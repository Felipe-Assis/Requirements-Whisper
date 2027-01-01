# Somente teste: candidatas fora do manifesto, sem desbloqueio na coleção.
testsuite audio_favor_piloto:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        run Jump("rw_audio_teste_base")
        pause until "Base de áudio."
        $ rw_audio_in_transit = True
        $ rw_audio_music_gain = .45

    after testcase:
        $ rw_audio_in_transit = False
        $ rw_audio_context = None
        run Function(rw_audio_crossfade_reset)

    testcase candidata_e_acervo_no_mixer_real:
        parameter candidata = ["joice_cover", "joice_novo", "feira", "nara", "sergio_sintetico", "sergio_acustico"]
        $ rw_ap_base = "joice" if candidata.startswith("joice") else "feira" if candidata == "feira" else "galeria"
        $ rw_ap_voice = "st_mentora" if candidata.startswith("joice") else "favor_nair" if candidata == "feira" else "favor_nara" if candidata == "nara" else "favor_sergio"
        $ rw_ap_file = config.basedir.replace("\\", "/") + "/docs/catalogo/amostras-audio/favores-piloto-20261114/favor_piloto_" + candidata + ".ogg"
        assert eval renpy.loadable(rw_ap_file)
        run Function(rw_audio_music_play, rw_ap_file, .3)
        pause until eval renpy.music.get_playing() == rw_ap_file and (renpy.music.get_pos() or 0) > .1 timeout 6
        assert eval renpy.music.get_playing() == rw_ap_file
        run Play("voice", RW_AUDIO["voices"][rw_ap_voice]["percepcao"])
        pause until eval renpy.music.get_pos(channel="voice") is not None timeout 3
        run Function(rw_audio_volumes)
        assert eval _rw_audio_mix == (True, .45, False)
        $ rw_ap_position = renpy.music.get_pos()
        pause .2
        assert eval renpy.music.get_pos() > rw_ap_position
        run Function(rw_audio_music_play, RW_AUDIO_ASSETS["music"][rw_ap_base], .3)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][rw_ap_base] and (renpy.music.get_pos() or 0) > .1 timeout 6
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][rw_ap_base]
        assert eval not any(k.startswith("favor_piloto_") for k in rw_player_found)
