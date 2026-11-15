# Regressões do feedback, executadas somente em snapshot com saves sintéticos.
label rw_feedback_cena:
    scene bg quarto_noite
    "Cena de feedback."
    "Fim da cena de feedback."
    return

label rw_feedback_amizade_rollback:
    "Antes do ganho."
    $ add_friendship_point("st_mentora", 1)
    "Depois do ganho."
    "Fim do ganho."
    return

label rw_feedback_remota:
    call mensagem_recebida_entrada("st_mentora")
    show st_mentora portrait at retrato_remoto
    st_mentora "Mensagem depois do sinal de entrada."
    hide st_mentora
    "Fim da mensagem remota."
    return

label rw_feedback_resumo:
    call screen im_resumo(1)
    "Depois do resumo."
    return

testsuite celular_feedback:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._feedback_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps)
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_feedback_cena")
        pause until "Cena de feedback."
        $ hud_avisos_limpar()

    after testcase:
        $ persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps = renpy._feedback_prefs
        $ chat_fechar()
        $ hud_avisos_limpar()

    testcase dois_ganhos_preservam_totais_distintos:
        $ amizade_st_mentora = 0
        $ HUD_TEMPO = 5.0
        $ add_friendship_point("st_mentora", 1)
        $ add_friendship_point("st_mentora", 1)
        pause 0.3
        assert eval amizade_st_mentora == 2
        assert eval len([a for a in hud_fila.itens if a["tipo"] == "amizade"]) == 2
        assert eval [a["total"] for a in hud_fila.itens if a["tipo"] == "amizade"] == ["1", "2"]
        assert eval AMIZADE_EVENTOS.count(hud_ouvinte_amizade) == 1
        screenshot rw_insp.cap("amizade_dois_ganhos")
        $ HUD_TEMPO = 1.0

    testcase resumo_pausa_avisos_sem_consumir_fila:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ im_semana_atual = 1
        $ im_local = "bandejao"
        $ energia_semana = 8
        $ im_registro_bloco(1)
        $ energia_ganhar(1, "foi para casa mais cedo")
        $ rw_resumo_ids = [a["id"] for a in hud_fila.itens]
        run Call("rw_feedback_resumo")
        pause until screen "im_resumo"
        assert eval hud_avisos_esperam()
        assert eval renpy.get_widget("hud_avisos", "hud_avisos_coluna") is None
        pause 4.0
        assert eval [a["id"] for a in hud_fila.itens] == rw_resumo_ids
        assert eval energia_semana == 9
        screenshot rw_insp.cap("resumo_sem_aviso", maior)
        click id "im_resumo_continuar"
        pause until "Depois do resumo."
        assert eval not hud_avisos_esperam()
        pause 0.4
        assert eval [a["id"] for a in hud_fila.itens] == rw_resumo_ids
        assert eval renpy.get_widget("hud_avisos", "hud_avisos_coluna") is not None
        screenshot rw_insp.cap("resumo_aviso_retomado", maior)

    testcase resposta_local_nao_chega_no_clique:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ amigo_selecionado = "st_mentora"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ chat_historicos = dict()
        $ chat_roteiro_progresso = dict()
        $ chat_amizade_dada = set()
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        assert eval len(chat_history) == 1
        pause 0.3
        assert eval len(chat_history) == 1 and not is_waiting
        screenshot rw_insp.cap("celular_digitando", maior)
        pause 1.2
        assert eval len(chat_history) == 2
        click id "chat_escolha_continuar"
        assert eval len(chat_history) == 3
        pause 1.2
        assert eval len(chat_history) == 4
        screenshot rw_insp.cap("celular_resposta", maior)
        keysym "K_ESCAPE"

    testcase entrada_remota_antes_do_retrato:
        parameter efeitos = [False, True]
        $ persistent.texto_maior = not efeitos
        $ persistent.vida_movimento = efeitos
        $ _preferences.transitions = 2 if efeitos else 0
        $ RW_AUDIO_LOG[:] = []
        $ rw_throttle_zerar()
        run Jump("rw_feedback_remota")
        pause until screen "mensagem_recebida_aviso"
        assert eval not mensagem_remetente_remoto("st_mentora")
        assert eval hud_movimento() == efeitos
        screenshot rw_insp.cap("entrada_remota" + ("_movimento" if efeitos else "_estatica"))
        pause until "Mensagem depois do sinal de entrada."
        # O runner pode reconhecer o say antes de o checkpoint estar pronto.
        pause 0.3
        assert not screen "mensagem_recebida_aviso"
        assert eval rw_toques() == 1
        run FileSave("feedback-remota", confirm=False)
        run FileLoad("feedback-remota", confirm=False)
        pause until "Mensagem depois do sinal de entrada."
        assert eval rw_toques() == 1

    testcase pendente_salva_fecha_reabre_sem_duplicar:
        $ chosen_job = "startup"
        $ amigo_selecionado = "st_mentora"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ chat_historicos = dict()
        $ chat_roteiro_progresso = dict()
        $ chat_amizade_dada = set()
        $ amizade_st_mentora = 0
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval len(chat_history) == 2
        click id "chat_escolha_continuar"
        assert eval len(chat_history) == 3 and amizade_st_mentora == 0
        run FileSave("feedback-pendente", confirm=False)
        run FileLoad("feedback-pendente", confirm=False)
        pause until screen "chat_with_backend"
        assert eval len(chat_history) == 3 and amizade_st_mentora == 0
        keysym "K_ESCAPE"
        pause until not screen "chat_with_backend"
        $ contato_st_mobile = True
        $ disponivel_st_mobile = True
        $ chat_abrir("st_mobile")
        assert eval chat_history == [] and chat_roteiro_pendente("st_mentora")
        assert eval not chat_roteiro_entregar("st_mentora", chat_roteiro_pendente("st_mentora"))
        $ amigo_selecionado = "st_mentora"
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause until eval len(chat_history) == 4
        assert eval amizade_st_mentora == 1
        assert eval not chat_roteiro_entregar("st_mentora", None)
        assert eval not chat_roteiro_escolher("st_mentora", "apresentacao", "continuar")
        keysym "K_ESCAPE"

    testcase rollback_nao_deixa_aviso_da_linha_abandonada:
        $ amizade_st_mentora = 1
        $ HUD_TEMPO = 10.0
        run Jump("rw_feedback_amizade_rollback")
        pause until "Antes do ganho."
        click pos (960, 900)
        pause until "Depois do ganho."
        assert eval amizade_st_mentora == 2 and len(hud_fila.itens) == 1
        run Rollback()
        pause until "Antes do ganho."
        assert eval amizade_st_mentora == 1
        click pos (960, 900)
        pause until "Depois do ganho."
        pause 0.3
        screenshot rw_insp.cap("amizade_rollback_reexecucao")
        assert eval amizade_st_mentora == 2
        assert eval len(hud_fila.itens) <= 1
        $ HUD_TEMPO = 1.0
