# Frente H: releitura de contato indisponível pela lista do celular, tela de
# saves em português e nota do resumo final sobre decisões com orientação.

default rw_h_marca = ""

label rw_h_contatos:
    call screen contacts_screen
    "Depois dos contatos."
    return

testsuite retomada_interface:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ contato_st_techlead = True
        $ contato_st_mobile = True
        $ set_available("all")

    testcase indisponivel_com_historico_abre_so_para_ler:
        $ chat_abrir("st_mentora")
        $ chat_roteiro_escolher("st_mentora", "apresentacao")
        $ chat_roteiro_entregar("st_mentora", chat_roteiro_pendente("st_mentora"))
        $ chat_roteiro_escolher("st_mentora", "apresentacao", "continuar")
        $ rw_h_pendente = chat_roteiro_pendente("st_mentora")
        $ rw_h_mensagens = list(chat_history)
        $ chat_fechar()
        # Mentora e tech lead estão na sala; só a mobile pode receber mensagem.
        $ set_available("st_mobile")
        $ rw_h_antes = (game_hour, game_minute, get_friendship_point("st_mentora"))
        run Jump("rw_h_contatos")
        pause until screen "contacts_screen"
        pause 0.5
        screenshot rw_insp.cap("h_contatos_releitura")
        assert eval renpy.get_widget("contacts_screen", "contato_reler_st_mentora") is not None
        # Sem conversa salva, o cartão indisponível continua sem ação.
        assert eval renpy.get_widget("contacts_screen", "contato_reler_st_techlead") is None
        assert eval renpy.get_widget("contacts_screen", "contato_st_techlead").action is None
        click id "contato_st_mentora"
        advance until screen "chat_with_backend"
        assert eval chat_contato_ativo == "st_mentora" and chat_history == rw_h_mensagens
        assert eval renpy.get_widget("chat_with_backend", "chat_escolhas_rolagem") is None
        # O timer da resposta não dispara durante a releitura.
        pause 1.2
        assert eval chat_history == rw_h_mensagens
        click id "chat_fechar"
        advance until "Depois dos contatos."
        assert eval (game_hour, game_minute, get_friendship_point("st_mentora")) == rw_h_antes
        assert eval chat_historicos["st_mentora"] == rw_h_mensagens
        $ set_available("st_mentora")
        assert eval chat_roteiro_pendente("st_mentora") == rw_h_pendente

    testcase tela_de_saves_em_portugues:
        $ rw_h_marca = "no slot"
        $ save_name = "Semana 3 · GranaGo"
        # O save guarda o ponto de rollback da fala; isto inclui as mudanças acima.
        $ renpy.retain_after_load()
        run FileSave("6", page="9", confirm=False)
        $ rw_h_marca = "depois do save"
        assert eval FileSaveName("6", page="9") == "Semana 3 · GranaGo"
        pause 0.3
        assert eval __import__("re").search(r"\d\d/\d\d/\d{4}, \d\d:\d\d$", FileTime("6", page="9", format=__("{#file_time}%d/%m/%Y, %H:%M")))
        $ persistent._file_page = "1"
        run ShowMenu("load")
        pause until screen "load"
        pause 1.0
        screenshot rw_insp.cap("h_carregar_pagina")
        click id "pagina_automaticos"
        pause 0.2
        assert eval persistent._file_page == "auto"
        $ persistent._file_page = "9"
        $ renpy.restart_interaction()
        pause 0.5
        screenshot rw_insp.cap("h_carregar_slot")
        # Pela tela, como a pessoa faria: tocar no slot e responder à confirmação.
        click id "slot_6"
        click id "partida_continuar"
        pause until screen "confirm"
        assert eval renpy.get_screen("confirm").scope["message"] == layout.LOADING
        pause 0.5
        screenshot rw_insp.cap("h_confirmar_carregar")
        click "Não"
        pause 0.2
        assert not screen "confirm"
        assert eval rw_h_marca == "depois do save"
        # "Onde eu parei" ligado, como vem no jogo.
        $ persistent.rw_retomada_ativa = True
        click id "slot_6"
        click id "partida_continuar"
        pause until screen "confirm"
        click "Sim"
        pause until eval rw_h_marca == "no slot"
        pause until eval renpy.get_widget("retomada_resumo", "retomada_continuar") is not None
        click id "retomada_continuar"
        pause until eval retomada_volta.dados is None
        pause until screen "say"
        assert eval not renpy.get_screen("load")
        $ persistent._file_page = "1"
        $ renpy.unlink_save("9-6")

    testcase resumo_explica_orientacao:
        parameter apoio = [False, True]
        $ aprendizagem.clear()
        if eval apoio:
            $ aprendizagem_orientar("st_d17_token")
        $ st_decidir("st_d17_token", True)
        $ st_decidir("st_d17_exclusao", True)
        $ st_checar_conquistas()
        assert eval st_conq_guardiao == (not apoio)
        run Show("resumo_rota", inicio="numeros")
        pause until screen "resumo_rota"
        pause 1.0
        assert eval (renpy.get_widget("resumo_rota", "resumo_nota_apoio") is not None) == apoio
        screenshot rw_insp.cap("h_resumo_apoio" if apoio else "h_resumo_sem_apoio")
        run Hide("resumo_rota")
