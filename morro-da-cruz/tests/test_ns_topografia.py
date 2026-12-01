"""NS no modelo da topografia (ns_topografia): a planilha .xls ou .xlsx sem o PDF, a leitura, as conferências T01/T02,
o croqui conferido pela rede e pelo DN do título, e o registro pelo HTTP na base real. A NS é sintética
(tests/ns_topografia_sintetica.py)."""
import os
import sys
import unittest
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import ns_leitura as L  # noqa: E402
import ns_sintetica as NSS  # noqa: E402
import ns_topografia as T  # noqa: E402
import ns_topografia_sintetica as NTS  # noqa: E402
from base_real import TR006, TR007, TR020, BaseReal, b64  # noqa: E402

CONTRATO, HOJE = "10239/2026", "2026-12-01"
NUMERO = "REDE ZONA 03 PB08 PEAD 160MM (0+0,00 A 28+13,97)"


def ler(dados, **kw):
    return L.ler_documentos(planilha=dados, contrato_obra=CONTRATO, hoje=HOJE, **kw)


def falhas(ns):
    return {v["id"]: v["nivel"] for v in ns["verificacoes"] if not v["ok"]}


def elementos(ns):
    return [(l["elemento"], l["dist_acumulada"], l["dist_parcial"]) for g in ns["grupos"] for l in g["linhas"] if l["elemento"]]


class TestModelo(unittest.TestCase):
    def test_reconhece_o_modelo_e_nao_confunde_com_o_da_caesb(self):
        self.assertTrue(T.eh_modelo_topografia(NTS.xls()))
        self.assertTrue(T.eh_modelo_topografia(NTS.xlsx()))
        self.assertFalse(T.eh_modelo_topografia(NSS.xls_de_ns(**NSS.ns_zona03_pb08())))
        self.assertFalse(T.eh_modelo_topografia(b"%PDF-1.4 nada"))

    def test_le_as_duas_folhas_numa_rede_so(self):
        ns = ler(NTS.xls())
        self.assertEqual(ns["resultado"]["erros"], 0, ns["resultado"]["motivos"])
        self.assertTrue(ns["resultado"]["aceita"])
        cab = ns["cabecalho"]
        self.assertEqual((cab["numero"], cab["numero_int"], cab["contrato"], cab["data"], cab["total_folhas"], cab["modelo"]),
                         (NUMERO, None, CONTRATO, "2026-10-15", 2, "TOPOGRAFIA"))
        self.assertEqual([f["folha"] for f in ns["folhas"]], [1, 2])
        self.assertEqual(len(ns["grupos"]), 1)                              # as duas folhas têm o mesmo título
        g = ns["grupos"][0]
        self.assertEqual((g["material"], g["dn_mm"], g["extensao"], ns["total_geral"]), ("PEAD", 160, 573.97, 573.97))
        self.assertEqual(len(g["linhas"]), 31)                              # 29 estacas inteiras + NÓ9.1 + VRP-15
        self.assertEqual(elementos(ns), [("NÓ6.1", 0.0, 0.0), ("NÓ9.1", 277.99, 17.99), ("CURVA", 400.0, 20.0),
                                         ("VRP-15", 573.97, 13.97)])
        self.assertEqual([l["chave"] for l in g["linhas"] if l["elemento"]], ["NO6.1", "NO9.1", "CURVA", "VRP-15"])
        self.assertEqual(g["linhas"][0]["cota_terreno"], 1012.45)
        self.assertEqual(g["linhas"][0]["profundidade"], 1.4)
        av = " | ".join(ns["avisos"])
        self.assertIn("2 linha(s) repetida(s) juntada(s)", av)              # NÓ9.1 (fim de trecho e de folha) e a curva
        self.assertIn(f"não tem número: identificada pela rede e pelas estacas ({NUMERO})", av)
        self.assertIn(f"contrato em branco na NS: vale o da obra ({CONTRATO})", av)
        topo = next(a for a in ns["assinaturas"] if a["papel"] == "TOPOGRAFIA")
        self.assertEqual((topo["nome"], topo["crea"]), ("FULANO DE TAL", None))
        fis = next(a for a in ns["assinaturas"] if a["papel"] == "FISCALIZACAO")
        self.assertEqual((fis["empresa"], fis["nome"], fis["crea"]), ("CAESB", None, None))    # 000/D-DF é o modelo
        e07 = next(v for v in ns["verificacoes"] if v["id"] == "E07")
        self.assertEqual(e07["nivel"], "INFO")                              # estaca sem elemento é o normal aqui
        self.assertFalse({"A08", "A11", "A13", "A14"} & {v["id"] for v in ns["verificacoes"]})    # sem segmentos nem RESUMO
        self.assertTrue(all(v["ok"] for v in ns["verificacoes"] if v["id"] in ("T01", "T02")))

    def test_xlsx_le_igual_ao_xls(self):
        a, b = ler(NTS.xls()), ler(NTS.xlsx())
        self.assertTrue(b["resultado"]["aceita"])
        self.assertEqual(L.impressao_tecnica(a), L.impressao_tecnica(b))
        self.assertEqual(elementos(a), elementos(b))

    def test_uma_folha_so_e_contrato_escrito(self):
        ns = ler(NTS.xls(quebra=None, contrato="10.239/2026"))
        self.assertTrue(ns["resultado"]["aceita"], ns["resultado"]["motivos"])
        self.assertEqual((ns["cabecalho"]["total_folhas"], ns["total_geral"]), (1, 573.97))
        self.assertFalse(any("contrato em branco" in a for a in ns["avisos"]))

    def test_observacao_que_nao_bate_com_a_linha_e_aviso(self):
        ns = ler(NTS.xls(obs_trocada=("NÓ9.1", "NÓ9.2")))
        self.assertEqual(falhas(ns).get("T02"), "AVISO")
        self.assertTrue(ns["resultado"]["aceita"])

    def test_acumulada_errada_e_erro(self):
        ns = ler(NTS.xls(acum_errada=(200.0, 201.0)))
        self.assertEqual(falhas(ns).get("A04"), "ERRO")
        self.assertFalse(ns["resultado"]["aceita"])

    def test_contrato_de_outra_obra_e_erro(self):
        ns = ler(NTS.xls(contrato="99999/2025"))
        self.assertEqual(falhas(ns).get("V01"), "ERRO")

    def test_data_futura_e_erro(self):
        ns = ler(NTS.xls(data_ns=date(2027, 1, 5)))
        self.assertEqual(falhas(ns).get("V02"), "ERRO")

    def test_dn_da_linha_diferente_do_titulo_avisa(self):
        ns = ler(NTS.xls(dn_m=0.11))
        self.assertTrue(any("DN 110 na linha × 160 no título" in a for a in ns["avisos"]))

    def test_pdf_junto_fica_como_copia(self):
        ns = L.ler_documentos(pdf=b"%PDF-1.4 exportado", planilha=NTS.xls(), contrato_obra=CONTRATO, hoje=HOJE)
        self.assertTrue(ns["resultado"]["aceita"])
        self.assertIn("o PDF fica guardado como cópia; a leitura vem da planilha (modelo da topografia)", ns["avisos"])

    def test_planilha_sem_aba_no_modelo_e_recusada(self):
        import io

        import openpyxl
        wb = openpyxl.Workbook()
        wb.active["A1"] = "qualquer coisa"
        buf = io.BytesIO()
        wb.save(buf)
        with self.assertRaises(L.LeituraRecusada):
            T.ler(buf.getvalue(), contrato_obra=CONTRATO, hoje=HOJE)


