"""Carga dos dados reais pelo console (carga_obra.py, D-251), medições da Caesb (medicoes_caesb.py, D-252) e a
requisição com a ordem de compra aguardando a entrega. Na base real das planilhas; NS, fornecedor e valores sintéticos."""
import contextlib
import io
import json
import os
import zipfile

from base_real import TR006, TR007, TR020, BaseReal
from test_ns_locacao import folhas, xlsx
import carga_obra as CG
import medicoes_caesb as MC
import ns_sintetica as NSS
from servicos import RegraViolada

FORNECEDOR = {"nome": "FORNECEDOR DE TESTE LTDA", "cnpj": "11.222.333/0001-81"}
LUVA_63, COLARINHO_63 = "5.1_1.14.27", "5.1_1.14.9"


def oc(numero="900001", **kw):
    d = {"numero": numero, "data": "2026-11-10", "prazo": "2026-11-25", "total": 1000.0, "fornecedor": FORNECEDOR,
         "itens": [{"descricao": "Luva de eletrofusão DE 63", "quantidade": 20, "valor_unitario": 30.0, "material_id": LUVA_63},
                   {"descricao": "Flange DN 63", "quantidade": 4, "valor_unitario": 100.0}]}
    d.update(kw)
    return d


def medicao(numero=1, situacao="APROVADA", q=100.0):
    return {"numero": numero, "periodo_ini": f"2026-{9 + numero:02d}-01", "periodo_fim": f"2026-{9 + numero:02d}-30",
            "situacao": situacao, "fonte": "BM de teste",
            "itens": [{"item": "1.2_5.1.2", "quantidade": q, "valor": round(q * 90.39, 2)},
                      {"item": "2.2_5.8.43", "quantidade": 22.0, "valor": 410.08}]}


VINCULO = {"ordem": 2, "de": "NÓ 9.1 · 13+17,99", "para": "CURVA · 28+13,97",
           "faixas": [{"membros": ["Zona03_PB08_Rede_TR007", "Zona03_PB08_Rede_TR006"], "ini_m": 0}]}


class TestMedicoesCaesb(BaseReal):
    def test_registra_atualiza_a_provisoria_e_nao_muda_a_aprovada(self):
        self.assertEqual(MC.listar(self.c), [])                               # sem tabela ainda: lista vazia
        r = MC.registrar(self.c, **{k: v for k, v in medicao().items()}, por="eng1")
        self.assertEqual((r["acao"], r["itens"], r["valor"]), ("registrada", 2, 9449.08))
        self.assertEqual(MC.registrar(self.c, **medicao(), por="eng1")["acao"], "ja_registrada")
        with self.assertRaisesRegex(RegraViolada, "aprovada"):
            MC.registrar(self.c, **medicao(q=101.0), por="eng1")
        MC.registrar(self.c, **medicao(2, "PROVISORIA"), por="eng1")
        self.assertEqual(MC.registrar(self.c, **medicao(2, "PROVISORIA", q=50.0), por="eng1")["acao"], "atualizada")
        self.assertEqual(MC.registrar(self.c, **medicao(2, "APROVADA", q=50.0), por="eng1")["acao"], "atualizada")
        ms = MC.listar(self.c)
        self.assertEqual([(m["numero"], m["situacao"], len(m["itens"])) for m in ms], [(1, "APROVADA", 2), (2, "APROVADA", 2)])
        self.assertEqual(MC.medido_por_item(self.c)["1.2_5.1.2"], 150.0)
        self.assertEqual(MC.medido_por_item(self.c)["2.2_5.8.43"], 44.0)

    def test_item_fora_do_bm_ou_repetido_e_recusado(self):
        m = medicao()
        m["itens"].append({"item": "9.9_9.9.9", "quantidade": 1, "valor": 1})
        with self.assertRaisesRegex(RegraViolada, "não existe no BM"):
            MC.registrar(self.c, **m, por="eng1")
        m["itens"][-1] = dict(m["itens"][0])
        with self.assertRaisesRegex(RegraViolada, "duas vezes"):
            MC.registrar(self.c, **m, por="eng1")
        with self.assertRaisesRegex(RegraViolada, "Situação"):
            MC.registrar(self.c, **medicao(situacao="ABERTA"), por="eng1")

    def test_rota_mostra_a_quem_ve_a_medicao(self):
        MC.registrar(self.c, **medicao(), por="eng1")
        r = self.ok(self.cli("eng1").get("/api/medicoes-caesb"))
        self.assertEqual((r[0]["numero"], r[0]["situacao_nome"], r[0]["valor"]), (1, "aprovada pela Caesb", 9449.08))
        self.assertEqual(self.cli("enc3").get("/api/medicoes-caesb")[0], 403)


