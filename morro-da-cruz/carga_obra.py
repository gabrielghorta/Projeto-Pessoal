"""Carga dos dados reais da obra no banco do site, a partir de um pacote privado (D-251).

O repositório é público: notas de serviço, ordens de compra e medições reais não entram nele. O pacote é um .zip (ou
uma pasta) com o `carga.json` e os arquivos que ele cita. Ele fica fora do Git, é enviado para o PythonAnywhere pela
aba Files e aplicado por este comando, com o site parado:

    python3.13 carga_obra.py ~/carga_obra.zip --por <login>              # só simula: diz o que faria e desfaz
    python3.13 carga_obra.py ~/carga_obra.zip --por <login> --aplicar    # faz o backup verificado e grava

Cada passo usa a mesma regra do site, com o login informado como autor:
- ns_topografia: a planilha de locação e os croquis (ns_locacao.enviar, D-225); as faixas que o site não liga sozinho
  são ligadas pelos `vinculos` do pacote, com os mesmos limites da tela (ns_locacao.vincular).
- ordens_compra: cada ordem de compra vira a requisição (o que foi comprado) e o pedido de compra emitido. Sem nota
  fiscal ainda, a requisição fica "aguardando a entrega". Linha sem material do catálogo fica "a identificar".
- medicoes_caesb: a medição que a Caesb já fez fora do sistema (medicoes_caesb.py, D-252).
Rodar de novo não duplica: o que já está gravado é pulado."""
import argparse
import base64
import json
import os
import re
import sys
import zipfile

import compras as C
import medicoes_caesb as MC
import ns_locacao as NL
import servicos as S
from servicos import RegraViolada, _agora, _one, transacao

MANIFESTO = "carga.json"
LIMITE_ARQUIVO = 64 * 2 ** 20


class Pacote:
    """O carga.json e os arquivos do pacote (.zip ou pasta). Só lê arquivos citados, pelo nome, dentro do pacote."""

    def __init__(self, caminho):
        self.caminho = caminho
        if os.path.isdir(caminho):
            self._zip = None
        elif zipfile.is_zipfile(caminho):
            self._zip = zipfile.ZipFile(caminho)
        else:
            raise RegraViolada(f"{caminho}: o pacote precisa ser um .zip ou uma pasta.")
        self.dados = json.loads(self.ler(MANIFESTO).decode("utf-8"))
        if not isinstance(self.dados, dict):
            raise RegraViolada(f"{MANIFESTO} inválido.")

    def ler(self, nome):
        nome = str(nome or "").replace("\\", "/").lstrip("/")
        if not nome or ".." in nome.split("/"):
            raise RegraViolada(f"Arquivo inválido no pacote: {nome!r}.")
        try:
            if self._zip:
                info = self._zip.getinfo(nome)
                if info.file_size > LIMITE_ARQUIVO:
                    raise RegraViolada(f"{nome}: maior que {LIMITE_ARQUIVO // 2 ** 20} MB.")
                return self._zip.read(info)
            with open(os.path.join(self.caminho, *nome.split("/")), "rb") as f:
                return f.read(LIMITE_ARQUIVO + 1)
        except (KeyError, FileNotFoundError):
            raise RegraViolada(f"O pacote não tem o arquivo {nome!r}.") from None

    def b64(self, nome):
        return base64.b64encode(self.ler(nome)).decode()


def _exigir_autor(conn, por):
    u = _one(conn, "SELECT * FROM usuarios WHERE lower(login)=lower(?)", por)
    if not u or not u["ativo"]:
        raise RegraViolada(f"Usuário {por!r} não existe ou está desativado neste banco: informe o seu login em --por.")
    return u["login"]


# ------------------------------------------------------------------ notas de serviço de topografia (planilha de locação)
def _faixa(conn, f):
    """A faixa do pacote pelas linhas da 06.1 do trecho físico (`membros`), não pelo id do trecho físico, que é
    calculado: o id certo é achado aqui, no banco em que a carga roda."""
    import topologia as TP
    membros = [str(m) for m in f.get("membros") or []]
    fis = [x for x in TP.trechos_fisicos(conn) if [m["ponto"] for m in x["membros"]] == membros]
    if len(fis) != 1:
        raise RegraViolada(f"Trecho físico com as linhas {membros} não encontrado na 06.1 deste banco. Nada foi gravado.")
    fim = fis[0]["extensao_m"] if f.get("fim_m") in (None, "fim") else f["fim_m"]
    return {"fisico_id": fis[0]["id"], "ini_m": f.get("ini_m", 0), "fim_m": fim}


