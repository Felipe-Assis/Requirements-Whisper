import ast
import collections as _collections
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


class CanalFalso:
    """rw_notice com a semântica do SDK 8.5.3 que importa ao decisor.

    - play(): para o som atual e esvazia a fila (renpy/audio/music.py, play).
    - queue(): clear_queue=True é o padrão e esvazia a fila antes de
      acrescentar, exceto o que foi enfileirado na mesma interação
      (keep_queue, renpy/audio/audio.py dequeue/interact); clear_queue=False
      acrescenta ao fim. Com o canal parado, o som começa já.
    - rollback(): rollback e load param canais sem loop (audio.rollback).
    - get_playing(): o som corrente; a duração de cada arquivo é conhecida,
      como no mixer real. Logo depois de play(), enquanto dura o fade
      (config.fadeout_audio = 0,016 s), devolve o som cortado, como
      renpysound.playing_name.
    """

    FADE = .016

    def __init__(self, calls, clock, duracoes):
        self.calls, self.clock, self.dur = calls, clock, duracoes
        self.atual, self.inicio, self.fila, self.keep, self.tocados = None, 0.0, [], 0, []
        self.cortado, self.fade_ate = None, 0.0

    def _iniciar(self, path, quando):
        self.atual, self.inicio = path, quando
        self.tocados.append(path)

    def _avancar(self):
        while self.atual is not None and self.clock[0] >= self.inicio + self.dur[self.atual]:
            fim = self.inicio + self.dur[self.atual]
            self.atual = None
            if self.fila:
                self._iniciar(self.fila.pop(0), fim)

    def get_playing(self, channel=None):
        self._avancar()
        if self.cortado is not None and self.clock[0] < self.fade_ate:
            return self.cortado
        return self.atual

    def _reportado(self):
        if self.cortado is not None and self.clock[0] < self.fade_ate:
            return self.cortado
        return self.atual

    def play(self, path, channel=None, **kw):
        self._avancar()
        self.calls.append(('play', path))
        self.cortado, self.fade_ate = self._reportado(), self.clock[0] + self.FADE
        self.fila, self.keep = [], 0
        self._iniciar(path, self.clock[0])

    def queue(self, path, channel=None, clear_queue=True, **kw):
        self._avancar()
        self.calls.append(('queue', path))
        if clear_queue:
            self.fila = self.fila[:self.keep]
        if self.atual is None:
            self._iniciar(path, self.clock[0])
        else:
            self.fila.append(path)
            self.keep += 1

    def interagir(self):
        self._avancar()
        self.keep = 0

    def rollback(self, fade=0.0):
        # audio.rollback(): fadeout(config.fadeout_audio) nos canais sem loop.
        # Durante o fade o SDK ainda informa o som antigo (até ele acabar).
        self._avancar()
        if self.atual is not None and fade > 0:
            self.cortado = self.atual
            self.fade_ate = min(self.clock[0] + fade, self.inicio + self.dur[self.atual])
        else:
            self.cortado = None
        self.atual, self.fila, self.keep = None, [], 0


DURACOES = {'audio/local/ui/fb_adequado.wav': .62,
            'audio/local/ui/fb_confirmacao.wav': .16,
            'audio/local/ui/fb_registro.wav': .4,
            'audio/local/ui/item_receive.wav': .22,
            'audio/local/ui/favor_complete.wav': 1.08,
            'audio/local/ui/achievement_unlocked.wav': .95,
            'audio/local/ui/contact_unlocked.wav': .35}


