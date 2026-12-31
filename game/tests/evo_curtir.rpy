testsuite evo_curtir:
    before testcase:
        $ _test.timeout = 25
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.set_physical_size((1920, 1080))
        $ rw_msg.preparar("startup", 6)
        $ rw_curtir_maior = persistent.texto_maior

    after testcase:
        $ persistent.texto_maior = rw_curtir_maior

    testcase teclado_e_dois_aparelhos:
        $ persistent.texto_maior = False
        $ recados_entregar("st_s6_davi")
        run Call("chat_no_aparelho", "st_mobile")
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("davi_antes")
        assert id "chat_curtir_0"
        $ rw_antes = (game_hour, game_minute, amizade_st_mobile, len(chat_history))
        click pos (800, 400)
        run Function(renpy.set_focus, "chat_with_backend", "chat_curtir_1")
        pause 0.1
        keysym "K_UP"
        pause 0.2
        assert eval "Curtir mensagem de Davi" in renpy.display.focus.get_focused()._tts_all(False)
        keysym "K_RETURN"
        pause 0.3
        assert eval ("st_mobile", "chega:st_s6_davi") in papo_curtidas
        assert eval "Você curtiu" in renpy.get_widget("chat_with_backend", "chat_curtir_0")._tts_all(False)
        assert eval rw_antes == (game_hour, game_minute, amizade_st_mobile, len(chat_history))
        screenshot rw_insp.cap("teclado")
        click id "chat_escolha_cancelou"
        pause until eval len(chat_history) == 3
        assert not id "chat_curtiu_2"
        pause until id "chat_curtiu_2"
        pause 0.3
        screenshot rw_insp.cap("davi_depois")
        run [Hide("chat_with_backend"), Show("notebook_registros")]
        pause until screen "notebook_registros"
        click id "notebook_aba_papo"
        pause 0.2
        click id "notebook_papo_st_mobile"
        pause 0.3
        assert id "chat_curtiu_2"
        screenshot rw_insp.cap("notebook")
        click id "chat_curtir_0"
        assert eval not papo_curtidas
        assert eval len(conversa_mensagens("st_mobile")) == 4

    testcase grupo_e_save:
        $ persistent.texto_maior = True
        $ rw_msg.preparar("corporativo", 3)
        $ conversa_entregar("grupo_corporativo", "foto", "co_legado", "A equipe do lançamento do SGC em 2008.")
        $ conversa_entregar("grupo_corporativo", "co_s3_foto:eu", "user", "Dá para colocar essa foto no wiki do SGC?", citacao="foto")
        $ conversa_entregar("grupo_corporativo", "co_s3_foto:3", "co_qualidade", "Coloca com data e nomes.", audio="audio/effects/bus.ogg")
        run Call("chat_no_aparelho", "grupo_corporativo")
        pause until screen "chat_with_backend"
        pause 0.3
        assert id "chat_audio_2"
        assert not id "chat_curtir_1"
        assert id "chat_curtiu_1"
        assert eval "Jorge curtiu sua mensagem" in renpy.get_widget("chat_with_backend", "chat_curtiu_1", base=True)._tts_all(False)
        click id "chat_curtir_2"
        pause 0.3
        screenshot rw_insp.cap("grupo", True)
        run FileSave("evo-curtir", slot=True, confirm=False)
        click id "chat_curtir_2"
        assert eval not papo_curtidas
        run FileLoad("evo-curtir", slot=True, confirm=False)
        pause until eval ("grupo_corporativo", "co_s3_foto:3") in papo_curtidas
        pause 0.3
        assert id "chat_curtiu_1"
        screenshot rw_insp.cap("grupo_reaberto", True)

    testcase foto_e_comentario:
        $ persistent.texto_maior = True
        $ conversa_entregar("st_mobile", "foto", "st_mobile", "Olha a vista!", foto="images/bg/startup_terraco_noite.png")
        run Call("chat_no_aparelho", "st_mobile")
        pause until screen "chat_with_backend"
        pause 0.3
        assert id "chat_foto_0"
        click id "chat_curtir_0"
        pause 0.3
        screenshot rw_insp.cap("foto", True)
        click id "chat_assunto_apresentacao"
        pause until id "chat_escolha_continuar"
        click id "chat_curtir_2"
        pause 0.3
        assert eval len(chat_history) == 4
        click id "chat_curtir_2"
        click id "chat_curtir_2"
        assert eval len(chat_history) == 4
        assert id "chat_escolha_continuar"
        screenshot rw_insp.cap("comentario", True)
