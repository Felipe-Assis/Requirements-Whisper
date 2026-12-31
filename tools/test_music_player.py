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
    ns.update(rw_app_apresentar=Mock(), cel_rota=lambda: 'saude', cel_semana=lambda: 1)
    renpy = Mock()
    renpy.variant.return_value = False
    renpy.music.get_playing.return_value = 'a.ogg'
    renpy.music.get_pos.return_value = None
    renpy.music.get_pause.return_value = False
    ns.update(store=store, renpy=renpy, RW_AUDIO_ASSETS={'music': {'a': 'a.ogg', 'b': 'b.ogg', 'menu': 'menu.ogg'}},
              rw_audio_allowed=lambda: True, rw_audio_background=lambda: 'bg campus_sala_dia',
              rw_audio_music_stop=Mock(), rw_audio_tick=Mock(), rw_audio_ui=Mock(), __=lambda s: s,
              persistent=SimpleNamespace(rw_player_dica_vista=False), FAVORES_SO_LEMBRANCA=('robo',), **data())
    return ns, store, renpy


def data():
    # Os define do arquivo de dados viram atribuições Python; _() é identidade.
    source = (ROOT / 'game/data/music_player.rpy').read_text(encoding='utf-8').replace('define ', '')
    ns = {'_': lambda s: s}
    exec(compile(source, 'music_player_data', 'exec'), ns)
    return {k: ns[k] for k in ('RW_PLAYER_TITLES', 'RW_PLAYER_FAMILIAS', 'RW_PLAYER_FAMILIA_DE')}


