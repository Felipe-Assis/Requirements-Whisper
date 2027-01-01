"""Direção narrativa pura, sem inicializar o SDK ou carregar áudio."""
import ast
import json
from pathlib import Path
import textwrap
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, call


ROOT = Path(__file__).resolve().parents[1]


def rules():
    source = (ROOT / 'game/logic/audio_local.rpy').read_text(encoding='utf-8')
    tree = ast.parse(textwrap.dedent(source.split('init 20 python:\n', 1)[1]))
    data = json.loads((ROOT / 'game/data/audio_local.json').read_text(encoding='utf-8'))
    for family in ('saude_foco', 'saude_celebracao', 'startup_foco', 'startup_tensao',
                   'startup_celebracao', 'corporativo_foco', 'corporativo_tensao',
                   'corporativo_celebracao'):
        data['assets']['music'].setdefault(family, family + '.ogg')
    ns = {'RW_AUDIO': data, 'RW_AUDIO_ASSETS': data['assets']}
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
    player_source = (ROOT / 'game/logic/music_player.rpy').read_text(encoding='utf-8')
    player_tree = ast.parse(textwrap.dedent(player_source.split('init 21 python:\n', 1)[1]))
    functions += [node for node in player_tree.body if isinstance(node, ast.FunctionDef)]
    exec(compile(ast.Module(body=functions, type_ignores=[]), '<audio direction>', 'exec'), ns)
    return ns


