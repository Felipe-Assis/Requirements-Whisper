"""Microaulas e transferência voluntária, sem abrir o SDK."""
from copy import deepcopy
from types import SimpleNamespace
import unittest
from tools.test_world_routine import load_init


class UniversidadeTests(unittest.TestCase):
    def setUp(self):
        self.rota = 'saude'
        self.store = SimpleNamespace(universidade_caderno={}, universidade_atividade={},
            universidade_apoios={}, registros=set(), im_semana_atual=3,
            game_hour=18, game_minute=30, im_minutos=30, energia_semana=7,
            aprendizagem={}, sa_cadastro_ordem=['gravar', 'validar', 'duplicidade'])
        self.routes = {r: {'extras': []} for r in ('saude', 'startup', 'corporativo')}
        self.ns = {'store': self.store, '_': lambda s: s, '__': lambda s: s,
            'ROUTES': self.routes, 'current_route': lambda: self.rota,
            'im_registrar_extra': self.registrar}
        load_init('game/data/universidade.rpy', self.ns)
        load_init('game/logic/universidade.rpy', self.ns)

    def registrar(self, rid, rota=None):
        self.store.registros.add(rid)
        return True

    def learn(self, tema='hierarquia', ideia=None):
        self.ns['universidade_iniciar'](tema)
        self.ns['universidade_modo']('exemplo')
        self.ns['universidade_ideia'](ideia or self.ns['UNIVERSIDADE_TEMAS'][tema]['ideias'][0][0])
        return self.ns['universidade_concluir']()

    def test_opening_does_not_grant_lesson_or_change_project(self):
        before = deepcopy(self.store.sa_cadastro_ordem)
        self.ns['universidade_iniciar']('hierarquia')
        self.assertFalse(self.ns['universidade_concluir']())
        self.assertEqual({}, self.store.universidade_caderno)
        self.assertEqual(set(), self.store.registros)
        self.assertEqual(before, self.store.sa_cadastro_ordem)

    def test_three_visual_experiments_have_observable_results(self):
        self.ns['universidade_iniciar']('hierarquia')
        self.ns['universidade_modo']('experimentar')
        self.ns['universidade_experimentar']('organizar', 'resposta')
        self.assertEqual('resposta', self.store.universidade_atividade['ordem'][0])
        self.assertFalse(self.store.universidade_atividade['guardado'])
        self.ns['universidade_experimentar']('guardar')
        self.assertTrue(self.store.universidade_atividade['guardado'])
        self.ns['universidade_iniciar']('criterio')
        self.ns['universidade_modo']('experimentar')
        self.ns['universidade_experimentar']('cancelar')
        self.assertEqual(3, self.store.universidade_atividade['depois'])
        self.ns['universidade_iniciar']('capacidade')
        self.ns['universidade_modo']('experimentar')
        for card in ('amostra', 'rotulos', 'feedback'):
            self.ns['universidade_experimentar']('cartao', card)
        self.assertEqual(105, self.ns['universidade_minutos_selecionados']())

    def test_first_occurrence_survives_repeat_and_save(self):
        self.assertTrue(self.learn())
        original = deepcopy(self.store.universidade_caderno)
        self.store.universidade_caderno = deepcopy(original)
        self.assertFalse(self.learn())
        self.assertEqual(original, self.store.universidade_caderno)
        self.assertEqual(1, len(self.store.registros))

    def test_note_and_support_do_not_apply_idea(self):
        self.learn()
        self.ns['universidade_documentos']('saude')
        self.ns['universidade_apoiar']('hierarquia', 'saude')
        self.assertIsNone(self.store.universidade_caderno['saude']['hierarquia']['aplicacao'])

    def test_review_and_prepare_existing_sheets_are_free_and_do_not_restart_them(self):
        estado = self.ns['universidade_estado_tema']
        for tema in self.ns['UNIVERSIDADE_TEMAS']:
            self.assertEqual(tema, self.ns['universidade_tema_sugerido']())
            self.assertEqual('nova', estado(tema))
            self.learn(tema)
            self.assertEqual('guardada', estado(tema))
            self.assertFalse(self.ns['universidade_iniciar'](tema))
            self.ns['universidade_documentos']()
            self.ns['universidade_apoiar'](tema)
            self.assertEqual('preparada', estado(tema))
        self.assertIsNone(self.ns['universidade_tema_sugerido']())
        self.assertEqual((30, 7, 3), (self.store.im_minutos, self.store.energia_semana, len(self.store.registros)))

    def test_lab_revelation_starts_corrected_comparison_even_without_lab_note(self):
        for source in ('laboratorio_defeito_visto', 'laboratorio_observado'):
            setattr(self.store, source, True)
            self.ns['universidade_iniciar']('criterio')
            self.ns['universidade_modo']('experimentar')
            a = self.store.universidade_atividade
            self.assertTrue(a['laboratorio_anterior'])
            self.assertFalse(a['defeito'])
            self.assertIn('dois', a['feedback'])
            self.assertEqual(0, a['interacoes'])
            self.ns['universidade_experimentar']('cancelar')
            self.assertEqual((3, 3), (a['antes'], a['depois']))
            setattr(self.store, source, False)

    def test_real_operation_is_required_after_voluntary_support(self):
        self.learn('criterio')
        detalhe = {'caso': 'nome_ausente', 'revisao': 2, 'observacoes': {'antes_depois': 'Fichas: 2 → 3.'}}
        self.assertFalse(self.ns['universidade_registrar_operacao']('saude', 'ensaio', detalhe))
        self.ns['universidade_apoiar']('criterio', 'saude')
        self.assertTrue(self.ns['universidade_registrar_operacao']('saude', 'ensaio', detalhe))
        self.assertEqual('aplicada', self.ns['universidade_estado_tema']('criterio'))
        app = self.store.universidade_caderno['saude']['criterio']['aplicacao']
        self.assertEqual(2, app['detalhe']['revisao'])
        self.assertFalse(self.ns['universidade_registrar_operacao']('saude', 'ensaio', {'revisao': 3}))
        self.assertEqual(2, app['detalhe']['revisao'])

    def test_wrong_operation_or_other_route_cannot_apply(self):
        self.learn('capacidade')
        self.ns['universidade_apoiar']('capacidade', 'saude')
        self.assertFalse(self.ns['universidade_registrar_operacao']('saude', 'ensaio', {}))
        self.assertFalse(self.ns['universidade_registrar_operacao']('startup', 'planejamento', {}))
        self.assertEqual([], self.ns['universidade_documentos']('startup'))

    def test_lesson_never_changes_clock_energy_or_competency(self):
        before = (self.store.game_hour, self.store.game_minute, self.store.im_minutos, self.store.energia_semana, dict(self.store.aprendizagem))
        self.learn()
        after = (self.store.game_hour, self.store.game_minute, self.store.im_minutos, self.store.energia_semana, dict(self.store.aprendizagem))
        self.assertEqual(before, after)


