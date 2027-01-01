testsuite chat_roteiro:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_roteiro_maior = persistent.texto_maior
            renpy._rw_roteiro_cps = _preferences.text_cps
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # O DSL de testes não transforma literais em containers reversíveis.
        $ chat_roteiro_progresso = dict()
        $ chat_historicos = dict()
        $ chat_history = list()
        $ chat_remoto_ativado = False
        $ im_semana_atual = 1

    after testcase:
        $ persistent.texto_maior = renpy._rw_roteiro_maior
        $ _preferences.text_cps = renpy._rw_roteiro_cps
        $ chat_fechar()

    testcase cadastro_47_e_comuns_fora_da_equipe:
        assert eval len(AMIGOS_DATA) == 48
        assert eval set(CHAT_ROTEIROS) == set(AMIGOS_DATA)
        assert eval all(renpy.loadable(d["portrait"]) for d in AMIGOS_DATA.values())
        assert eval all(cid not in route_team() for cid in CONTATOS_CIDADE)
        assert eval AMIGOS_DATA["favor_malu"]["name"] == NOME_FAVOR_MALU

    testcase conhecer_sem_trocar_numero:
        $ contato_favor_nina = False
        $ chat_conhecer("favor_nina")
        assert eval chat_pessoa_conhecida("favor_nina")
        assert eval chat_contato_pode_trocar("favor_nina")
        assert eval not contato_favor_nina and not chat_roteiro_assuntos("favor_nina")
        $ add_contact("favor_nina")
        assert eval not chat_contato_pode_trocar("favor_nina")
        assert eval "favor_nina" in chat_contatos_ordem()

    testcase teclado_abre_novo_no_sem_recompensa_repetida:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = rota
        $ amigo_selecionado = route_team()[0]
        $ setattr(store, "contato_" + amigo_selecionado, True)
        $ setattr(store, "disponivel_" + amigo_selecionado, True)
        $ rw_chat_afinidade = get_friendship_point(amigo_selecionado)
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        screenshot rw_insp.cap("chat_roteiro_" + rota, maior)
        assert eval not chat_remoto_ativado
        assert eval get_friendship_point(amigo_selecionado) == rw_chat_afinidade
        # A execução oculta precisa entregar foco à janela antes do teclado.
        click pos (800, 400)
        run Function(renpy.set_focus, "chat_with_backend", "chat_assunto_apresentacao")
        pause 0.1
        keysym "K_RETURN"
        pause until eval len(chat_history) == 2 and not chat_roteiro_pendente(amigo_selecionado)
        assert eval len(chat_history) == 2 and chat_roteiro_opcoes(amigo_selecionado)
        click id "chat_escolha_continuar"
        pause until eval len(chat_history) == 4 and not chat_roteiro_pendente(amigo_selecionado)
        assert eval len(chat_history) == 4
        assert eval get_friendship_point(amigo_selecionado) == min(10, rw_chat_afinidade + 1)
        assert eval not chat_roteiro_escolher(amigo_selecionado, "apresentacao", "continuar")
        click id "chat_assunto_semana_1"
        pause until eval len(chat_history) == 6 and not chat_roteiro_pendente(amigo_selecionado)
        click id "chat_escolha_continuar"
        pause until eval len(chat_history) == 8 and not chat_roteiro_pendente(amigo_selecionado)
        assert eval len(chat_history) == 8
        assert eval get_friendship_point(amigo_selecionado) == min(10, rw_chat_afinidade + 1)
        keysym "K_ESCAPE"
        assert not screen "chat_with_backend"

    testcase teclado_rola_historico_com_respostas_abertas:
        $ persistent.texto_maior = True
        $ chosen_job = "saude"
        $ amigo_selecionado = "developer_requirements"
        $ contato_developer_requirements = True
        $ disponivel_developer_requirements = True
        $ chat_historicos[amigo_selecionado] = [("assistant", "Mensagem anterior %d." % n) for n in range(12)]
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval renpy.get_widget("chat_with_backend", "chat_escolha_continuar") is not None
        $ rw_chat_total = len(chat_history)
        assert eval renpy.get_screen_variable("chat_adj", screen="chat_with_backend").value == renpy.get_screen_variable("chat_adj", screen="chat_with_backend").range > 0
        run Function(renpy.set_focus, "chat_with_backend", "chat_escolha_continuar")
        pause 0.1
        keysym "K_PAGEUP"
        pause 0.1
        assert eval renpy.get_screen_variable("chat_adj", screen="chat_with_backend").value < renpy.get_screen_variable("chat_adj", screen="chat_with_backend").range
        keysym "K_PAGEUP"
        keysym "K_PAGEUP"
        # No toque os balões são maiores, e a mesma conversa pede mais páginas.
        if eval renpy.variant("touch"):
            keysym "K_PAGEUP"
            keysym "K_PAGEUP"
            keysym "K_PAGEUP"
        pause 0.1
        assert eval renpy.get_screen_variable("chat_adj", screen="chat_with_backend").value == 0
        keysym "K_PAGEDOWN"
        pause 0.1
        assert eval renpy.get_screen_variable("chat_adj", screen="chat_with_backend").value > 0
        assert eval len(chat_history) == rw_chat_total
        keysym "K_RETURN"
        pause until eval len(chat_history) == rw_chat_total + 2
        keysym "K_ESCAPE"
        assert not screen "chat_with_backend"

    testcase continuar_segue_e_encerrar_se_despede:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ im_semana_atual = 8
        $ amigo_selecionado = "st_mobile"
        $ contato_st_mobile = True
        $ disponivel_st_mobile = True
        $ chat_roteiro_progresso["st_mobile"] = {"concluidos": {"apresentacao"}, "atual": None}
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        # Continuar responde do jeito da pessoa e a lista de assuntos volta.
        click id "chat_assunto_despedida"
        pause until eval chat_roteiro_opcoes("st_mobile")
        assert "vou cobrar esse trocadilho"
        click id "chat_escolha_continuar"
        pause until eval len(chat_history) == 4 and not chat_roteiro_pendente("st_mobile")
        assert eval "trocadilho" in chat_history[-1][1]
        assert eval chat_roteiro_assuntos("st_mobile")
        # Encerrar é tchau: nenhum assunto novo até abrir de novo.
        click id "chat_assunto_semana_8"
        pause until eval chat_roteiro_opcoes("st_mobile")
        click id "chat_escolha_encerrar"
        pause until eval len(chat_history) == 8 and not chat_roteiro_pendente("st_mobile")
        pause 0.2
        assert id "chat_despedida"
        assert eval not chat_roteiro_assuntos("st_mobile")
        screenshot rw_insp.cap("chat_despedida", maior)
        keysym "K_ESCAPE"
        pause until not screen "chat_with_backend"
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        assert eval chat_roteiro_assuntos("st_mobile")
        keysym "K_ESCAPE"

    testcase robo_no_papo_so_depois_da_brincadeira:
        $ chosen_job = "saude"
        $ im_semana_atual = 8
        $ contato_favor_aline = contato_favor_bento = True
        $ disponivel_favor_aline = disponivel_favor_bento = True
        $ chat_roteiro_progresso = {cid: {"concluidos": {"apresentacao"}, "atual": None} for cid in ("favor_aline", "favor_bento")}
        $ favor_escolher("robo", "convite", "recusado")
        assert eval not any(a.get("favor") == "robo" for cid in ("favor_aline", "favor_bento") for a in chat_roteiro_assuntos(cid, limite=None))
        $ favor_aceitar("robo")
        $ favor_escolher("robo", "convite", "aceito")
        $ favor_retornar("robo", "preparar")
        assert eval any(a.get("favor") == "robo" for a in chat_roteiro_assuntos("favor_aline"))
        assert eval not any(a.get("favor") == "robo" for a in chat_roteiro_assuntos("favor_bento", limite=None))
        $ favor_retornar("robo", "retorno")
        assert eval any(a.get("favor") == "robo" for a in chat_roteiro_assuntos("favor_bento"))

    testcase semana_avancada_nao_inventa_favor:
        $ chosen_job = "startup"
        $ amigo_selecionado = "favor_nina"
        $ contato_favor_nina = True
        $ disponivel_favor_nina = True
        $ im_semana_atual = 8
        $ chat_abrir("favor_nina")
        $ chat_roteiro_escolher("favor_nina", "apresentacao")
        $ chat_roteiro_entregar(chat_contato_ativo, chat_roteiro_pendente(chat_contato_ativo))
        $ chat_roteiro_escolher("favor_nina", "apresentacao", "continuar")
        $ chat_roteiro_entregar(chat_contato_ativo, chat_roteiro_pendente(chat_contato_ativo))
        assert eval "retomada" not in [a["id"] for a in chat_roteiro_assuntos("favor_nina", limite=None)]
        $ chat_atualizar_disponibilidade_cidade(["favor_nina"])
        assert eval not chat_roteiro_assuntos("favor_nina")
        assert eval not chat_roteiro_escolher("favor_nina", "pessoal_1")

    testcase rollback_reverte_historico_no_e_afinidade_juntos:
        $ chosen_job = "startup"
        $ amigo_selecionado = "st_mentora"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ chat_amizade_dada = set()
        # O valor de referência do teste precisa sobreviver ao rollback do store.
        $ renpy._rw_chat_afinidade_antes_do_rollback = get_friendship_point("st_mentora")
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(amigo_selecionado)
        click id "chat_escolha_continuar"
        pause until eval len(chat_history) == 4 and not chat_roteiro_pendente(amigo_selecionado)
        assert eval len(chat_history) == 4
        assert eval "apresentacao" in chat_roteiro_progresso["st_mentora"]["concluidos"]
        assert eval get_friendship_point("st_mentora") == min(10, renpy._rw_chat_afinidade_antes_do_rollback + 1)
        run Rollback()
        pause until not screen "chat_with_backend"
        pause until screen "say"
        assert eval chat_history == []
        assert eval "apresentacao" not in chat_roteiro_progresso.get("st_mentora", {}).get("concluidos", set())
        assert eval get_friendship_point("st_mentora") == renpy._rw_chat_afinidade_antes_do_rollback
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(amigo_selecionado)
        click id "chat_escolha_continuar"
        pause until eval len(chat_history) == 4 and not chat_roteiro_pendente(amigo_selecionado)
        assert eval len(chat_history) == 4
        assert eval get_friendship_point("st_mentora") == min(10, renpy._rw_chat_afinidade_antes_do_rollback + 1)
        keysym "K_ESCAPE"
