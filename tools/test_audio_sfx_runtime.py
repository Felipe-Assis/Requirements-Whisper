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


class FeedbackPriorityTests(unittest.TestCase):
    """rw_audio_feedback: resultado não é mascarado; repetição é ignorada."""

    def runtime(self):
        source = (Path(__file__).resolve().parents[1]/'game/logic/audio_local.rpy').read_text(encoding='utf-8')
        tree = ast.parse(textwrap.dedent(source.split('init 20 python:\n', 1)[1]))
        names = ('_rw_audio_notice', 'rw_audio_ui', 'rw_audio_feedback')
        functions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
        self.assertEqual(len(functions), 3)
        calls, clock, line = [], [100.0], [('game/story/x.rpy', 1)]
        feedback = {'adequado': {'asset': 'fb_adequado', 'priority': 4},
                    'confirmacao': {'asset': 'fb_confirmacao', 'priority': 1},
                    'registro': {'asset': 'fb_registro', 'priority': 2},
                    'item_recebido': {'asset': 'item_receive', 'priority': 2}}
        ui = ('fb_adequado', 'fb_confirmacao', 'fb_registro', 'item_receive', 'favor_complete', 'achievement_unlocked')
        ns = {'RW_AUDIO': {'feedback': feedback},
              'RW_AUDIO_ASSETS': {'ui': {k: f'audio/local/ui/{k}.wav' for k in ui}},
              'renpy': SimpleNamespace(
                  get_filename_line=lambda: line[0],
                  music=SimpleNamespace(play=lambda path, **kw: calls.append(('play', path)),
                                        queue=lambda path, **kw: calls.append(('queue', path)))),
              '_rw_audio_time': SimpleNamespace(monotonic=lambda: clock[0]),
              '_rw_audio_feedback_state': {'until': 0.0, 'priority': 0, 'key': None, 'time': -10.0},
              '_rw_audio_notice_fila': [],
              '_rw_audio_feedback_seconds': {'audio/local/ui/fb_adequado.wav': .62,
                                             'audio/local/ui/fb_confirmacao.wav': .16,
                                             'audio/local/ui/fb_registro.wav': .4,
                                             'audio/local/ui/item_receive.wav': .22,
                                             'audio/local/ui/favor_complete.wav': 1.08,
                                             'audio/local/ui/achievement_unlocked.wav': .95},
              '_rw_audio_seconds': lambda path: .5, '_rw_audio_ui_time': -10.0, '_rw_audio_ui_priority': 0,
              'rw_audio_allowed': lambda: True, 'rw_audio_log': lambda *a: calls.append(('log',) + a)}
        exec(compile(ast.Module(body=functions, type_ignores=[]), '<feedback>', 'exec'), ns)
        return ns, calls, clock, line

    def test_confirmation_after_a_result_does_not_mask_it(self):
        ns, calls, clock, line = self.runtime()
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        clock[0] += .1
        line[0] = ('game/story/x.rpy', 2)
        self.assertFalse(ns['rw_audio_feedback']('confirmacao'))
        self.assertEqual([c for c in calls if c[0] in ('play', 'queue')], [('play', 'audio/local/ui/fb_adequado.wav')])

    def test_secondary_gain_waits_in_queue_and_result_interrupts_confirmation(self):
        ns, calls, clock, line = self.runtime()
        ns['rw_audio_feedback']('confirmacao')
        clock[0] += .05
        ns['rw_audio_feedback']('adequado')
        clock[0] += .05
        ns['rw_audio_feedback']('registro')
        sounds = [c for c in calls if c[0] in ('play', 'queue')]
        self.assertEqual(sounds, [('play', 'audio/local/ui/fb_confirmacao.wav'),
                                  ('play', 'audio/local/ui/fb_adequado.wav'),
                                  ('queue', 'audio/local/ui/fb_registro.wav')])

    def test_same_event_on_same_line_is_idempotent_and_skip_is_silent(self):
        ns, calls, clock, line = self.runtime()
        self.assertTrue(ns['rw_audio_feedback']('registro'))
        clock[0] += 2
        self.assertTrue(ns['rw_audio_feedback']('registro') is True)
        line[0] = ('game/story/x.rpy', 1)
        clock[0] += .2
        self.assertFalse(ns['rw_audio_feedback']('registro'))
        ns['rw_audio_allowed'] = lambda: False
        line[0] = ('game/story/x.rpy', 9)
        self.assertFalse(ns['rw_audio_feedback']('adequado'))
        self.assertFalse(ns['rw_audio_feedback']('evento_inexistente'))


    def test_achievement_right_after_a_result_waits_instead_of_vanishing(self):
        # Antes o debounce de 0,22 s descartava o aviso antes de chegar à fila.
        ns, calls, clock, line = self.runtime()
        ns['rw_audio_feedback']('adequado')
        clock[0] += .1
        self.assertTrue(ns['rw_audio_ui']('achievement_unlocked', 3))
        self.assertIn(('log', 'ui_queued', 'achievement_unlocked'), calls)
        self.assertEqual([c for c in calls if c[0] in ('play', 'queue')],
                         [('play', 'audio/local/ui/fb_adequado.wav'),
                          ('queue', 'audio/local/ui/achievement_unlocked.wav')])

    def test_item_after_favor_completion_does_not_cut_it(self):
        ns, calls, clock, line = self.runtime()
        ns['rw_audio_ui']('favor_complete', 3)
        clock[0] += .3
        self.assertTrue(ns['rw_audio_feedback']('item_recebido'))
        self.assertEqual([c for c in calls if c[0] in ('play', 'queue')],
                         [('play', 'audio/local/ui/favor_complete.wav'),
                          ('queue', 'audio/local/ui/item_receive.wav')])

    def test_focus_burst_is_still_debounced_and_unknown_event_says_so(self):
        ns, calls, clock, line = self.runtime()
        ns['rw_audio_ui']('fb_confirmacao', 1)
        clock[0] += .05
        self.assertFalse(ns['rw_audio_ui']('fb_confirmacao', 1))
        self.assertIsNone(ns['rw_audio_feedback']('acesso_inexistente'))