class TestOrdemCompra(BaseReal):
    def test_ordem_de_compra_vira_requisicao_aguardando_a_entrega(self):
        r = CG.carregar_ordem_compra(self.c, oc(), "eng1")
        self.assertEqual((r["acao"], r["itens"], r["a_identificar"]), ("registrada", 1, 1))
        s = next(x for x in self.ok(self.cli("eng1").get("/api/solicitacoes"))["solicitacoes"] if x["id"] == r["requisicao"])
        self.assertEqual(s["situacao"], "AGUARDANDO")
        self.assertIsNone(s["frente_id"])                                     # a compra é da obra toda
        self.assertEqual([(c["numero"], c["fornecedor"], c["prazo"]) for c in s["compras"]],
                         [("900001", "FORNECEDOR DE TESTE LTDA", "2026-11-25")])
        self.assertEqual([(f["material_id"], f["quantidade"]) for f in s["falta"]], [(LUVA_63, 20)])
        self.assertEqual(s["a_identificar"], 1)
        self.assertIn("total R$ 1.000,00", s["motivo"])
        self.assertEqual(CG.carregar_ordem_compra(self.c, oc(), "eng1")["acao"], "ja_registrada")
        self.assertEqual(self.n("pedidos_compra"), 1)
        CG.carregar_ordem_compra(self.c, oc("900002", itens=[oc()["itens"][0]]), "eng1")
        self.assertEqual(self.n("fornecedores"), 1)                           # o mesmo CNPJ não é cadastrado de novo

    def test_requisicao_sem_compra_continua_aberta(self):
        CG.carregar_ordem_compra(self.c, oc(), "eng1")
        self.c.execute("UPDATE pedidos_compra SET status='CANCELADO'")
        s = self.ok(self.cli("eng1").get("/api/solicitacoes"))["solicitacoes"][0]
        self.assertEqual((s["situacao"], s["compras"]), ("ABERTA", []))    # pedido cancelado: volta a aberta

    def test_ordem_invalida_e_recusada_sem_gravar(self):
        with self.assertRaisesRegex(RegraViolada, "quantidade > 0"):
            CG.carregar_ordem_compra(self.c, oc(itens=[dict(oc()["itens"][0], quantidade=0)]), "eng1")
        with self.assertRaisesRegex(RegraViolada, "CNPJ"):
            CG.carregar_ordem_compra(self.c, oc(fornecedor={"nome": "X", "cnpj": "11.111.111/1111-11"}), "eng1")
        self.assertEqual(self.n("solicitacoes_compra"), 0)


