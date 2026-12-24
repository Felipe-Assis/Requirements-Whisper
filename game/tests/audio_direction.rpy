label rw_audio_scope:
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    "Atividade em casa."
    return

label rw_audio_scope_return:
    scene bg quarto_noite
    $ chosen_job = "startup"
    $ rw_audio_label = "st_12_casa_sem3"
    $ rw_audio_activity = False
    call rw_audio_scope
    "Depois da atividade."
    return

testsuite audio_direction:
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
        # O nome pode estar só na fila durante o fade de entrada do menu.
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["saude_escuta"] and (renpy.music.get_pos() or 0) > .1 timeout 6

    testcase porta_luz_preserva_incidente_e_reduz_na_ajuda:
        $ chosen_job = "corporativo"
        $ rw_audio_label = "co_16b_incidente"
        run Function(renpy.show, "bg compasso_escritorio_telas_manha")
        run Function(rw_audio_direct, "problema")
        run Function(next(cb for cb in config.label_callbacks if getattr(cb, "__name__", "") == "rw_audio_label"), "co_minijogo_porta_luz", False)
        $ co_porta = co_porta_nova()
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["rede_calma"]] timeout 4
        $ co_porta["fase"] = "jogo"
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["rede_media"]] timeout 4
        $ co_porta["rodada"] = 3
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["rede_agitada"]] timeout 4
        $ co_porta["dica"] = 1
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["rede_calma"]] timeout 4
        $ co_porta = {}
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["incidente_agitada"]] timeout 4
        assert eval rw_audio_label == "co_16b_incidente"

    testcase foco_com_identidade_da_rota:
        parameter route = ["saude", "startup", "corporativo"]
        $ chosen_job = route
        $ rw_audio_label = {"saude": "scene_18_codificacao_implementacao", "startup": "st_16_codificacao", "corporativo": "co_16_codificacao"}[route]
        run Function(renpy.show, "bg escritorio_interior_tarde")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][route + "_foco"] timeout 4
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][route + "_foco"]
        assert eval rw_audio_music_gain == .4

    testcase homenagem_faz_silencio_e_volta_ao_bolo:
        $ chosen_job = "corporativo"
        $ rw_audio_label = "co_14_comemoracao"
        run Function(renpy.show, "bg escritorio_interior_festa")
        run Function(rw_audio_direct, "silencio")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() is None timeout 4
        assert eval renpy.music.get_playing() is None
        assert eval rw_audio_music_gain == 0.
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["escritorio_noite"] timeout 4
        run Function(rw_audio_direct, "celebracao")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["corporativo_celebracao"] timeout 4
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["corporativo_celebracao"]

    testcase conversa_muda_volume_sem_reiniciar_faixa:
        $ chosen_job = "startup"
        $ rw_audio_label = "st_14_comemoracao"
        run Function(renpy.show, "bg startup_terraco_noite")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["startup_celebracao"] timeout 4
        pause until eval (renpy.music.get_pos() or 0) > .1 timeout 5
        $ rw_audio_position = renpy.music.get_pos()
        run Function(rw_audio_direct, "conversa")
        run Function(rw_audio_tick)
        pause .1
        assert eval rw_audio_music_gain == .30
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["startup_celebracao"]
        assert eval renpy.music.get_pos() >= rw_audio_position

    testcase efeito_dirigido_respeita_redraw:
        $ rw_audio_effect = RW_AUDIO_SFX_CUES[0]
        $ rw_audio_effect_text = renpy.substitute(rw_audio_effect["text"])
        $ rw_audio_effect_source = rw_audio_effect["source"].rsplit(":", 1)[0]
        run Function(rw_audio_scene_sfx, rw_audio_effect["character"], rw_audio_effect_text, rw_audio_effect_source)
        pause .1
        assert eval renpy.music.get_playing(channel="sound") == RW_AUDIO_ASSETS["sfx"][rw_audio_effect["sfx"]]
        $ rw_audio_n = RW_AUDIO_LOG.count(("sfx", rw_audio_effect["sfx"]))
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        assert eval RW_AUDIO_LOG.count(("sfx", rw_audio_effect["sfx"])) == rw_audio_n

    testcase mesclagem_real_e_encerramento_da_cauda:
        run Function(rw_audio_music_stop, 0.)
        run Function(rw_audio_music_play, RW_AUDIO_ASSETS["music"]["casa"], 0.)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["casa"] timeout 4
        # get_playing também devolve uma faixa apenas enfileirada.
        pause until eval (renpy.music.get_pos() or 0) > .1 timeout 4
        assert eval (renpy.music.get_pos() or 0) > .1
        $ rw_audio_tail_position = renpy.music.get_pos()
        run Function(rw_audio_music_play, RW_AUDIO_ASSETS["music"]["saude_foco"], .8)
        pause .1
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["saude_foco"]
        assert eval renpy.music.get_playing(channel="rw_music_tail") is not None
        assert eval (renpy.music.get_pos() or 0) > 0
        assert eval (renpy.music.get_pos(channel="rw_music_tail") or 0) > rw_audio_tail_position
        pause 1.
        assert eval renpy.music.get_playing(channel="rw_music_tail") is None

    testcase foco_em_casa_restaura_tema_no_return:
        run Jump("rw_audio_scope_return")
        pause until "Atividade em casa."
        assert eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["startup_foco"]]
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["startup_foco"] timeout 4
        assert eval rw_audio_activity
        click id "what"
        pause until "Depois da atividade."
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["casa_noite"] timeout 4
        assert eval not rw_audio_activity

    testcase menu_recupera_volume_apos_silencio:
        $ rw_audio_music_gain = 0.
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        pause .2
        assert eval rw_audio_music_gain == .55

    testcase fim_do_dia_nao_altera_relogio_nem_reinicia_musica:
        $ rw_audio_end = next(c for c in RW_AUDIO_TRANSITION_CUES if c["event"] == "day_end")
        $ rw_audio_clock_before = (game_hour, game_minute)
        $ _rw_audio_ui_time = -10.
        run Function(rw_audio_scene_transition, rw_audio_end["character"], renpy.substitute(rw_audio_end["text"]), rw_audio_end["source"].rsplit(":", 1)[0])
        pause .1
        assert eval ("transition", "day_end") in RW_AUDIO_LOG
        assert eval (game_hour, game_minute) == rw_audio_clock_before
        run Function(rw_audio_tick)
        pause 1.1
        assert eval renpy.music.get_playing() is None
