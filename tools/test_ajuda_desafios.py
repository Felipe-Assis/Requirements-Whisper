"""Orientação não confirma; aplicar exemplos preserva tentativas e publicações."""
from pathlib import Path
from types import SimpleNamespace
import copy
import re
import textwrap
import unittest

from tools.test_entrega_projeto import load, ROOT


class OrientacaoTests(unittest.TestCase):
    def setUp(self):
        self.s = SimpleNamespace()
        self.ns = {'store': self.s, '_': lambda s: s, '__': lambda s: s}
        load('game/logic/learning.rpy', self.ns)

    def test_saude_negotiation_explains_distinct_timing_and_costs(self):
        source = (ROOT / 'game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy').read_text(encoding='utf-8-sig')
        reasons = re.findall(r'ajuda=True, orientacao=_\("([^"]+)"\)', source)
        self.assertEqual(2, len(reasons))
        later, now = (reason.lower() for reason in reasons)
        self.assertNotEqual(later, now, 'Investigar agora não pode explicar entrega da base primeiro.')
        self.assertIn('autosave e escalas primeiro', later)
        self.assertIn('adiar esse novo recurso', later)
        self.assertIn('investigar a integração agora', now)
        self.assertRegex(now, r'adiar.*primeira entrega')
        self.assertRegex(now, r'(renegoci|nova data)')
        self.assertRegex(now, r'não garante.*viável')

    def test_preferences_offers_optional_tutorial(self):
        source = (ROOT / 'game/scripts/mechanics/menus.rpy').read_text(encoding='utf-8-sig')
        preferences = source[source.index('screen preferences('):source.index('screen pref_pagina_texto')]
        self.assertIn('use pref_pagina_salvar', preferences)
        page = source[source.index('screen pref_pagina_salvar'):source.index('screen pref_exemplo_movimento')]
        guide = page[page.index('if renpy.has_screen("tutorial_rever_botao"):'):]
        self.assertIn('sensitive not main_menu', guide)
        self.assertIn('action Function(tutorial_rever_acao)', guide)

    def test_help_never_records_attempt_or_runs_action_even_repeated(self):
        calls = []
        item = SimpleNamespace(kwargs={'ajuda': True, 'questao': 'pergunta'}, action=lambda: calls.append(1))
        for _ in range(10):
            self.ns['aprendizagem_orientar']('pergunta')
        self.assertEqual([], calls)
        self.assertEqual({}, self.s.aprendizagem)
        item.action()
        self.ns['decisao']('pergunta', True)
        self.assertEqual([1], calls)
        self.assertEqual({'pergunta': False}, self.s.aprendizagem)

    def test_support_survives_reopening_and_other_answer_and_revision(self):
        self.ns['aprendizagem_orientar']('q')
        self.s.aprendizagem_apoios = copy.deepcopy(self.s.aprendizagem_apoios)
        self.ns['decisao']('q', False)
        self.ns['decisao']('q', True)
        self.assertEqual({'q': False}, self.s.aprendizagem)
        self.ns['decisao']('independente', True)
        self.ns['aprendizagem_orientar']('independente')
        self.ns['decisao']('independente', False)
        self.assertTrue(self.s.aprendizagem['independente'])

    def test_feedback_uses_semantic_hook_without_double_support_event(self):
        events = []
        self.ns['rw_audio_feedback'] = events.append
        self.ns['aprendizagem_orientar']('q')
        self.ns['aprendizagem_orientar']('q')
        self.ns['decisao']('q', False)
        self.ns['aprendizagem_submeter']('q')
        self.ns['decisao']('q', True)
        self.assertEqual(['apoio', 'revisar', 'adequado'], events)
        self.assertFalse(self.s.aprendizagem['q'])

    def test_reentry_is_silent_but_explicit_resubmission_has_feedback(self):
        events = []
        self.ns['rw_audio_feedback'] = events.append
        self.ns['decisao']('q', False)
        self.ns['decisao']('q', False)
        self.ns['decisao']('q', True)
        self.assertEqual(['revisar'], events)
        self.ns['aprendizagem_submeter']('q')
        self.ns['decisao']('q', True)
        self.ns['decisao']('q', True)
        self.assertEqual(['revisar', 'adequado'], events)
        self.assertFalse(self.s.aprendizagem['q'])
        self.assertTrue(self.ns['decisao_adequada']('q'))

    def test_guidance_emphasis_preserves_caption_and_has_contrast_in_focus(self):
        source = (ROOT / 'game/screens.rpy').read_text(encoding='utf-8-sig')
        block = source[source.index('    MENU_TIPOS ='):source.index('screen choice_selo')]
        gui_source = (ROOT / 'game/gui.rpy').read_text(encoding='utf-8-sig')
        accent = re.search(r"define gui.accent_color = '([^']+)'", gui_source).group(1)
        ns = {'_': lambda s: s, '__': lambda s: s, 'gui': SimpleNamespace(accent_color=accent)}
        exec(textwrap.dedent(block), ns)
        def luminance(color):
            rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
            return sum(v * w for v, w in zip(linear, (.2126, .7152, .0722)))
        style = source[source.index('style choice_orientada_button'):source.index('## Selo do tipo')]
        backgrounds = set(re.findall(r'Solid\("(#[0-9a-f]+)"\)', style))
        self.assertEqual(2, len(backgrounds))
        for category in [None] + list(ns['MENU_TIPOS']):
            item = SimpleNamespace(caption='Resultado verificável', kwargs={'tipo': category})
            self.assertEqual(item.caption, ns['menu_legenda'](item, False))
            label = ns['menu_legenda'](item, True)
            self.assertIn('{b}', label)
            self.assertIn('Solução possível', label)
            color = re.search(r'\{color=(#[0-9a-f]+)\}', label).group(1)
            for background in backgrounds:
                high, low = sorted([luminance(color), luminance(background)], reverse=True)
                self.assertGreaterEqual((high + .05) / (low + .05), 4.5, (category, background))

    def test_adequacy_is_distinct_from_independence_and_legacy_is_not_rewritten(self):
        for supported, correct in ((False, True), (True, True), (False, False)):
            with self.subTest(supported=supported, correct=correct):
                self.setUp()
                if supported:
                    self.ns['aprendizagem_orientar']('q')
                self.ns['decisao']('q', correct)
                self.assertEqual(correct, self.ns['decisao_adequada']('q'))
                self.assertEqual(correct and not supported, self.s.aprendizagem['q'])
                self.ns['decisao']('q', not correct)
                self.assertEqual(correct, self.ns['decisao_adequada']('q'))
        self.s.aprendizagem = {'legado_certo': True, 'legado_revisado': False}
        self.s.aprendizagem_adequacao = {}
        self.assertTrue(self.ns['decisao_adequada']('legado_certo'))
        self.assertFalse(self.ns['decisao_adequada']('legado_revisado'))
        self.ns['decisao']('legado_revisado', True)
        self.assertEqual({}, self.s.aprendizagem_adequacao)
        self.ns['aprendizagem_submeter']('legado_revisado')
        self.ns['decisao']('legado_revisado', True)
        self.assertTrue(self.ns['decisao_adequada']('legado_revisado'))
        self.assertFalse(self.s.aprendizagem['legado_revisado'])


