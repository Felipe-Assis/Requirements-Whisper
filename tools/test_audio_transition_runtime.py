import ast
import json
import re
from pathlib import Path
from types import SimpleNamespace
import textwrap
import unittest


class DayTransitionTests(unittest.TestCase):
    def runtime(self):
        root = Path(__file__).resolve().parents[1]
        source = (root/'game/logic/audio_local.rpy').read_text(encoding='utf-8')
        tree = ast.parse(textwrap.dedent(source.split('init 20 python:\n', 1)[1]))
        functions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'rw_audio_scene_transition']
        calls = []
        ns = {'RW_AUDIO_TRANSITION_CUES': [{'character': None, 'text': 'Você apaga a luz.',
               'source': 'game/story/example.rpy:10', 'event': 'day_end'}],
              'renpy': SimpleNamespace(substitute=lambda s: s,
                       music=SimpleNamespace(stop=lambda **kwargs: calls.append(('stop', kwargs)))),
              'rw_audio_allowed': lambda: True,
              'rw_audio_ui': lambda *args: calls.append(('ui', args)),
              'rw_audio_feedback': lambda *args: calls.append(('feedback', args)),
              'rw_audio_music_stop': lambda **kwargs: calls.append(('music', kwargs)),
              'rw_player_pause': lambda **kwargs: calls.append(('day_end', kwargs)),
              'rw_audio_log': lambda *args: calls.append(('log', args))}
        exec(compile(ast.Module(body=functions, type_ignores=[]), '<day transition>', 'exec'), ns)
        return ns, calls

    def test_sleep_closes_music_and_beds_without_touching_the_clock(self):
        ns, calls = self.runtime()
        ns['rw_audio_scene_transition'](None, 'Você apaga a luz.', 'game/story/example.rpy')
        # Fim do dia é evento semântico único; o manifesto escolhe o som.
        self.assertIn(('feedback', ('fim_dia',)), calls)
        self.assertIn(('day_end', {'end_day': True}), calls)
        self.assertIn(('stop', {'channel': 'rw_ambience', 'fadeout': 1.}), calls)
        self.assertIn(('stop', {'channel': 'rw_atmosphere', 'fadeout': 1.}), calls)

    def test_skip_mention_or_wrong_scene_does_not_close_the_day(self):
        ns, calls = self.runtime()
        ns['rw_audio_scene_transition'](None, 'Antes de dormir, confira o celular.', 'game/story/example.rpy')
        ns['rw_audio_scene_transition'](None, 'Você apaga a luz.', 'game/story/other.rpy')
        ns['rw_audio_allowed'] = lambda: False
        ns['rw_audio_scene_transition'](None, 'Você apaga a luz.', 'game/story/example.rpy')
        self.assertEqual(calls, [])

    def test_transition_sources_and_events_are_real(self):
        root = Path(__file__).resolve().parents[1]
        cues = json.loads((root/'game/data/audio_transition_cues.json').read_text(encoding='utf-8'))
        for cue in cues:
            path, line = cue['source'].rsplit(':', 1)
            self.assertIn(cue['event'], ('day_end', 'scene_arrive'))
            lines = (root/path).read_text(encoding='utf-8').splitlines()
            literals = [re.sub(r'\{[^}]*\}', '', ast.literal_eval(l.strip())) for l in lines
                        if re.fullmatch(r'\s*"(?:[^"\\]|\\.)*"\s*', l)]
            # A linha indicada é dica; outras frentes podem deslocá-la sem mudar
            # o texto, e o runtime compara arquivo + texto.
            self.assertEqual(literals.count(cue['text']), 1, cue['source'])
