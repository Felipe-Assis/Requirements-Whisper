testsuite evo_papo_audio:
    before testcase:
        $ _test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_celular_preparar("startup")
        $ rw_pa_idioma, rw_pa_voz, rw_pa_segue = _preferences.language, persistent.rw_voz_cenas, _preferences.voice_sustain
        $ persistent.rw_voz_cenas = False
        # Um som comprido do jogo faz o papel da gravação.
        $ conversa_entregar("grupo_startup", "a1", "st_mobile", "Tirei quarenta fotos.", audio="audio/effects/bus.ogg")
        $ conversa_entregar("grupo_startup", "a2", "st_mobile", "Esta ainda não foi gravada.", audio="audio/voz/st_mobile/nao_existe.ogg")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id "papo_grupo_startup"
        pause until screen "chat_with_backend"
        pause 0.3

    after testcase:
        $ renpy.music.stop(channel="voice")
        $ persistent.rw_voz_cenas = rw_pa_voz
        $ _preferences.language = rw_pa_idioma
        $ _preferences.voice_sustain = rw_pa_segue

    testcase ouvir_toca_no_canal_da_voz:
        assert id "chat_mensagem_0"
        assert id "chat_mensagem_1"
        assert not id "chat_audio_1"
        click id "chat_audio_0"
        pause 0.1
        assert eval renpy.music.get_playing("voice") == "audio/effects/bus.ogg"

    testcase em_ingles_fica_so_o_texto:
        assert id "chat_audio_0"
        $ _preferences.language = "english"
        $ renpy.restart_interaction()
        pause 0.3
        assert not id "chat_audio_0"
        assert id "chat_mensagem_0"

    # A sustentação do Ren'Py não para a voz na interação seguinte: quem para é o fechamento.
    testcase fechar_para_o_audio:
        parameter saida = ["botao", "esc"]
        parameter segue = [False, True]
        $ _preferences.voice_sustain = segue
        click id "chat_audio_0"
        pause 0.1
        assert eval renpy.music.get_playing("voice") == "audio/effects/bus.ogg"
        if eval saida == "botao":
            click id "chat_fechar"
        else:
            keysym "K_ESCAPE"
        pause until screen "app_papo"
        assert eval renpy.music.get_playing("voice") is None

    testcase fechar_nao_corta_outra_voz:
        $ _preferences.voice_sustain = True
        $ renpy.music.play("audio/effects/ambiente_reuniao.ogg", channel="voice", loop=False)
        pause 0.1
        click id "chat_fechar"
        pause until screen "app_papo"
        assert eval renpy.music.get_playing("voice") == "audio/effects/ambiente_reuniao.ogg"
