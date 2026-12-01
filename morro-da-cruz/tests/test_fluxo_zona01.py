"""Piloto Zona01 (TESTE) sobre as planilhas oficiais reais em planilhas/ (não versionadas).

Importa num banco temporário e percorre TR001, NÓ1.8, DF-33 e um trecho MND, conferindo as travas das
etapas 0/1: nenhuma medição oficial, nenhum regime de material aplicado, MND sem substituição automática,
pendências fora do valor e totalização do BM na ordem das células.
"""
import os
import shutil
import sqlite3
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exportar  # noqa: E402
import importacao as I  # noqa: E402
import importar  # noqa: E402
import regras as R  # noqa: E402
import servicos as S  # noqa: E402
from fotos_teste import jpeg  # noqa: E402
from perfil_teste import cfg_teste_real  # noqa: E402
from test_importacao import liberar_tudo  # noqa: E402

CFG = I.carregar_config()
TEM_DADOS = all(I.caminho(CFG, k) for k in ("redes", "conexoes", "bm", "reajuste"))
TR = "Zona01_PB01_Rede_TR001"
MND = "Zona02_PB04_Rede_TR036"
NO18 = "Zona01_PB01_Rede_NÓ1.8"
D = "2026-10-15"


@unittest.skipUnless(TEM_DADOS, "planilhas oficiais ausentes em planilhas/")
class PilotoZona01(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.db = os.path.join(cls.tmp, "piloto.db")
        cls.rel = importar.executar(cls.db, "APLICACAO", cfg=cfg_teste_real(), dir_relatorios=os.path.join(cls.tmp, "relatorios"))
        liberar_tudo(cls.db)                       # a execução exige a liberação topográfica (D-20)
        cls.c = S.conectar(cls.db)
        from equipes_teste import cadastrar
        cadastrar(cls.c)
        cls.fotos = os.path.join(cls.tmp, "fotos")
        cls.med = S.criar_medicao(cls.c, 1, "2026-10-01", "2026-10-31")
        for t in ("MANHA", "TARDE"):
            for eq in ("Zona01", "Zona02"):
                S.registrar_clima(cls.c, D, eq, t, "SOL")

    @classmethod
    def tearDownClass(cls):
        cls.c.close()
        shutil.rmtree(cls.tmp)

    def foto(self, tipo, alvo, cat):
        S.registrar_foto(self.c, tipo, alvo, cat, jpeg(), data_hora=f"{D}T10:00:00", dir_fotos=self.fotos)

    def lanc(self, alvo_id):
        return S.resumo_medicao(self.c, self.med), [dict(r) for r in self.c.execute(
            "SELECT l.*, b.item FROM medicao_lancamentos l LEFT JOIN bm_itens b ON b.id=l.bm_item_id WHERE alvo_id=?", (alvo_id,))]

    # ---------------------------------------------------------------- carga real
    def test_01_auditoria_da_carga_real(self):
        a = self.rel["auditoria"]
        self.assertTrue(a["contagens_ok"], a["contagens"])
        self.assertTrue(a["totalizacao_bm"]["ok"])
        self.assertAlmostEqual(a["totalizacao_bm"]["sistema"]["p0"], 49878748.6575869, places=6)
        self.assertEqual(a["total_contratual"]["contrato_3_1"], 49878748.56)
        self.assertAlmostEqual(a["total_contratual"]["diferenca"], 0.0975869, places=6)
        self.assertIn("DIVERGÊNCIA", a["total_contratual"]["situacao"])
        u = a["unidades_06_2"]
        self.assertEqual((u["M"]["linhas"], u["M"]["quantidade"]), (73, 72.95))
        self.assertEqual(u["PÇ"]["linhas"], 54)
        self.assertEqual(u["PENDENTE"]["linhas"], 361)
        self.assertEqual(a["enquadramento_bm_BA"]["APROVAR — SEM ITEM NO BM"], 361)
        self.assertEqual(len(a["trechos_mnd"]), 4)
        self.assertEqual(self.rel["conferencias"]["agrupamento_vs_evidencias"], {"evidencias": 1191, "iguais": 1191})

    def test_02_df33_um_elemento_duas_atividades(self):
        el = self.c.execute("SELECT id FROM elementos WHERE numero='DF-33' AND handle='5FDEA'").fetchall()
        self.assertEqual(len(el), 1)
        noms = sorted(r[0] for r in self.c.execute("SELECT nomenclatura FROM atividades WHERE elemento_id=?", (el[0][0],)))
        self.assertEqual(noms, ["Zona01_PB01_CH_DF-33", "Zona01_PB01_Rede_DF-33"])
        self.assertEqual(S.totais_atividade(self.c, "Zona01_PB01_CH_DF-33")["texto"], "17 UN · 0,71 m")

    # ---------------------------------------------------------------- piloto
    def test_03_tr001_proposta_sem_regime_e_pendencias_fora_do_valor(self):
        c = self.c
        S.entrada_material(c, D, "CAESB-PEAD-DE63", 100, "ROMANEIO_CAESB", "ROM-1")
        ck = S.checkin(c, D, "Zona01", "TRECHO", TR, materiais=[{"material_id": "CAESB-PEAD-DE63", "quantidade": 80}])
        S.apontar(c, D, "Zona01", "TRECHO", TR, intervalos_novos=[{"etapa": "ASSENTADO", "ini_m": 0, "fim_m": 40}, {"etapa": "REATERRADO", "ini_m": 0, "fim_m": 30}])
        S.apontar(c, D, "Zona01", "TRECHO", TR, concluido_100=True)
        for cat in ("SINALIZACAO", "EXECUCAO", "CONCLUIDO"):
            self.foto("TRECHO", TR, cat)
        S.checkout(c, ck, [{"material_id": "CAESB-PEAD-DE63", "aplicado": 76.55, "sobra": 3.45}])
        sid = S.registrar_soldas(c, D, "Zona01", "TRECHO", TR, "ELETROFUSAO", 11, "Soldador X", "Encarregado")
        S.registrar_soldas(c, D, "Zona01", "TRECHO", TR, "ELETROFUSAO", 2, "Soldador X", "Encarregado")   # sem verificação
        S.verificar_soldas(c, sid, "Fiscal", "APROVADA")
        S.verificar_trecho(c, TR, "Fiscal")                              # o OK interno exige a verificação (v20)
        S.ok_fiscalizacao(c, "TRECHO", TR, "eng", D)
        r, ls = self.lanc(S.alvo(c, "TRECHO", TR)["id"])
        por = {l["servico"]: l for l in ls}
        self.assertEqual((por["ASSENTAMENTO"]["item"], por["ASSENTAMENTO"]["status"]), ("2.2_5.8.44", "PROPOSTO"))
        self.assertAlmostEqual(por["ASSENTAMENTO"]["quantidade"], 76.55)
        # Só as 11 soldas verificadas e aprovadas entram no item do contrato.
        solda = por["SOLDA ELETROFUSAO DE63"]
        self.assertEqual((solda["status"], solda["quantidade"], solda["item"]), ("PROPOSTO", 11, "2.2_5.8.47"))
        self.assertTrue(all(l["material_id"] is None for l in ls))        # nenhum regime de material
        # D-249: os 14 serviços da 06.1 que não tinham item
        tid = S.alvo(c, "TRECHO", TR)["id"]
        conf = dict(c.execute(
            """SELECT q.servico, SUM(q.confirmado) FROM apontamento_quantidades q JOIN apontamentos ap ON ap.id=q.apontamento_id
               WHERE ap.alvo_tipo='TRECHO' AND ap.alvo_id=? AND ap.anulado_por IS NULL GROUP BY q.servico""", (tid,)).fetchall())
        de = lambda serv: {l["item"]: l["quantidade"] for l in ls if l["servico"] == serv}
        self.assertEqual((por["LASTRO"]["item"], por["LASTRO"]["status"]), ("2.2_5.5.4", "PROPOSTO"))
        ate, funda = S.divisao_profundidade(S.alvo(c, "TRECHO", TR))
        self.assertAlmostEqual(ate + funda, 1.0)
        self.assertTrue(0 < funda < ate)                                  # TR001 tem um pouco de vala acima de 1,5 m
        for serv, raso, fundo in (("ATERRO AREIA", "2.2_5.4.1", "2.2_5.4.2"), ("REATERRO", "2.2_5.4.21", "2.2_5.4.20")):
            q = de(serv)
            self.assertEqual(set(q), {raso, fundo}, serv)
            self.assertAlmostEqual(q[raso], conf[serv] * ate, places=3)
            self.assertAlmostEqual(q[fundo], conf[serv] * funda, places=3)
        self.assertEqual(set(de("CARGA")), {"2.2_5.4.7", "2.2_5.14.1"})  # a mesma quantidade na carga e no espalhamento
        self.assertTrue(all(abs(v - conf["CARGA"]) < 1e-3 for v in de("CARGA").values()))
        self.assertEqual(set(de("CARGA DE ROCHA")), {"2.2_5.4.7"})
        self.assertEqual(set(de("ESC. PONTALETE >=1,25 M <1,5 M")), {"2.2_5.5.3"})
        self.assertNotIn("TRANSPORTE A GRANEL", conf)                    # não é apontado: vem da carga × km
        volume = conf["CARGA"] + conf["CARGA DE ROCHA"]
        self.assertEqual({k: round(v, 2) for k, v in de("TRANSPORTE A GRANEL").items()},
                         {"2.2_5.4.23": round(volume * 30, 2), "2.2_5.4.22": round(volume * 14.85, 2)})
        self.assertEqual((por["TAPUME DESC. MÓVEL"]["item"], por["TAPUME DESC. MÓVEL"]["status"]), ("2.2_5.3.2", "PROPOSTO"))
        self.assertEqual((por["PLACA SINALIZAÇÃO"]["item"], por["PLACA SINALIZAÇÃO"]["status"]), ("2.2_5.14.6", "PROPOSTO"))
        for serv in ("FURO SOND.", "SINALIZAÇÃO NOTURNA", "PASSADIÇO - CHAPA DE AÇO (VEÍCULOS)", "PASSADIÇO - TÁBUAS (PEDESTRE)"):
            self.assertEqual((por[serv]["status"], por[serv]["restricao"], por[serv]["bm_item_id"]), ("PENDENTE", "EXTRACONTRATUAL", None), serv)
        self.assertTrue(r["teste"])
        # valor = só PROPOSTOS, na ordem do BM
        itens = {}
        for l in ls:
            if l["status"] == "PROPOSTO":
                b = c.execute("SELECT classificacao, preco_unitario FROM bm_itens WHERE id=?", (l["bm_item_id"],)).fetchone()
                itens.setdefault(l["bm_item_id"], [b[0], 0, b[1]])[1] += l["quantidade"]
        esperado = R.totalizar_bm([tuple(v) for v in itens.values()], 0.1528, 0.2148, -1 + (1 - 0.1404))["total"]
        self.assertAlmostEqual(r["gavetas"][1]["valor"], esperado, places=2)

    def test_03b_placa_passa_do_contrato_e_o_excedente_fica_pendente(self):
        """D-249: tapume e placa só até a quantidade do item no contrato; o excedente fica PENDENTE (EXCEDE_CONTRATO)."""
        c = self.c
        bm = S._bm_item(c, "2.2_5.14.6")                                 # placa: 8 m² no contrato
        ja = S._ja_proposto_no_item(c, "TESTE", "2.2_5.14.6")
        outro = S.alvo(c, "TRECHO", "Zona01_PB01_Rede_TR002")["id"]
        with S.transacao(c):
            S._lancar_no_limite(c, self.med, "PLACA SINALIZAÇÃO", bm, "M2", 10.0, "TRECHO", outro)
        ls = {l["servico"]: l for l in self.lanc(outro)[1]}
        self.assertAlmostEqual(ls["PLACA SINALIZAÇÃO"]["quantidade"], 8 - ja, places=3)
        self.assertEqual(ls["PLACA SINALIZAÇÃO"]["status"], "PROPOSTO")
        exc = ls["PLACA SINALIZAÇÃO (EXCEDENTE)"]
        self.assertEqual((exc["status"], exc["restricao"], exc["item"]), ("PENDENTE", "EXCEDE_CONTRATO", "2.2_5.14.6"))
        self.assertAlmostEqual(exc["quantidade"], 10 - (8 - ja), places=3)
        self.assertAlmostEqual(S._ja_proposto_no_item(c, "TESTE", "2.2_5.14.6"), 8.0, places=3)
        with S.transacao(c):                                             # sem saldo: tudo fica PENDENTE
            S._lancar_no_limite(c, self.med, "PLACA SINALIZAÇÃO", bm, "M2", 1.0, "TRECHO", S.alvo(c, "TRECHO", "Zona01_PB01_Rede_TR003")["id"])
        ls = self.lanc(S.alvo(c, "TRECHO", "Zona01_PB01_Rede_TR003")["id"])[1]
        self.assertEqual([(l["servico"], l["status"]) for l in ls], [("PLACA SINALIZAÇÃO (EXCEDENTE)", "PENDENTE")])
        c.execute("DELETE FROM medicao_lancamentos WHERE alvo_id IN (?,?)", (outro, S.alvo(c, "TRECHO", "Zona01_PB01_Rede_TR003")["id"]))
        c.commit()

    def test_03c_recomposicao_de_asfalto_em_tres_itens(self):
        """D-250: asfalto em m² e espessura: imprimação e pintura de ligação em m², concreto asfáltico em m³."""
        c = self.c
        with self.assertRaisesRegex(S.RegraViolada, "espessura"):
            S.recomposicao_ok(c, "TRECHO", TR, "ASFALTO", 10, D)
        S.recomposicao_ok(c, "TRECHO", TR, "ASFALTO", 10, D, espessura_cm=5)
        ls = [l for l in self.lanc(S.alvo(c, "TRECHO", TR)["id"])[1] if l["gaveta"] == 4]
        self.assertEqual(sorted((l["item"], round(l["quantidade"], 4), l["status"]) for l in ls),
                         [("2.2_5.9.2", 10.0, "PROPOSTO"), ("2.2_5.9.4", 10.0, "PROPOSTO"), ("2.2_5.9.5", 0.5, "PROPOSTO")])

    def test_04_mnd_de63_na_perfuracao_direcional(self):
        c = self.c
        S.apontar(c, D, "Zona02", "TRECHO", MND, concluido_100=True)
        for cat in ("SINALIZACAO", "EXECUCAO", "CONCLUIDO"):
            self.foto("TRECHO", MND, cat)
        S.verificar_trecho(c, MND, "Fiscal")
        S.ok_fiscalizacao(c, "TRECHO", MND, "eng", D)
        _, ls = self.lanc(S.alvo(c, "TRECHO", MND)["id"])
        ass = [l for l in ls if l["servico"] == "ASSENTAMENTO"][0]
        # D-238: o MND de DE 63 vai para a perfuração direcional 5.16.7, nunca para o item de vala da 06.1
        self.assertEqual((ass["status"], ass["item"]), ("PROPOSTO", "2.2_5.16.7"))
        self.assertNotIn("TRANSPORTE A GRANEL", {l["servico"] for l in ls})   # MND: sem serviços de vala
        # D-250: calçada no 5.9.3 só até os 156,36 m² do contrato; o resto fica PENDENTE para o ofício
        S.recomposicao_ok(c, "TRECHO", MND, "CALÇADA", 200, D)
        cal = {l["servico"]: l for l in self.lanc(S.alvo(c, "TRECHO", MND)["id"])[1] if l["gaveta"] == 4}
        self.assertEqual((cal["RECOMPOSIÇÃO CALÇADA"]["item"], cal["RECOMPOSIÇÃO CALÇADA"]["status"]), ("2.2_5.9.3", "PROPOSTO"))
        self.assertAlmostEqual(cal["RECOMPOSIÇÃO CALÇADA"]["quantidade"], 156.36, places=2)
        exc = cal["RECOMPOSIÇÃO CALÇADA (EXCEDENTE)"]
        self.assertEqual((exc["status"], exc["restricao"]), ("PENDENTE", "EXCEDE_CONTRATO"))
        self.assertAlmostEqual(exc["quantidade"], 200 - 156.36, places=2)

    def test_05_no18_material_fica_pendente(self):
        c = self.c
        prev = S.previsto(c, "ATIVIDADE", NO18, 0)
        self.assertEqual({p["unidade"] for p in prev}, {"UN"})
        S.apontar(c, D, "Zona01", "ATIVIDADE", NO18, concluido_100=True)
        self.assertEqual(S.fotos_faltando(c, "ATIVIDADE", NO18), ["EXECUCAO", "CONCLUIDO"])   # herdou sinalização do TR001
        for cat in ("EXECUCAO", "CONCLUIDO"):
            self.foto("ATIVIDADE", NO18, cat)
        S.ok_fiscalizacao(c, "ATIVIDADE", NO18, "eng", D)
        _, ls = self.lanc(S.alvo(c, "ATIVIDADE", NO18)["id"])
        self.assertTrue(ls)
        self.assertTrue(all(l["status"] == "PENDENTE" and "regime" in l["motivo"] for l in ls))

    def test_06_nf_aceita_cria_estoque_sem_lancamento(self):
        c = self.c
        antes = c.execute("SELECT COUNT(*) FROM medicao_lancamentos").fetchone()[0]
        mat = c.execute("SELECT id FROM materiais WHERE propriedade='ANKARA' AND unidade='UN' LIMIT 1").fetchone()[0]
        nf = S.registrar_nf(c, "N1", "F", D, [{"material_id": mat, "quantidade": 10, "valor_unitario": 1}], faturamento_etapas=True)
        S.aceitar_nf(c, nf, "laudo.pdf")
        self.assertEqual(S.saldo_almox(c, mat)[0], 10)
        self.assertEqual(c.execute("SELECT COUNT(*) FROM medicao_lancamentos").fetchone()[0], antes)

    def test_07_medicao_oficial_bloqueada_e_export_marcado(self):
        with self.assertRaisesRegex(R.RegraViolada, "OFICIAL bloqueada"):
            S.criar_medicao(self.c, 1, "2026-10-01", "2026-10-31", tipo="OFICIAL")
        nome, dados = exportar.planilha_medicao(self.c, self.med)
        self.assertTrue(nome.startswith("TESTE_"))
        import io
        from openpyxl import load_workbook
        wb = load_workbook(io.BytesIO(dados))
        self.assertTrue(all("NÃO OFICIAL" in str(ws["A1"].value) for ws in wb.worksheets))

    def test_08_reimportacao_real_sem_alteracoes(self):
        copia = os.path.join(self.tmp, "copia.db")
        o, d = sqlite3.connect(self.db), sqlite3.connect(copia)
        o.backup(d)
        d.close()
        o.close()
        rel = importar.executar(copia, "SIMULACAO", cfg=cfg_teste_real(), dir_relatorios=os.path.join(self.tmp, "relatorios"))
        self.assertEqual(rel["status"], "SEM_ALTERACOES")


if __name__ == "__main__":
    unittest.main()
