"""As consultas visuais mostram escolhas e evidências sem executar trabalho."""
from copy import deepcopy
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


class ArtefatosVivosTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(chosen_job="startup", planejamentos={},
            st_oficina_gastos={}, sa_cadastro_aberta=False, sa_cadastro_ordem=["gravar", "validar", "duplicidade"],
            sa_cadastro_revisao=0, sa_cadastro_resultados={}, sa_cadastro_caso="", pistas_usadas=set(),
            co_farol_iniciado=False, co_farol_registros={}, co_farol_amostra={}, co_farol_revisao=0,
            co_farol_patch="tela", co_farol_descricao="VPN configurada", co_farol_evidencias={},
            co_farol_reabertura_preparada=False)
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
            "current_route": lambda: self.store.chosen_job,
            "ST_PLANO_ITENS": ["Excluir", "Recalcular", "Medalhas", "Redes"],
            "CO_FAROL_PATCHES": [("tela", "Tela"), ("atomico", "Atômico")],
            "projeto_registrar_ensaio": lambda *a: None}
        load_init("game/logic/oficina_saude.rpy", self.ns)
        load_init("game/logic/artefatos_vivos.rpy", self.ns)

    def test_nao_antecipa_instrumentos_ou_expoe_outra_rota(self):
        self.assertEqual([], self.ns["artefatos_vivos_documentos"]())
        self.store.sa_cadastro_aberta = True
        self.assertIsNone(self.ns["artefato_vivo"]("saude"))
        self.assertEqual([], self.ns["artefatos_vivos_documentos"]("saude"))

    def test_kanban_reflete_plano_revisado_sem_inventar_resultado(self):
        self.store.planejamentos["st_plano"] = {"selecionados": [2, 3]}
        primeiro = self.ns["artefato_vivo"]()
        self.assertEqual(["Medalhas", "Redes"], primeiro["no_ciclo"])
        self.assertEqual(["Excluir", "Recalcular"], primeiro["adiados"])
        self.assertEqual([], primeiro["casos"])
        self.store.planejamentos["st_plano"]["selecionados"] = [0, 1]
        self.assertEqual(["Excluir", "Recalcular"], self.ns["artefato_vivo"]()["no_ciclo"])
        self.assertEqual(["Medalhas", "Redes"], primeiro["no_ciclo"])

    def test_resultados_do_kanban_vem_somente_de_casos_armazenados(self):
        self.store.planejamentos["st_plano"] = {"selecionados": [0, 1]}
        self.store.st_oficina_gastos = {"revisao": 3, "patch": "abrir", "linhas": [],
            "testes": {"revisao": 3, "patch": "abrir", "amostra": [], "casos": {
                "cancelar": {"ok": False}, "confirmar": {"ok": True}}}}
        dados = self.ns["artefato_vivo"]()
        self.assertEqual([("cancelar", False), ("confirmar", True)], dados["casos"])
        self.assertEqual(3, dados["revisao"])
        self.store.st_oficina_gastos["revisao"] = 4
        self.assertEqual([], self.ns["artefato_vivo"]()["casos"])

    def test_cadastro_mostra_efeito_real_e_invalida_resultado_antigo(self):
        self.store.chosen_job = "saude"
        self.store.sa_cadastro_aberta = True
        self.assertIsNone(self.ns["artefato_vivo"]()["ensaio"])
        self.ns["sa_cadastro_ensaiar"]("nome_ausente")
        dados = self.ns["artefato_vivo"]()
        self.assertEqual(2, len(dados["ensaio"]["antes"]))
        self.assertEqual(3, len(dados["ensaio"]["depois"]))
        self.assertTrue(dados["ensaio"]["indevida"])
        self.store.sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        self.assertIsNone(self.ns["artefato_vivo"]()["ensaio"])
        self.ns["sa_cadastro_ensaiar"]("nome_ausente")
        self.assertEqual(2, len(self.ns["artefato_vivo"]()["ensaio"]["depois"]))
        self.assertFalse(self.ns["artefato_vivo"]()["ensaio"]["indevida"])
        self.store.pistas_usadas.add("saude_p_cpf")
        self.assertIsNone(self.ns["artefato_vivo"]()["ensaio"])

    def test_farol_preserva_diferenca_e_nao_muta_store(self):
        self.store.chosen_job = "corporativo"
        self.store.co_farol_iniciado = True
        self.store.co_farol_amostra = {"48213": {"estado": "Resolvido", "estado_publico": "Em atendimento"}}
        self.store.co_farol_evidencias = {"normal": {"revisao": 0, "patch": "tela", "descricao": "VPN configurada",
            "antes": {"48213": {"estado_publico": "Em atendimento"}}, "depois": deepcopy(self.store.co_farol_amostra)}}
        antes = deepcopy(vars(self.store))
        dados = self.ns["artefato_vivo"]()
        self.assertEqual("Em atendimento", dados["atual"]["48213"]["estado_publico"])
        dados["atual"]["48213"]["estado_publico"] = "Adulterado"
        self.ns["artefatos_vivos_documentos"]()
        self.assertEqual(antes, vars(self.store))
        self.store.co_farol_patch = "atomico"
        self.assertEqual({}, self.ns["artefato_vivo"]()["atual"])
        self.assertEqual("", self.ns["artefato_vivo"]()["caso"])


if __name__ == "__main__":
    unittest.main()