class FeedbackPriorityTests(unittest.TestCase):
    """rw_audio_feedback: resultado não é mascarado; repetição é ignorada."""

    def runtime(self):
        source = (Path(__file__).resolve().parents[1]/'game/logic/audio_local.rpy').read_text(encoding='utf-8')
        tree = ast.parse(textwrap.dedent(source.split('init 20 python:\n', 1)[1]))
        names = ('_rw_audio_notice_sincronizar', '_rw_audio_notice', 'rw_audio_ui', 'rw_audio_feedback')
        opcionais = ('_rw_audio_notice_limpar', '_rw_audio_notice_ao_interagir')
        functions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names + opcionais]
        self.assertEqual(len([n for n in functions if n.name in names]), 4)
        self.rollback = [False]
        calls, clock, line = [], [100.0], [('game/story/x.rpy', 1)]
        feedback = {'adequado': {'asset': 'fb_adequado', 'priority': 4},
                    'confirmacao': {'asset': 'fb_confirmacao', 'priority': 1},
                    'registro': {'asset': 'fb_registro', 'priority': 2},
                    'item_recebido': {'asset': 'item_receive', 'priority': 2}}
        ui = ('fb_adequado', 'fb_confirmacao', 'fb_registro', 'item_receive', 'favor_complete',
              'achievement_unlocked', 'contact_unlocked')
        self.canal = CanalFalso(calls, clock, DURACOES)
        ns = {'RW_AUDIO': {'feedback': feedback},
              'RW_AUDIO_ASSETS': {'ui': {k: f'audio/local/ui/{k}.wav' for k in ui}},
              'renpy': SimpleNamespace(get_filename_line=lambda: line[0], music=self.canal,
                                       in_rollback=lambda: self.rollback[0]),
              '_rw_audio_time': SimpleNamespace(monotonic=lambda: clock[0]),
              '_rw_audio_feedback_state': {'key': None, 'time': -10.0},
              '_rw_audio_notice_fila': _collections.deque(), '_rw_audio_notice_cortado': [None],
              '_rw_audio_ui_time': -10.0, '_rw_audio_ui_priority': 0,
              'rw_audio_allowed': lambda: True, 'rw_audio_log': lambda *a: calls.append(('log',) + a)}
        exec(compile(ast.Module(body=functions, type_ignores=[]), '<feedback>', 'exec'), ns)
        return ns, calls, clock, line

    def test_confirmation_after_a_result_does_not_mask_it(self):
        ns, calls, clock, line = self.runtime()
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        clock[0] += .1
        line[0] = ('game/story/x.rpy', 2)
        self.assertFalse(ns['rw_audio_feedback']('confirmacao'))
        # Um retorno mascarado não interrompe a proteção da fala contra repetição.
        clock[0] += .25
        line[0] = ('game/story/x.rpy', 1)
        self.assertFalse(ns['rw_audio_feedback']('adequado'))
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
    """N3: prioridade maior toca já, mas não apaga avisos ganhos pendentes,
    nem em interações separadas; avisos desfeitos por rollback não voltam."""

    def runtime(self):
        ns, calls, clock, line = FeedbackPriorityTests.runtime(self)
        return ns, calls, clock, line, self.canal

    def caminhos(self, *nomes):
        return [f'audio/local/ui/{n}.wav' for n in nomes]

    def test_resultado_preempta_mas_conquista_e_contato_continuam_na_fila(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('achievement_unlocked', 3)
        clock[0] += .1
        ns['rw_audio_ui']('contact_unlocked', 2)
        clock[0] += .05
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados, self.caminhos('achievement_unlocked', 'fb_adequado',
                                                      'achievement_unlocked', 'contact_unlocked'))
        self.assertIn(('log', 'notice_requeued', ['achievement_unlocked', 'contact_unlocked']), calls)

    def test_fila_sobrevive_a_interacoes_separadas(self):
        # I1: resultado tocando; conquista e contato em interações diferentes.
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_feedback']('adequado')
        canal.interagir()
        clock[0] += .1
        self.assertTrue(ns['rw_audio_ui']('achievement_unlocked', 3))
        canal.interagir()
        clock[0] += .1
        self.assertTrue(ns['rw_audio_ui']('contact_unlocked', 2))
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados, self.caminhos('fb_adequado', 'achievement_unlocked', 'contact_unlocked'))

    def test_preempcoes_repetidas_em_interacoes(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('achievement_unlocked', 3)
        canal.interagir()
        clock[0] += .05
        ns['rw_audio_ui']('contact_unlocked', 2)
        canal.interagir()
        clock[0] += .05
        line[0] = ('game/story/x.rpy', 2)
        ns['rw_audio_feedback']('adequado')
        canal.interagir()
        # O primeiro resultado termina; a conquista volta e é cortada de novo.
        clock[0] += .9
        line[0] = ('game/story/x.rpy', 3)
        ns['rw_audio_feedback']('adequado')
        canal.interagir()
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados, self.caminhos('achievement_unlocked', 'fb_adequado', 'achievement_unlocked',
                                                      'fb_adequado', 'achievement_unlocked', 'contact_unlocked'))

    def test_rollback_nao_ressuscita_aviso_desfeito_e_preserva_o_novo(self):
        # I2: a conquista é desfeita por rollback (o SDK para o canal); um
        # contato e um resultado novos chegam antes do fim que ela teria.
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('achievement_unlocked', 3)
        canal.interagir()
        clock[0] += .1
        canal.rollback()
        canal.interagir()
        clock[0] += .1
        line[0] = ('game/story/x.rpy', 2)
        self.assertTrue(ns['rw_audio_ui']('contact_unlocked', 2))
        canal.interagir()
        clock[0] += .1
        line[0] = ('game/story/x.rpy', 3)
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados, self.caminhos('achievement_unlocked', 'contact_unlocked',
                                                      'fb_adequado', 'contact_unlocked'))

    def test_dois_avisos_no_mesmo_passo_durante_o_fade_do_cortado(self):
        # Registro tocando; conclusão (3) e conquista (3) no mesmo passo: o SDK
        # ainda informa o registro cortado. Depois um resultado (4) corta tudo.
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_feedback']('registro')
        canal.interagir()
        clock[0] += .25
        ns['rw_audio_ui']('favor_complete', 3)
        self.assertEqual(canal.get_playing(), 'audio/local/ui/fb_registro.wav')
        ns['rw_audio_ui']('achievement_unlocked', 3)
        canal.interagir()
        clock[0] += .1
        line[0] = ('game/story/x.rpy', 2)
        ns['rw_audio_feedback']('adequado')
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados, self.caminhos('fb_registro', 'favor_complete', 'fb_adequado',
                                                      'favor_complete', 'fb_registro', 'achievement_unlocked'))

    def interacao_em_rollback(self, ns):
        # O que o motor chama ao começar uma interação depois do rollback.
        self.rollback[0] = True
        ns.get('_rw_audio_notice_ao_interagir', lambda: None)()
        self.rollback[0] = False

    def limpar_no_load(self, ns):
        # rw_audio_after_load: o helper de limpeza, ou o que o load fazia antes.
        limpar = ns.get('_rw_audio_notice_limpar')
        if limpar:
            limpar()
        else:
            ns['_rw_audio_notice_fila'].clear()
            ns['_rw_audio_notice_cortado'][0] = None

    def test_rollback_com_fade_nao_ressuscita_e_preserva_contato(self):
        # O SDK ainda informa a conquista desfeita quando contato e resultado chegam.
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('achievement_unlocked', 3)
        canal.interagir()
        clock[0] += .05
        canal.rollback(fade=3.0)
        self.interacao_em_rollback(ns)
        clock[0] += .05
        self.assertEqual(canal.get_playing(), 'audio/local/ui/achievement_unlocked.wav')
        line[0] = ('game/story/x.rpy', 2)
        self.assertTrue(ns['rw_audio_ui']('contact_unlocked', 2))
        canal.interagir()
        clock[0] += .05
        line[0] = ('game/story/x.rpy', 3)
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        self.assertEqual([i['path'] for i in ns['_rw_audio_notice_fila']], self.caminhos('fb_adequado', 'contact_unlocked'))
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados, self.caminhos('achievement_unlocked', 'contact_unlocked',
                                                      'fb_adequado', 'contact_unlocked'))
        self.assertFalse(any(c[:2] == ('log', 'notice_requeued') and 'achievement_unlocked' in c[2] for c in calls))

    def test_load_com_fade_contato_em_rajada_nao_se_perde(self):
        # Load logo depois da conquista: o SDK ainda a informa; o contato chega
        # dentro da rajada de 0,22 s dela e o resultado logo depois.
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('achievement_unlocked', 3)
        canal.interagir()
        clock[0] += .05
        canal.rollback(fade=3.0)
        self.limpar_no_load(ns)
        clock[0] += .05
        line[0] = ('game/story/x.rpy', 2)
        self.assertTrue(ns['rw_audio_ui']('contact_unlocked', 2))
        canal.interagir()
        clock[0] += .05
        line[0] = ('game/story/x.rpy', 3)
        self.assertTrue(ns['rw_audio_feedback']('adequado'))
        clock[0] += 5
        canal.get_playing()
        self.assertEqual(canal.tocados[-2:], self.caminhos('fb_adequado', 'contact_unlocked'))
        self.assertNotIn('audio/local/ui/achievement_unlocked.wav', canal.tocados[1:])

    def test_confirmacao_interrompida_nao_volta_e_fila_terminada_nao_repete(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_ui']('fb_confirmacao', 1)
        clock[0] += .05
        ns['rw_audio_feedback']('adequado')
        self.assertEqual(canal.fila, [])
        # Depois que a fila inteira já tocou, um novo resultado não repete nada.
        clock[0] += 5
        line[0] = ('game/story/x.rpy', 2)
        ns['rw_audio_ui']('achievement_unlocked', 3)
        clock[0] += 5
        ns['rw_audio_feedback']('adequado')
        self.assertEqual(canal.fila, [])

    def test_par_que_corta_outro_par_nao_faz_o_cortado_repetir(self):
        ns, calls, clock, line, canal = self.runtime()
        ns['rw_audio_feedback']('registro')
        clock[0] += .3
        line[0] = ('game/story/x.rpy', 2)
        ns['rw_audio_feedback']('registro')
        self.assertEqual(canal.atual, 'audio/local/ui/fb_registro.wav')
        self.assertEqual(canal.fila, [])


if __name__ == '__main__':
    unittest.main()
