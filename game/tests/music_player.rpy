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

    # A captura do tocador pode terminar depois do limite padrão dos hooks.
    setup:
        $ renpy._rw_mp_timeout = _test.timeout
        $ _test.timeout = 30

    teardown:
        $ _test.timeout = renpy._rw_mp_timeout
        $ del renpy._rw_mp_timeout

    before testcase:
        python hide:
            renpy._rw_mp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.get_mute("music"), persistent.rw_player_dica_vista)
            persistent.rw_player_dica_vista = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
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
        run Function(renpy.music.set_pause, False, channel="music")
        run Hide("music_player")
        run Hide("inventory_screen")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, muted, persistent.rw_player_dica_vista = renpy._rw_mp_prefs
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
        assert not id "inventory_receber_tocador"
        keysym "K_ESCAPE"
        pause until not screen "inventory_screen"
        # A Mochila não entrega mais: o ícone chegou com a oferta e o aplicativo entrega.
        run Call("celular_abrir")
        pause until screen "celular_inicio"
        click id "celular_app_tocador"
        pause until screen "app_tocador"
        click id "tocador_pegar"
        pause 0.2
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
        screenshot rw_insp.cap("tocador_lista_longa", maior)
        run Function(renpy.set_focus, "music_player", "player_automatico")
        keysym "K_RETURN"
        assert eval rw_player_selected is None
        keysym "K_ESCAPE"
        pause until not screen "music_player"
        assert screen "inventory_screen"
        screenshot rw_insp.cap("tocador_volta_mochila", maior)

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

    testcase visor_folheia_sem_tocar_e_tocar_escolhe:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_player_owned = True
        $ rw_player_found = ["cafe", "joice", "varal"]
        run Show("music_player")
        pause until screen "music_player"
        assert eval renpy.get_screen_variable("visor", screen="music_player") == "cafe"
        screenshot rw_insp.cap("tocador_fluxo_1_visor", maior)
        # Anterior na primeira faixa está desligado.
        assert eval rw_player_vizinha(renpy.get_screen_variable("visor", screen="music_player"), -1) is None
        click id "player_proxima"
        assert eval renpy.get_screen_variable("visor", screen="music_player") == "joice"
        assert eval rw_player_selected is None
        screenshot rw_insp.cap("tocador_fluxo_2_proxima", maior)
        $ rw_mp_ui = len([e for e in RW_AUDIO_LOG if e[1] == "ui_toggle_on"])
        click id "player_tocar"
        assert eval rw_player_selected == "joice"
        assert eval len([e for e in RW_AUDIO_LOG if e[1] == "ui_toggle_on"]) == rw_mp_ui + 1
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["joice"] timeout 5
        pause until eval rw_player_estado("joice").startswith("Tocando agora.") timeout 5
        screenshot rw_insp.cap("tocador_fluxo_3_tocando", maior)
        # O timer redesenha quando o início se confirma; clicar depois dele.
        pause 0.7
        # Tocar de novo a mesma faixa não repete o som.
        click id "player_tocar"
        assert eval len([e for e in RW_AUDIO_LOG if e[1] == "ui_toggle_on"]) == rw_mp_ui + 1
        click id "player_proxima"
        pause until eval renpy.get_screen_variable("visor", screen="music_player") == "varal" timeout 2
        # Próxima só existe se houver faixa depois (o observador pode ter achado outra).
        assert eval (rw_player_vizinha("varal", 1) is None) == (rw_player_faixas()[-1] == "varal")
        assert eval rw_player_selected == "joice"
        click id "player_ajuda"
        pause until eval renpy.get_displayable("music_player", "player_dica") is not None timeout 2
        screenshot rw_insp.cap("tocador_fluxo_4_ajuda", maior)
        click id "player_ajuda"
        click id "player_automatico"
        assert eval rw_player_selected is None
        assert eval any(e[1] == "ui_toggle_off" for e in RW_AUDIO_LOG)
        click id "player_voltar"
        pause until not screen "music_player"

    testcase estado_real_silencio_mudo_e_trilha:
        $ rw_player_owned = True
        $ rw_player_found = ["varal", "estudo"]
        run Function(rw_player_select, "varal")
        pause until eval rw_player_estado("varal").startswith("Tocando agora.") timeout 5
        assert eval rw_player_estado("estudo").startswith("Na coleção.")
        run Preference("music mute", "enable")
        assert eval "mudo" in rw_player_estado("varal")
        run Preference("music mute", "disable")
        run Function(rw_player_pause)
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing() is None timeout 3
        assert eval "silêncio" in rw_player_estado("varal")
        assert eval rw_player_selected == "varal"
        run Function(rw_player_select, None)
        run Function(renpy.show, "bg campus_sala_dia")
        run Function(rw_audio_tick)
        pause until eval rw_player_estado("estudo") == "Tocando agora na trilha da história." timeout 5

    testcase vazio_filtrado_invalida_chaves_antigas:
        # Canal pausado: o observador não descobre a música da base no meio.
        run Function(renpy.music.set_pause, True, channel="music")
        $ rw_player_owned = True
        $ rw_player_found = ["menu", "faixa_que_saiu"]
        $ rw_player_selected = "faixa_que_saiu"
        run Show("music_player")
        pause until screen "music_player"
        assert eval rw_player_faixas() == []
        assert eval rw_player_escolhida() is None
        assert eval renpy.get_displayable("music_player", "player_vazio") is not None
        assert eval rw_player_estado(None) == "Nenhuma música encontrada ainda."
        assert eval rw_player_inicio_visor() is None
        assert eval rw_player_selected == "faixa_que_saiu"
        screenshot rw_insp.cap("tocador_vazio_filtrado")

    testcase dica_primeiro_uso_some_com_o_gesto:
        $ persistent.rw_player_dica_vista = False
        $ rw_player_owned = True
        $ rw_player_found = ["varal"]
        run Show("music_player")
        pause until screen "music_player"
        assert eval renpy.get_displayable("music_player", "player_dica") is not None
        screenshot rw_insp.cap("tocador_dica_primeiro_uso")
        click id "player_faixa_varal"
        assert eval rw_player_selected == "varal"
        assert eval persistent.rw_player_dica_vista
        pause until eval renpy.get_displayable("music_player", "player_dica") is None timeout 2
        click id "player_ajuda"
        pause until eval renpy.get_displayable("music_player", "player_dica") is not None timeout 2

    testcase origem_epilogo_volta_ao_quarto_e_devolve_roteiro:
        $ rw_player_owned = True
        $ rw_player_found = ["varal", "joice"]
        run Show("music_player", origem="epilogo")
        pause until screen "music_player"
        screenshot rw_insp.cap("tocador_epilogo")
        click id "player_faixa_joice"
        assert eval rw_player_selected == "joice"
        keysym "K_i"
        pause until not screen "music_player"
        assert not screen "inventory_screen"
        run Show("music_player", origem="epilogo")
        pause until screen "music_player"
        click id "player_voltar"
        pause until not screen "music_player"
        assert not screen "inventory_screen"
        assert eval rw_player_selected == "joice"
        run Function(rw_player_devolver_roteiro)
        assert eval rw_player_selected is None and rw_player_silence is None
        pause until eval renpy.music.get_playing() != RW_AUDIO_ASSETS["music"]["joice"] timeout 5
        assert eval rw_player_found[:2] == ["varal", "joice"] and rw_player_owned

    testcase recompensa_soa_uma_vez_no_resgate_efetivo:
        $ favores_dados = {"mostra": {"concluido": True}}
        $ rw_mp_ui = len([e for e in RW_AUDIO_LOG if e[1] == "reward_object"])
        run Function(rw_player_receive_action)
        run Function(rw_player_receive_action)
        assert eval rw_player_owned
        assert eval len([e for e in RW_AUDIO_LOG if e[1] == "reward_object"]) == rw_mp_ui + 1
