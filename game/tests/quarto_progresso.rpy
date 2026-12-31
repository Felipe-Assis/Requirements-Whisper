label rw_quarto_mural:
    $ cg_retirar(animar=False)
    hide screen quarto_ambiente
    if time_period() == "noite":
        scene bg quarto_noite
    else:
        scene bg quarto_manha
    "O que ficou registrado no meu percurso."
    "O quarto conserva apenas o que aconteceu."
    return

testsuite quarto_progresso:
    enabled False
    before testcase:
        python hide:
            renpy._rw_quarto_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_quarto_prefs
            del renpy._rw_quarto_prefs

    testcase abertura_coleta_hover_sem_conquista:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        assert eval quarto_mural_progresso() == []
        move pos (258, 640)
        pause 0.3
        assert eval renpy.get_screen("quarto_objetos").scope["foco"] == "celular"
        screenshot rw_insp.cap("quarto_celular_hover", maior)
        move pos (700, 500)
        pause 0.2
        assert eval renpy.get_screen("quarto_objetos").scope["foco"] == ""
        click id "quarto_obj_celular"
        advance until screen "choice"
        click "Levantar a lista"
        advance until screen "choice"
        click "Apontar o celular"
        advance until screen "quarto_objetos"
        move pos (1700, 580)
        pause 0.3
        assert eval renpy.get_screen("quarto_objetos").scope["foco"] == "notebook"
        screenshot rw_insp.cap("quarto_notebook_hover", maior)
        click id "quarto_obj_notebook"
        advance until screen "curriculo_inicial"
        assert eval item_notebook and item_celular and item_caneta and item_bloco_de_notas
        assert eval quarto_mural_progresso() == []

    testcase marco_entrega_lembrancas_persistem:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter hora = [8, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = rota
        $ set_time(hora, 0)
        $ im_semana_atual = 8
        $ registros = set()
        $ projeto_entregas = {}
        assert eval quarto_mural_progresso() == []
        $ registros.add({"saude": "saude_reg_inspecao", "startup": "st_reg_metricas", "corporativo": "co_reg_transicao"}[rota])
        assert eval len(quarto_mural_progresso()) == 1
        $ projeto_entregas = {rota: {"revisao": 2}}
        $ favor_iniciar("varal_chuva")
        $ favor_iniciar("campus_avesso")
        $ favor_entregar("varal_chuva", "varal_impressao")
        $ favor_item_destino("varal_impressao", "quarto")
        $ favor_entregar("campus_avesso", "campus_suporte_fotos")
        $ favor_item_destino("campus_suporte_fotos", "quarto")
        $ rw_quarto_antes = (game_hour, game_minute, energia_diaria, deepcopy(favores_itens))
        run Jump("rw_quarto_mural")
        advance until "O que ficou registrado"
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.3
        assert eval len(quarto_mural_progresso()) == 2 and len(favor_quarto_desenho()) == 2
        assert eval favor_quarto_visivel() and renpy.get_screen("favores_quarto_ambiente") is not None
        screenshot rw_insp.cap("mural_" + rota + "_h" + str(hora), maior)
        run FileSave("mural", page="quarto", confirm=False)
        $ registros = set()
        $ projeto_entregas = {}
        run FileLoad("mural", page="quarto", confirm=False)
        pause until screen "say"
        assert eval len(quarto_mural_progresso()) == 2
        assert eval rw_quarto_antes == (game_hour, game_minute, energia_diaria, favores_itens)
