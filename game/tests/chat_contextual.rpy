testsuite chat_contextual:
    before testcase:
        python hide:
            renpy._rw_chat_prefs = (persistent.texto_maior, _preferences.text_cps)
            persistent.texto_maior = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ amigo_selecionado = "st_mentora"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ contato_st_mobile = True
        $ disponivel_st_mobile = True

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps = renpy._rw_chat_prefs
            del renpy._rw_chat_prefs
            if hasattr(renpy, "_rw_chat_salvo"):
                del renpy._rw_chat_salvo

    testcase historico_reabre_sem_misturar_contatos:
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.2
        $ rw_chat_primeira = list(chat_history)
        assert eval len(chat_historicos["st_mentora"]) == 2
        click id "chat_fechar"
        assert not screen "chat_with_backend"
        $ amigo_selecionado = "st_mobile"
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        assert eval chat_history == []
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.2
        assert eval len(chat_historicos["st_mobile"]) == 2
        click id "chat_fechar"
        $ amigo_selecionado = "st_mentora"
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        assert eval chat_history == rw_chat_primeira
        assert eval not is_waiting and pending_response is None
        keysym "K_ESCAPE"
        assert not screen "chat_with_backend"

    testcase contexto_e_save_load_com_texto_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ registrar("st_reg_mvp")
        $ rw_chat_inicial = chat_resposta_local("st_mentora", "O que revisar?")
        $ registrar("st_reg_elicitacao")
        assert eval rw_chat_inicial != chat_resposta_local("st_mentora", "O que revisar?")
        assert eval "Da queixa ao requisito" in chat_contexto_resumo()
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.2
        $ renpy._rw_chat_salvo = list(chat_history)
        assert eval len(renpy._rw_chat_salvo) == 2
        run FileSave("rw_chat_contextual", confirm=False)
        pause 0.3
        $ chat_historicos.clear()
        $ chat_history = []
        $ is_waiting = True
        run FileLoad("rw_chat_contextual", confirm=False)
        pause until eval chat_history == renpy._rw_chat_salvo
        assert eval chat_historicos["st_mentora"] == renpy._rw_chat_salvo
        assert eval not is_waiting and pending_response is None and not chat_request_token
        assert screen "chat_with_backend"
        assert eval chat_roteiro_opcoes("st_mentora")
        click id "chat_escolha_continuar"
        pause until eval len(chat_history) == 4 and not chat_roteiro_pendente(chat_contato_ativo)
        assert eval len(chat_history) == 4
        assert eval not chat_roteiro_escolher("st_mentora", "apresentacao", "continuar")
        keysym "K_ESCAPE"
        assert not screen "chat_with_backend"

    testcase marco_explicito_e_conhecimento_do_contato:
        $ registros = set()
        $ im_semana_atual = 8
        assert eval chat_contexto_publico("st_mentora")["fatos"] == []
        $ registrar("st_reg_elicitacao")
        assert eval chat_contexto_publico("st_mentora")["marco"] == "st_reg_elicitacao"
        $ contato_st_mobile = True
        assert eval chat_contexto_publico("st_mobile")["fatos"] == []
        assert eval chat_contexto_publico("co_mentora")["fatos"] == []
        $ contato_st_mentora = False
        assert eval chat_contexto_publico("st_mentora")["fatos"] == []

    testcase bia_despedida_na_segunda_e_no_intervalo:
        $ contato_st_estudante = True
        $ set_available("st_estudante")
        $ chat_roteiro_progresso["st_estudante"] = {"concluidos": {"apresentacao"}, "atual": None}
        $ registros = set(r["id"] for r in route_records())
        $ im_feitas = {"startup": {7: {"concluida": True}}}
        $ agenda_entrar_semana(7)
        assert eval "despedida" not in [a["id"] for a in chat_roteiro_assuntos("st_estudante")]
        $ agenda_entrar_semana(8)
        assert eval "despedida" in [a["id"] for a in chat_roteiro_assuntos("st_estudante")]
        $ im_semana_atual = 8
        assert eval "despedida" in [a["id"] for a in chat_roteiro_assuntos("st_estudante")]

    testcase historico_presencial_adia_resposta_e_amizade:
        $ chat_abrir("st_mentora")
        $ chat_roteiro_escolher("st_mentora", "apresentacao")
        $ chat_roteiro_entregar("st_mentora", chat_roteiro_pendente("st_mentora"))
        $ chat_roteiro_escolher("st_mentora", "apresentacao", "continuar")
        $ rw_entrega = chat_roteiro_pendente("st_mentora")
        assert eval rw_entrega and rw_entrega["amizade"]
        $ rw_mensagens = list(chat_history)
        $ rw_antes = (game_hour, game_minute, get_friendship_point("st_mentora"))
        $ chat_fechar()
        $ set_available("st_mobile")
        assert eval not chat_roteiro_acessivel("st_mentora") and bool(chat_historicos.get("st_mentora"))
        assert eval not chat_historicos.get("st_mobile")
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        assert eval chat_history == rw_mensagens and not chat_roteiro_pendente("st_mentora")
        assert eval not chat_roteiro_assuntos("st_mentora") and not chat_roteiro_opcoes("st_mentora")
        assert eval not chat_roteiro_escolher("st_mentora", "semana_1")
        # O timer normal entrega em um segundo. Reabrir só para ler não o arma.
        pause 1.2
        assert eval chat_history == rw_mensagens
        click id "chat_fechar"
        assert not screen "chat_with_backend"
        assert eval chat_historicos["st_mentora"] == rw_mensagens
        assert eval (game_hour, game_minute, get_friendship_point("st_mentora")) == rw_antes
        $ set_available("st_mentora")
        assert eval chat_roteiro_pendente("st_mentora") == rw_entrega
        $ chat_roteiro_entregar("st_mentora", rw_entrega)
        assert eval len(chat_history) == len(rw_mensagens) + 1
        assert eval get_friendship_point("st_mentora") == min(10, rw_antes[2] + 1)
        assert eval not chat_roteiro_entregar("st_mentora", rw_entrega)

    testcase acordo_confirmado_nao_vira_reserva_nova:
        $ agenda_semanas = {"startup": {2: {"reservas": {"quinta": "aula"}, "acordo": {"terca": "grupo"}, "realizadas": {}, "pedido_quinta": True}}}
        $ rw_chat_antes = dict(agenda_semanas["startup"][2]["acordo"])
        assert eval chat_contexto_publico("st_mentora")["compromissos"] == [{"semana": 2, "noites": {"terca": "grupo"}}]
        $ rw_chat_resposta = chat_resposta_local("st_mentora", "Como ficou a agenda?")
        assert eval "confirmado" in rw_chat_resposta and "curso aberto" not in rw_chat_resposta
        assert eval agenda_semanas["startup"][2]["acordo"] == rw_chat_antes
        assert eval chat_contexto_publico("st_mobile")["compromissos"] == []

    testcase tags_completas_e_incompletas_sao_texto_literal:
        $ texto = "{b}oi{/b} [player_name] {color"
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        # Históricos anteriores e respostas futuras permanecem texto literal.
        $ chat_guardar(amigo_selecionado, "user", texto)
        # A entrega roteirizada atualiza a tela; esta injeção de teste também.
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("chat_with_backend", "chat_mensagem_0") is not None
        assert eval renpy.get_widget("chat_with_backend", "chat_mensagem_0").text[0] == texto.replace("{", "{{")
        $ chat_guardar(amigo_selecionado, "assistant", texto)
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("chat_with_backend", "chat_mensagem_1") is not None
        assert eval renpy.get_widget("chat_with_backend", "chat_mensagem_1").text[0] == texto.replace("{", "{{")
        keysym "K_ESCAPE"
        assert not screen "chat_with_backend"

    testcase fechar_limpa_estado_antigo_sem_alterar_historico:
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        $ rw_chat_local = list(chat_history)
        $ is_waiting = True
        $ pending_response = ["Resposta antiga"]
        $ chat_request_token = "pedido_antigo"
        $ chat_fechar()
        assert eval not is_waiting and pending_response is None and not chat_request_token
        assert eval chat_history == rw_chat_local
        keysym "K_ESCAPE"
        assert not screen "chat_with_backend"
