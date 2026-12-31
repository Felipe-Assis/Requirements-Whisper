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

    after testcase:
        if eval hasattr(renpy, "_evo_traducao"):
            $ renpy.game.script.translator.strings["english"].translations = renpy._evo_traducao
            $ del renpy._evo_traducao
            run Language(None)

    testcase cabecalho_ingles:
        # Tradução temporária, independente da extração por lote.
        python hide:
            ingles = renpy.game.script.translator.strings["english"]
            renpy._evo_traducao = ingles.translations
            ingles.translations = ingles.translations.copy()
            ingles.translations["{empresa} · conversa com {nome}"] = "{empresa} · chat with {nome}"
        run Language("english")
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("evo_cabecalho_en")
        assert eval chat_contexto_resumo() == "GranaGo · chat with " + __(AMIGOS_DATA["st_mentora"]["name"])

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

    testcase empresa_sem_assunto:
        $ chosen_job = "corporativo"
        $ amigo_selecionado = "co_mentora"
        assert eval chat_contexto_resumo() == "Grupo Vértice · conversa com " + AMIGOS_DATA["co_mentora"]["name"]
        $ chosen_job = "saude"
        $ amigo_selecionado = "developer_requirements"
        assert eval chat_contexto_resumo() == "ISR-UG · conversa com " + AMIGOS_DATA["developer_requirements"]["name"]

    testcase joice:
        $ agenda_entrar_semana(7)
        run Call("namoro_apoio_entrega")
        advance until screen "choice"
        click "Como você sabe?"
        pause until eval len(conversa_mensagens("joice")) == 2
        run Rollback()
        pause until screen "choice"
        assert eval not conversa_mensagens("joice")
        click "Estou com medo de dar errado."
        pause until eval len(conversa_mensagens("joice")) == 2
        run FileSave("evo-joice", slot=True, confirm=False)
        advance until eval len(conversa_mensagens("joice")) == 3
        run FileLoad("evo-joice", slot=True, confirm=False)
        pause until eval len(conversa_mensagens("joice")) == 2
        advance until eval len(conversa_mensagens("joice")) == 4
        assert eval [m["autor"] for m in rw_conversas["joice"]] == ["joice", "user", "joice", "joice"]
        assert eval chat_historicos["joice"][1] == ("user", "Estou com medo de dar errado.")
        assert eval conversa_nao_lidas("joice") == 0
        $ conversa_entregar("joice", "foto", "joice", "O desenho", foto="ilustracao")
        assert eval conversa_nao_lidas("joice") == 1
        $ chat_abrir("joice")
        assert eval conversa_nao_lidas("joice") == 0
        assert eval chat_history[-1] == ("assistant", "O desenho")
        $ conversa_entregar("joice", "resposta", "joice", "Chegou?")
        $ evo_notebook = conversa_ler("joice")
        assert eval len(evo_notebook) == 6 and conversa_nao_lidas("joice") == 0
        $ chat_abrir("joice")
        assert eval len(chat_history) == 6 and chat_history[-1][1] == evo_notebook[-1]["texto"]

    testcase grupo:
        $ conversa_entregar("grupo", "foto", "joice", "Café", foto="mesa")
        $ conversa_entregar("grupo", "audio", "st_mobile", "Já vou!", citacao="foto", audio="recado")
        $ conversa_entregar("grupo", "ok", "user", "Até já!")
        assert eval not conversa_entregar("grupo", "foto", "joice", "Outra foto")
        assert eval not conversa_entregar("grupo", "x", "user", "Qual?", citacao="ausente")
        assert eval conversa_nao_lidas("grupo") == 2 and "grupo" not in chat_historicos
        run FileSave("evo-grupo", slot=True, confirm=False)
        $ conversa_ler("grupo")
        assert eval not conversa_nao_lidas("grupo")
        run FileLoad("evo-grupo", slot=True, confirm=False)
        pause until eval conversa_nao_lidas("grupo") == 2
        $ evo_conversa_grupo = conversa_ler("grupo")
        assert eval len(evo_conversa_grupo) == 3 and evo_conversa_grupo[0]["foto"] == "mesa"
        assert eval evo_conversa_grupo[1]["citacao"] == "foto" and evo_conversa_grupo[1]["autor"] == "st_mobile"
        assert eval evo_conversa_grupo[1]["audio"] == "recado" and evo_conversa_grupo[1]["texto"] == "Já vou!"
        assert eval not conversa_entregar("grupo", "audio", "st_mobile", "Já vou!")
        assert eval conversa_ler("grupo") == evo_conversa_grupo and not conversa_nao_lidas("grupo")
        $ conversa_entregar("joice", "foto", "joice", "Outro café")
        run FileSave("evo-lido", slot=True, confirm=False)
        $ conversa_ler("joice")
        run FileLoad("evo-lido", slot=True, confirm=False)
        pause until eval conversa_nao_lidas("joice") == 1
        assert eval not conversa_nao_lidas("grupo")

    testcase resposta_pendente:
        $ amizade_st_mentora = 0
        $ chat_abrir("st_mentora")
        $ chat_roteiro_escolher("st_mentora", "apresentacao")
        $ chat_roteiro_entregar("st_mentora", chat_roteiro_pendente("st_mentora"))
        $ chat_roteiro_escolher("st_mentora", "apresentacao", "continuar")
        $ renpy._evo_timer = chat_roteiro_pendente("st_mentora")
        run FileSave("evo-antes", slot=True, confirm=False)
        $ chat_abrir("joice")
        assert eval not chat_roteiro_entregar("st_mentora", renpy._evo_timer)
        run FileLoad("evo-antes", slot=True, confirm=False)
        pause until eval chat_contato_ativo == "st_mentora"
        $ disponivel_st_mentora = False
        assert eval not chat_roteiro_entregar("st_mentora", renpy._evo_timer)
        assert eval len(conversa_ler("st_mentora")) == 3 and amizade_st_mentora == 0
        $ disponivel_st_mentora = True
        $ chat_roteiro_entregar("st_mentora", chat_roteiro_pendente("st_mentora"))
        assert eval not chat_roteiro_entregar("st_mentora", renpy._evo_timer)
        assert eval not chat_roteiro_entregar("st_mentora", renpy._evo_timer)
        run FileSave("evo-depois", slot=True, confirm=False)
        $ amizade_st_mentora = 0
        run FileLoad("evo-depois", slot=True, confirm=False)
        pause until eval amizade_st_mentora == 1
        assert eval not chat_roteiro_entregar("st_mentora", renpy._evo_timer)
        assert eval len(conversa_ler("st_mentora")) == len(chat_history) == 4 and amizade_st_mentora == 1
        $ del renpy._evo_timer

    testcase voltar_e_refazer:
        $ amizade_st_mentora = 0
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente("st_mentora")
        click id "chat_escolha_continuar"
        pause until eval amizade_st_mentora == 1
        assert eval len(conversa_mensagens("st_mentora")) == 4
        run Rollback()
        pause until not screen "chat_with_backend"
        assert eval not conversa_mensagens("st_mentora") and not rw_conversas_lidas and not amizade_st_mentora
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente("st_mentora")
        click id "chat_escolha_continuar"
        pause until eval not chat_roteiro_pendente("st_mentora")
        assert eval len(conversa_mensagens("st_mentora")) == 4 and amizade_st_mentora == 1
