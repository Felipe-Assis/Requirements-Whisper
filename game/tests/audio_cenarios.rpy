# Regressão de integração; executar com --savedir isolado no X:.
label rw_audio_cinema_contexto:
    $ rw_audio_label = "im_intermissao"
    scene bg favor_cine_sala_acesa_publico
    call cinema_sessao("mare_estrelas")
    "Sessão sonora encerrada."
    return

testsuite audio_cenarios:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(cg_retirar, False)
        $ _preferences.text_cps = 0
        $ rw_audio_projection = False
        run Jump("rw_audio_teste_base")
        pause until "Base de áudio."

    testcase identidade_dinamica:
        parameter local = ["biblioteca", "laboratorio", "saude_recepcao", "saude_atendimento", "praia_areia"]
        parameter hora = [10, 21]
        $ set_time(hora, 0)
        run Function(cenario_exibir, local)
        run Function(renpy.restart_interaction)
        pause .1
        run Function(rw_audio_tick)
        assert eval rw_audio_context[0].startswith("bg " + local)
        assert eval rw_audio_resolve(rw_audio_background(), current_route(), "im_intermissao") is not None
        run Function(renpy.show, "bg quarto_manha")
        pause .1
        assert eval rw_audio_background() == "bg quarto_manha"

    testcase homenagem_e_recuperacao:
        $ chosen_job = "corporativo"
        $ rw_audio_label = "co_14_comemoracao"
        run Function(renpy.show, "bg compasso_escritorio_festa")
        run Function(rw_audio_direct, "silencio")
        pause .1
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() is None timeout 4
        assert eval rw_audio_music_gain == 0.
        assert eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["escritorio_noite"]
        run Function(rw_audio_direct, "celebracao")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["corporativo_celebracao"] timeout 4
        $ rw_audio_label = "co_18_implantacao_avaliacao"
        run Function(renpy.show, "bg compasso_escritorio_noite_ocupado")
        run Function(rw_audio_direct, "problema")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["corporativo_tensao"] timeout 4
        run Function(rw_audio_direct, "recuperacao")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["corporativo_foco"] timeout 4
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["corporativo_foco"]

    testcase cinema_saida_e_load:
        parameter saida = ["cancelar", "encerrar", "fim"]
        run Jump("rw_audio_cinema_contexto")
        pause until screen "choice"
        if eval saida == "cancelar":
            click "Deixar esta sessão para outro momento"
        else:
            click "Assistir a Maré de Estrelas"
            pause until screen "cinema_quadro"
            pause .3
            assert eval rw_audio_projection
            assert eval renpy.music.get_playing(channel="rw_atmosphere") == RW_AUDIO_ASSETS["ambience"]["projector_loop"]
            run FileSave("audio_contexto", page="qa", confirm=False)
            run FileLoad("audio_contexto", page="qa", confirm=False)
            pause until screen "cinema_quadro"
            assert eval rw_audio_projection
            if eval saida == "encerrar":
                click "Encerrar exibição"
            else:
                click "Próximo quadro"
                pause until eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("02_observatorio.png")
                run Rollback()
                pause until eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("01_nave.png")
                assert eval rw_audio_projection
                click "Próximo quadro"
                click "Próximo quadro"
                click "Próximo quadro"
        pause until "Sessão sonora encerrada."
        pause .8
        assert not eval rw_audio_projection
        assert eval renpy.music.get_playing(channel="rw_atmosphere") is None
        assert eval rw_audio_background() == "bg favor_cine_sala_acesa_publico"

    testcase copas_consumidores:
        parameter rota = ["startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ player_name = "Ana"
        $ item_notebook = True
        $ item_celular = True
        $ persistent.texto_maior = maior
        if eval rota == "startup":
            run Jump("st_10_almoco")
            advance until "Chegou na hora"
        else:
            run Jump("co_07_cafe")
            advance until "Olha isso aqui que eu achei hoje"
        pause .3
        assert eval rw_audio_background() == ("bg copa_casarao_almoco" if rota == "startup" else "bg copa_torre_tarde")
        screenshot "X:/dev-tmp/requirements-whisper/audio-contextos/copa_%s_%s.png" % (rota, maior)

    testcase mixer_ativo_e_posicoes:
        run Function(rw_audio_music_stop, 0.)
        run Function(rw_audio_music_play, RW_AUDIO_ASSETS["music"]["casa"], 0.)
        pause until eval (renpy.music.get_pos() or 0) > .1 timeout 5
        assert eval renpy.audio.audio.pcm_ok
        $ rw_audio_pos_inicio = renpy.music.get_pos()
        pause .4
        assert eval renpy.music.get_pos() > rw_audio_pos_inicio
        python:
            import json, os
            with open("X:/dev-tmp/requirements-whisper/audio-contextos/mixer.json", "w", encoding="utf-8") as audio_qa_file:
                json.dump({"pcm_ok": bool(renpy.audio.audio.pcm_ok), "SDL_AUDIODRIVER": os.environ.get("SDL_AUDIODRIVER"), "RENPY_SOUND": os.environ.get("RENPY_SOUND"), "inicio": rw_audio_pos_inicio, "depois": renpy.music.get_pos(), "music": renpy.music.get_playing(), "subjective_listening": False}, audio_qa_file)