class TestPacote(BaseReal):
    def pacote(self, vinculo=VINCULO, **kw):
        man = {"ns_topografia": [{"planilha": "ns/locacao.xlsx", "croquis": ["ns/croqui.pdf"], "zona": "Zona03", "pb": "PB08",
                                  "vinculos": [vinculo]}],
               "ordens_compra": [oc()], "medicoes_caesb": [medicao(), medicao(2, "PROVISORIA")]}
        man.update(kw)
        caminho = os.path.join(self.tmp, "carga.zip")
        with zipfile.ZipFile(caminho, "w") as z:
            z.writestr("carga.json", json.dumps(man, ensure_ascii=False))
            z.writestr("ns/locacao.xlsx", xlsx(folhas()))
            z.writestr("ns/croqui.pdf", NSS.pdf_de_texto(["PLANTA DE LOCAÇÃO\nNº DA PRANCHA: 9/12"]))
        return caminho

    def rodar(self, *args):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            cod = CG.main([*args, "--db", self.db])
        return cod, saida.getvalue()

    def test_simula_aplica_e_nao_duplica(self):
        p = self.pacote()
        cod, txt = self.rodar(p, "--por", "eng1")
        self.assertEqual(cod, 0, txt)
        self.assertIn("SIMULAÇÃO", txt)
        self.assertEqual((self.n("notas_servico"), self.n("pedidos_compra")), (0, 0))   # simular não grava nada
        cod, txt = self.rodar(p, "--por", "eng1", "--aplicar")
        self.assertEqual(cod, 0, txt)
        self.assertIn("Backup verificado", txt)
        self.assertIn("faixas ligadas pela carga: [2]", txt)
        self.assertIn("2ª medição da Caesb: registrada", txt)
        self.assertEqual(self.liberacoes(TR020), [(0.0, 277.99, "locacao.xlsx", True)])
        self.assertEqual(self.liberacoes(TR007), [(0.0, 2.51, "locacao.xlsx", True)])
        self.assertEqual(self.liberacoes(TR006), [(0.0, 293.47, "locacao.xlsx", True)])
        self.assertEqual([m["situacao"] for m in MC.listar(self.c)], ["APROVADA", "PROVISORIA"])
        cod, txt = self.rodar(p, "--por", "eng1", "--aplicar")
        self.assertEqual(cod, 0, txt)
        self.assertIn("já estava registrada", txt)
        self.assertEqual((self.n("notas_servico"), self.n("pedidos_compra"), self.n("solicitacoes_compra")), (1, 1, 1))

    def test_faixa_diferente_da_lida_recusa_tudo(self):
        cod, txt = self.rodar(self.pacote(dict(VINCULO, para="NÓ 99.1 · 28+13,97")), "--por", "eng1", "--aplicar")
        self.assertEqual(cod, 1)
        self.assertIn("não é a que o site leu", txt)
        self.assertEqual((self.n("notas_servico"), self.n("pedidos_compra")), (0, 0))
        self.assertFalse(MC.existe(self.c))

    def test_trecho_fisico_inexistente_e_autor_desconhecido(self):
        ruim = dict(VINCULO, faixas=[{"membros": ["Zona03_PB08_Rede_TR999"], "ini_m": 0}])
        cod, txt = self.rodar(self.pacote(ruim), "--por", "eng1", "--aplicar")
        self.assertEqual(cod, 1)
        self.assertIn("não encontrado na 06.1", txt)
        cod, txt = self.rodar(self.pacote(), "--por", "ninguem")
        self.assertEqual(cod, 1)
        self.assertIn("não existe ou está desativado", txt)

    def test_arquivo_fora_do_pacote_e_recusado(self):
        p = self.pacote(ns_topografia=[{"planilha": "../segredo.xlsx", "croquis": []}])
        cod, txt = self.rodar(p, "--por", "eng1")
        self.assertEqual(cod, 1)
        self.assertIn("Arquivo inválido", txt)


