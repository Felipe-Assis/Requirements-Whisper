# Integração da folha usada pela Prova; só a confirmação entrega uma resposta.
label rw_pc_prova:
    call favor_historia_prova("evento")
    $ rw_pc_retorno = _return
    "Fim da Prova de confirmação."
    return

label rw_pc_mostra:
    call favor_historia_mostra("preparar")
    "Fim da Mostra de confirmação."
    return

testsuite prova_confirmacao:
    before testcase:
        python hide:
            renpy._rw_pc_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        run Function(add_contact, "favor_helena")
        run Function(favor_iniciar, "prova")

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_pc_prefs
        $ del renpy._rw_pc_prefs
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "favor_banco")
        run Hide("informacoes_mostra")

    testcase duas_respostas_manuais_previa_desfazer_confirmar:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_pc_prova")
        advance until screen "prova_questao"
        click id "favor_opcao_0"
        screenshot rw_insp.cap("prova_manual_selecao", maior)
        assert eval renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        assert eval "três" in renpy.get_widget("prova_questao", "favor_previa").text[0]
        assert eval favor_historia_valor("prova", "resposta_1") is None
        click id "favor_desfazer"
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        run Function(renpy.set_focus, "prova_questao", "favor_opcao_1")
        keysym "K_RETURN"
        assert eval "verificação" in renpy.get_widget("prova_questao", "favor_previa").text[0]
        run Function(renpy.set_focus, "prova_questao", "favor_confirmar")
        keysym "K_RETURN"
        advance until eval renpy.get_screen("prova_questao") and "Questão 2" in renpy.get_screen("prova_questao").scope["titulo"]
        assert eval favor_historia_valor("prova", "resposta_1") == "registro"
        click id "favor_opcao_1"
        screenshot rw_insp.cap("prova_hipotese_manual", maior)
        assert eval "Suponho" in renpy.get_widget("prova_questao", "favor_previa").text[0]
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("prova", "resposta_2") == "hipotese"
        assert eval favor_historia_valor("prova", "nota_original") is None
        click "Entregar estas respostas"
        advance until "Fim da Prova de confirmação."
        assert eval favor_historia_valor("prova", "nota_original") == 8

    testcase orientacao_nao_seleciona_nem_entrega_e_aceita_alternativa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_pc_prova")
        advance until screen "prova_questao"
        run Function(renpy.set_focus, "prova_questao", "prova_resolver")
        keysym "K_RETURN"
        pause .1
        assert screen "prova_questao"
        screenshot rw_insp.cap("prova_orientacao_1", maior)
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        assert eval favor_historia_valor("prova", "resposta_1") is None
        python hide:
            import renpy.pygame as pygame
            for repeticao in range(3):
                pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, scancode=pygame.K_RETURN, unicode="\r", mod=0, repeat=True, test=True))
            pygame.event.post(pygame.event.Event(pygame.KEYUP, key=pygame.K_RETURN, scancode=pygame.K_RETURN, mod=0, repeat=False, test=True))
        pause .2
        assert screen "prova_questao"
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        click id "favor_opcao_0"
        click id "prova_resolver"
        assert eval renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        screenshot rw_insp.cap("prova_orientada_selecionada", maior)
        click id "favor_confirmar"
        advance until eval renpy.get_screen("prova_questao") and "Questão 2" in renpy.get_screen("prova_questao").scope["titulo"]
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        click id "prova_resolver"
        assert screen "prova_questao"
        screenshot rw_insp.cap("prova_orientacao_2", maior)
        assert eval favor_historia_valor("prova", "resposta_2") is None
        click id "favor_opcao_1"
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("prova", "resposta_1") == "registro_verificacao"
        assert eval favor_historia_valor("prova", "resposta_2") == "hipotese"
        assert eval favor_historia_valor("prova", "nota_original") is None
        click "Entregar estas respostas"
        advance until "Fim da Prova de confirmação."
        assert eval favor_historia_valor("prova", "nota_original") == 10

    testcase escape_e_carga_nao_entregam_rascunho:
        run Jump("rw_pc_prova")
        advance until screen "prova_questao"
        click id "favor_opcao_0"
        run FileSave("rw_pc_prova", confirm=False)
        click id "prova_resolver"
        click id "favor_opcao_2"
        run FileLoad("rw_pc_prova", confirm=False)
        pause until screen "prova_questao"
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        assert eval favor_historia_valor("prova", "resposta_1") is None
        click id "favor_opcao_1"
        keysym "K_ESCAPE"
        advance until "Fim da Prova de confirmação."
        assert eval rw_pc_retorno is False
        assert eval favor_historia_valor("prova", "interrompida") is True
        assert eval favor_historia_valor("prova", "resposta_1") is None
        assert eval favor_historia_valor("prova", "nota_original") is None

    testcase rollback_reabre_questao_sem_reaplicar_resposta:
        run Jump("rw_pc_prova")
        advance until screen "prova_questao"
        click id "favor_opcao_1"
        click id "favor_confirmar"
        advance until eval renpy.get_screen("prova_questao") and "Questão 2" in renpy.get_screen("prova_questao").scope["titulo"]
        run Rollback(force=True)
        pause until screen "prova_questao"
        assert eval "Questão 1" in renpy.get_screen("prova_questao").scope["titulo"]
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        assert eval favor_historia_valor("prova", "resposta_1") is None

    testcase mostra_chamada_direta_conserva_previa_e_cancelamento:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_pc_mostra")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "choice"
        click "Ajudar a montar a mesa do grupo"
        advance until screen "favor_folha"
        click id "favor_opcao_2"
        assert eval renpy.get_widget("favor_folha", "favor_confirmar", base=True).is_sensitive()
        screenshot rw_insp.cap("mostra_previa_direta", maior)
        click id "favor_desfazer"
        assert eval not renpy.get_widget("favor_folha", "favor_confirmar", base=True).is_sensitive()
        click id "favor_opcao_1"
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("mostra", "ordem") == "tentativa"