class MusicDirectionTests(unittest.TestCase):
    def test_themes_follow_story_moments_across_camera_changes(self):
        ns = rules()
        resolve = ns['rw_audio_resolve']
        music = ns['RW_AUDIO_ASSETS']['music']
        for bg in ('bg compasso_escritorio_manha', 'bg compasso_escritorio_telas_manha'):
            for moment, key in [('problema', 'incidente_agitada'), ('contido', 'incidente_media'),
                                ('recuperacao', 'incidente_calma')]:
                self.assertEqual(resolve(bg, 'corporativo', 'co_16b_incidente', moment=moment)[0], music[key])
        for bg in ('bg demo_day_auditorio', 'bg demo_day_coxia'):
            self.assertEqual(resolve(bg, 'startup', 'st_18_lancamento', moment='palco')[0], music['taina_agitada'])
        self.assertEqual(resolve('bg joice_sofa_chuva', 'saude', 'joice_semana_5')[0], music['joice_chuva'])
        for key in ('joice', 'joice_noite'):
            self.assertEqual(resolve('bg joice_casa_tarde', 'saude', 'escolha_' + key)[0], music[key])
        for bg in ('bg joice_sofa_apagao', 'bg joice_sofa_vela'):
            track, _, rain = resolve(bg, 'saude', 'joice_semana_5_apagao')
            self.assertEqual(track, music['joice_calma'])
            self.assertEqual(rain, ns['RW_AUDIO_ASSETS']['ambience']['chuva_janela'])

    def test_every_original_mp3_has_a_secondary_scene(self):
        ns = rules()
        data = ns['RW_AUDIO']
        heard = set()
        for label, cue in data['secondary_music'].items():
            route = 'startup' if label.startswith('st_') else 'corporativo' if label.startswith('co_') else 'saude'
            bg = next(b for b in data['bindings'] if b.startswith(cue['bg']))
            track = ns['rw_audio_resolve'](bg, route, label, moment=cue['moment'])[0]
            self.assertEqual(track, cue['path'])
            heard.add(track)
        self.assertEqual(heard, set(data['legacy_music']))

    def test_ponto_changes_from_theme_to_waltz_at_the_kiss(self):
        ns = rules(); f = ns['rw_audio_resolve']; m = ns['RW_AUDIO_ASSETS']['music']
        # Os dois fundos do ponto usam a rua à noite; ver RW_AUDIO_PLANOS em cenas_saude.rpy.
        ouvir = lambda bg, label, moment: f(bg, 'saude', label, moment=moment)[0]
        self.assertIsNone(ouvir('bg transito_noite', 'encontro_ponto', 'rua'))
        self.assertEqual(ouvir('bg transito_noite', 'encontro_ponto', 'espera'), m['joice_ponto'])
        self.assertEqual(ouvir('bg transito_noite', 'encontro_ponto', 'beijo'), m['joice_valsa'])
        self.assertIsNone(ouvir('bg transito_noite', 'encontro_ponto', 'despedida'))
        self.assertIsNone(ouvir('bg quarto_noite', 'encontro_ligacao', 'chegada'))
        self.assertEqual(ouvir('bg quarto_noite', 'encontro_ligacao', 'conversa'), m['joice_calma'])

    def test_disclosure_silence_and_investigation(self):
        ns = rules()
        resolve = ns['rw_audio_resolve']
        args = ('bg escritorio_interior_tarde_ocupado', 'saude', 'scene_17b_resumos_ia')
        self.assertIsNone(resolve(*args, moment='revelacao')[0])
        self.assertEqual(resolve(*args, moment='investigacao', activity=True)[0],
                         ns['RW_AUDIO_ASSETS']['music']['emily_agitada'])

    def test_story_identity_crosses_rooms_without_changing_free_visits(self):
        ns = rules(); f = ns['rw_audio_resolve']; m = ns['RW_AUDIO_ASSETS']['music']
        for route in ('saude', 'startup', 'corporativo'):
            for bg in ('bg campus_sala_dia', 'bg favor_mercado_salao', 'bg favor_orla_tarde'):
                for story in ('concurso_joice', 'versoes_joice', 'pagina_joice', 'foto_joice'):
                    with self.subTest(route=route, bg=bg, story=story):
                        self.assertEqual(f(bg, route, 'favor_historia_' + story)[0], m['joice_media'])
            bg = 'bg favor_pontes_sala_plantao'
            self.assertEqual(f(bg, route, 'favor_historia_animais')[0], m['favor_animais_media'])
            self.assertEqual(f(bg, route, 'favor_historia_voluntariado')[0], m.get('favor_voluntariado', 'audio/local/music/favor_voluntariado.ogg'))
            self.assertEqual(f(bg, route, 'im_intermissao')[0], m['pontes'])

    def test_story_families_keep_the_original_campus_avesso_theme(self):
        ns = rules(); f = ns['rw_audio_direction']
        families = {}
        for story in ('mostra', 'prova', 'concurso_joice', 'campus_avesso', 'foto_joice',
                      'feira', 'jantar', 'cineclube', 'varal_chuva', 'portfolio', 'catalogo',
                      'academia', 'voluntariado', 'animais', 'copa_aterro'):
            family = f('bg campus_sala_dia', 'saude', 'favor_historia_' + story)[0]
            self.assertTrue(family.startswith(('favor_', 'joice_')), (story, family))
            families[story] = family
        self.assertEqual(len(set(families.values())), 13)
        self.assertEqual(families['mostra'], families['prova'])
        self.assertEqual(families['campus_avesso'], 'favor_joice')
        self.assertEqual(families['concurso_joice'], families['foto_joice'])
        data = ns['RW_AUDIO']
        self.assertEqual(data['bindings']['bg favor_mercado_salao']['music'], data['assets']['music']['feira'])

    def test_arrival_acceptance_climax_and_return(self):
        ns = rules()
        music = ns['RW_AUDIO_ASSETS']['music']
        for story, base in [('mostra', 'helena'), ('prova', 'helena'), ('jantar', 'jantar'),
                            ('conta_sopa', 'jantar'), ('cineclube', 'cineclube'), ('animais', 'animais'),
                            ('plaquinha', 'animais'), ('camisas', 'campeonato'), ('copa_aterro', 'campeonato')]:
            with self.subTest(story=story):
                key = 'favor_' + base
                stage = 'combinar' if story == 'copa_aterro' else 'preparar'
                args = ('bg campus_sala_noite', 'saude', 'favor_historia_' + story)
                resolve = ns['rw_audio_resolve']
                self.assertEqual(resolve(*args, stage)[0], music['patio_animal' if story == 'animais' else 'campus_noite'])
                self.assertEqual(resolve(*args, stage, moment='atividade')[0],
                                 music[key if base == 'campeonato' else key + '_media'])
                self.assertEqual(resolve(*args, stage, moment='climax')[0], music[key + '_agitada'])
                self.assertEqual(resolve(*args, 'retorno')[0],
                                 music[key + '_calma' if base == 'campeonato' else key])
        for story, stage, key in [('conta_sopa', 'retorno', 'favor_jantar'),
                                  ('animais', 'preparar', 'favor_animais'),
                                  ('plaquinha', 'preparar', 'favor_animais'),
                                  ('camisas', 'preparar', 'favor_campeonato')]:
            args = ('bg favor_orla_tarde', 'saude', 'favor_historia_' + story, stage)
            self.assertEqual(resolve(*args, moment='climax')[0], music[key + '_agitada'])
            self.assertEqual(resolve(*args, moment='calma')[0],
                             music[key + '_calma' if story == 'camisas' else key])
        self.assertIsNone(resolve('bg campus_sala_dia', 'saude', 'favor_historia_prova', 'evento')[0])
        self.assertEqual(resolve('bg favor_orla_tarde', 'saude', 'encontro_atividade')[0], music['joice_media'])

    def test_joice_story_gain_is_contextual_and_garden_stays_independent(self):
        ns = rules(); d = ns['rw_audio_direction']; f = ns['rw_audio_resolve']
        self.assertGreater(d('bg campus_sala_dia', 'saude', 'favor_historia_concurso_joice')[1],
                           d('bg campus_sala_dia', 'saude', 'favor_historia_foto_joice')[1])
        self.assertEqual(f('bg favor_jardim_joice_chuva', 'saude', 'favor_jardim_joice')[0],
                         ns['RW_AUDIO_ASSETS']['music']['jardim'])
        self.assertEqual(d('bg campus_sala_dia', 'saude', 'favor_historia_animais', activity=True)[0], 'saude_foco')

    def test_every_story_source_recovers_its_owner_after_shared_helpers(self):
        ns = rules(); f = ns['rw_audio_story_label']
        for source in (ROOT / 'game/story/favores').glob('*.rpy'):
            if source.name == '00_comum.rpy':
                self.assertEqual(f('game/story/favores/00_comum.rpy', 'favor_historia_animais'), 'favor_historia_animais')
                continue
            import re
            match = re.search(r'^label (favor_historia_\w+)\(', source.read_text(encoding='utf-8'), re.M)
            if match:
                with self.subTest(source=source.name):
                    self.assertEqual(f('game/story/favores/' + source.name, 'favor_historia_presente'), match[1])

    def test_focus_keeps_each_route_identity(self):
        ns = rules()
        for route, label, bg in (
            ('saude', 'scene_18_codificacao_implementacao', 'bg escritorio_interior_manha'),
            ('startup', 'st_17_testes_seguranca', 'bg startup_coworking_tarde'),
            ('corporativo', 'co_16_codificacao', 'bg escritorio_interior_tarde')):
            self.assertEqual(ns['rw_audio_resolve'](bg, route, label)[0],
                             ns['RW_AUDIO_ASSETS']['music'][route + '_foco'])

    def test_release_tension_requires_the_problem_moment(self):
        ns = rules(); f = ns['rw_audio_resolve']; music = ns['RW_AUDIO_ASSETS']['music']
        for route, label, bg in (('startup', 'st_18_lancamento', 'bg startup_coworking_tarde'),
                                 ('corporativo', 'co_18_implantacao_avaliacao', 'bg escritorio_interior_noite')):
            self.assertNotEqual(f(bg, route, label)[0], music[route + '_tensao'])
            self.assertEqual(f(bg, route, label, moment='problema')[0], music[route + '_tensao'])
            self.assertNotEqual(f(bg, route, label, moment='recuperacao')[0], music[route + '_tensao'])

    def test_celebration_is_local_and_does_not_approve_a_demonstration(self):
        ns = rules(); f = ns['rw_audio_resolve']; m = ns['RW_AUDIO_ASSETS']['music']
        self.assertEqual(f('bg startup_terraco_noite', 'startup', 'st_14_comemoracao')[0], m['startup_celebracao'])
        self.assertEqual(f('bg escritorio_interior_festa', 'saude', 'scene_15_aniversario_surpresa')[0], m['saude_celebracao'])
        self.assertEqual(f('bg escritorio_interior_festa', 'corporativo', 'co_14_comemoracao', moment='silencio')[0], None)
        self.assertEqual(f('bg escritorio_interior_tarde', 'saude', 'scene_20_deploy_final')[0], m['saude_foco'])
        self.assertEqual(f('bg escritorio_interior_noite', 'saude', 'scene_20_deploy_final', moment='celebracao')[0], m['saude_celebracao'])
        self.assertEqual(f('bg demo_day_auditorio', 'startup', 'st_18_lancamento')[0], m['startup_apresentacao'])
        self.assertEqual(f('bg demo_day_auditorio', 'startup', 'st_18_lancamento', moment='resultado')[0], m['epilogo_reflexivo'])

    def test_projection_ends_before_the_conversation(self):
        ns = rules(); f = ns['rw_audio_resolve']; bg = 'bg favor_cine_sala_escura'
        self.assertEqual(f(bg, 'saude', 'favor_historia_cineclube', 'evento', 'curta', 'projecao')[2], ns['RW_AUDIO_ASSETS']['ambience']['projector_loop'])
        self.assertIsNone(f(bg, 'saude', 'favor_historia_cineclube', 'evento', 'curta', 'conversa')[2])
        self.assertIsNone(f(bg, 'saude', 'favor_historia_cineclube', 'evento', 'roda', 'projecao')[2])
        self.assertIsNone(f(bg, 'saude', 'favor_historia_cineclube', 'evento', 'curta', 'presente')[0])
        self.assertIsNone(f(bg, 'saude', 'favor_historia_cineclube', 'evento', 'curta', 'presente')[2])
        self.assertEqual(f('bg favor_cine_sala_acesa', 'saude', 'favor_historia_cineclube', 'evento', 'comentada', 'projecao')[2], ns['RW_AUDIO_ASSETS']['ambience']['projector_loop'])

    def test_retirement_silence_removes_the_gathering_until_cake(self):
        ns = rules(); f = ns['rw_audio_resolve']; a = ns['RW_AUDIO_ASSETS']
        quiet = f('bg escritorio_interior_festa', 'corporativo', 'co_14_comemoracao', moment='silencio')
        cake = f('bg escritorio_interior_festa', 'corporativo', 'co_14_comemoracao', moment='celebracao')
        self.assertIsNone(quiet[0])
        self.assertEqual(quiet[1], a['ambience']['escritorio_noite'])
        self.assertEqual(cake[:2], (a['music']['corporativo_celebracao'], a['ambience']['office_gathering']))

    def test_special_rooms_and_home_keep_their_identity(self):
        ns = rules(); f = ns['rw_audio_resolve']; m = ns['RW_AUDIO_ASSETS']['music']
        for bg, route, label, expected in (
            ('bg sala_reunioes_manha', 'corporativo', 'co_13_arquitetura', 'cab'),
            ('bg sala_servidores', 'corporativo', 'co_18_implantacao_avaliacao', 'servidores'),
            ('bg escritorio_medica', 'saude', 'scene_6_entrevista_doutoras', 'saude_escuta')):
            self.assertEqual(f(bg, route, label)[0], m[expected])
        self.assertNotEqual(f('bg quarto_noite', 'startup', 'st_16_codificacao')[0], m['startup_foco'])

    def test_institute_facade_keeps_the_interview_score_across_clock_periods(self):
        ns = rules()
        assets = ns['RW_AUDIO_ASSETS']
        for period, ambience in [('manha', 'campus'), ('tarde', 'campus'), ('noite', 'campus_noite')]:
            with self.subTest(period=period):
                mix = ns['rw_audio_resolve']('bg fachada_instituto_' + period, 'saude',
                                             'scene_6_entrevista_stakeholders')
                self.assertEqual(mix, (assets['music']['saude_escuta'], assets['ambience'][ambience], None))

    def test_som_da_tela_nao_repete_ao_trocar_de_aba_ou_fase(self):
        ns = rules()
        store = SimpleNamespace(rw_audio_screens=None)
        ns.update(store=store, rw_audio_ui=Mock(), rw_audio_allowed=lambda: True)
        tela = ns["rw_audio_telas"]
        tela([])
        tela(["inventory"])
        tela(["notebook"])
        tela(["app_copa"])
        tela(["notebook", "av_documento_tela"])
        tela(["notebook"])
        tela([])
        tela(["app_notas"])
        store.cel_direto = False
        tela(["celular_inicio"])
        tela(["app_papo"])
        tela(["chat_with_backend"])
        tela(["app_fotos"])
        tela([], foto_pelo_app=True)  # Captura do cenário sem a interface.
        tela(["foto_visor"], foto_pelo_app=True)
        tela(["foto_leitor"], foto_pelo_app=True)
        tela(["app_fotos"])
        tela([])
        tela(["foto_visor"])
        tela(["robo_tela"])
        tela(["robo_fim"])
        tela([])
        self.assertEqual(ns["rw_audio_ui"].call_args_list, [
            call("bag_open"), call("notebook_open"), call("document_open"), call("document_close"),
            call("notebook_close"), call("ui_tab"), call("ui_back"), call("ui_tab"), call("ui_back")])

    def test_context_switches_keep_same_track_and_apply_gain(self):
        ns = rules()
        store = SimpleNamespace(rw_audio_context=None, rw_audio_label='st_16_codificacao',
                                rw_audio_moment=None, rw_audio_in_transit=False,
                                rw_audio_legacy_seen=None, rw_audio_screens=None,
                                rw_audio_achievements=None)
        renpy = Mock()
        renpy.get_attributes.return_value = ('startup_coworking_manha',)
        renpy.get_filename_line.return_value = ('game/story/rota_startup/st_16_codificacao.rpy', 30)
        renpy.get_showing_tags.return_value = set()
        renpy.music.get_playing.return_value = None
        ns.update(store=store, renpy=renpy, current_route=lambda: 'startup',
                  favor_historia_valor=lambda *args: None, rw_audio_allowed=lambda: True,
                  RW_AUDIO_LOG=[], rw_audio_music_play=Mock())
        ns['rw_audio_tick']()
        renpy.get_attributes.return_value = ('startup_coworking_tarde',)
        ns['rw_audio_tick']()
        music_calls = ns['rw_audio_music_play'].call_args_list
        self.assertEqual(len(music_calls), 2)
        self.assertEqual(music_calls[0].args, music_calls[1].args)
        self.assertTrue(all(call.kwargs['transition'] == 1.5 for call in music_calls))
        self.assertEqual(store.rw_audio_music_gain, .4)

    def test_voice_ducking_follows_scene_gain_and_load_refreshes_mix(self):
        ns = rules(); renpy = Mock()
        prefs = Mock()
        prefs.get_volume.return_value = 1.
        prefs.get_mute.return_value = False
        ns.update(store=SimpleNamespace(rw_audio_context=None, rw_audio_music_gain=.4),
                  renpy=renpy, _preferences=prefs, _rw_audio_mix=None, rw_audio_music_volume=Mock(),
                  _rw_audio_notice_fila=[{'path': 'antigo.wav'}], _rw_audio_notice_cortado=['antigo.wav'],
                  _rw_audio_feedback_state={'key': ('adequado', 1), 'time': 99.}, _rw_audio_ui_time=99., _rw_audio_ui_priority=3)
        renpy.music.get_playing.return_value = None
        renpy.music.get_pos.return_value = None
        ns['rw_audio_volumes']()
        ns['rw_audio_music_volume'].assert_any_call(.4, delay=.6)
        renpy.music.get_playing.return_value = 'voice.ogg'
        renpy.music.get_pos.return_value = .1
        ns['rw_audio_volumes']()
        ns['rw_audio_music_volume'].assert_any_call(.4 * .44, delay=.18)
        ns['rw_audio_after_load']()
        self.assertIsNone(ns['_rw_audio_mix'])
        # Avisos pendentes de antes do load não voltam depois dele.
        self.assertEqual(ns['_rw_audio_notice_fila'], [])
        self.assertEqual(ns['_rw_audio_notice_cortado'], [None])
        # A rajada e a repetição de antes do load também não seguram avisos novos.
        self.assertEqual((ns['_rw_audio_ui_time'], ns['_rw_audio_ui_priority']), (-10.0, 0))
        self.assertEqual(ns['_rw_audio_feedback_state'], {'key': None, 'time': -10.0})

    def test_requested_voice_only_ducks_during_audible_playback(self):
        ns = rules()
        renpy = Mock()
        volumes = {'voice': 1., 'main': 1.}
        muted = {'voice': False, 'main': False}
        ns.update(store=SimpleNamespace(rw_audio_music_gain=.55, rw_audio_context=None, voice=Mock()), renpy=renpy,
                  _preferences=SimpleNamespace(get_volume=volumes.get, get_mute=muted.get),
                  _rw_audio_mix=None, rw_audio_music_volume=Mock(), rw_audio_allowed=lambda: True,
                  rw_audio_voice_file=Mock(return_value='voice.wav'), rw_audio_log=Mock(),
                  persistent=SimpleNamespace(rw_reacoes_curtas=True))
        tick = ns['rw_audio_volumes']
        renpy.music.get_playing.return_value = None
        renpy.music.get_pos.return_value = None
        tick()
        volumes['voice'] = 0.
        ns['rw_audio_speak']('developer_requirements', 'concordancia')
        tick()
        renpy.music.get_playing.return_value = 'voice.wav'
        renpy.music.get_pos.return_value = .05
        tick()
        volumes['voice'] = .8
        muted['voice'] = True
        tick()
        muted['voice'] = False
        volumes['main'] = 0.
        tick()
        volumes['main'] = 1.
        renpy.music.get_pos.return_value = None  # Nome já na fila, PCM ainda parado.
        tick()
        ns['rw_audio_music_volume'].assert_called_once_with(.55, delay=.6)
        renpy.music.get_pos.return_value = .10
        tick()
        muted['voice'] = True
        tick()
        self.assertEqual(ns['rw_audio_music_volume'].call_args_list,
                         [call(.55, delay=.6), call(.55 * .44, delay=.18), call(.55, delay=.6)])
        for channel, normal, low in [('rw_ambience', .55, .30), ('rw_atmosphere', .30, .15), ('rw_gesto', 1., .55)]:
            self.assertEqual([c for c in renpy.music.set_volume.call_args_list if c.kwargs['channel'] == channel],
                             [call(normal, delay=.6, channel=channel), call(low, delay=.18, channel=channel),
                              call(normal, delay=.6, channel=channel)])
        # Com a música calada pela pausa de conversa, a voz ainda abaixa o ambiente, e a música só volta depois.
        muted['voice'] = False
        for pausa, tocando, musica, ambiente in ((True, True, 0, .30), (True, False, 0, .55),
                                                 (False, True, .55 * .44, .30), (False, False, .55, .55)):
            with self.subTest(pausa=pausa, tocando=tocando):
                ns['store'].rw_pausa_musica = pausa
                renpy.music.get_pos.return_value = .1 if tocando else None
                tick()
                delay = .18 if tocando else .6
                self.assertEqual(ns['rw_audio_music_volume'].call_args, call(musica, delay=delay))
                self.assertIn(call(ambiente, delay=delay, channel='rw_ambience'), renpy.music.set_volume.call_args_list[-2:])

    def test_late_terrace_conversation_lowers_the_same_celebration(self):
        ns = rules(); f = ns['rw_audio_direction']
        party = f('bg startup_terraco_noite', 'startup', 'st_14_comemoracao')
        quiet = f('bg startup_terraco_noite', 'startup', 'st_14_comemoracao', 'conversa')
        self.assertEqual(party[0], quiet[0])
        self.assertEqual(party[1], .44)
        self.assertEqual(quiet[1], .30)

    def test_story_source_restores_context_after_helpers(self):
        ns = rules(); f = ns['rw_audio_story_label']
        self.assertEqual(f('game/story/rota_startup/st_18_lancamento.rpy', 'im_intermissao.fim'), 'st_18_lancamento')
        self.assertEqual(f('game/story/favores/02_prova.rpy', 'favor_historia_presente'), 'favor_historia_prova')
        self.assertEqual(f('game/scripts/mechanics/oficina_startup.rpy', 'st_16_codificacao'), 'st_16_codificacao')
        self.assertEqual(f('game/story/intermissoes/startup/s08.rpy', 'favor_historia_prova'), 'im_intermissao')


if __name__ == '__main__':
    unittest.main()
