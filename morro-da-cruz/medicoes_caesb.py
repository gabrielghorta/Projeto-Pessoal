"""Medições que a Caesb já fez fora do sistema (D-252): a quantidade e o valor de cada item do BM, como estão no BM da
medição. A 1ª está aprovada; a 2ª foi executada e ainda espera a aprovação (PROVISORIA).

Ficam à parte da medição do sistema, que continua de TESTE (D-56): servem de histórico, mostram o que cada item já teve
medido e entram pela carga (carga_obra.py). As tabelas são criadas aqui, sem mudar a versão do esquema: o banco
oficial já no ar ganha as tabelas na primeira carga."""
import hashlib
import json

import servicos as S
from servicos import RegraViolada, _agora, _one, _rows, transacao

SITUACOES = {"APROVADA": "aprovada pela Caesb", "PROVISORIA": "executada, aguardando a aprovação da Caesb"}
DDL = (
    """CREATE TABLE IF NOT EXISTS medicoes_caesb (
  id INTEGER PRIMARY KEY,
  numero INTEGER NOT NULL UNIQUE CHECK (numero > 0),
  periodo_ini TEXT NOT NULL,
  periodo_fim TEXT NOT NULL,
  situacao TEXT NOT NULL CHECK (situacao IN ('APROVADA','PROVISORIA')),
  fonte TEXT NOT NULL,
  impressao TEXT NOT NULL,
  registrada_por TEXT NOT NULL, registrada_em TEXT NOT NULL,
  atualizada_por TEXT, atualizada_em TEXT
)""",
    """CREATE TABLE IF NOT EXISTS medicoes_caesb_itens (
  medicao_id INTEGER NOT NULL REFERENCES medicoes_caesb(id),
  bm_item_id INTEGER NOT NULL REFERENCES bm_itens(id),
  quantidade REAL NOT NULL,
  valor REAL NOT NULL,
  PRIMARY KEY (medicao_id, bm_item_id)
)""")


def garantir(conn):
    for cmd in DDL:
        conn.execute(cmd)


def existe(conn):
    return bool(_one(conn, "SELECT 1 FROM sqlite_master WHERE type='table' AND name='medicoes_caesb'"))


def _num(v, rotulo):
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise RegraViolada(f"{rotulo}: número inválido ({v!r}).") from None
    if x != x or abs(x) == float("inf"):
        raise RegraViolada(f"{rotulo}: número inválido.")
    return x


def registrar(conn, numero, periodo_ini, periodo_fim, situacao, itens, fonte, por):
    """Grava a medição da Caesb (ou a atualiza, se o BM mudou ou a situação mudou). Devolve o que aconteceu."""
    numero = int(numero)
    if numero <= 0:
        raise RegraViolada("Número da medição inválido.")
    if situacao not in SITUACOES:
        raise RegraViolada("Situação da medição: APROVADA ou PROVISORIA.")
    if not (str(periodo_ini or "")[:10] and str(periodo_fim or "")[:10] and periodo_ini <= periodo_fim):
        raise RegraViolada("Informe o período da medição (início e fim).")
    if not str(fonte or "").strip():
        raise RegraViolada("Informe o arquivo do BM de onde vieram as quantidades.")
    linhas = {}
    for it in itens or []:
        b = S._bm_item(conn, str(it.get("item") or "").strip())
        if not b:
            raise RegraViolada(f"Item {it.get('item')!r} não existe no BM importado.")
        q, v = _num(it.get("quantidade"), f"{b['item']} quantidade"), _num(it.get("valor"), f"{b['item']} valor")
        if q < 0 or v < 0 or (q == 0 and v == 0):
            raise RegraViolada(f"{b['item']}: quantidade e valor precisam ser positivos.")
        if b["id"] in linhas:
            raise RegraViolada(f"{b['item']} aparece duas vezes na medição {numero}.")
        linhas[b["id"]] = (round(q, 6), round(v, 2))
    if not linhas:
        raise RegraViolada(f"A medição {numero} não tem nenhum item.")
    impressao = hashlib.sha256(json.dumps([situacao, periodo_ini, periodo_fim, sorted(linhas.items())]).encode()).hexdigest()
    with transacao(conn):
        garantir(conn)
        atual = _one(conn, "SELECT * FROM medicoes_caesb WHERE numero=?", numero)
        if atual and atual["impressao"] == impressao:
            return {"numero": numero, "acao": "ja_registrada"}
        if atual:
            if atual["situacao"] == "APROVADA" and situacao == "APROVADA":
                raise RegraViolada(f"A {numero}ª medição já está registrada como aprovada com outras quantidades. "
                                   "Medição aprovada não muda pela carga.")
            conn.execute("DELETE FROM medicoes_caesb_itens WHERE medicao_id=?", (atual["id"],))
            conn.execute("""UPDATE medicoes_caesb SET periodo_ini=?,periodo_fim=?,situacao=?,fonte=?,impressao=?,
                            atualizada_por=?,atualizada_em=? WHERE id=?""",
                         (periodo_ini, periodo_fim, situacao, fonte.strip(), impressao, por, _agora(), atual["id"]))
            mid, acao = atual["id"], "atualizada"
        else:
            mid = conn.execute("""INSERT INTO medicoes_caesb(numero,periodo_ini,periodo_fim,situacao,fonte,impressao,
                                  registrada_por,registrada_em) VALUES (?,?,?,?,?,?,?,?)""",
                               (numero, periodo_ini, periodo_fim, situacao, fonte.strip(), impressao, por, _agora())).lastrowid
            acao = "registrada"
        conn.executemany("INSERT INTO medicoes_caesb_itens VALUES (?,?,?,?)",
                         [(mid, bid, q, v) for bid, (q, v) in sorted(linhas.items())])
    return {"numero": numero, "acao": acao, "itens": len(linhas), "valor": round(sum(v for _, v in linhas.values()), 2)}


def listar(conn):
    """As medições da Caesb, da mais antiga para a mais nova, com os itens na ordem do BM."""
    if not existe(conn):
        return []
    out = []
    for m in _rows(conn.execute("SELECT * FROM medicoes_caesb ORDER BY numero")):
        itens = _rows(conn.execute(
            """SELECT b.item, b.descricao, b.unidade, b.quantidade contrato, i.quantidade, i.valor
               FROM medicoes_caesb_itens i JOIN bm_itens b ON b.id=i.bm_item_id WHERE i.medicao_id=? ORDER BY b.id""",
            (m["id"],)))
        out.append(dict(m, situacao_nome=SITUACOES[m["situacao"]], itens=itens,
                        valor=round(sum(i["valor"] for i in itens), 2)))
    return out


def medido_por_item(conn, so_aprovadas=False):
    """{item do BM: quantidade já medida pela Caesb}, somando as medições (só as aprovadas, se pedido)."""
    if not existe(conn):
        return {}
    filtro = "WHERE m.situacao='APROVADA'" if so_aprovadas else ""
    return {r["item"]: r["q"] for r in conn.execute(
        f"""SELECT b.item, SUM(i.quantidade) q FROM medicoes_caesb_itens i JOIN medicoes_caesb m ON m.id=i.medicao_id
            JOIN bm_itens b ON b.id=i.bm_item_id {filtro} GROUP BY b.item""")}
