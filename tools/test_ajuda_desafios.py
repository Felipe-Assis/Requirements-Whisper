"""Ajuda executa operações reais, preservando tentativas e publicações."""
from pathlib import Path
from types import SimpleNamespace
import copy
import re
import textwrap
import unittest

from tools.test_entrega_projeto import load, ROOT


class AjudaTests(unittest.TestCase):
    def setUp(self):
        self.s = SimpleNamespace(pistas_usadas=set(), aprendizagem={}, game_hour=10, game_minute=0)
        self.ns = {"store": self.s, "_": lambda x: x, "__": lambda x: x,
                   "current_route": lambda: "saude", "route_team": lambda r: [],
                   "route_data": lambda r: {"produto": r}, "route_records": lambda r: [],
                   "get_friendship_point": lambda c: 0,
                   "ROUTES": {r: {} for r in ("saude", "startup", "corporativo")}}
        self.ns["decisao"] = lambda key, value: self.s.aprendizagem.setdefault(key, value)
        for path in ("logic/oficina_saude", "logic/oficina_trocado", "logic/oficina_farol",
                     "logic/entrega_projeto", "logic/avaliacao_projeto", "scripts/mechanics/ambiguidade",
                     "scripts/mechanics/rastreabilidade", "scripts/mechanics/learning_activities",
                     "data/ambiguidade_dados", "data/rastreabilidade_dados"):
            load("game/" + path + ".rpy", self.ns)
        self.s.planejamentos = {}

    def f(self, name, *args):
        return self.ns[name](*args)

    def test_saude_exige_conversa_e_ajuda_nao_inventa_confirmacao(self):
        self.s.sa_cadastro_aberta = True
        self.assertFalse(self.f("sa_cadastro_resolver"))
        self.assertEqual(set(), self.s.pistas_usadas)
        self.s.pistas_usadas.add("saude_p_cpf")
        self.f("sa_cadastro_ensaiar", "duplicata")
        self.assertTrue(self.f("sa_cadastro_resolver"))
        self.assertTrue(self.f("sa_cadastro_pronto"))
        self.assertEqual(set(self.ns["SA_CADASTRO_CASOS"]), set(self.s.sa_cadastro_resultados))
        self.f("projeto_publicar", "saude")
        original = copy.deepcopy(self.s.projeto_entregas)
        revision = self.s.sa_cadastro_revisao
        self.f("sa_cadastro_resolver")
        self.assertEqual(revision, self.s.sa_cadastro_revisao)
        self.assertEqual(original, self.s.projeto_entregas)
        self.assertEqual("consistente", self.f("projeto_avaliar", "saude")["status"])

    def test_granago_recupera_interacao_parcial_e_produz_antes_e_depois(self):
        for patch, action in (("abrir", "abrir"), ("confirmar", "abrir"), ("confirmar", "confirmar")):
            with self.subTest(patch=patch, action=action):
                self.s.st_oficina_gastos = {}
                self.f("st_gastos_iniciar")
                self.f("st_gastos_patch", patch)
                self.f("st_gastos_acao", "abrir", "AL-18")
                if action == "confirmar":
                    self.f("st_gastos_acao", "confirmar")
                self.assertTrue(self.f("st_gastos_resolver"))
                self.assertTrue(self.f("st_gastos_pronto"))
                state = copy.deepcopy(self.s.st_oficina_gastos)
                self.f("st_gastos_resolver")
                self.assertEqual(state, self.s.st_oficina_gastos)
                self.assertFalse(state["antes"]["casos"]["cancelar"]["ok"])
                self.f("projeto_publicar", "startup")
                self.assertEqual("consistente", self.f("projeto_avaliar", "startup")["status"])

    def test_farol_resolucao_perfis_reabertura_sem_historico_duplicado(self):
        self.s.co_farol_descricao = "   "
        self.f("co_farol_escolher_patch", "todos")
        self.f("co_farol_ensaiar", "normal")
        self.assertTrue(self.f("co_farol_resolver", "resolucao"))
        self.assertTrue(self.f("co_farol_testes_prontos"))
        self.assertEqual(set(dict(self.ns["CO_FAROL_CASOS"] + self.ns["CO_FAROL_PERFIS"])), set(self.s.co_farol_evidencias))
        self.f("co_farol_resolver", "reabertura")
        events = copy.deepcopy(self.s.co_farol_registros["48213"]["historico"])
        self.f("co_farol_resolver", "reabertura")
        self.assertEqual(events, self.s.co_farol_registros["48213"]["historico"])
        self.assertEqual(1, sum("motivo" in e for e in events))
        self.f("projeto_publicar", "corporativo")
        self.assertEqual("consistente", self.f("projeto_avaliar", "corporativo")["status"])

    def test_ambiguidade_e_rastreabilidade_preservam_primeira_tentativa(self):
        for route in self.ns["ROUTES"].values():
            for aid in route["ambiguidades"]:
                self.f("amb_iniciar", aid)
                self.f("amb_conferir", aid, ("conferir", []))
                self.f("amb_resolver", aid)
                result = self.s.amb_resultados[aid]
                self.assertTrue(result["concluido"])
                self.assertEqual([], result["marcadas_primeira"])
                self.assertEqual(set(self.f("amb_vagas", aid)), set(result["trocas"]))
                original = copy.deepcopy(result)
                self.f("amb_resolver", aid)
                self.assertEqual(original, result)
            for qid in route["rastreabilidade"]:
                self.f("rast_iniciar", qid)
                self.f("rast_conferir", qid)
                original = copy.deepcopy(self.s.rast_quadros[qid]["primeira"])
                self.assertTrue(self.f("rast_resolver", qid))
                self.assertTrue(self.f("rast_lacuna_achada", qid))
                self.assertEqual(original, self.s.rast_quadros[qid]["primeira"])

    def test_planejamento_substitui_parcial_mas_preserva_cobertura_inicial(self):
        items = ["dependência", "entrega", "extra", "outro"]
        self.s.planejamento_sel = [2, 3]
        self.f("planejamento_conferir", "p", items, [0, 1])
        result = self.f("planejamento_resolver", "p", items, [0, 1], 2)
        self.assertEqual(2, result["cobertura"])
        self.assertEqual(0, self.s.planejamentos["p"]["primeira_cobertura"])
        self.assertEqual([0, 1], self.s.planejamento_sel)

    def test_menus_executam_a_mesma_acao_so_com_marcador_explicito(self):
        ns = {"_": lambda x: x}
        source = (ROOT / "game/screens.rpy").read_text(encoding="utf-8-sig")
        function = re.search(r"    def menu_ajudas\(items\):\n(?:        .*\n)+", source)
        self.assertIsNotNone(function)
        exec(textwrap.dedent(function.group()), ns)
        action = object()
        items = [SimpleNamespace(kwargs={"tipo": "trabalho"}, action=object()),
                 SimpleNamespace(kwargs={"ajuda": True}, action=action)]
        self.assertEqual([items[1]], ns["menu_ajudas"](items))
        self.assertIs(action, ns["menu_ajudas"](items)[0].action)
        paths = list((ROOT / "game/story/rota_startup").glob("*.rpy")) + list((ROOT / "game/story/rota_corporativo").glob("*.rpy"))
        self.assertGreater(sum(p.read_text(encoding="utf-8-sig").count("ajuda=True") for p in paths), 40)

    def test_sugestao_de_escrita_nao_substitui_texto_ate_adocao(self):
        self.s.escrita_texto_editor = "Meu texto"
        example = self.f("escrita_sugestao", "co_reabrir", 1)
        self.assertIn("reabrir", example.lower())
        self.assertEqual("Meu texto", self.s.escrita_texto_editor)
        self.f("escrita_adotar_sugestao", "co_reabrir", 1)
        self.assertEqual(example, self.s.escrita_texto_editor)
        self.assertEqual([False] * 4, self.s.escrita_marcas)

    def test_ajuda_desde_inicio_nas_tres_rotas(self):
        for route in self.ns["ROUTES"].values():
            for aid in route["ambiguidades"]:
                self.f("amb_iniciar", aid)
                self.f("amb_resolver", aid)
                self.assertTrue(self.s.aprendizagem[aid + "_marcar"])
            for qid in route["rastreabilidade"]:
                self.f("rast_iniciar", qid)
                self.f("rast_resolver", qid)
                self.assertTrue(self.s.rast_quadros[qid]["primeira"]["lacuna_ok"])
        self.f("st_gastos_resolver")
        self.assertTrue(self.f("st_gastos_pronto"))

    def test_prova_e_copa_reutilizam_respostas_e_revisao_reais(self):
        source = (ROOT / "game/story/favores/02_prova.rpy").read_text(encoding="utf-8-sig")
        self.assertIn('solucao="registro_verificacao"', source)
        self.assertIn('solucao="ambiguidade"', source)
        self.assertIn('action Return(solucao)', source)
        copa = (ROOT / "game/scripts/mechanics/campeonato.rpy").read_text(encoding="utf-8-sig")
        self.assertIn('Return(("revisao" if etapa == "conferir" else "delegar", aba))', copa)

    def test_sugestao_visual_exige_adocao(self):
        self.s.st_interface_ordem = ["acoes", "lancamentos", "total"]
        self.f("st_interface_adotar_sugestao")
        self.assertEqual(["lancamentos", "total", "acoes"], self.s.st_interface_ordem)

    def test_farol_renova_evidencia_quando_texto_foi_editado(self):
        self.f("co_farol_resolver")
        self.s.co_farol_descricao = "Outro texto da solução."
        self.f("co_farol_resolver")
        self.f("projeto_publicar", "corporativo")
        self.assertEqual("consistente", self.f("projeto_avaliar", "corporativo")["status"])

    def test_universidade_reaproveita_exemplo_existente(self):
        source = (ROOT / "game/scripts/mechanics/universidade.rpy").read_text(encoding="utf-8-sig")
        self.assertIn('id "uni_resolver"', source)

    def test_ligacao_suspende_notebook_e_restaura_navegacao(self):
        scroll = SimpleNamespace(value=183)
        original = {"aba": "documentos", "documento_id": "sa_doc_oficina_cadastro",
                    "mensagem_id": "mensagem_guardada", "rolagem": scroll}
        screens = {"notebook_registros": SimpleNamespace(scope=dict(original))}
        self.ns["renpy"] = SimpleNamespace(
            get_screen=lambda name: screens.get(name),
            hide_screen=lambda name: screens.pop(name, None),
            show_screen=lambda name: screens.setdefault(name, SimpleNamespace(scope={})),
            get_screen_variable=lambda key, screen: screens[screen].scope[key],
            set_screen_variable=lambda key, value, screen: screens[screen].scope.__setitem__(key, value))
        load("game/scripts/mechanics/oficina_saude.rpy", self.ns)
        suspended = self.f("sa_cadastro_suspender_notebook")
        self.assertNotIn("notebook_registros", screens)
        self.f("sa_cadastro_restaurar_notebook", suspended)
        self.assertEqual(original, screens["notebook_registros"].scope)
        self.assertIs(scroll, screens["notebook_registros"].scope["rolagem"])
        screens.clear()
        self.assertIsNone(self.f("sa_cadastro_suspender_notebook"))
        self.f("sa_cadastro_restaurar_notebook", None)
        self.assertEqual({}, screens)

    def test_granago_refaz_antes_sem_alvo_em_vez_de_publicar_demonstracao_invalida(self):
        self.f("st_gastos_iniciar")
        self.f("st_gastos_acao", "abrir", "AL-18")
        self.f("st_gastos_acao", "cancelar")
        self.f("st_gastos_ensaiar")
        before = copy.deepcopy(self.s.st_oficina_gastos["antes"])
        first_attempt = copy.deepcopy(self.s.projeto_primeiros_ensaios["startup"])
        self.assertEqual(3, len(before["amostra"]))
        self.f("st_gastos_acao", "repor")
        self.f("st_gastos_patch", "confirmar")
        self.f("st_gastos_ensaiar")
        self.assertFalse(self.f("st_gastos_pronto"))
        self.assertTrue(self.f("st_gastos_resolver"))
        repaired = self.s.st_oficina_gastos["antes"]
        self.assertEqual(self.f("st_gastos_fixture"), repaired["amostra"])
        self.assertNotEqual(before, repaired)
        self.assertEqual(self.f("st_gastos_fixture"), repaired["casos"]["cancelar"]["antes"])
        self.assertEqual(3, len(repaired["casos"]["cancelar"]["depois"]))
        self.assertIn("AL-18", repaired["casos"]["cancelar"]["antes"][1]["id"])
        self.assertFalse(repaired["casos"]["cancelar"]["ok"])
        self.assertEqual(first_attempt, self.s.projeto_primeiros_ensaios["startup"])
        self.f("projeto_publicar", "startup")
        self.assertEqual("consistente", self.f("projeto_avaliar", "startup")["status"])


if __name__ == "__main__":
    unittest.main()
