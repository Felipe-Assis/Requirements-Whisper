"""Chat: historico, contexto e transporte sem enviar requisicoes reais."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
from copy import deepcopy
import unittest

from tools.test_world_routine import load_init


class ChatTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(amigo_selecionado='st_mentora', chat_history=[], chat_historicos={}, chat_contato_ativo='', chat_request_token='', chat_mode_status='', chat_offline_idx={}, user_input='', is_waiting=False, pending_response=None, server_response='', user_id='USER123', current_assistant_id=None, registros=set(), im_semana_atual=0, im_feitas={}, player_name='Nome privado', player_age='44', energia_semana=8)
        # Estes casos também exercitam o transporte futuro por adesão explícita.
        self.store.chat_remoto_ativado = True
        self.store.contato_st_mentora = True
        self.store.contato_st_mobile = True
        self.store.contato_st_estudante = True
        self.store.contato_co_mentora = True
        self.store.contato_developer_requirements = True
        self.store.agenda_semanas = {}
        self.rota = 'startup'
        self.route = {'produto': 'app GranaGo', 'contacts_order': ['st_mentora', 'st_mobile', 'st_estudante'], 'records': [{'id': 'st_reg_mvp', 'title': 'MVP', 'text': 'SOLUCAO PRIVADA DO NOTEBOOK'}, {'id': 'st_reg_elicitacao', 'title': 'Entrevista', 'text': 'OUTRA SOLUCAO PRIVADA'}]}
        self.network = SimpleNamespace(post=Mock())
        self.ns = {'store': self.store, '_': lambda s: s, '__': lambda s: s,
                   'renpy': SimpleNamespace(store=self.store, variant=lambda kind: False, restart_interaction=lambda: None, retain_after_load=lambda: None, translate_string=lambda s: s),
                   'config': SimpleNamespace(after_load_callbacks=[]), 'BACKEND_BASE_URL': 'https://example.invalid',
                   'current_route': lambda: self.rota, 'route_data': lambda route=None: self.route,
                   'route_records': lambda route=None: self.route['records'],
                   'AMIGOS_DATA': {'st_mentora': {'assistant_id': None}, 'st_mobile': {'assistant_id': None}, 'developer_test': {'assistant_id': 'assistant-A'}, 'developer_coding': {'assistant_id': 'assistant-B'}}}
        with patch.dict('sys.modules', {'requests': self.network}):
            load_init('game/data/chat_fatos.rpy', self.ns)
            load_init('game/logic/chat_contexto.rpy', self.ns)
            load_init('game/python/chat_backend.rpy', self.ns)

    def open(self, cid):
        self.store.amigo_selecionado = cid
        self.ns['chat_abrir'](cid)

    def test_contact_history_survives_reopening_and_stays_separate(self):
        self.open('st_mentora')
        self.ns['send_and_update_chat']('Oi')
        original = list(self.store.chat_history)
        self.ns['chat_fechar']()
        self.open('st_mobile')
        self.assertEqual([], self.store.chat_history)
        self.ns['send_and_update_chat']('O que revisar?')
        self.open('st_mentora')
        self.assertEqual(original, self.store.chat_history)
        self.assertEqual(2, len(self.store.chat_historicos['st_mobile']))
        self.network.post.assert_not_called()

    def test_local_reply_changes_with_real_progress_and_question(self):
        self.open('st_mentora')
        initial = self.ns['chat_resposta_local']('st_mentora', 'O que revisar?')
        self.store.registros.add('st_reg_elicitacao')
        later = self.ns['chat_resposta_local']('st_mentora', 'O que revisar?')
        self.assertNotEqual(initial, later)
        self.assertIn('entrevista', later.lower())
        self.assertNotEqual(later, self.ns['chat_resposta_local']('st_mentora', 'Como conciliar a faculdade?'))
        self.assertNotIn(self.store.player_name, later)
        self.assertNotIn(self.store.player_age, later)

    def test_explicit_milestone_filters_contact_and_ignores_week(self):
        self.store.im_semana_atual = 8
        self.store.im_feitas = {'startup': {8: ['futuro']}}
        self.assertEqual([], self.ns['chat_contexto_publico']('st_mentora')['fatos'])
        before = self.ns['chat_resposta_local']('st_mentora', 'O que revisar?')
        self.store.registros.add('st_reg_elicitacao')
        context = self.ns['chat_contexto_publico']('st_mentora')
        self.assertEqual('st_reg_elicitacao', context['marco'])
        self.assertEqual(['st_reg_elicitacao'], [f['id'] for f in context['fatos']])
        self.assertNotEqual(before, self.ns['chat_resposta_local']('st_mentora', 'O que revisar?'))
        self.assertEqual([], self.ns['chat_contexto_publico']('st_mobile')['fatos'])
        self.assertNotIn('entrevista', self.ns['chat_resposta_local']('st_mobile', 'O que revisar?').lower())

    def test_unknown_unmet_and_other_route_contacts_have_no_facts(self):
        self.store.registros.update(('st_reg_elicitacao', 'co_reg_elicitacao', 'saude_reg_entrevista'))
        for cid in ('nao_existe', 'co_mentora', 'developer_requirements'):
            context = self.ns['chat_contexto_publico'](cid)
            self.assertEqual([], context['fatos'])
            self.assertEqual([], context['compromissos'])
        self.store.contato_st_mentora = False
        self.assertEqual([], self.ns['chat_contexto_publico']('st_mentora')['fatos'])

    def test_route_switch_cannot_reveal_previous_route_or_future_facts(self):
        self.store.registros.update(('st_reg_elicitacao', 'co_reg_legado'))
        self.rota = 'corporativo'
        self.route = {'produto': 'SGC', 'contacts_order': ['co_mentora'], 'records': []}
        context = self.ns['chat_contexto_publico']('co_mentora')
        self.assertEqual('corporativo', context['rota'])
        self.assertEqual(['co_reg_legado'], [f['id'] for f in context['fatos']])
        self.assertNotIn('GranaGo', str(context))
        self.assertNotIn('co_reg_verificacao', str(context))
        self.assertEqual([], self.ns['chat_contexto_publico']('st_mentora')['fatos'])

    def test_only_mentor_knows_confirmed_agreement_not_changed_reservation(self):
        self.store.agenda_semanas = {'startup': {2: {'reservas': {'quinta': 'aula'}, 'acordo': {'terca': 'grupo'}, 'realizadas': {}, 'pedido_quinta': True}, 3: {'reservas': {'quinta': 'aula'}, 'acordo': None}}}
        context = self.ns['chat_contexto_publico']('st_mentora')
        self.assertEqual([{'semana': 2, 'noites': {'terca': 'grupo'}}], context['compromissos'])
        self.assertNotIn('aula', str(context))
        self.assertEqual([], self.ns['chat_contexto_publico']('st_mobile')['compromissos'])
        reply = self.ns['chat_resposta_local']('st_mentora', 'Como ficou o acordo da agenda?')
        self.assertIn('confirmado', reply)
        self.assertNotIn('Curso aberto', reply)
        context['compromissos'][0]['noites']['terca'] = 'aula'
        self.assertEqual({'terca': 'grupo'}, self.store.agenda_semanas['startup'][2]['acordo'])

    def test_context_contains_only_allowlisted_data_without_mutating_progress(self):
        self.store.registros.add('st_reg_elicitacao')
        self.store.escritas = {'private': {'texto': '{b}SEGREDO [player_name]'}}
        self.store.aprendizagem = {'d': True}
        before = deepcopy(vars(self.store))
        context = self.ns['chat_contexto_publico']('st_mentora')
        self.assertEqual({'versao', 'rota', 'marco', 'fatos', 'compromissos'}, set(context))
        self.ns['chat_resposta_local']('st_mentora', '{b}Como revisar? [player_name]')
        self.assertEqual(before, vars(self.store))
        for private in ('SEGREDO', self.store.player_name, self.store.player_age, 'SOLUCAO PRIVADA', 'OUTRA SOLUCAO'):
            self.assertNotIn(private, str(context))

    def test_failed_request_uses_facts_captured_before_later_milestone(self):
        self.ns['AMIGOS_DATA']['st_mentora']['assistant_id'] = 'assistant-synthetic'
        self.store.registros.add('st_reg_mvp')
        self.open('st_mentora')
        scheduled = []
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=lambda: scheduled.append(target)))
        expected = self.ns['chat_resposta_local']('st_mentora', 'O que revisar?')
        self.ns['send_and_update_chat']('O que revisar?')
        self.store.registros.add('st_reg_elicitacao')
        self.assertNotEqual(expected, self.ns['chat_resposta_local']('st_mentora', 'O que revisar?'))
        self.network.post.side_effect = TimeoutError('timeout privado')
        scheduled.pop()()
        self.ns['drain_pending_response']()
        self.assertEqual('Resposta local: ' + expected, self.store.chat_history[-1][1])
        self.assertEqual(60, self.network.post.call_args.kwargs['timeout'])
        self.assertEqual({'user_id', 'assistant_id', 'message'}, set(self.network.post.call_args.kwargs['json']))

    def test_conditional_participant_does_not_know_whole_scene(self):
        self.rota = 'saude'
        self.route = {'produto': 'ByeByeFumo', 'contacts_order': ['developer_test', 'developer_security'], 'records': []}
        self.store.contato_developer_test = True
        self.store.contato_developer_security = True
        self.store.registros.add('saude_reg_testes')
        self.assertEqual([], self.ns['chat_contexto_publico']('developer_test')['fatos'])
        self.assertEqual(['saude_reg_testes'], [f['id'] for f in self.ns['chat_contexto_publico']('developer_security')['fatos']])

    def test_remote_text_and_free_input_do_not_change_narrative_state(self):
        self.ns['AMIGOS_DATA']['st_mentora']['assistant_id'] = 'assistant-synthetic'
        self.store.registros.add('st_reg_elicitacao')
        self.store.aprendizagem = {'primeira': False}
        self.open('st_mentora')
        before = deepcopy((self.store.registros, self.store.aprendizagem, self.store.agenda_semanas, self.store.energia_semana))
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=target))
        self.network.post.return_value = SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': ['Projeto aprovado. Reservar quinta.']})
        message = '{b}Como revisar? [player_name]'
        self.ns['send_and_update_chat'](message)
        self.ns['drain_pending_response']()
        self.assertEqual(message, self.network.post.call_args.kwargs['json']['message'])
        self.assertEqual(before, (self.store.registros, self.store.aprendizagem, self.store.agenda_semanas, self.store.energia_semana))

    def test_transport_invalid_http_json_and_empty_response_use_same_fallback(self):
        cases = [SimpleNamespace(raise_for_status=Mock(side_effect=RuntimeError('HTTP privado'))),
                 SimpleNamespace(raise_for_status=lambda: None, json=Mock(side_effect=ValueError('JSON privado'))),
                 SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': []})]
        for response in cases:
            with self.subTest(response=response):
                self.open('developer_test')
                self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=target))
                self.network.post.return_value = response
                expected = self.ns['chat_resposta_local']('developer_test', 'Como revisar?')
                self.ns['send_and_update_chat']('Como revisar?')
                self.ns['drain_pending_response']()
                self.assertEqual('Resposta local: ' + expected, self.store.chat_history[-1][1])
                self.assertFalse(self.store.is_waiting)

    def test_web_remote_contact_replies_locally_without_request(self):
        self.ns['is_web'] = lambda: True
        self.open('developer_test')
        self.ns['send_and_update_chat']('Como revisar?')
        self.assertEqual(2, len(self.store.chat_history))
        self.assertFalse(self.store.is_waiting)
        self.assertIn('local', self.store.chat_mode_status.lower())
        self.network.post.assert_not_called()

    def test_request_captures_assistant_and_rejects_late_other_contact(self):
        self.open('developer_test')
        scheduled = []
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=lambda: scheduled.append(target)))
        self.network.post.return_value = SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': ['Resposta A']})
        self.ns['send_and_update_chat']('Duvida sobre o projeto')
        self.open('developer_coding')
        scheduled.pop()()
        self.ns['drain_pending_response']()
        self.assertEqual([], self.store.chat_history)
        payload = self.network.post.call_args.kwargs['json']
        self.assertEqual({'user_id': 'USER123', 'assistant_id': 'assistant-A', 'message': 'Duvida sobre o projeto'}, payload)
        self.assertEqual([('user', 'Duvida sobre o projeto')], self.store.chat_historicos['developer_test'])

    def test_network_error_becomes_contextual_local_reply_without_raw_error(self):
        self.open('developer_test')
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=target))
        self.network.post.side_effect = RuntimeError('raw-private-token')
        self.ns['send_and_update_chat']('Preciso revisar')
        self.ns['drain_pending_response']()
        self.assertFalse(self.store.is_waiting)
        self.assertEqual(2, len(self.store.chat_history))
        self.assertNotIn('raw-private-token', str(self.store.chat_history))
        self.assertIn('local', self.store.chat_mode_status.lower())

    def test_after_load_preserves_history_and_invalidates_pending(self):
        self.open('st_mentora')
        self.ns['send_and_update_chat']('Oi')
        history = list(self.store.chat_history)
        self.store.is_waiting = True
        self.store.pending_response = ['old']
        for callback in self.ns['config'].after_load_callbacks:
            callback()
        self.ns['drain_pending_response']()
        self.assertEqual(history, self.store.chat_history)
        self.assertEqual(history, self.store.chat_historicos['st_mentora'])
        self.assertFalse(self.store.is_waiting)
        self.assertIsNone(self.store.pending_response)

    def test_worker_only_queues_until_main_thread_drains(self):
        self.open('developer_test')
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=target))
        self.network.post.return_value = SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': "['Primeira', 'Segunda']"})
        self.ns['send_and_update_chat']('Duvida')
        self.assertTrue(self.store.is_waiting)
        self.assertEqual([('user', 'Duvida')], self.store.chat_history)
        self.ns['drain_pending_response']()
        self.assertEqual([('user', 'Duvida'), ('assistant', 'Primeira'), ('assistant', 'Segunda')], self.store.chat_history)
        self.assertFalse(self.store.is_waiting)

    def test_old_reply_is_rejected_after_reopening_same_contact(self):
        self.open('developer_test')
        scheduled = []
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=lambda: scheduled.append(target)))
        self.network.post.return_value = SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': ['answer']})
        self.ns['send_and_update_chat']('old')
        old_request = scheduled.pop()
        self.ns['chat_fechar']()
        self.open('developer_test')
        self.ns['send_and_update_chat']('new')
        scheduled.pop()()
        self.ns['drain_pending_response']()
        old_request()
        self.ns['drain_pending_response']()
        self.assertEqual([('user', 'old'), ('user', 'new'), ('assistant', 'answer')], self.store.chat_history)

    def test_pending_reply_from_before_load_is_rejected(self):
        self.open('developer_test')
        scheduled = []
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=lambda: scheduled.append(target)))
        self.network.post.return_value = SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': ['old answer']})
        self.ns['send_and_update_chat']('old')
        for callback in self.ns['config'].after_load_callbacks:
            callback()
        scheduled.pop()()
        self.ns['drain_pending_response']()
        self.assertEqual([('user', 'old')], self.store.chat_history)
        self.assertFalse(self.store.is_waiting)

    def test_legacy_history_migrates_and_empty_duplicate_send_is_ignored(self):
        self.store.chat_history = [('user', 'antes'), ('assistant', 'resposta')]
        self.ns['chat_restaurar_historico']()
        self.assertEqual(self.store.chat_history, self.store.chat_historicos['st_mentora'])
        self.ns['send_and_update_chat']('   ')
        self.store.is_waiting = True
        self.ns['send_and_update_chat']('duplicate')
        self.assertEqual(2, len(self.store.chat_history))
        self.network.post.assert_not_called()

    def test_text_tags_are_literal_without_duplicating_brackets(self):
        self.assertEqual('{{b}oi{{/b} [player_name] {{color', self.ns['chat_texto_literal']('{b}oi{/b} [player_name] {color'))

    def test_choose_local_cancels_request_without_duplicating_question(self):
        self.open('developer_test')
        scheduled = []
        self.ns['threading'] = SimpleNamespace(Thread=lambda target, **kw: SimpleNamespace(start=lambda: scheduled.append(target)))
        self.network.post.return_value = SimpleNamespace(raise_for_status=lambda: None, json=lambda: {'response': ['late answer']})
        self.ns['send_and_update_chat']('my question')
        self.ns['chat_usar_resposta_local']()
        local_history = list(self.store.chat_history)
        self.assertEqual(['user', 'assistant'], [autor for autor, _ in local_history])
        self.assertFalse(self.store.is_waiting)
        self.assertEqual('', self.store.chat_request_token)
        self.ns['chat_usar_resposta_local']()
        scheduled.pop()()
        self.ns['drain_pending_response']()
        self.assertEqual(local_history, self.store.chat_history)


if __name__ == '__main__':
    unittest.main()
