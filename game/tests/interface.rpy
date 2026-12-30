# Chat offline, perfil, acessibilidade e resumo do epílogo.
default rw_interface_escolha = None

label rw_teste_menu_longo:
    $ rw_interface_escolha = None
    python:
        rw_interface_escolha = renpy.display_menu([
            (_("Revisar o requisito e conferir o resultado com a pessoa responsável pelo pedido, antes de assumir uma nova entrega."), "revisar"),
            (_("Conversar com a equipe sobre dependências e riscos, deixando a decisão registrada para a próxima reunião."), "conversar"),
            (_("Voltar ao documento para comparar o requisito com o critério de aceitação e com o teste disponível."), "comparar"),
            (_("Guardar as dúvidas no notebook e retomar a revisão quando a pessoa responsável estiver disponível."), "guardar"),
        ])
    "Fim do teste de menu longo."
    return

testsuite interface:
    before testcase:
        python hide:
            renpy._rw_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_prefs
            del renpy._rw_prefs

    testcase chat_offline_sem_rede:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ amigo_selecionado = "st_mentora"
        run Jump("chat_amigo")
        advance until screen "chat_with_backend"
        # O chat padrão é roteirizado: a pessoa escolhe o assunto, sem rede nem campo de texto.
        assert eval not chat_remoto_ativado
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.2
        assert eval len(chat_history) == 2 and chat_history[0][0] == "user" and chat_history[0][1]
        assert eval chat_history[1][0] == "assistant" and chat_history[1][1]
        assert eval not is_waiting and pending_response is None
        click "Fechar"
        pause 0.2
        assert not screen "chat_with_backend"

    testcase nome_vazio_vira_alex:
        run Start()
        # A coleta modal exige clique antes de continuar até o nome.
        advance until screen "quarto_objetos"
        click id "quarto_obj_notebook"
        advance until eval item_notebook and renpy.get_screen("quarto_objetos") is not None and renpy.get_screen("quarto_objetos").scope["alvo"] == "celular"
        click id "quarto_obj_celular"
        advance until screen "curriculo_inicial"
        click id "curriculo_genero_Feminino"
        click id "curriculo_continuar"
        advance until eval player_gender == "Feminino"
        assert eval player_name == "Alex"
        assert eval player_age == ""

    testcase nome_sem_tags:
        run Start()
        advance until screen "quarto_objetos"
        click id "quarto_obj_notebook"
        advance until eval item_notebook and renpy.get_screen("quarto_objetos") is not None and renpy.get_screen("quarto_objetos").scope["alvo"] == "celular"
        click id "quarto_obj_celular"
        advance until screen "curriculo_inicial"
        type "Ana [x]\\"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until eval player_gender == "Outro"
        assert eval player_name == "Ana x"

    testcase preferencias_acessibilidade:
        run ShowMenu("preferences")
        pause until screen "preferences"
        pause until "Português"
        run SetField(persistent, "texto_maior", False)
        click id "pref_texto_maior"
        assert eval persistent.texto_maior
        run SetField(_preferences, "text_cps", 40)
        click id "pref_texto_instantaneo"
        assert eval _preferences.text_cps == 0
        run SetField(_preferences, "transitions", 2)
        click id "pref_pagina_imagem"
        click id "pref_transicoes_nao"
        assert eval _preferences.transitions == 0
        keysym "K_ESCAPE"
        pause 0.2
        assert not screen "preferences"

    testcase texto_maior_em_falas_e_escolhas:
        $ persistent.texto_maior = True
        run Start()
        pause until screen "say"
        assert eval texto_maior_ativo()
        run Jump("rw_teste_menu_longo")
        advance until screen "choice"
        assert eval renpy.get_widget("choice", "choice_scroll") is not None
        keysym "K_DOWN"
        keysym "K_RETURN"
        pause 0.2
        assert eval rw_interface_escolha in ("revisar", "conversar", "comparar", "guardar")

    testcase resumo_do_epilogo:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ registrar("saude_reg_ciclo")
        $ decisao("rw_d1", True)
        $ inventario.append("medalha_estudioso")
        run Jump("scene_epilogo_conquistas_final")
        advance until screen "choice"
        click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        assert eval projeto_avaliar("saude")["status"] == "nao_avaliado"
        # O resumo é consulta do notebook no quarto final.
        click id "epi_notebook"
        pause until screen "epilogo_painel"
        click id "epi_resumo"
        pause until screen "resumo_rota"
        click id "retro_avancar"
        pause 0.1
        click id "retro_avancar"
        pause until eval renpy.get_widget("resumo_rota", "resumo_registros") is not None
        assert eval "1 de 8" in renpy.get_widget("resumo_rota", "resumo_registros").text[0]
        assert eval [a["id"] for a in route_achievements() if achievement_unlocked(a)] == ["medalha_estudioso"]
        keysym "K_PAGEDOWN"
        click id "resumo_continuar"
        pause 0.2
        assert not screen "resumo_rota"
