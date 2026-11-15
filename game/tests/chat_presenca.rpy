# Presenca, respostas roteirizadas e compatibilidade de saves antigos.
init python:
    def rw_chat_status():
        w = renpy.get_widget("chat_with_backend", "chat_status_contato")
        return w.text[0] if w is not None else None

label rw_chat_presenca(cid):
    $ amigo_selecionado = cid
    call chat_amigo
    "Fim do chat."
    return

testsuite chat_presenca:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ contato_developer_requirements = True
        $ contato_developer_coding = True
        $ disponivel_developer_requirements = True
        $ disponivel_developer_coding = True

    after testcase:
        python hide:
            if hasattr(renpy, "_rw_chat_presenca_salvo"):
                del renpy._rw_chat_presenca_salvo

    testcase roteirizado_indisponivel_diz_indisponivel_e_nao_oferece_assuntos:
        $ disponivel_developer_requirements = False
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        assert eval rw_chat_status() == "Indisponível agora"
        assert eval renpy.get_widget("chat_with_backend", "chat_assunto_apresentacao") is None

    testcase flag_antiga_nao_ativa_entrada_livre:
        $ chat_remoto_ativado = True
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        assert eval renpy.get_widget("chat_with_backend", "chat_input") is None
        assert eval renpy.get_widget("chat_with_backend", "chat_assunto_apresentacao") is not None
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        assert eval len(chat_history) == 2 and not is_waiting

    testcase troca_de_contato_nao_transfere_resposta_pendente:
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        $ chat_roteiro_escolher("developer_requirements", "apresentacao")
        $ rw_pedido = chat_roteiro_pendente("developer_requirements")
        $ chat_abrir("developer_coding")
        $ amigo_selecionado = "developer_coding"
        assert eval not chat_roteiro_entregar("developer_requirements", rw_pedido)
        assert eval chat_history == [] and not is_waiting

    testcase carregar_estado_antigo_preserva_conversa_sem_travar:
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        $ renpy._rw_chat_presenca_salvo = list(chat_history)
        $ chat_remoto_ativado = True
        $ is_waiting = True
        $ pending_response = ["resposta antiga"]
        run FileSave("chat-presenca-teste", confirm=False)
        run FileLoad("chat-presenca-teste", confirm=False)
        pause until screen "chat_with_backend"
        assert eval not is_waiting and not chat_remoto_ativado and pending_response is None
        assert eval chat_history == renpy._rw_chat_presenca_salvo
        assert eval renpy.get_widget("chat_with_backend", "chat_input") is None
