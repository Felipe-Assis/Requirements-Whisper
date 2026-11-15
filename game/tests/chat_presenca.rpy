# Status e envio do chat seguem a presença real do contato (contato conhecido e
# disponibilidade), em modo roteirizado e remoto. O modo remoto não prova
# presença. O backend é substituído por um falso: nenhum teste usa a rede.
init python:
    import threading as _rw_threading

    class _RwBackendFalso(object):
        """Substitui requests.post: registra o envio e fica pendente até ser liberado.

        Fica fora do store: assinar o store com outra função entraria no log de
        rollback e quebraria o save. Nenhum envio sai para a rede."""
        def __init__(self):
            self.chamadas = []
            self.liberar = _rw_threading.Event()
            self.original = requests.post

        def post(self, url, json=None, timeout=None):
            self.chamadas.append(json["message"] if json else None)
            self.liberar.wait(20)
            raise RuntimeError("backend falso: sem resposta")

    def rw_backend_falso_ligar():
        falso = _RwBackendFalso()
        renpy._rw_backend_falso = falso
        requests.post = falso.post
        return falso

    def rw_backend_falso_desligar():
        falso = getattr(renpy, "_rw_backend_falso", None)
        if falso is not None:
            requests.post = falso.original
            falso.liberar.set()
            del renpy._rw_backend_falso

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
        $ renpy._rw_chat_envios = rw_backend_falso_ligar()

    after testcase:
        python:
            rw_backend_falso_desligar()
            store.chat_remoto_ativado = False

    testcase roteirizado_indisponivel_diz_indisponivel_e_nao_oferece_assuntos:
        $ disponivel_developer_requirements = False
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        assert eval rw_chat_status() == "Indisponível agora"
        assert eval renpy.get_widget("chat_with_backend", "chat_assunto_apresentacao") is None

    testcase remoto_sem_disponibilidade_nao_anuncia_nem_envia:
        $ chat_remoto_ativado = True
        $ disponivel_developer_requirements = False
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        assert eval rw_chat_status() == "Indisponível agora"
        assert eval renpy.get_widget("chat_with_backend", "chat_input") is None
        $ user_input = "Oi, tem um minuto?"
        pause 0.3
        keysym "K_RETURN"
        pause 0.2
        assert eval not is_waiting and renpy._rw_chat_envios.chamadas == [] and chat_history == []

    testcase remoto_disponivel_mostra_disponivel_e_envia_uma_vez:
        $ chat_remoto_ativado = True
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        assert eval rw_chat_status() == "Disponível agora"
        assert eval renpy.get_widget("chat_with_backend", "chat_input") is not None
        $ user_input = "Oi, tem um minuto?"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval is_waiting and len(chat_history) == 1
        assert eval renpy._rw_chat_envios.chamadas == ["Oi, tem um minuto?"]

    testcase contato_fica_indisponivel_com_pedido_pendente_sem_softlock:
        $ chat_remoto_ativado = True
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        $ user_input = "Pergunta pendente"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval is_waiting
        $ disponivel_developer_requirements = False
        pause 0.3
        assert eval rw_chat_status() == "Indisponível agora"
        assert eval renpy.get_widget("chat_with_backend", "chat_usar_local") is not None
        click id "chat_usar_local"
        pause 0.3
        assert eval not is_waiting and len(chat_history) == 2
        click id "chat_fechar"
        advance until "Fim do chat."

    testcase troca_de_contato_durante_pedido_descarta_a_resposta_tardia:
        $ chat_remoto_ativado = True
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        $ user_input = "Pergunta antes da troca"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        $ rw_pedido = _chat_runtime.request
        $ chat_abrir("developer_coding")
        $ amigo_selecionado = "developer_coding"
        $ process_respostas(["Resposta tardia"], rw_pedido)
        $ drain_pending_response()
        assert eval not is_waiting
        assert eval all("tardia" not in msg for _a, msg in chat_historicos.get("developer_requirements", []))
        assert eval all("tardia" not in msg for _a, msg in chat_historicos.get("developer_coding", []))

    testcase carregar_com_pedido_pendente_volta_ao_modo_roteirizado_sem_travar:
        $ chat_remoto_ativado = True
        run Call("rw_chat_presenca", "developer_requirements")
        advance until screen "chat_with_backend"
        $ user_input = "Pergunta ao salvar"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval is_waiting
        run FileSave("chat-presenca-teste", confirm=False)
        run FileLoad("chat-presenca-teste", confirm=False)
        pause until screen "chat_with_backend"
        assert eval not is_waiting and not chat_remoto_ativado
        assert eval rw_chat_status() == "Disponível agora"
        assert eval renpy.get_widget("chat_with_backend", "chat_input") is None
        $ disponivel_developer_requirements = False
        pause 0.3
        assert eval rw_chat_status() == "Indisponível agora"
        click id "chat_fechar"
        advance until "Fim do chat."
