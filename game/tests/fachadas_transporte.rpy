# Entradas reais do transporte, com estado de visita controlado; n?o altera agenda.
label rw_fachadas_deslocar:
    call im_deslocar({"poi": rw_ft_poi})
    $ im_mostrar_local({"poi": rw_ft_poi})
    "Interior depois da chegada."
    "A visita conserva o custo do trajeto."
    return

label rw_fachadas_skip:
    call rw_fachadas_deslocar
    menu:
        "Conferir o trajeto":
            pass
    return

label rw_fachadas_transicao_direta:
    call screen im_transicao(rw_ft_info, cartao=rw_ft_cartao)
    "Trajeto encerrado."
    return

label rw_fachadas_viagem_inicial(caso):
    call im_viagem_inicial(*caso)
    "Chegada inicial concluída."
    return

testsuite fachadas_transporte:
    enabled False
    before testcase:
        $ renpy._rw_ft_prefs = (_preferences.transitions, _preferences.text_cps, _preferences.skip_unseen, MAPA_TEMPO_CARTAO)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ chosen_job = "startup"
        $ im_iniciar(5)
        $ set_time(15, 0)
        $ cenarios_fachadas_vistas = []
        $ im_local = "campus_sala"
        $ im_minutos = 240
    after testcase:
        $ _preferences.transitions, _preferences.text_cps, _preferences.skip_unseen, MAPA_TEMPO_CARTAO = renpy._rw_ft_prefs

    testcase chegada_inicial_tem_percurso:
        parameter caso = [("predio_projeto", 13, 30), ("casarao", 9, 0), ("torre_vertice", 8, 50)]
        assert eval renpy.has_label("im_viagem_inicial")
        run Call("rw_fachadas_viagem_inicial", caso)
        pause until screen "im_transicao"
        assert eval renpy.get_screen("im_transicao").scope["desl"]["de"] == "republica"
        assert eval renpy.get_screen("im_transicao").scope["desl"]["para"] == caso[0]
        pause 0.4
        keysym "K_RETURN"
        pause until "Chegada inicial concluída."
        assert eval (game_hour, game_minute) == caso[1:]

    testcase entrada_real_uma_viagem:
        parameter caso = [("saude", "scene_2_escritorio", "predio_projeto", 13, 30), ("startup", "st_01_chegada", "casarao", 9, 0), ("corporativo", "co_01_chegada", "torre_vertice", 8, 50)]
        $ chosen_job = caso[0]
        $ _preferences.transitions = 2
        $ rw_ft_telas = len(IM_DIAG.telas)
        run Call(caso[1])
        pause until screen "im_transicao"
        $ rw_ft_primeiro = renpy.get_screen("im_transicao").scope["desl"]
        assert eval (rw_ft_primeiro["de"], rw_ft_primeiro["para"]) == ("republica", caso[2])
        assert eval rw_ft_primeiro["hora_fim"] - rw_ft_primeiro["hora_ini"] == rw_ft_primeiro["minutos"]
        assert eval (game_hour, game_minute) == _im_hm(rw_ft_primeiro["hora_ini"])
        pause 0.4
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == caso[2]
        assert eval (game_hour, game_minute) == caso[3:]
        assert eval IM_DIAG.telas[rw_ft_telas:] == ["transicao"]
        run FileSave("rw_primeira_chegada", confirm=False)
        pause 0.3
        run FileLoad("rw_primeira_chegada", confirm=False)
        pause until screen "cenario_endereco"
        assert eval (game_hour, game_minute) == caso[3:]
        assert eval IM_DIAG.telas[rw_ft_telas:] == ["transicao"]

    testcase protege_clique_herdado:
        parameter cartao = [False, True]
        parameter teclado = [False, True]
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["duracao"] = 30.0
        $ MAPA_TEMPO_CARTAO = 30.0
        $ rw_ft_cartao = cartao
        run Jump("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        if eval teclado:
            keysym "K_RETURN"
        else:
            click pos (960, 540)
        assert screen "im_transicao"
        pause 0.4
        if eval teclado:
            keysym "K_RETURN"
        else:
            click pos (960, 540)
        pause until "Trajeto encerrado."

    testcase trajeto_entrada_save_retorno:
        parameter poi = ["favor_republica_cozinha", "cidade_oficina", "bandejao", "cafe", "favor_mercado_atelie", "favor_cine_foyer", "favor_galeria_corredor", "favor_academia_recepcao"]
        parameter transicoes = [0, 2]
        $ _preferences.transitions = transicoes
        $ rw_ft_poi = poi
        $ rw_ft_info = im_deslocamento_info({"poi": poi})
        $ rw_ft_antes = (_im_minutos_do_dia(), im_minutos, energia_diaria)
        run Jump("rw_fachadas_deslocar")
        pause until screen "cenario_endereco" timeout 15
        assert eval not rw_audio_in_transit
        assert eval _im_minutos_do_dia() == rw_ft_antes[0] + rw_ft_info["minutos"]
        assert eval im_minutos == rw_ft_antes[1] - rw_ft_info["minutos"]
        assert eval energia_diaria == rw_ft_antes[2]
        run FileSave("chegada", page="fachadas", confirm=False)
        keysym "K_ESCAPE"
        advance until "Interior depois da chegada."
        run Function(rw_audio_tick)
        assert eval rw_audio_background() is not None and "exterior" not in rw_audio_background()
        assert eval not rw_audio_in_transit
        pause .4
        assert eval renpy.music.get_playing(channel="rw_travel") is None
        run FileLoad("chegada", page="fachadas", confirm=False)
        pause until screen "cenario_endereco"
        keysym "K_RETURN"
        advance until "Interior depois da chegada."
        assert eval _im_minutos_do_dia() == rw_ft_antes[0] + rw_ft_info["minutos"]
        advance until "A visita conserva"
        run Rollback()
        pause until screen "say"
        assert eval _im_minutos_do_dia() == rw_ft_antes[0] + rw_ft_info["minutos"]
        assert eval im_deslocamento_info({"poi": poi}) is None

    testcase skip_preserva_chegada_e_custo:
        $ _preferences.transitions = 2
        $ _preferences.skip_unseen = True
        $ rw_ft_poi = "favor_cine_foyer"
        $ rw_ft_info = im_deslocamento_info({"poi": rw_ft_poi})
        $ rw_ft_inicio = _im_minutos_do_dia()
        run Jump("rw_fachadas_skip")
        run Skip(fast=True)
        pause until screen "cenario_endereco"
        keysym "K_ESCAPE"
        advance until "Interior depois da chegada."
        run Skip(fast=True)
        pause until screen "choice"
        assert eval _im_minutos_do_dia() == rw_ft_inicio + rw_ft_info["minutos"]
        assert eval not rw_audio_in_transit
        assert eval "exterior" not in rw_audio_background()