class TestDiariosERede1(BaseReal):
    """D-253 e D-254: a NS sem croqui pela carga, a folha sem o total e o executado dos diários."""

    def pacote(self, croquis=True, execucoes=()):
        man = {"ns_topografia": [{"planilha": "ns/locacao.xlsx", "croquis": ["ns/croqui.pdf"] if croquis else [],
                                  "zona": "Zona03", "pb": "PB08", "vinculos": [VINCULO]}],
               "execucoes": list(execucoes)}
        caminho = os.path.join(self.tmp, "carga.zip")
        with zipfile.ZipFile(caminho, "w") as z:
            z.writestr("carga.json", json.dumps(man, ensure_ascii=False))
            z.writestr("ns/locacao.xlsx", xlsx(folhas()))
            z.writestr("ns/croqui.pdf", NSS.pdf_de_texto(["PLANTA DE LOCAÇÃO"]))
        return caminho

    def rodar(self, *args):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            cod = CG.main([*args, "--db", self.db])
        return cod, saida.getvalue()

    def test_folha_sem_total_e_rede_com_zero_a_esquerda(self):
        import ns_leitura as L
        abas = folhas()
        abas[0][1][(1, 24)], abas[1][1][(1, 24)] = "No. Folha:01", "No. Folha: 02"
        abas[1][1][(3, 6)] = "TRECHO: SUB ADUTORA REDE 04 PEAD 160mm"
        ns = L.ler_locacao(xlsx(abas), "10239/2026", "2026-11-15")
        self.assertEqual((ns["total_geral"], ns["cabecalho"]["total_folhas"]), (573.97, 2))
        self.assertTrue(any("não traz o total de folhas" in a for a in ns["avisos"]))
        abas[1][1][(1, 24)] = "No. Folha: 02/03"                           # uma folha diz 3: faltam folhas
        with self.assertRaisesRegex(L.LeituraRecusada, "faltando"):
            L.ler_locacao(xlsx(abas), "10239/2026", "2026-11-15")

    def test_ns_sem_croqui_entra_com_aviso(self):
        cod, txt = self.rodar(self.pacote(croquis=False), "--por", "eng1", "--aplicar")
        self.assertEqual(cod, 0, txt)
        self.assertIn("sem croqui (pendente)", txt)
        self.assertEqual(self.liberacoes(TR006), [(0.0, 293.47, "locacao.xlsx", True)])
        leitura = json.loads(self.c.execute("SELECT leitura FROM notas_servico").fetchone()[0])
        self.assertIn("croqui da topografia está pendente", " ".join(leitura.get("avisos_croqui") or []))

    def test_executado_dos_diarios_escava_e_assenta_sem_duplicar(self):
        ex = {"ponto": TR020, "equipe": "Zona03", "dias": [
            {"data": "2026-11-18", "ini_m": 0, "fim_m": 22, "referencia": "Diário de 18/11: est. 0+00 à 1+02"},
            {"data": "2026-11-19", "ini_m": 22, "fim_m": 31, "referencia": "Diário de 19/11: est. 1+02 à 1+11"}]}
        cod, txt = self.rodar(self.pacote(execucoes=[dict(ex, equipe="X9")]), "--por", "eng1", "--aplicar")
        self.assertEqual(cod, 0, txt)
        self.assertIn("31,00 m escavados e 0,00 m assentados", txt)                   # sem a equipe: só a escavação
        self.assertIn("ASSENTAMENTO NÃO LANÇADO", txt)
        cod, txt = self.rodar(self.pacote(execucoes=[ex]), "--por", "eng1", "--aplicar")
        self.assertIn("0,00 m escavados e 31,00 m assentados", txt)
        iv = self.c.execute("""SELECT ini_m, fim_m, data, origem FROM intervalos_execucao i JOIN trechos t ON t.id=i.trecho_id
                               WHERE t.ponto=? AND etapa='ASSENTADO' ORDER BY ini_m""", (TR020,)).fetchall()
        self.assertEqual([tuple(r) for r in iv], [(0.0, 22.0, "2026-11-18", "INFORMADO"), (22.0, 31.0, "2026-11-19", "INFORMADO")])
        ap = self.c.execute("SELECT motivo_sem_ns FROM apontamentos ORDER BY id").fetchall()
        self.assertEqual([r[0] for r in ap], ["Diário de obra da Caesb de 18/11/2026", "Diário de obra da Caesb de 19/11/2026"])
        cod, txt = self.rodar(self.pacote(execucoes=[ex]), "--por", "eng1", "--aplicar")
        self.assertIn("0,00 m escavados e 0,00 m assentados", txt)
        self.assertEqual(self.n("apontamentos"), 2)