def carregar_ns(conn, pac, item, por, hoje=None):
    nome = os.path.basename(item["planilha"])
    croquis = [{"croqui_b64": pac.b64(c), "nome": os.path.basename(c)} for c in item.get("croquis") or []]
    r = NL.enviar(conn, pac.b64(item["planilha"]), nome, croquis, por, item.get("zona"), item.get("pb"), hoje,
                  sem_croqui=not croquis)
    out = {"passo": "NS de topografia", "arquivo": nome, "ns_id": r["id"], "sem_croqui": not croquis,
           "acao": "ja_registrada" if r.get("repetida") else "registrada", "gravado_m": r.get("gravado_m", 0.0),
           "ligadas": []}
    for v in item.get("vinculos") or []:
        seg = _one(conn, "SELECT * FROM ns_segmentos WHERE ns_id=? AND ordem=?", r["id"], int(v["ordem"]))
        if not seg or (seg["de"], seg["para"]) != (v["de"], v["para"]):
            raise RegraViolada(f"{nome}: a faixa {v['ordem']} ({v['de']} → {v['para']}) não é a que o site leu "
                               f"({seg['de'] if seg else '—'} → {seg['para'] if seg else '—'}). Nada foi gravado.")
        if seg["situacao"] not in NL.A_CONFERIR:
            continue
        g = NL.vincular(conn, r["id"], seg["id"], [_faixa(conn, f) for f in v["faixas"]], por)
        out["gravado_m"] = round(out["gravado_m"] + g["gravado_m"], 3)
        out["ligadas"].append(v["ordem"])
    faltam = [x["ordem"] for x in S._rows(conn.execute(
        f"SELECT ordem FROM ns_segmentos WHERE ns_id=? AND situacao IN {tuple(NL.A_CONFERIR)} ORDER BY ordem", (r["id"],)))]
    out["faixas_a_ligar"] = faltam
    return out


# ------------------------------------------------------------------ ordens de compra: requisição + pedido emitido
def _fornecedor(conn, f, por):
    cnpj = re.sub(r"\D", "", str(f.get("cnpj") or ""))
    atual = _one(conn, "SELECT id FROM fornecedores WHERE cnpj=?", cnpj)
    return atual["id"] if atual else C.cadastrar_fornecedor(conn, cnpj, f.get("nome"), por, f.get("contato"))


def carregar_ordem_compra(conn, oc, por):
    """A ordem de compra emitida pela Ankara: a requisição com o que foi comprado (obra toda) e o pedido de compra,
    com o fornecedor, a data, o prazo e o preço de cada item do catálogo. Sem nota fiscal, fica aguardando a entrega."""
    numero = str(oc.get("numero") or "").strip()
    if not numero:
        raise RegraViolada("Ordem de compra sem número.")
    atual = _one(conn, "SELECT id, solicitacao_id FROM pedidos_compra WHERE numero=?", numero)
    if atual:
        return {"passo": "ordem de compra", "numero": numero, "acao": "ja_registrada", "requisicao": atual["solicitacao_id"]}
    data, itens = str(oc.get("data") or "")[:10], oc.get("itens") or []
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", data):
        raise RegraViolada(f"OC {numero}: data de emissão inválida.")
    if not itens:
        raise RegraViolada(f"OC {numero}: sem itens.")
    linhas = []
    for it in itens:
        q, vu = float(it.get("quantidade") or 0), float(it.get("valor_unitario") or 0)
        desc = str(it.get("descricao") or "").strip()
        if q <= 0 or vu < 0 or not desc:
            raise RegraViolada(f"OC {numero}: item com descrição, quantidade > 0 e preço ≥ 0.")
        mid = it.get("material_id")
        if mid:
            C._material_compravel(conn, mid)
        linhas.append((mid, desc, q, vu, str(it.get("unidade") or "UN").upper()))
    total = oc.get("total")
    valor = f"{float(total):,.2f}".replace(",", "§").replace(".", ",").replace("§", ".") if total else None
    motivo = (f"Ordem de compra {numero} de {oc['fornecedor'].get('nome')}" + (f", total R$ {valor}" if valor else "")
              + (f". {oc['observacao']}" if oc.get("observacao") else "."))
    with transacao(conn):
        fid = _fornecedor(conn, oc["fornecedor"], por)
        sid = conn.execute("INSERT INTO solicitacoes_compra(data,solicitante,motivo,criada_em) VALUES (?,?,?,?)",
                           (data, por, motivo, _agora())).lastrowid
        for mid, desc, q, _, un in linhas:
            if mid:
                conn.execute("INSERT INTO solicitacao_itens(solicitacao_id,material_id,quantidade) VALUES (?,?,?)", (sid, mid, q))
            else:
                conn.execute("""INSERT INTO solicitacao_avulsos(solicitacao_id,descricao,quantidade,unidade,documento_id)
                                VALUES (?,?,?,?,NULL)""", (sid, desc, q, un if un in ("UN", "M", "KG", "M2", "M3", "L", "PC") else "UN"))
        pid = conn.execute(
            """INSERT INTO pedidos_compra(numero,data,fornecedor_id,solicitacao_id,prazo,faturamento_etapas,emitido_por,emitido_em)
               VALUES (?,?,?,?,?,0,?,?)""", (numero, data, fid, sid, oc.get("prazo"), por, _agora())).lastrowid
        for mid, _, q, vu, _ in linhas:
            if mid:
                conn.execute("INSERT INTO pedido_itens(pedido_id,material_id,quantidade,valor_unitario) VALUES (?,?,?,?)",
                             (pid, mid, q, vu))
    return {"passo": "ordem de compra", "numero": numero, "acao": "registrada", "requisicao": sid,
            "itens": sum(1 for x in linhas if x[0]), "a_identificar": sum(1 for x in linhas if not x[0])}


