"""Entrada remota: sinal único e preferências, sem rede nem assets mutáveis."""
from types import SimpleNamespace
from unittest.mock import Mock
import unittest

from tools.test_world_routine import load_init


class EntradaTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(mensagem_remota_corrente=None)
        self.renpy = SimpleNamespace(is_skipping=lambda: False, in_rollback=lambda: False,
            music=SimpleNamespace(get_playing=lambda **kw: None))
        self.sound = Mock()
        self.ns = dict(store=self.store, renpy=self.renpy, inventario_feedback=self.sound,
            config=SimpleNamespace(all_character_callbacks=[]))
        load_init('game/scripts/mechanics/mensagens_recebidas.rpy', self.ns)

    def test_entry_signals_once_and_marks_sequence_before_the_portrait(self):
        self.assertTrue(self.ns['mensagem_recebida_preparar']('st_mentora'))
        self.sound.assert_called_once_with('mensagem', 'message_new')
        self.assertEqual('st_mentora', self.store.mensagem_remota_corrente)
        self.ns['mensagem_remetente_remoto'] = lambda cid: True
        self.ns['mensagem_recebida_callback']('begin', rw_audio_character='st_mentora')
        self.sound.assert_called_once()

    def test_existing_vibration_does_not_gain_a_second_sound(self):
        self.renpy.music.get_playing = lambda **kw: 'audio/local/sfx/cell_vibration.wav'
        self.assertTrue(self.ns['mensagem_recebida_preparar']('st_mentora'))
        self.sound.assert_not_called()

    def test_skip_and_rollback_do_not_signal_or_pause(self):
        for key in ('is_skipping', 'in_rollback'):
            with self.subTest(key=key):
                setattr(self.renpy, key, lambda: True)
                self.assertFalse(self.ns['mensagem_recebida_preparar']('st_mentora'))
                self.sound.assert_not_called()
                setattr(self.renpy, key, lambda: False)


if __name__ == '__main__':
    unittest.main()
