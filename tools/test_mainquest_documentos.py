"""Testes das projeções de leitura; SDK verifica screens e fluxo separadamente."""
import copy
from pathlib import Path
import textwrap
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[1]

class DocumentosTest(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(registros=set(), aprendizagem={}, rast_quadros={},
            st_metricas_apresentadas=False)
        self.route = "saude"
        self.ns = {"store": self.store, "_": lambda x:x, "__":lambda x:x,
            "current_route":lambda:self.route,
            "rast_lacuna_achada":lambda q:bool(self.store.rast_quadros.get(q,{}).get("lacuna_achada"))}
        self.ns["ROUTES"] = {r:{} for r in ("saude", "startup", "corporativo")}
        data = (ROOT / "game/data/rastreabilidade_dados.rpy").read_text(encoding="utf-8-sig")
        exec(textwrap.dedent(data.split("init 3 python:\n",1)[1]), self.ns)
        self.ns["rast_dados"] = lambda q:self.ns["ROUTES"][self.route]["rastreabilidade"][q]
        source = (ROOT / "game/logic/artefatos_vivos.rpy").read_text(encoding="utf-8-sig")
        exec(textwrap.dedent(source.split("init python:\n",1)[1]),self.ns)
    def docs(self):
        self.assertTrue("av_documentos_didaticos" in self.ns, "Faltam as consultas didáticas persistentes")
        return self.ns["av_documentos_didaticos"]()
    def test_sem_marcos_nao_antecipa_documentos(self):
        self.assertEqual(self.docs(), [])
    def test_revisao_obrigatoria_nao_depende_do_acerto_inicial(self):
        self.store.registros.add("saude_reg_inspecao")
        self.store.aprendizagem["saude_d12_fagerstrom"] = False
        before=copy.deepcopy(vars(self.store))
        docs=self.docs()
        self.assertEqual(docs[0]["id"], "sa_doc_fagerstrom")
        self.assertIn("Revisado", docs[0]["estado"])
        self.assertIn("11",str(docs[0]["linhas"]))
        self.assertEqual(vars(self.store),before)
    def test_metrica_separa_acordo_de_relato_futuro(self):
        self.route="startup"
        self.store.registros.add("st_reg_metricas")
        self.store.aprendizagem["st_d15_metrica"]=False
        doc=self.docs()[0]
        self.assertNotIn("57%",str(doc))
        self.assertIn("30 dias",str(doc))
        self.store.st_metricas_apresentadas=True
        self.assertIn("57%",str(self.docs()[0]))
    def test_lacuna_nao_vira_teste_passou(self):
        self.store.rast_quadros["saude_rast_acesso"]={"concluido":True,"lacuna_achada":False,
            "ligacoes":{"C3":["R3","T2"]}}
        doc=self.docs()[0]
        self.assertIn("T2",str(doc["linhas"]))
        self.assertIn("Não identificada",str(doc))
        self.assertIn("não comprova",doc["limite"])
    def test_rota_nao_expoe_documento_de_outra_rota(self):
        self.store.registros.update(["saude_reg_inspecao","st_reg_metricas","co_reg_transicao"])
        self.assertEqual([d["id"] for d in self.docs()],["sa_doc_fagerstrom"])
    def test_save_sem_primeira_resposta_nao_inventa_erro(self):
        self.store.registros.add("saude_reg_inspecao")
        self.assertIn("Não registrada",str(self.docs()[0]["linhas"]))
    def test_compasso_preserva_lacuna_e_nao_inventa_execucao(self):
        self.route="corporativo"
        self.store.registros.add("co_reg_transicao")
        doc=self.docs()[0]
        self.assertEqual(doc["id"],"co_doc_arquitetura_visual")
        self.assertNotIn("C6",str(doc))
        self.store.rast_quadros["co_rast_farol"]={"concluido":True,"lacuna_achada":True,
            "ligacoes":{"C6":["RF-06",None]}}
        self.assertIn("C6",str(self.docs()[0]))
        self.assertIn("nenhum teste",str(self.docs()[0]))

if __name__ == "__main__": unittest.main()