class PlanejamentoAutonomiaTests(unittest.TestCase):
    def setUp(self):
        self.s = SimpleNamespace()
        self.ns = {'store': self.s, '_': lambda x: x, '__': lambda x: x,
                   'ROUTES': {'startup': {}}, 'route_team': lambda r: [],
                   'get_friendship_point': lambda cid: 0}
        load('game/logic/learning.rpy', self.ns)
        load('game/scripts/mechanics/learning_activities.rpy', self.ns)
        load('game/story/rota_startup/estado_startup.rpy', self.ns)
        self.ns['renpy'] = SimpleNamespace(notify=lambda msg: None, retain_after_load=lambda: None)

    def check_plan(self, support, first_correct=True, support_metric=False):
        self.s.planejamento_sel = [0, 1] if first_correct else [2, 3]
        if support == 'before':
            self.ns['aprendizagem_orientar']('st_d15_plano')
        self.ns['planejamento_conferir']('st_plano', self.ns['ST_PLANO_ITENS'], [0, 1])
        self.ns['st_registrar_plano'](self.s.planejamentos['st_plano']['primeira_cobertura'])
        if support == 'after':
            self.ns['aprendizagem_orientar']('st_d15_plano')
            self.s.planejamento_sel = [0, 1]
            self.ns['planejamento_conferir']('st_plano', self.ns['ST_PLANO_ITENS'], [0, 1])
            self.ns['st_registrar_plano'](2)
        if support_metric:
            self.ns['aprendizagem_orientar']('st_d15_metrica')
        self.ns['st_decidir']('st_d15_metrica', True)
        self.ns['st_checar_conquistas']()

    def test_help_before_first_plan_is_not_independent_for_achievement(self):
        self.check_plan('before')
        self.assertEqual(2, self.s.planejamentos['st_plano']['primeira_cobertura'])
        self.assertFalse(self.s.st_conq_foco)
        self.assertTrue(self.s.planejamentos['st_plano']['primeira_com_apoio'])

    def test_help_after_independent_success_does_not_erase_first_result(self):
        self.check_plan('after')
        self.assertFalse(self.s.planejamentos['st_plano']['primeira_com_apoio'])
        self.assertTrue(self.s.st_conq_foco)

    def test_wrong_first_plan_and_supported_metric_do_not_award_focus(self):
        self.check_plan('after', first_correct=False)
        self.assertFalse(self.s.st_conq_foco)
        self.setUp()
        self.check_plan(None, support_metric=True)
        self.assertFalse(self.s.st_conq_foco)

    def test_legacy_coverage_is_not_rewritten_or_existing_achievement_revoked(self):
        self.s.st_plano_primeira_cobertura = 2
        self.s.st_d15_metrica = True
        self.s.aprendizagem = {'st_d15_plano': True, 'st_d15_metrica': True}
        self.s.planejamentos['st_plano'] = {'selecionados': [0, 1], 'cobertura': 2, 'total': 2, 'primeira_cobertura': 2}
        self.s.planejamento_sel = [2, 3]
        self.ns['planejamento_conferir']('st_plano', self.ns['ST_PLANO_ITENS'], [0, 1])
        self.assertEqual(2, self.s.planejamentos['st_plano']['primeira_cobertura'])
        self.assertIsNone(self.s.planejamentos['st_plano']['primeira_com_apoio'])
        self.ns['st_checar_conquistas']()
        self.assertTrue(self.s.st_conq_foco)
        self.s.aprendizagem['st_d15_plano'] = False
        self.ns['st_checar_conquistas']()
        self.assertTrue(self.s.st_conq_foco)

    def test_every_guided_teaching_menu_uses_the_decision_id(self):
        for path in (ROOT / 'game/story').rglob('*.rpy'):
            lines = path.read_text(encoding='utf-8-sig').splitlines()
            for n, line in enumerate(lines):
                if not re.match(r'\s*menu.*:', line):
                    continue
                indent = len(line) - len(line.lstrip())
                end = n + 1
                while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) > indent):
                    end += 1
                body = lines[n + 1:end]
                if not any('ajuda=True' in x and len(x) - len(x.lstrip()) == indent + 4 for x in body):
                    continue
                ids = set(re.findall(r'(?:decisao|st_decidir|co_acerto|co_erro)\("([^"]+)"', '\n'.join(body)))
                self.assertIn('questao=', line, (path, n + 1))
                if len(ids) == 1:
                    self.assertIn('questao="%s"' % ids.pop(), line, (path, n + 1))

    def test_story_guidance_has_a_translatable_contextual_reason(self):
        for path in (ROOT / 'game/story').rglob('*.rpy'):
            for n, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines()):
                if 'ajuda=True' not in line:
                    continue
                self.assertNotIn('Compare o efeito desta alternativa', line, (path, n + 1))
                self.assertIn('orientacao=_(', line, (path, n + 1))
                reason = re.search(r'orientacao=_\(("(?:[^"\\]|\\.)*")\)', line)
                self.assertIsNotNone(reason, (path, n + 1))
                self.assertGreater(len(reason.group(1)), 80, (path, n + 1))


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

    def test_evidence_is_a_located_excerpt_not_automatic_semantic_grading(self):
        self.ns['desescapar_texto'] = lambda s: s
        self.s.escritas = {}
        self.s.escrita_atual = {'req': 'A estudante confirma antes de excluir.', 'crit': 'Cancelar preserva o total.'}
        self.s.escrita_marcas = [False] * 4
        self.assertFalse(self.f('escrita_associar_evidencia', 0, 'texto ausente'))
        self.assertNotIn('evidencias', self.s.escrita_atual)
        self.assertTrue(self.f('escrita_associar_evidencia', 0, 'A estudante'))
        self.assertEqual('A estudante', self.s.escrita_atual['evidencias'][0])
        self.assertEqual([False] * 4, self.s.escrita_marcas)
        self.s.escrita_atual['req'] = 'O sistema aguarda a confirmação.'
        self.f('escrita_guardar', 'q', 'pendente')
        self.assertNotIn('evidencias', self.s.escritas['q'])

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

    def test_menus_revelam_so_itens_com_marcador_explicito(self):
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

    def test_prova_orienta_e_copa_mantem_revisao_real(self):
        source = (ROOT / "game/story/favores/02_prova.rpy").read_text(encoding="utf-8-sig")
        self.assertIn('solucao="registro_verificacao"', source)
        self.assertIn('solucao="ambiguidade"', source)
        self.assertNotIn('action Return(solucao)', source)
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
