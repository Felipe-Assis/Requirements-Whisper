label rw_audio_favor_percurso:
    call im_executar(im_semana_atual, ("acao", rw_af_room, "favor", rw_af_favor + ":" + rw_af_stage))
    $ rw_fh_piloto.desligar()
    $ rw_af_done = True
    "Fim do percurso de áudio do favor."
    return

init 999 python in rw_af_probe:
    import json
    import os
    import pathlib
    import types
    import store
    renpy = store.renpy
    state = types.SimpleNamespace(active=False, rows=[])

    def sample():
        if not state.active:
            return
        position = renpy.music.get_pos()
        context = (store.rw_audio_background(), store.rw_audio_label,
                   getattr(store, "etapa", None), store.rw_audio_moment,
                   renpy.music.get_playing(), store.rw_audio_music_gain,
                   bool(position and position > 0))
        if not state.rows or state.rows[-1]["context"] != context:
            state.rows.append(dict(context=context, position=position,
                             source=renpy.get_filename_line()))

    def finish(favor, route, hour):
        state.active = False
        root = pathlib.Path(os.environ.get("RW_AUDIO_FAVOR_REPORT_DIR", "X:/dev-tmp/Requirements-Whisper/favores-piloto-20261114"))
        path = root / ("percurso_%s_%s_%s.json" % (favor, route, hour))
        path.write_text(json.dumps(dict(favor=favor, route=route, hour=hour,
                                       kind="SDK scripted first-stage path, not artistic listening", rows=state.rows),
                                   ensure_ascii=False, indent=2), encoding="utf-8")

    store.config.periodic_callbacks.append(sample)
    store.config.interact_callbacks.append(sample)

testsuite audio_favores_percursos:
    enabled False

    before testcase:
        python hide:
            renpy._rw_af_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ joice_conhecida, contato_joice, joice_intro_vista = True, True, True
        $ joice_entrada_semana = 1
        $ joice_encontros = {1: {}, 2: {}}
        $ rw_af_done = False
        $ rw_player_owned = False
        $ rw_player_reward_offered = True
        $ rw_player_selected = None
        $ rw_player_silence = None
        $ rw_audio_story = None
        $ favores_dados, favores_aceitos, favores_itens = {}, {}, {}

    after testcase:
        $ rw_fh_piloto.desligar()
        $ rw_af_probe.state.active = False
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_af_prefs
            del renpy._rw_af_prefs

    testcase primeira_etapa_real:
        parameter favor = ["mostra", "prova", "concurso_joice", "feira", "jantar", "cineclube", "varal_chuva", "campus_avesso", "foto_joice", "portfolio", "catalogo", "academia", "voluntariado", "animais", "copa_aterro", "versoes_joice", "pagina_joice", "conta_sopa", "camisas", "plaquinha"]
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ rw_af_favor = favor
        $ rw_af_info = FAVORES_HISTORIAS[favor]["etapas"][0]
        $ rw_af_stage = rw_af_info["id"]
        $ rw_af_room = FAVORES_ETAPA_POI[favor][rw_af_stage]
        $ im_iniciar(rw_af_info["semana_min"])
        $ im_local = rw_af_room
        $ im_mostrar_local({"poi": rw_af_room})
        $ im_minutos = 240
        $ energia_semana = 8
        $ set_time(15, 0)
        $ rw_af_probe.state.rows = []
        $ rw_af_probe.state.active = True
        run Jump("rw_audio_favor_percurso")
        pause until eval rw_audio_story == FAVORES_HISTORIAS[favor]["label"] timeout 8
        $ rw_af_expected = rw_audio_direction(rw_audio_background(), rota, rw_audio_story)[0]
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][rw_af_expected] and (renpy.music.get_pos() or 0) > .1 timeout 8
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][rw_af_expected]
        $ rw_af_probe.sample()
        $ rw_fh_piloto.ligar(0)
        pause until eval rw_af_done timeout 60
        assert eval favor_aceito(favor)
        assert eval rw_audio_story is None
        assert eval rw_af_probe.state.rows
        run Function(rw_audio_tick)
        assert eval not rw_audio_label.startswith("favor_historia_")
        $ rw_af_free_music = rw_audio_resolve(rw_audio_background(), rota, rw_audio_label)[0]
        pause until eval renpy.music.get_playing() == rw_af_free_music and (renpy.music.get_pos() or 0) > .1 timeout 8
        assert eval renpy.music.get_playing() == rw_af_free_music
        $ rw_af_probe.sample()
        $ rw_af_probe.finish(favor, rota, 15)