class MusicPlayerTests(unittest.TestCase):
    def test_reward_requires_completion_and_claim_is_idempotent(self):
        ns, s, r = player()
        self.assertFalse(ns['rw_player_receive']())
        s.favores_dados = {'robo': {'concluido': True}}
        self.assertFalse(ns['rw_player_receive']())
        s.favores_dados['mostra'] = {'concluido': True}
        self.assertTrue(ns['rw_player_receive']())
        self.assertTrue(s.rw_player_owned)
        self.assertFalse(ns['rw_player_receive']())
        ns['rw_audio_ui'].assert_called_once_with('reward_object', 2)
        ns['rw_app_apresentar'].assert_called_once_with('primeiro_favor', 'saude', 1)

    def test_collection_requires_real_start_and_excludes_menu_skip_and_pause(self):
        ns, s, r = player()
        ns['rw_player_observe']()
        self.assertEqual(s.rw_player_found, [])
        r.music.get_pos.return_value = .2
        ns['rw_player_observe'](); ns['rw_player_observe']()
        self.assertEqual(s.rw_player_found, ['a'])
        r.retain_after_load.assert_not_called()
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
        ns['rw_audio_music_stop'].assert_not_called()
        r.music.pump.assert_not_called()

    def test_web_manual_switch_releases_the_previous_buffer(self):
        ns, s, r = player()
        r.variant.side_effect = lambda variant: variant == 'web'
        s.rw_player_owned = True
        s.rw_player_found = ['a', 'b']
        s.rw_player_selected = 'a'
        events = []
        ns['rw_audio_music_stop'].side_effect = lambda **kwargs: events.append(('stop', kwargs['fadeout']))
        r.music.pump.side_effect = lambda: events.append(('pump', None))
        ns['rw_audio_tick'].side_effect = lambda: events.append(('tick', s.rw_player_selected))
        self.assertTrue(ns['rw_player_select']('b'))
        self.assertEqual(events, [('stop', 0), ('pump', None), ('tick', 'b')])
        events.clear()
        self.assertTrue(ns['rw_player_select']('b'))
        self.assertEqual(events, [('tick', 'b')])
        events.clear()
        ns['rw_player_devolver_roteiro']()
        self.assertEqual(events, [('stop', 0), ('pump', None), ('tick', None)])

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

    def test_filtered_list_neighbours_and_orphan_selection(self):
        ns, s, r = player()
        s.rw_player_found = ['menu', 'gone', 'a', 'b']
        s.rw_player_selected = 'gone'
        self.assertEqual(ns['rw_player_faixas'](), ['a', 'b'])
        self.assertIsNone(ns['rw_player_escolhida']())
        self.assertIsNone(ns['rw_player_vizinha']('a', -1))
        self.assertEqual(ns['rw_player_vizinha']('a', 1), 'b')
        self.assertIsNone(ns['rw_player_vizinha']('b', 1))
        self.assertIsNone(ns['rw_player_vizinha']('gone', 1))
        r.music.get_playing.return_value = 'b.ogg'
        self.assertEqual(ns['rw_player_inicio_visor'](), 'b')
        s.rw_player_found = ['gone']
        self.assertIsNone(ns['rw_player_inicio_visor']())

    def test_play_and_release_cues_only_on_effective_change(self):
        ns, s, r = player()
        s.rw_player_owned = True; s.rw_player_found = ['a']
        ns['rw_player_tocar']('a'); ns['rw_player_tocar']('a')
        ns['rw_audio_ui'].assert_called_once_with('ui_toggle_on')
        self.assertTrue(ns['persistent'].rw_player_dica_vista)
        ns['rw_audio_ui'].reset_mock()
        ns['rw_player_soltar'](); ns['rw_player_soltar']()
        ns['rw_audio_ui'].assert_called_once_with('ui_toggle_off')
        self.assertIsNone(s.rw_player_selected)

    def test_playing_state_needs_confirmed_start(self):
        ns, s, r = player()
        s.rw_player_owned = True; s.rw_player_found = ['a', 'b']; s.rw_player_selected = 'a'
        ns['rw_player_mudo'] = lambda: False
        r.music.get_playing.return_value = 'a.ogg'
        for pos in (None, 0):
            r.music.get_pos.return_value = pos
            self.assertIn('Aguardando', ns['rw_player_estado']('a'))
        r.music.get_pos.return_value = .3
        self.assertTrue(ns['rw_player_estado']('a').startswith('Tocando agora.'))
        r.music.get_pause.return_value = True
        self.assertIn('Aguardando', ns['rw_player_estado']('a'))
        r.music.get_pause.return_value = False
        r.music.get_playing.return_value = None; r.music.get_pos.return_value = None
        self.assertIn('silêncio', ns['rw_player_estado']('a'))
        r.music.get_playing.return_value = 'b.ogg'
        self.assertTrue(ns['rw_player_estado']('b').startswith('Na coleção.'))
        r.music.get_pos.return_value = .1
        self.assertEqual(ns['rw_player_estado']('b'), 'Tocando agora na trilha da história.')
        ns['_rw_player_ultimo'] = None; r.restart_interaction.reset_mock()
        ns['rw_player_atualizar'](); ns['rw_player_atualizar']()
        r.restart_interaction.assert_called_once()

    def test_epilogue_hand_back_keeps_collection(self):
        ns, s, r = player()
        s.rw_player_owned = True; s.rw_player_found = ['a']; s.rw_player_selected = 'a'
        s.rw_player_silence = ('bg x', 'y')
        ns['rw_player_devolver_roteiro']()
        self.assertIsNone(s.rw_player_selected); self.assertIsNone(s.rw_player_silence)
        self.assertEqual(s.rw_player_found, ['a']); self.assertTrue(s.rw_player_owned)
        ns['rw_audio_tick'].assert_called()

    def test_every_track_has_a_place_family_with_existing_art(self):
        import json, re
        music = json.loads((ROOT / 'game/data/audio_local.json').read_text(encoding='utf-8'))['assets']['music']
        d = data()
        keys = [k for k in music if k != 'menu']
        self.assertEqual(len(keys), 88)
        sem_lugar = [k for k in keys if k not in d['RW_PLAYER_FAMILIA_DE']]
        self.assertEqual(sorted(sem_lugar), ['epilogo_reflexivo', 'patio_animal'])
        self.assertEqual(set(d['RW_PLAYER_FAMILIA_DE'].values()) - set(d['RW_PLAYER_FAMILIAS']), set())
        self.assertIn('caminho', d['RW_PLAYER_FAMILIAS'])
        images = set()
        for f in (ROOT / 'game').rglob('*.rpy'):
            images.update(re.findall(r'^\s*image (bg [a-z0-9_]+)', f.read_text(encoding='utf-8'), re.M))
        capas = [f['capa'] for f in d['RW_PLAYER_FAMILIAS'].values()]
        self.assertEqual(len(capas), len(set(capas)), 'uma arte por família')
        for capa in capas:
            self.assertIn(capa, images)
        for k in keys:
            self.assertIn(k, d['RW_PLAYER_TITLES'])


if __name__ == '__main__':
    unittest.main()
