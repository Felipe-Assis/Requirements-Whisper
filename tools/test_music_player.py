"""Contratos do tocador sem carregar modelos ou iniciar Ren'Py."""
import ast
from pathlib import Path
from types import SimpleNamespace
import textwrap
import unittest
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]


def player():
    source = ROOT / 'game/logic/music_player.rpy'
    assert source.exists(), 'Falta o estado e runtime do tocador'
    tree = ast.parse(textwrap.dedent(source.read_text(encoding='utf-8').split('init 21 python:\n', 1)[1]))
    ns = {}
    exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef)], type_ignores=[]), str(source), 'exec'), ns)
    store = SimpleNamespace(rw_player_owned=False, rw_player_found=[], rw_player_selected=None,
                            rw_player_silence=None, rw_audio_context='old', main_menu=False,
                            favores_dados={}, rw_audio_label='favor_historia_animais')
    renpy = Mock()
    renpy.music.get_playing.return_value = 'a.ogg'
    renpy.music.get_pos.return_value = None
    renpy.music.get_pause.return_value = False
    ns.update(store=store, renpy=renpy, RW_AUDIO_ASSETS={'music': {'a': 'a.ogg', 'b': 'b.ogg', 'menu': 'menu.ogg'}},
              rw_audio_allowed=lambda: True, rw_audio_background=lambda: 'bg campus_sala_dia',
              rw_audio_music_stop=Mock(), rw_audio_tick=Mock(), __=lambda s: s)
    return ns, store, renpy


class MusicPlayerTests(unittest.TestCase):
    def test_reward_requires_completion_and_claim_is_idempotent(self):
        ns, s, r = player()
        self.assertFalse(ns['rw_player_receive']())
        s.favores_dados = {'mostra': {'concluido': True}}
        self.assertTrue(ns['rw_player_receive']())
        self.assertTrue(s.rw_player_owned)
        self.assertFalse(ns['rw_player_receive']())

    def test_collection_requires_real_start_and_excludes_menu_skip_and_pause(self):
        ns, s, r = player()
        ns['rw_player_observe']()
        self.assertEqual(s.rw_player_found, [])
        r.music.get_pos.return_value = .2
        ns['rw_player_observe'](); ns['rw_player_observe']()
        self.assertEqual(s.rw_player_found, ['a'])
        r.music.get_playing.return_value = 'b.ogg'
        ns['rw_audio_allowed'] = lambda: False
        ns['rw_player_observe']()
        self.assertEqual(s.rw_player_found, ['a'])
        ns['rw_audio_allowed'] = lambda: True
        s.main_menu = True
        ns['rw_player_observe']()
        s.main_menu = False
        r.music.get_playing.return_value = 'menu.ogg'
        ns['rw_player_observe']()
        r.music.get_playing.return_value = 'b.ogg'
        r.music.get_pause.return_value = True
        ns['rw_player_observe']()
        self.assertEqual(s.rw_player_found, ['a'])

    def test_selection_checks_possession_and_discovery_and_preserves_menu_save(self):
        ns, s, r = player()
        self.assertFalse(ns['rw_player_select']('a'))
        s.rw_player_owned = True
        self.assertFalse(ns['rw_player_select']('a'))
        s.rw_player_found = ['a']
        self.assertTrue(ns['rw_player_select']('a'))
        self.assertEqual(s.rw_player_selected, 'a')
        self.assertIsNone(s.rw_audio_context)
        r.retain_after_load.assert_called()
        self.assertTrue(ns['rw_player_select'](None))
        self.assertIsNone(s.rw_player_selected)
        self.assertIsNone(ns['rw_player_choose']('a'))
        self.assertEqual(s.rw_player_selected, 'a')

    def test_silence_suspends_then_resumes_and_day_end_clears(self):
        ns, s, r = player()
        s.rw_player_owned = True; s.rw_player_selected = 'a'
        f = ns['rw_player_context_music']
        self.assertEqual(f('b.ogg', 'bg room', 'scene_x'), 'a.ogg')
        self.assertIsNone(f(None, 'bg room', 'scene_x'))
        ns['rw_player_pause']()
        self.assertIsNone(f('b.ogg', 'bg campus_sala_dia', s.rw_audio_label))
        self.assertEqual(s.rw_player_selected, 'a')
        self.assertEqual(f('b.ogg', 'bg another', 'scene_y'), 'a.ogg')
        ns['rw_player_pause'](end_day=True)
        self.assertIsNone(s.rw_player_selected)


if __name__ == '__main__':
    unittest.main()
