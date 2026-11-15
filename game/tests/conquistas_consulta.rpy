# As capturas usam estado de teste e cenas reais, nunca o save da pessoa autora.
init python:
    def rw_conquistas_estado():
        flags = {a["var"]: getattr(store, a["var"], False)
                 for a in route_achievements() + conquistas_extra() if "var" in a}
        return deepcopy((inventario, flags, favores_aceitos, aprendizagem, registros,
                         chosen_job, im_minutos, energia_diaria, energia_semana,
                         game_hour, game_minute))


testsuite conquistas_consulta:
    before testcase:
        python hide:
            renpy._rw_conquistas_prefs = (persistent.texto_maior, _preferences.transitions, _preferences.text_cps)
            _preferences.transitions = 0
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ player_name = "Ana"
        $ item_notebook = True

    after testcase:
        run Hide("notebook_registros")
        python hide:
            persistent.texto_maior, _preferences.transitions, _preferences.text_cps = renpy._rw_conquistas_prefs
            del renpy._rw_conquistas_prefs

    testcase abas_vazias_normal_e_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        assert eval notebook_conquistas() == [] and favores_lista_dados() == []
        $ rw_estado_antes = rw_conquistas_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_conquistas"
        pause until "Conquistas desta partida"
        pause 0.3
        screenshot rw_insp.cap("notebook_conquistas_vazio", maior)
        assert eval notebook_conquistas() == []
        click id "notebook_aba_favores"
        pause until "Você ainda não combinou nenhum favor."
        pause 0.3
        screenshot rw_insp.cap("notebook_favores_vazio", maior)
        keysym "K_PAGEDOWN"
        keysym "K_n"
        assert not screen "notebook_registros"
        assert eval rw_conquistas_estado() == rw_estado_antes
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        keysym "K_ESCAPE"
        assert not screen "notebook_registros"
        assert eval rw_conquistas_estado() == rw_estado_antes

    testcase consultas_apos_escolhas_reais_pela_mochila:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("scene_17_tarde_estudos_tecnicos")
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Deve ser objetivo, mensurável e validável."
        advance until screen "choice"
        click "Revisão do código por um colega para identificar melhorias e evitar bugs."
        advance until screen "choice"
        click "Prefiro avançar para as próximas tarefas."
        advance until screen "choice"
        assert eval [a["id"] for a in notebook_conquistas()] == ["medalha_estudioso"]
        $ im_semana_atual = 3
        $ im_local = "joice_campus"
        run Jump("rw_favor_joice_cena")
        advance until screen "choice"
        click "Continuar a conversa"
        pause until screen "choice"
        click "Oferecer ajuda para anotar os movimentos"
        advance until "Fim do encontro de teste."
        pause until not screen "favor_aceito_aviso"
        assert eval [f["id"] for f in favores_lista_dados()] == ["concurso_joice"]
        $ rw_estado_antes = rw_conquistas_estado()
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        click id "inv_notebook"
        pause until screen "notebook_registros"
        click id "notebook_aba_conquistas"
        pause until "Medalha de Estudo"
        pause 0.3
        screenshot rw_insp.cap("notebook_conquistas_obtida", maior)
        click id "notebook_aba_favores"
        pause until "Bonita quando se move"
        pause 0.3
        screenshot rw_insp.cap("notebook_favores_aceito", maior)
        keysym "K_PAGEDOWN"
        keysym "K_ESCAPE"
        pause 0.2
        assert not screen "notebook_registros"
        assert screen "say"
        assert eval rw_conquistas_estado() == rw_estado_antes
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        click id "inv_notebook"
        pause until screen "notebook_registros"
        keysym "K_n"
        pause 0.2
        assert not screen "notebook_registros"
        assert eval rw_conquistas_estado() == rw_estado_antes