class UniversidadeBenchTests(unittest.TestCase):
    setUp = UniversidadeTests.setUp
    registrar = UniversidadeTests.registrar
    learn = UniversidadeTests.learn

    def saude(self):
        self.store.pistas_usadas = set()
        self.store.sa_cadastro_revisao = 0
        self.store.sa_cadastro_resultados = {}
        self.store.sa_cadastro_caso = ''
        self.ns['projeto_registrar_ensaio'] = lambda rota: None
        load_init('game/logic/oficina_saude.rpy', self.ns)

    def test_saude_real_case_records_application_without_approving_bad_order(self):
        self.saude()
        self.learn('criterio')
        self.ns['universidade_apoiar']('criterio')
        self.ns['sa_cadastro_ensaiar']('nome_ausente')
        app = self.store.universidade_caderno['saude']['criterio']['aplicacao']
        self.assertTrue(app['detalhe']['indevida'])
        self.assertFalse(self.ns['sa_cadastro_pronto']())
        self.assertEqual(['gravar', 'validar', 'duplicidade'], self.store.sa_cadastro_ordem)

    def preparar_dupla(self):
        for tema in ('hierarquia', 'criterio'):
            self.learn(tema)
            self.ns['universidade_apoiar'](tema)

    def test_saude_order_and_trial_have_separate_evidence_in_either_order(self):
        for ordem in [('hierarquia', 'criterio'), ('criterio', 'hierarquia')]:
            with self.subTest(ordem=ordem):
                self.setUp()
                self.saude()
                self.preparar_dupla()
                for i, tema in enumerate(ordem):
                    if tema == 'hierarquia':
                        self.ns['sa_cadastro_selecionar']('validar')
                        self.ns['sa_cadastro_posicionar'](1)
                        self.assertEqual('preparada', self.ns['universidade_estado_tema'](tema))
                        self.ns['sa_cadastro_posicionar'](0)
                    else:
                        self.ns['sa_cadastro_ensaiar']('nome_ausente')
                    self.assertEqual('aplicada', self.ns['universidade_estado_tema'](tema))
                    if i == 0:
                        self.assertEqual('preparada', self.ns['universidade_estado_tema'](ordem[1]))
                h, c = self.ns['universidade_documentos']()
                self.assertIn('Conferir obrigatórios →', h['corpo'])
                self.assertIn('Fichas antes: 2', c['corpo'])

    def test_saude_one_trial_can_show_both_response_and_unintended_write(self):
        self.saude()
        self.learn('hierarquia', 'feedback')
        self.learn('criterio', 'resposta_visivel')
        for tema in ('hierarquia', 'criterio'):
            self.ns['universidade_apoiar'](tema)
        self.ns['sa_cadastro_ensaiar']('nome_ausente')
        h, c = self.ns['universidade_documentos']()
        self.assertIn('Recusado: falta nome', h['corpo'])
        self.assertNotIn('Fichas antes', h['corpo'])
        self.assertIn('Fichas depois: 3', c['corpo'])
        self.assertIn('recusada ficou gravada', c['corpo'])

    def test_startup_organizer_only_records_a_real_change(self):
        self.rota = 'startup'
        self.store.st_oficina_gastos = {}
        self.store.st_interface_ordem = ['total', 'lancamentos', 'acoes']
        self.ns['projeto_registrar_ensaio'] = lambda rota: None
        load_init('game/logic/oficina_trocado.rpy', self.ns)
        self.ns['st_gastos_iniciar']()
        self.learn('hierarquia')
        self.ns['universidade_apoiar']('hierarquia')
        self.ns['st_interface_colocar']('total', 0)
        self.assertIsNone(self.store.universidade_caderno['startup']['hierarquia']['aplicacao'])
        self.ns['st_interface_colocar']('acoes', 0)
        app = self.store.universidade_caderno['startup']['hierarquia']['aplicacao']
        self.assertEqual(['acoes', 'lancamentos', 'total'], app['detalhe']['ordem'])
        self.assertEqual('abrir', self.store.st_oficina_gastos['patch'])
        self.assertEqual({}, self.store.st_oficina_gastos['testes'])

    def test_startup_failed_experiment_is_application_without_certification(self):
        self.rota = 'startup'
        self.store.st_oficina_gastos = {}
        self.ns['projeto_registrar_ensaio'] = lambda rota: None
        load_init('game/logic/oficina_trocado.rpy', self.ns)
        self.ns['st_gastos_iniciar']()
        self.learn('criterio')
        self.ns['universidade_apoiar']('criterio')
        self.ns['st_gastos_ensaiar']()
        app = self.store.universidade_caderno['startup']['criterio']['aplicacao']
        self.assertFalse(app['detalhe']['casos']['cancelar'])
        self.assertFalse(self.ns['st_gastos_pronto']())
        corpo = self.ns['universidade_documentos']('startup')[0]['corpo']
        self.assertIn('falhou na amostra', corpo)
        self.assertNotIn("{'cancelar'", corpo)

    def corporativo(self):
        self.rota = 'corporativo'
        for key, value in dict(co_farol_iniciado=False, co_farol_patch='tela', co_farol_registros={},
            co_farol_testes={}, co_farol_revisao=0, co_farol_evidencias={}, co_farol_auditoria=[],
            co_farol_amostra={}, co_farol_reproduzido=False, co_farol_ultimas_operacoes={},
            co_farol_descricao='Descrição de demonstração.').items():
            setattr(self.store, key, value)
        self.ns['projeto_registrar_ensaio'] = lambda rota: None
        load_init('game/logic/oficina_farol.rpy', self.ns)

    def test_corporativo_real_case_keeps_observed_failure(self):
        self.corporativo()
        self.learn('criterio')
        self.ns['universidade_apoiar']('criterio')
        self.ns['co_farol_ensaiar']('normal')
        app = self.store.universidade_caderno['corporativo']['criterio']['aplicacao']
        self.assertEqual('divergente', app['detalhe']['resultado'])
        self.assertEqual('tela', self.store.co_farol_patch)
        self.assertEqual('Em atendimento', self.store.co_farol_amostra['48213']['estado_publico'])

    def test_farol_public_view_and_reopening_keep_distinct_records_in_either_order(self):
        for ordem in [('hierarquia', 'criterio'), ('criterio', 'hierarquia')]:
            with self.subTest(ordem=ordem):
                self.setUp()
                self.corporativo()
                self.ns['co_farol_ensaiar']('normal')
                self.preparar_dupla()
                self.assertFalse(self.ns['co_farol_conferir_consulta']('48214', 'resolucao'))
                for i, tema in enumerate(ordem):
                    if tema == 'hierarquia':
                        self.ns['co_farol_conferir_consulta']('48213', 'resolucao')
                    else:
                        self.assertFalse(self.ns['co_farol_operar']('reabrir', '48213', 'solicitante', 'Campo', 'Edson'))
                    self.assertEqual('aplicada', self.ns['universidade_estado_tema'](tema))
                    if i == 0:
                        self.assertEqual('preparada', self.ns['universidade_estado_tema'](ordem[1]))
                h, c = self.ns['universidade_documentos']()
                self.assertIn('estado público: Em atendimento', h['corpo'])
                self.assertIn('Reabertura · chamado 48213 · recusada', c['corpo'])
                self.assertIn('Histórico: 1 → 1', c['corpo'])
                self.assertNotIn('Reabertura', h['corpo'])

    def test_legacy_operation_keeps_its_actual_ticket_result_without_inventing_trace(self):
        self.corporativo()
        self.learn('criterio')
        self.store.universidade_caderno[self.rota]['criterio']['aplicacao'] = {
            'semana': 4, 'operacao': 'operacao', 'detalhe': {
                'operacao': 'reabrir', 'chamado': '48213', 'resultado': 'recusado', 'revisao': 2}}
        corpo = self.ns['universidade_documentos']()[0]['corpo']
        self.assertIn('Reabertura · chamado 48213 · recusada', corpo)
        self.assertNotIn('Histórico:', corpo)

    def test_farol_compares_other_tickets_and_rejects_stale_public_view(self):
        self.corporativo()
        self.preparar_dupla()
        self.ns['co_farol_escolher_patch']('todos')
        self.ns['co_farol_ensaiar']('outro')
        self.assertIn('Outros chamados alterados: 48214, 48215', self.ns['universidade_documentos']()[1]['corpo'])
        self.ns['co_farol_escolher_patch']('atomico')
        self.assertFalse(self.ns['co_farol_conferir_consulta']('48213', 'resolucao'))
        self.store.co_farol_descricao = ' '
        self.assertEqual('recusado', self.ns['co_farol_ensaiar']('normal'))
        self.assertTrue(self.ns['co_farol_conferir_consulta']('48213', 'resolucao'))

    def test_capacity_renegotiation_requires_an_actual_conversation_about_an_omitted_item(self):
        self.learn('capacidade', 'renegociar')
        self.ns['universidade_apoiar']('capacidade')
        self.store.planejamentos = {'saude_plano': {'selecionados': [1]}}
        self.assertFalse(self.ns['universidade_registrar_operacao']('saude', 'planejamento',
            {'plano': 'saude_plano', 'selecionados': [1]}))
        self.assertEqual(['Duplicidade'], self.ns['universidade_itens_a_combinar']('saude_plano', ['Duplicidade', 'Nome']))
        self.assertTrue(self.ns['universidade_registrar_operacao']('saude', 'renegociar', {
            'plano': 'saude_plano', 'observacoes': {'renegociar': 'Combinei retomar a duplicidade na revisão.'}}))
        self.assertEqual([], self.ns['universidade_itens_a_combinar']('saude_plano', ['Duplicidade', 'Nome']))

    def test_capacity_is_applied_by_each_routes_actual_planning(self):
        self.store.planejamentos = {}
        self.store.planejamento_sel = [0, 2]
        self.store.universidade_registrar_operacao = self.ns['universidade_registrar_operacao']
        load_init('game/scripts/mechanics/learning_activities.rpy', self.ns)
        for rota, pid in (('saude', 'saude_plano'), ('startup', 'st_plano'), ('corporativo', 'co_plano')):
            self.rota = rota
            self.learn('capacidade')
            self.ns['universidade_apoiar']('capacidade')
            self.ns['planejamento_conferir'](pid, ['Primeiro', 'Segundo', 'Depois'], [0, 1])
            app = self.store.universidade_caderno[rota]['capacidade']['aplicacao']
            self.assertEqual(pid, app['detalhe']['plano'])
            self.assertEqual([0, 2], app['detalhe']['selecionados'])
            self.assertEqual(1, self.store.planejamentos[pid]['primeira_cobertura'])


if __name__ == '__main__':
    unittest.main()