class TestCroqui(unittest.TestCase):
    """Sem número de NS, o croqui é conferido pela rede e pelo DN do título."""

    def setUp(self):
        self.ns = ler(NTS.xls(titulo="SUB ADUTORA REDE 4   PEAD 225mm", dn_m=0.225))

    def croqui(self, texto):
        return L.conferir_croqui(NSS.pdf_de_texto([texto]), self.ns)

    def test_croqui_da_mesma_rede_nao_avisa(self):
        self.assertEqual(self.croqui("REDE 04\nPEAD Ø225mm\nNº DA PRANCHA: 9/12"), [])

    def test_croqui_de_outra_rede_e_outro_dn_avisa(self):
        av = self.croqui("REDE 01\nPEAD Ø500mm")
        self.assertEqual(av, ["o croqui é da rede 1, e a nota é da rede 4", "o croqui traz DN 500, e a nota é DN 225"])

    def test_croqui_sem_rede_nem_dn_nao_avisa(self):
        self.assertEqual(self.croqui("PLANTA DE LOCAÇÃO"), [])


class TestRegistro(BaseReal):
    """A planilha da topografia sozinha pelo HTTP: lida, casada com a 06.1 e gravada; o arquivo é o documento da NS."""

    def ler_planilha(self, login, dados, **kw):
        return self.cli(login).post("/api/ns/ler", dict(tipo="TOPOGRAFIA", planilha_b64=b64(dados), **kw))

    def registrar_planilha(self, login, dados, **kw):
        return self.cli(login).post("/api/ns", dict(dict(tipo="TOPOGRAFIA", planilha_b64=b64(dados), planilha_nome="NS rede.xls"), **kw))

    def test_planilha_sozinha_lida_casada_e_gravada(self):
        xls = NTS.xls()
        r = self.ok(self.ler_planilha("eng1", xls))
        self.assertTrue(r["contrato_ok"])
        self.assertEqual((r["contexto"]["zona"], r["contexto"]["pb"]), ("Zona03", "PB08"))
        self.assertEqual([(s["situacao"], s["escolhido"]["fisico_id"], s["escolhido"]["extensao_m"]) for s in r["segmentos"]],
                         [("AUTOMATICO", "TF-00351", 277.99), ("AUTOMATICO", "TF-00337", 295.98)])  # a curva não corta
        self.assertEqual(self.n("notas_servico"), 0)
        r = self.ok(self.registrar_planilha("eng1", xls))
        self.assertEqual((r["gravado_m"], r["pendente_m"]), (573.97, 0.0))
        ref = f"NS {NUMERO} fl. 01–02/02"
        self.assertEqual(self.liberacoes(TR020), [(0.0, 277.99, ref, True)])
        self.assertEqual(self.liberacoes(TR007), [(0.0, 2.51, ref, True)])
        self.assertEqual(self.liberacoes(TR006), [(0.0, 293.47, ref, True)])
        ns = self.c.execute("SELECT * FROM notas_servico").fetchone()
        self.assertEqual((ns["numero"], ns["contrato"], ns["folhas"], ns["data"], ns["zona"], ns["pb"]),
                         (NUMERO, CONTRATO, 2, "2026-10-15", "Zona03", "PB08"))
        self.assertEqual(ns["pdf_id"], ns["planilha_id"])                   # sem PDF, o documento da NS é a planilha
        corpo = self.c.execute("SELECT corpo FROM auditoria WHERE rota='/api/ns' AND status=200").fetchone()[0]
        self.assertNotIn(b64(xls)[:40], corpo)                             # o base64 não vai para a auditoria
        for qual in ("pdf", "planilha"):
            st, h, dados = self.abrir("eng1", f"/api/ns/arquivo?id={ns['id']}&qual={qual}")
            self.assertEqual((st, h["Content-Type"], dados), (200, "application/vnd.ms-excel", xls))
        self.recusa(self.registrar_planilha("eng1", xls), 422, "já foi registrado")
        segs = self.ok(self.ler_planilha("eng1", NTS.xls(data_ns=date(2026, 10, 16))))
        self.assertEqual(segs["mesmo_numero"]["numero"], NUMERO)           # a mesma rede e o mesmo pedaço: é a revisão
        self.assertFalse(segs["mesmo_numero"]["mesma_impressao"])
        self.recusa(self.registrar_planilha("eng1", NTS.xls(data_ns=date(2026, 10, 16))), 422, "já está registrada com outro conteúdo")

    def test_a_estaca_sem_elemento_nao_vira_aviso_no_segmento(self):
        r = self.ok(self.ler_planilha("eng1", NTS.xls()))
        avisos = [a for s in r["segmentos"] for a in s["avisos"]]
        self.assertFalse([a for a in avisos if "(sem elemento)" in a], avisos)
        self.assertIn("linha 22 (CURVA) sem elemento da rede: tomada como ponto no meio", avisos)

    def test_a_mesma_rede_em_dois_pedacos_sao_duas_notas(self):
        p1 = NTS.xls(elementos=[(0.0, "NÓ6.1"), (277.99, "NÓ9.1")], quebra=None)
        p2 = NTS.xls(elementos=[(277.99, "NÓ9.1"), (400.0, "CURVA"), (573.97, "VRP-15")], quebra=None)
        self.assertEqual(self.ok(self.registrar_planilha("eng1", p1))["gravado_m"], 277.99)
        self.assertEqual(self.ok(self.registrar_planilha("eng1", p2, planilha_nome="NS rede 2.xls"))["gravado_m"], 295.98)
        self.assertEqual([r[0] for r in self.c.execute("SELECT numero FROM notas_servico ORDER BY id")],
                         ["REDE ZONA 03 PB08 PEAD 160MM (0+0,00 A 13+17,99)", "REDE ZONA 03 PB08 PEAD 160MM (13+17,99 A 28+13,97)"])
        self.assertEqual(self.liberacoes(TR006), [(0.0, 293.47, "NS REDE ZONA 03 PB08 PEAD 160MM (13+17,99 A 28+13,97) fl. 01/01", True)])

    def test_xlsx_tambem_e_aceita(self):
        r = self.ok(self.registrar_planilha("eng1", NTS.xlsx(), planilha_nome="NS rede.xlsx"))
        self.assertEqual(r["gravado_m"], 573.97)

    def test_croqui_de_outra_rede_avisa_na_leitura(self):
        croqui = NSS.pdf_de_texto(["REDE ZONA 03 PB08\nPEAD Ø110mm"])
        r = self.ok(self.ler_planilha("eng1", NTS.xls(), croqui_b64=b64(croqui)))
        self.assertEqual(r["avisos_croqui"], ["o croqui traz DN 110, e a nota é DN 160"])

    def test_sem_pdf_nem_planilha_e_recusada(self):
        self.recusa(self.cli("eng1").post("/api/ns/ler", dict(tipo="TOPOGRAFIA")), 422, "Envie o PDF ou a planilha")

    def test_planilha_com_erro_nao_grava(self):
        r = self.registrar_planilha("eng1", NTS.xls(acum_errada=(200.0, 201.0)))
        self.assertNotEqual(r[0], 200)
        self.assertEqual(self.n("notas_servico"), 0)


if __name__ == "__main__":
    unittest.main()
