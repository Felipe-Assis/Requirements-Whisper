# Fixtures dirigidas, sem alegação de audição artística ou campanha completa.
label rw_player_test_reward:
    call rw_player_reward_offer
    "Fim da recompensa do tocador."
    return

label rw_player_test_rollback:
    "Antes da escolha do tocador."
    $ rw_player_select("varal")
    "Depois da escolha do tocador."
    "Mais uma fala depois da escolha."
    return

testsuite music_player:
    enabled False

    before testcase:
        python hide:
            renpy._rw_mp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.get_mute("music"))
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar)
        run Hide("quarto_ambiente")
        run Jump("rw_audio_teste_base")
        pause until "Base de áudio."
        $ rw_player_owned = False
        $ rw_player_reward_offered = False
        $ rw_player_selected = None
        $ rw_player_silence = None
        $ rw_player_found = []
        $ favores_dados = {}

    after testcase:
        run Hide("music_player")
        run Hide("inventory_screen")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, muted = renpy._rw_mp_prefs
            _preferences.set_mute("music", muted)
            del renpy._rw_mp_prefs

    testcase confirma_inicio_antes_da_aquisicao_inclusive_mute:
        run Preference("music mute", "enable")
        run Function(rw_audio_music_play, RW_AUDIO_ASSETS["music"]["varal"], 0.)
        pause until eval (renpy.music.get_pos() or 0) > .1 timeout 5
        run Function(rw_player_observe)
        assert eval "varal" in rw_player_found
        assert not eval rw_player_owned
        $ rw_player_n = len(rw_player_found)
        run Function(rw_player_observe)
        assert eval len(rw_player_found) == rw_player_n
        assert not eval "menu" in rw_player_found

    testcase recompensa_pode_ficar_para_depois:
        $ favores_dados = {"mostra": {"concluido": True}}
        run Jump("rw_player_test_reward")
        advance until screen "choice"
        click "Deixar para pegar depois"
        advance until "Fim da recompensa do tocador."
        assert not eval rw_player_owned
        assert eval rw_player_reward_available()
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        click id "inventory_receber_tocador"
        assert eval rw_player_owned
        assert not eval rw_player_reward_available()

    testcase teclado_fonte_maior_lista_e_retorno:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_player_owned = True
        $ rw_player_found = [k for k in RW_AUDIO_ASSETS["music"] if k != "menu"]
        $ item_notebook, item_celular, item_bloco_de_notas, item_caneta, item_garrafinha = True, True, True, True, True
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inventory_tocador")
        keysym "K_RETURN"
        pause until screen "music_player"
        run Function(renpy.set_focus, "music_player", "player_faixa_academia")
        keysym "K_RETURN"
        assert eval rw_player_selected == "academia"
        # O RepeatCounter do runner 8.5.3 não reinicia entre estes parâmetros.
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        assert eval renpy.get_displayable("music_player", "player_lista").yadjustment.value > 0
        run Function(renpy.set_focus, "music_player", "player_faixa_favor_campeonato")
        keysym "K_RETURN"
        assert eval rw_player_selected == "favor_campeonato"
        screenshot "X:/dev-tmp/Requirements-Whisper/favores-piloto-20261114/player_%s.png" % maior
        run Function(renpy.set_focus, "music_player", "player_automatico")
        keysym "K_RETURN"
        assert eval rw_player_selected is None
        keysym "K_ESCAPE"
        pause until not screen "music_player"
        assert screen "inventory_screen"
        screenshot "X:/dev-tmp/Requirements-Whisper/favores-piloto-20261114/mochila_%s.png" % maior

    testcase selecao_salva_na_mesma_visita_showmenu:
        $ rw_player_owned = True
        $ rw_player_found = ["varal", "joice"]
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        assert eval _menu
        click id "inventory_tocador"
        click id "player_faixa_varal"
        assert eval rw_player_selected == "varal"
        run FileSave("tocador_mesma_visita", page="qa", confirm=False)
        click id "player_faixa_joice"
        run FileLoad("tocador_mesma_visita", page="qa", confirm=False)
        pause until eval rw_player_selected == "varal" timeout 5
        assert eval rw_player_selected == "varal"
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["varal"] timeout 5

    testcase override_reconcilia_legado_stop_e_intermissao:
        $ rw_player_owned = True
        $ rw_player_found = ["varal"]
        run Function(rw_player_select, "varal")
        pause until eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["varal"]] timeout 5
        run Play("music", RW_AUDIO["legacy_music"][0])
        run Function(rw_audio_tick)
        assert eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["varal"]]
        run Stop("music")
        run Function(rw_audio_tick)
        assert eval renpy.music.get_loop() == [RW_AUDIO_ASSETS["music"]["varal"]]
        run Function(rw_player_select, None)
        run Function(im_restaurar_musica, RW_AUDIO_ASSETS["music"]["varal"])
        run Function(rw_audio_tick)
        assert eval renpy.music.get_loop() != [RW_AUDIO_ASSETS["music"]["varal"]]

    testcase silencio_pausa_retoma_e_dia_limpa:
        $ rw_player_owned = True
        $ rw_player_found = ["varal"]
        run Function(rw_player_select, "varal")
        run Function(rw_player_pause)
        run Function(rw_audio_tick)
        pause 1.2
        assert eval renpy.music.get_playing() is None
        assert eval rw_player_selected == "varal"
        run Function(renpy.show, "bg campus_sala_dia")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["varal"] timeout 5
        run Function(rw_player_pause, True)
        run Function(rw_audio_tick)
        assert eval rw_player_selected is None
        run Function(set_time, 23, 50)
        run Function(advance_minutes, 20)
        assert eval rw_player_silence is None

    testcase rollback_da_escolha:
        $ rw_player_owned = True
        $ rw_player_found = ["varal"]
        run Jump("rw_player_test_rollback")
        pause until "Antes da escolha do tocador."
        click id "what"
        pause until "Depois da escolha do tocador."
        assert eval rw_player_selected == "varal"
        click id "what"
        pause until "Mais uma fala depois da escolha."
        run Rollback()
        pause until "Depois da escolha do tocador."
        run Rollback()
        pause until "Antes da escolha do tocador."
        assert eval rw_player_selected is None

    testcase save_anterior_a_recompensa_restaura_posse_e_colecao:
        run FileSave("tocador_antes_recompensa", page="qa", confirm=False)
        $ favores_dados = {"mostra": {"concluido": True}}
        run Function(rw_player_receive_action)
        $ rw_player_found = ["varal"]
        run Function(rw_player_choose, "varal")
        assert eval rw_player_owned and rw_player_selected == "varal"
        run FileLoad("tocador_antes_recompensa", page="qa", confirm=False)
        pause until eval not rw_player_owned timeout 5
        assert eval rw_player_selected is None
        assert not eval "varal" in rw_player_found

    testcase prova_e_projecao_suspendem_mas_roda_retoma:
        $ rw_player_owned = True
        $ rw_player_found = ["varal"]
        run Function(rw_player_choose, "varal")
        $ rw_audio_story = "favor_historia_prova"
        $ etapa = "evento"
        run Function(renpy.show, "bg campus_sala_dia")
        run Function(rw_audio_tick)
        pause .8
        assert eval renpy.music.get_playing() is None
        assert eval rw_player_selected == "varal"
        $ rw_audio_story = "favor_historia_cineclube"
        $ favor_escolher("cineclube", "formato", "curta")
        $ rw_audio_projection = True
        run Function(renpy.show, "bg favor_cine_sala_acesa")
        run Function(rw_audio_tick)
        assert eval not renpy.music.get_loop()
        $ rw_audio_projection = False
        $ favor_escolher("cineclube", "formato", "roda")
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["varal"] timeout 5
        assert eval rw_player_selected == "varal"
