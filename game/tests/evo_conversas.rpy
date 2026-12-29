testsuite evo_conversas:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ amigo_selecionado = "st_mentora"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True

    testcase cabecalho:
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("evo_cabecalho")
        assert eval chat_contexto_resumo() == "GranaGo · conversa com " + AMIGOS_DATA["st_mentora"]["name"]
        $ registrar("st_reg_elicitacao")
        assert eval "Da queixa ao requisito" in chat_contexto_resumo()
        $ chosen_job = "corporativo"
        assert eval "GranaGo" not in chat_contexto_resumo() and "Da queixa" not in chat_contexto_resumo()

        assert eval not chat_mode_status
        $ chosen_job = "startup"
        click id "chat_assunto_apresentacao"
        assert eval not chat_mode_status
        run FileSave("evo-cabecalho", slot=True, confirm=False)
        $ chat_mode_status = "antigo"
        run FileLoad("evo-cabecalho", slot=True, confirm=False)
        pause until screen "chat_with_backend"
        assert eval not chat_mode_status and "Da queixa ao requisito" in chat_contexto_resumo()