class NoticePreemptionQueueTests(unittest.TestCase):
    """N3: prioridade maior toca já, mas não apaga avisos ganhos pendentes.

    SDK falso com a semântica do 8.5.3: `play` para o som atual e esvazia a
    fila do canal; `queue` acrescenta (ou toca, com o canal vazio).
    """

    def runtime(self):
        ns, calls, clock, line = FeedbackPriorityTests.runtime(self)
        canal = {'atual': None, 'fila': []}

        def play(path, **kw):
            calls.append(('play', path))
            canal['atual'], canal['fila'] = path, []

        def queue(path, **kw):
            calls.append(('queue', path))
            if canal['atual'] is None:
                canal['atual'] = path
            else:
                canal['fila'].append(path)

        ns['renpy'].music.play, ns['renpy'].music.queue = play, queue
        ns['RW_AUDIO_ASSETS']['ui']['contact_unlocked'] = 'audio/local/ui/contact_unlocked.wav'
        ns['_rw_audio_feedback_seconds']['audio/local/ui/contact_unlocked.wav'] = .35
        return ns, calls, clock, line, canal

    def test_resultado_preempta_mas_conquista_e_contato_continuam_na_fila(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('achievement_unlocked', 3)
        clock[0] += .1
        ns['rw_audio_ui']('contact_unlocked', 2)
        clock[0] += .05
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        # O resultado toca já; a conquista interrompida e o contato pendente
        # voltam depois dele, na ordem em que foram pedidos.
        self.assertEqual(canal['atual'], 'audio/local/ui/fb_adequado.wav')
        self.assertEqual(canal['fila'], ['audio/local/ui/achievement_unlocked.wav', 'audio/local/ui/contact_unlocked.wav'])
        self.assertIn(('log', 'notice_requeued', ['achievement_unlocked', 'contact_unlocked']), calls)

    def test_confirmacao_interrompida_nao_volta_e_fila_terminada_nao_repete(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('fb_confirmacao', 1)
        clock[0] += .05
        ns['rw_audio_feedback']('adequado')
        self.assertEqual(canal['fila'], [])
        # Depois que a fila inteira já tocou, um novo resultado não repete nada.
        clock[0] += 5
        line[0] = ('game/story/x.rpy', 2)
        ns['rw_audio_ui']('achievement_unlocked', 3)
        clock[0] += 5
        ns['rw_audio_feedback']('adequado')
        self.assertEqual(canal['fila'], [])

    def test_par_que_corta_outro_par_nao_faz_o_cortado_repetir(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_feedback']('registro')
        clock[0] += .3
        line[0] = ('game/story/x.rpy', 2)
        ns['rw_audio_feedback']('registro')
        self.assertEqual(canal['atual'], 'audio/local/ui/fb_registro.wav')
        self.assertEqual(canal['fila'], [])


if __name__ == '__main__':
    unittest.main()