# ------------------------------------------------------------------ o executado dos diários de obra (D-253)
def carregar_execucao(conn, ex, por, equipe=None):
    """Cada dia do diário de obra, já em metros do trecho da 06.1 (a estaca da NS de topografia da rede convertida):
    a escavação (etapa complementar) e o assentamento (apontamento da equipe, informado, sem NS do dia). O que já está
    registrado no mesmo intervalo é pulado. Sem a equipe cadastrada com integrantes, só a escavação entra."""
    import equipes as EQ
    import regras as R
    t = S.alvo(conn, "TRECHO", ex["ponto"], operacao=True)
    eq, motivo_eq = equipe or ex.get("equipe"), None
    try:
        EQ.exigir(conn, eq)
    except RegraViolada as e:
        motivo_eq = f"equipe {eq}: {e}"
    feito = {"ESCAVADO": 0.0, "ASSENTADO": 0.0}
    for d in ex["dias"]:
        a, b, data = float(d["ini_m"]), float(d["fim_m"]), d["data"]
        ref = d["referencia"]
        cob = R.unir_intervalos([(x["ini_m"], x["fim_m"]) for x in S.etapas_complementares(conn, t["id"], "ESCAVADO")])
        if R.fora_da_cobertura((a, b), cob):
            S.registrar_etapa_complementar(conn, t["id"], "ESCAVADO", a, b, data, por, ref)
            feito["ESCAVADO"] += b - a
        if motivo_eq:
            continue
        cob = R.unir_intervalos([(x["ini_m"], x["fim_m"]) for x in S.intervalos(conn, t["id"], "ASSENTADO")])
        if R.fora_da_cobertura((a, b), cob):
            S.apontar(conn, data, eq, "TRECHO", t["id"], intervalos_novos=[
                {"etapa": "ASSENTADO", "ini_m": a, "fim_m": b, "referencia": ref}], informado_por=por,
                motivo_sem_ns=f"Diário de obra da Caesb de {'/'.join(reversed(data.split('-')))}")
            feito["ASSENTADO"] += b - a
    return {"passo": "execução", "ponto": t["ponto"], "escavado_m": round(feito["ESCAVADO"], 3),
            "assentado_m": round(feito["ASSENTADO"], 3), "sem_equipe": motivo_eq}


# ------------------------------------------------------------------ a carga inteira
def aplicar(conn, pac, por, hoje=None, equipe=None):
    """Aplica o pacote, passo a passo; cada passo é tudo ou nada. Devolve o relatório."""
    por = _exigir_autor(conn, por)
    d, rel = pac.dados, []
    for item in d.get("ns_topografia") or []:
        rel.append(carregar_ns(conn, pac, item, por, hoje))
    for oc in d.get("ordens_compra") or []:
        rel.append(carregar_ordem_compra(conn, oc, por))
    for m in d.get("medicoes_caesb") or []:
        r = MC.registrar(conn, m["numero"], m["periodo_ini"], m["periodo_fim"], m["situacao"], m["itens"], m["fonte"], por)
        rel.append(dict(r, passo="medição da Caesb"))
    for ex in d.get("execucoes") or []:
        rel.append(carregar_execucao(conn, ex, por, equipe))
    return rel


