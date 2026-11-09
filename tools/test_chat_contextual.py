"""Chat: historico, contexto e transporte sem enviar requisicoes reais."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
import unittest

from tools.test_world_routine import load_init


class ChatTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(amigo_selecionado='st_mentora', chat_history=[], chat_historicos={}, chat_contato_ativo='', chat_request_token='', chat_mode_status='', chat_offline_idx={}, user_input='', is_waiting=False, pending_response=None, server_response='', user_id='USER123', current_assistant_id=None, registros=set(), im_semana_atual=0, im_feitas={}, player_name='Nome privado', player_age='44', energia_semana=8)
        self.route = {'produto': 'app Trocado', 'records': [{'id': 'first', 'title': 'MVP', 'text': 'Comece pela necessidade observada.'}, {'id': 'second', 'title': 'Entrevista', 'text': 'Peca um episodio concreto.'}]}
        self.network = SimpleNamespace(post=Mock())
        self.ns = {'store': self.store, '_': lambda s: s, '__': lambda s: s,
                   'renpy': SimpleNamespace(store=self.store, variant=lambda kind: False, restart_interaction=lambda: None, retain_after_load=lambda: None, translate_string=lambda s: s),
                   'config': SimpleNamespace(after_load_callbacks=[]), 'BACKEND_BASE_URL': 'https://example.invalid',
                   'current_route': lambda: 'startup', 'route_data': lambda route=None: self.route,
                   'route_records': lambda route=None: self.route['records'],
                   'AMIGOS_DATA': {'st_mentora': {'assistant_id': None}, 'st_mobile': {'assistant_id': None}, 'developer_test': {'assistant_id': 'assistant-A'}, 'developer_coding': {'assistant_id': 'assistant-B'}}}
        with patch.dict('sys.modules', {'requests': self.network}):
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
        self.store.registros.add('second')
        later = self.ns['chat_resposta_local']('st_mentora', 'O que revisar?')
        self.assertNotEqual(initial, later)
        self.assertIn('Entrevista', later)
        self.assertNotEqual(later, self.ns['chat_resposta_local']('st_mentora', 'Como conciliar a faculdade?'))
        self.assertNotIn(self.store.player_name, later)
        self.assertNotIn(self.store.player_age, later)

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
