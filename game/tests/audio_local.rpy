label rw_audio_teste_base:
    scene bg escritorio_medica
    $ rw_audio_label = "scene_2_escritorio"
    $ rw_audio_last_voice = None
    $ rw_audio_voice_line = -10
    "Base de áudio."
    developer_requirements "Uhum. Vou conferir com você."
    "Fim do teste de áudio."
    return

testsuite audio_local:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_audio_teste_base")
        pause until "Base de áudio."

    testcase ambiente_e_redraw:
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["ambulatorio"] timeout 3
        assert eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["ambulatorio"]
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        assert eval len(RW_AUDIO_LOG) == rw_audio_n
        assert eval renpy.loadable(RW_AUDIO["voices"]["favor_malu"]["risadinha"])

    testcase legado_nao_reenfileira_durante_fade:
        $ rw_audio_legacy_seen = None
        run Play("music", RW_AUDIO["legacy_music"][0])
        pause .1
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        assert eval sum(kind == "context" for kind, value in RW_AUDIO_LOG[rw_audio_n:]) <= 1
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["saude_escuta"] timeout 3
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["saude_escuta"]

    testcase voz_pelo_dialogo:
        click id "what"
        pause until "Uhum. Vou conferir com você."
        pause .1
        assert eval ("voice", ("developer_requirements", "concordancia")) in RW_AUDIO_LOG
        assert eval renpy.music.get_playing(channel="voice") == RW_AUDIO["voices"]["developer_requirements"]["concordancia"]
        assert eval _rw_audio_duck

    testcase favor_sem_repeticao:
        $ _rw_audio_ui_time = -10
        $ rw_audio_fav_antes = RW_AUDIO_LOG.count(("ui", "favor_accept"))
        run Function(favor_iniciar, "portfolio")
        assert eval RW_AUDIO_LOG.count(("ui", "favor_accept")) == rw_audio_fav_antes + 1
        run Function(favor_iniciar, "portfolio")
        assert eval RW_AUDIO_LOG.count(("ui", "favor_accept")) == rw_audio_fav_antes + 1
        pause .3
        run Function(favor_retornar, "portfolio", "preparar")
        $ rw_audio_etapas = RW_AUDIO_LOG.count(("ui", "favor_update"))
        run Function(favor_retornar, "portfolio", "preparar")
        assert eval RW_AUDIO_LOG.count(("ui", "favor_update")) == rw_audio_etapas

    testcase transporte_e_skip:
        run Function(rw_audio_transport, {"som": RW_AUDIO_ASSETS["ambience"]["metro"], "volume": .5})
        pause .1
        assert eval renpy.music.get_playing(channel="rw_travel") == RW_AUDIO_ASSETS["ambience"]["metro"]
        run Function(rw_audio_transport_stop)
        pause .4
        assert eval renpy.music.get_playing(channel="rw_travel") is None
        $ rw_audio_skip_antes = len(RW_AUDIO_LOG)
        $ config.skipping = "fast"
        run Function(rw_audio_ui, "favor_complete")
        $ config.skipping = None
        assert eval len(RW_AUDIO_LOG) == rw_audio_skip_antes

    testcase preferencias_e_objeto:
        $ rw_audio_mixer = _preferences.get_mixer("music")
        $ _preferences.set_mixer("music", 0.0)
        run Function(rw_audio_volumes)
        assert eval _preferences.get_mixer("music") == 0.0
        $ _preferences.set_mixer("music", rw_audio_mixer)
        $ item_garrafinha = True
        $ garrafinha_cheia = True
        run Function(rw_audio_use, beber_agua, "water_drink")
        assert eval not garrafinha_cheia
        $ rw_audio_agua = RW_AUDIO_LOG.count(("sfx", "water_drink"))
        run Function(rw_audio_use, beber_agua, "water_drink")
        assert eval RW_AUDIO_LOG.count(("sfx", "water_drink")) == rw_audio_agua

    testcase load_e_redraw_nao_repetem:
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_after_load)
        run Function(rw_audio_tick)
        assert eval not any(kind in ("voice", "ui") for kind, value in RW_AUDIO_LOG[rw_audio_n:])

init 21 python:
    import os as _rw_at_os
    if _rw_at_os.environ.get("RW_AUDIO_TRACE"):
        from collections import Counter as _rw_at_counter
        _rw_at_counts = _rw_at_counter()
        _rw_at_log = rw_audio_log
        def _rw_at_record(kind, value):
            _rw_at_log(kind, value)
            _rw_at_counts[kind + ":" + str(value)] += 1
        rw_audio_log = _rw_at_record
        def _rw_at_export():
            import json
            with open(_rw_at_os.environ["RW_AUDIO_TRACE"], "w", encoding="utf-8") as stream:
                json.dump(dict(_rw_at_counts), stream, ensure_ascii=False, indent=2)
        config.quit_callbacks.append(_rw_at_export)