def _linha(r):
    if r["passo"] == "NS de topografia":
        acao = "já estava registrada" if r["acao"] == "ja_registrada" else "registrada"
        txt = (f"NS de topografia {r['arquivo']}: {acao}; " + f"{r['gravado_m']:.2f}".replace(".", ",") + " m liberados agora"
               + (f"; faixas ligadas pela carga: {r['ligadas']}" if r["ligadas"] else ""))
        txt += f"; faixas que ainda pedem a ligação na tela: {r['faixas_a_ligar']}" if r["faixas_a_ligar"] else ""
        return txt + ("; sem croqui (pendente)" if r.get("sem_croqui") else "")
    if r["passo"] == "execução":
        m = lambda v: f"{v:.2f}".replace(".", ",")
        txt = f"Execução em {r['ponto']} pelos diários: {m(r['escavado_m'])} m escavados e {m(r['assentado_m'])} m assentados agora"
        return txt + (f". ASSENTAMENTO NÃO LANÇADO, {r['sem_equipe']} Crie a equipe com os integrantes em Equipes e rode "
                      "a carga de novo." if r["sem_equipe"] else "")
    if r["passo"] == "ordem de compra":
        if r["acao"] == "ja_registrada":
            return f"Ordem de compra {r['numero']}: já estava registrada (requisição {r['requisicao']})"
        return (f"Ordem de compra {r['numero']}: requisição {r['requisicao']}, aguardando a entrega; {r['itens']} item(ns) "
                f"do catálogo" + (f", {r['a_identificar']} a identificar" if r["a_identificar"] else ""))
    if r["acao"] == "ja_registrada":
        return f"{r['numero']}ª medição da Caesb: já estava registrada"
    valor = f"{r['valor']:,.2f}".replace(",", "§").replace(".", ",").replace("§", ".")
    return f"{r['numero']}ª medição da Caesb: {r['acao']}, {r['itens']} itens, R$ {valor} (sem BDI e sem o K)"


def main(argv=None):
    import backup
    import nuvem
    ap = argparse.ArgumentParser(description="Carga dos dados reais da obra (pacote privado, fora do Git).")
    ap.add_argument("pacote", help="o .zip (ou a pasta) com o carga.json")
    ap.add_argument("--por", required=True, help="seu login no site: fica como autor de cada registro")
    ap.add_argument("--db", default=None, help="banco (padrão: o oficial do site)")
    ap.add_argument("--aplicar", action="store_true", help="grava de verdade (sem ele, só simula)")
    ap.add_argument("--equipe", default=None, help="equipe que executou (padrão: a do pacote)")
    a = ap.parse_args(argv)
    backup.utf8_console()
    db = a.db or nuvem.bancos()[0]
    if not os.path.exists(db):
        print(f"Banco oficial não encontrado em {db}. Crie o banco oficial antes (docs/NUVEM.md §3).")
        return 2
    try:
        pac = Pacote(a.pacote)
        conn = S.conectar(db)
    except (RegraViolada, S.EsquemaAntigo, json.JSONDecodeError) as e:
        print(f"Recusado: {e}")
        return 2
    if a.aplicar:
        pasta = backup.criar(db, os.path.join(os.path.dirname(os.path.abspath(db)), "backups"),
                             os.path.join(os.path.dirname(os.path.abspath(db)), "fotos"), rotulo="antes-da-carga")
        print(f"Backup verificado: {pasta}")
    conn.execute("BEGIN IMMEDIATE")
    try:
        rel = aplicar(conn, pac, a.por, equipe=a.equipe)
    except RegraViolada as e:
        conn.execute("ROLLBACK")
        conn.close()
        print(f"Recusado, nada foi gravado: {e}")
        return 1
    conn.execute("COMMIT" if a.aplicar else "ROLLBACK")
    conn.close()
    print(("GRAVADO" if a.aplicar else "SIMULAÇÃO (nada foi gravado; rode de novo com --aplicar)") + f" em {db}:")
    for r in rel:
        print(" - " + _linha(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
