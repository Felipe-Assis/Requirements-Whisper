"""Check offline chat initialization and recovery of legacy save state."""
import builtins
from pathlib import Path
import textwrap
import types
import unittest
from unittest.mock import patch


class ChatImportTests(unittest.TestCase):
    def initialize(self, web):
        source = (Path(__file__).resolve().parents[1] / 'game/python/chat_backend.rpy').read_text(encoding='utf-8')
        code = compile(textwrap.dedent(source.split('init python:\n', 1)[1]), 'chat_backend.rpy', 'exec')
        imported = []
        original_import = builtins.__import__

        def import_module(name, *args, **kwargs):
            if name in ('requests', 'threading', 'urllib3'):
                imported.append(name)
                raise ImportError('The game must not load an HTTP client')
            return original_import(name, *args, **kwargs)

        namespace = {
            'renpy': types.SimpleNamespace(variant=lambda name: web and name == 'web'),
            'config': types.SimpleNamespace(after_load_callbacks=[]),
        }
        with patch('builtins.__import__', side_effect=import_module):
            exec(code, namespace)
        return imported, namespace

    def test_web_initializes_without_requests(self):
        imported, namespace = self.initialize(True)
        self.assertEqual(imported, [])
        self.assertTrue(namespace['is_web']())

    def test_desktop_initializes_without_requests(self):
        imported, namespace = self.initialize(False)
        self.assertEqual(imported, [])
        self.assertFalse(namespace['is_web']())

    def test_old_save_cannot_enable_remote_chat(self):
        _, namespace = self.initialize(False)
        state = types.SimpleNamespace(chat_remoto_ativado=True, server_response='old')
        calls = []
        namespace.update(store=state, chat_fechar=lambda: calls.append('close'),
                         chat_restaurar_historico=lambda: calls.append('restore'))
        namespace['__reset_chat_transient']()
        self.assertFalse(state.chat_remoto_ativado)
        self.assertEqual(state.server_response, '')
        self.assertEqual(calls, ['close', 'restore'])
        self.assertTrue(namespace['chat_is_offline']('developer_requirements'))


if __name__ == '__main__':
    unittest.main()
