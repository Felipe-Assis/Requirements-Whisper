testsuite evo_papo_audio:
    before testcase:
        $ _test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_celular_preparar("startup")
        $ rw_pa_idioma, rw_pa_voz = _preferences.language, persistent.rw_voz_cenas
        $ persistent.rw_voz_cenas = False
        # Um som curto do jogo faz o papel da gravação.
        $ conversa_entregar("grupo_startup", "a1", "st_mobile", "Tirei quarenta fotos.", audio="audio/local/sfx/applause_small.wav")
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

    testcase ouvir_toca_no_canal_da_voz:
        assert id "chat_mensagem_0"
        assert id "chat_mensagem_1"
        assert not id "chat_audio_1"
        click id "chat_audio_0"
        pause 0.1
        assert eval renpy.music.get_playing("voice") == "audio/local/sfx/applause_small.wav"

    testcase em_ingles_fica_so_o_texto:
        assert id "chat_audio_0"
        $ _preferences.language = "english"
        $ renpy.restart_interaction()
        pause 0.3
        assert not id "chat_audio_0"
        assert id "chat_mensagem_0"
