import ast
from pathlib import Path
from types import SimpleNamespace
import textwrap
import unittest


class SceneSoundTests(unittest.TestCase):
    def runtime(self):
        source = (Path(__file__).resolve().parents[1]/'game/logic/audio_local.rpy').read_text(encoding='utf-8')
        tree = ast.parse(textwrap.dedent(source.split('init 20 python:\n', 1)[1]))
        functions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'rw_audio_scene_sfx']
        self.assertTrue(functions, 'Missing scene SFX callback')
        played = []
        ns = {'RW_AUDIO_SFX_CUES': [{'character': None, 'text': 'Você apoia a xícara.',
               'source': 'game/story/example.rpy:10', 'sfx': 'cup_place', 'volume': .4}],
              'RW_AUDIO_ASSETS': {'sfx': {'cup_place': 'audio/local/sfx/cup_place.wav'}},
              'renpy': SimpleNamespace(substitute=lambda text: text,
                       sound=SimpleNamespace(play=lambda *args, **kwargs: played.append((args, kwargs)))),
              'rw_audio_allowed': lambda: True, 'rw_audio_log': lambda *args: None}
        exec(compile(ast.Module(body=functions, type_ignores=[]), '<scene sfx>', 'exec'), ns)
        return ns, played

    def test_actual_action_uses_its_sound_and_directed_gain(self):
        ns, played = self.runtime()
        self.assertTrue(ns['rw_audio_scene_sfx'](None, 'Você apoia a xícara.', 'game/story/example.rpy'))
        self.assertEqual(played, [(('audio/local/sfx/cup_place.wav',), {'relative_volume': .4})])

    def test_other_speaker_scene_or_text_cannot_trigger_the_action(self):
        ns, played = self.runtime()
        callback = ns['rw_audio_scene_sfx']
        self.assertFalse(callback('joice', 'Você apoia a xícara.', 'game/story/example.rpy'))
        self.assertFalse(callback(None, 'Você apoia a xícara.', 'game/story/other.rpy'))
        self.assertFalse(callback(None, 'Ontem você apoiou a xícara.', 'game/story/example.rpy'))
        self.assertEqual(played, [])

    def test_skip_or_rollback_suppresses_the_sound(self):
        ns, played = self.runtime()
        ns['rw_audio_allowed'] = lambda: False
        self.assertFalse(ns['rw_audio_scene_sfx'](None, 'Você apoia a xícara.', 'game/story/example.rpy'))
        self.assertEqual(played, [])
