# Início real de cada família e descoberta no tocador; não é escuta humana.
testsuite audio_favores_entrega:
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
        $ rw_player_owned = False
        $ rw_player_found = []

    after testcase:
        $ rw_audio_in_transit = False
        $ rw_audio_context = None
        run Function(rw_audio_crossfade_reset)

    testcase familia_instalada_e_encontrada:
        parameter family = ["favor_joice", "favor_feira", "favor_nara", "favor_sergio", "favor_helena", "favor_jantar", "favor_cineclube", "favor_varal", "favor_academia", "favor_voluntariado", "favor_animais", "favor_campeonato",
            "favor_animais_media", "favor_animais_agitada", "favor_jantar_media", "favor_jantar_agitada", "favor_cineclube_media", "favor_cineclube_agitada", "favor_helena_media", "favor_helena_agitada", "favor_campeonato_calma", "favor_campeonato_agitada"]
        $ rw_ae_file = RW_AUDIO_ASSETS["music"][family]
        assert eval renpy.loadable(rw_ae_file)
        run Function(rw_audio_music_play, rw_ae_file, .3)
        pause until eval renpy.music.get_playing() == rw_ae_file and (renpy.music.get_pos() or 0) > .1 timeout 6
        run Function(rw_player_observe)
        assert eval family in rw_player_found
        assert not eval rw_player_owned
        assert eval family in RW_PLAYER_TITLES
        $ rw_player_owned = True
        run Function(rw_player_choose, family)
        assert eval rw_player_selected == family
        run Play("voice", RW_AUDIO["voices"]["st_mentora"]["percepcao"])
        pause until eval renpy.music.get_pos(channel="voice") is not None timeout 3
        run Function(rw_audio_volumes)
        assert eval _rw_audio_mix == (True, .45, False)
        assert eval renpy.music.get_loop() == [rw_ae_file]
