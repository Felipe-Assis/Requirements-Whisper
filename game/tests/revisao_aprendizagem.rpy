# Regressões dos achados da revisão independente da frente Sol.
label rw_review_oficina:
    if chosen_job == "saude":
        call sa_oficina_cadastro
    elif chosen_job == "startup":
        call st_oficina_exclusao
    else:
        call co_oficina_resolucao
    "Fim da oficina revisada."
    return

label rw_review_destaque:
    $ rw_review_confirmacoes = 0
    menu (tipo="trabalho" if rw_review_tipado else None, questao="rw_review_visual"):
        "Uma opção sem evidência":
            pass
        "Resultado verificável" (ajuda=True, orientacao=_("Um resultado observável permite conferir se o comportamento atende ao pedido, em vez de depender apenas de opinião.")):
            pass
        "Outra solução defensável" (ajuda=rw_review_multiplas, orientacao=_("Esta alternativa atende ao mesmo objetivo com outra sequência; compare seu custo e seu resultado antes de confirmar.")):
            pass
    $ rw_review_confirmacoes += 1
    menu (tipo="trabalho" if rw_review_tipado else None, questao="rw_review_visual"):
        "Uma opção sem evidência":
            pass
        "Resultado verificável" (ajuda=True):
            pass
    "Fim dos menus de destaque."
    return

init python in rw_sol_review:
    eventos = []

    def sem_guia_opcional(consultar):
        def sem_guia(nome, *args, **kwargs):
            if nome == "tutorial_rever_botao":
                return False
            return consultar(nome, *args, **kwargs)
        return sem_guia

    def feedback(evento):
        eventos.append(evento)

    def texto(widget):
        return "".join(parte for parte in widget.text if isinstance(parte, str))

    def gravar(nome, dados):
        import os
        import json
        pasta = os.environ.get("RW_SOL_REVIEW_DIR")
        if pasta:
            dados = dict(dados, pid=os.getpid())
            with open(os.path.join(pasta, nome + ".json"), "w", encoding="utf-8") as stream:
                json.dump(dados, stream, ensure_ascii=False, indent=2)

testsuite revisao_aprendizagem:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 35
            renpy._rw_review_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy._rw_review_feedback = getattr(store, "rw_audio_feedback", None)
            renpy._rw_review_has_screen = renpy.has_screen
            renpy._rw_review_guia_registrado = renpy.has_screen("tutorial_rever_botao")
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        # Também restaura em falhas; a definição real da tela nunca sai do registro.
        $ renpy.has_screen = renpy._rw_review_has_screen
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_review_prefs
        python hide:
            if renpy._rw_review_feedback is not None:
                store.rw_audio_feedback = renpy._rw_review_feedback
            elif hasattr(store, "rw_audio_feedback"):
                del store.rw_audio_feedback

    testcase feedback_exige_nova_submissao_apos_reentrada:
        $ rw_sol_review.eventos = []
        $ rw_audio_feedback = rw_sol_review.feedback
        $ decisao("rw_review_audio", False)
        pause 1.2
        $ decisao("rw_review_audio", False)
        $ decisao("rw_review_audio", True)
        assert eval rw_sol_review.eventos == ["revisar"]
        $ aprendizagem_submeter("rw_review_audio")
        $ decisao("rw_review_audio", True)
        $ decisao("rw_review_audio", True)
        assert eval rw_sol_review.eventos == ["revisar", "adequado"] and aprendizagem["rw_review_audio"] is False
        assert eval decisao_adequada("rw_review_audio")

    testcase saude_negociacao_orienta_dois_custos_e_preserva_acordo:
        parameter acordo = ["base_primeiro", "investigar_agora"]
        parameter maior = [False, True]
        $ chosen_job = "saude"
        $ persistent.texto_maior = maior
        run Jump("scene_14_discussao_arquitetura")
        advance until screen "choice"
        click id "choice_opcao_0"
        pause until not screen "choice"
        # A ficha apagada, no intervalo, também tem escolha.
        advance until screen "choice"
        click "Procurar a ficha no histórico, com o filtro de ativos desligado."
        pause until not screen "choice"
        advance until screen "choice"
        assert eval renpy.get_screen("choice").scope["questao"] == "saude_negociacao_escopo"
        click id "choice_resolver"
        $ rw_review_motivos = [item.kwargs["orientacao"] for item in menu_ajudas(renpy.get_screen("choice").scope["items"])]
        assert eval len(rw_review_motivos) == 2 and rw_review_motivos[0] != rw_review_motivos[1]
        assert eval "investigar a integração agora" in rw_review_motivos[1].lower() and "adiar" in rw_review_motivos[1].lower()
        assert eval "saude_negociacao_escopo" not in aprendizagem and s14_acordo_escopo == ""
        run Function(renpy.get_widget("choice", "choice_scroll").yadjustment.change, renpy.get_widget("choice", "choice_scroll").yadjustment.range)
        pause 0.1
        screenshot rw_insp.cap("review2_saude_negociacao_motivos_" + acordo, maior)
        run Function(renpy.get_widget("choice", "choice_scroll").yadjustment.change, 0)
        if eval acordo == "base_primeiro":
            click id "choice_opcao_2"
        else:
            click id "choice_opcao_3"
        advance until screen "choice"
        assert eval s14_acordo_escopo == "" and decisao_adequada("saude_negociacao_escopo") and aprendizagem["saude_negociacao_escopo"] is False
        click "Confirmar o acordo com os dois."
        advance until "Tá anotado o que muda e o que vem"
        assert eval s14_acordo_escopo == acordo

    testcase preferencias_funcionam_com_guia_opcional:
        parameter menu_inicial = [False, True]
        parameter maior = [False, True]
        parameter simular_ausencia = [False, True]
        $ persistent.texto_maior = maior
        $ renpy._rw_review_preferencias = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.fala_destaque, persistent.vida_movimento, dict(_preferences.volumes), dict(_preferences.mute))
        if eval simular_ausencia:
            $ renpy.has_screen = rw_sol_review.sem_guia_opcional(renpy._rw_review_has_screen)
        assert eval renpy.has_screen("tutorial_rever_botao") == (renpy._rw_review_guia_registrado and not simular_ausencia)
        assert eval renpy.has_screen("preferences") and renpy._rw_review_has_screen("tutorial_rever_botao") == renpy._rw_review_guia_registrado
        if eval menu_inicial:
            run MainMenu(confirm=False)
            pause until screen "main_menu"
        run ShowMenu("preferences", pagina="salvar")
        pause until screen "preferences"
        if eval renpy._rw_review_guia_registrado and not simular_ausencia:
            assert eval renpy.get_widget("preferences", "pref_rever_guia", base=True) is not None
            assert eval renpy.get_widget("preferences", "pref_rever_guia", base=True).is_sensitive() == (not menu_inicial)
            if not eval menu_inicial:
                $ renpy._rw_review_partida = (game_hour, game_minute, energia_diaria, dict(aprendizagem), set(registros))
                click id "pref_rever_guia"
                pause until screen "tutorial_passo"
                assert eval renpy.get_screen("tutorial_passo").scope["rever"]
                keysym "K_ESCAPE"
                pause until screen "preferences"
                assert not screen "tutorial_passo"
                assert eval renpy._rw_review_partida == (game_hour, game_minute, energia_diaria, dict(aprendizagem), set(registros))
                assert eval renpy._rw_review_preferencias == (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.fala_destaque, persistent.vida_movimento, dict(_preferences.volumes), dict(_preferences.mute))
        else:
            assert eval renpy.get_widget("preferences", "pref_rever_guia", base=True) is None
        click id "pref_pagina_texto"
        if eval maior:
            click id "pref_texto_maior_nao"
            pause until eval not persistent.texto_maior
            click id "pref_texto_maior"
        else:
            click id "pref_texto_maior"
            pause until eval persistent.texto_maior
            click id "pref_texto_maior_nao"
        pause until eval persistent.texto_maior == maior
        $ renpy._rw_review_transicoes = _preferences.transitions
        click id "pref_pagina_imagem"
        click id ("pref_transicoes_nao" if renpy._rw_review_transicoes else "pref_transicoes")
        pause until eval _preferences.transitions != renpy._rw_review_transicoes
        click id ("pref_transicoes" if renpy._rw_review_transicoes else "pref_transicoes_nao")
        pause until eval _preferences.transitions == renpy._rw_review_transicoes
        assert eval renpy._rw_review_preferencias == (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.fala_destaque, persistent.vida_movimento, dict(_preferences.volumes), dict(_preferences.mute))
        keysym "K_ESCAPE"
        if eval menu_inicial:
            pause until screen "main_menu"
        else:
            pause until screen "say"
        $ renpy.has_screen = renpy._rw_review_has_screen
        assert eval renpy.has_screen is renpy._rw_review_has_screen and renpy.has_screen("tutorial_rever_botao") == renpy._rw_review_guia_registrado
        assert eval renpy._rw_review_preferencias == (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.fala_destaque, persistent.vida_movimento, dict(_preferences.volumes), dict(_preferences.mute))

    testcase destaque_nao_depende_do_foco_e_nao_vaza_para_menu_seguinte:
        parameter tipado = [False, True]
        parameter maior = [False, True]
        parameter multiplas = [False, True]
        $ rw_review_tipado, rw_review_multiplas = tipado, multiplas
        $ persistent.texto_maior = maior
        run Jump("rw_review_destaque")
        advance until screen "choice"
        click id "choice_resolver"
        assert eval rw_review_confirmacoes == 0 and "rw_review_visual" not in aprendizagem
        assert eval "{color=" in rw_sol_review.texto(renpy.get_widget("choice", "choice_texto_1"))
        assert eval "{b}" in rw_sol_review.texto(renpy.get_widget("choice", "choice_texto_1"))
        assert eval ("{color=" in rw_sol_review.texto(renpy.get_widget("choice", "choice_texto_2"))) == multiplas
        run Function(renpy.set_focus, "choice", "choice_opcao_0")
        pause 0.1
        screenshot rw_insp.cap("review_destaque_outro_foco_" + str(tipado) + "_" + str(multiplas), maior)
        assert eval "{color=" in rw_sol_review.texto(renpy.get_widget("choice", "choice_texto_1"))
        run Function(renpy.set_focus, "choice", "choice_opcao_1")
        pause 0.1
        screenshot rw_insp.cap("review_destaque_foco_" + str(tipado) + "_" + str(multiplas), maior)
        click id "choice_opcao_1"
        pause until eval rw_review_confirmacoes == 1
        pause until screen "choice"
        assert eval "rw_review_visual" in aprendizagem_apoios
        assert eval not renpy.get_screen("choice").scope["orientada"]
        assert eval "{color=" not in rw_sol_review.texto(renpy.get_widget("choice", "choice_texto_1"))
        click id "choice_opcao_1"
        advance until "Fim dos menus de destaque."

    testcase destaque_real_no_legado_com_foco_em_outra_alternativa:
        parameter maior = [False, True]
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = maior
        run Jump("co_02_ciclo_legado")
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "co_doc_ciclo_legado"
        pause until "Ciclo do sistema legado"
        pause until "1. Entender o que já existe"
        pause until "7. Operar e aprender"
        assert eval "co_ok_manutencao" not in aprendizagem
        keysym "K_ESCAPE"
        advance until screen "choice"
        click id "choice_resolver"
        run Function(renpy.set_focus, "choice", "choice_opcao_0")
        pause 0.1
        assert eval "co_ok_manutencao" not in aprendizagem
        assert eval "{color=#f2c14e}" in rw_sol_review.texto(renpy.get_widget("choice", "choice_texto_1"))
        screenshot rw_insp.cap("review_destaque_sgc_outro_foco", maior)

    testcase entrevista_distingue_adequacao_e_autonomia:
        parameter caso = [(False, True), (True, True), (False, False), (True, False)]
        $ chosen_job = "saude"
        run Jump("scene_6_entrevista_stakeholders")
        advance until screen "choice"
        if eval caso[0]:
            click id "choice_resolver"
        if eval caso[1]:
            click "Como foi o último atendimento que ele atrapalhou?"
        else:
            click "Que função nova ajudaria mais no atendimento de vocês?"
        if eval caso[1]:
            advance until "Ih, semana passada mesmo!"
            assert not screen "choice"
        else:
            advance until screen "choice"
            assert eval renpy.get_screen("choice").scope["questao"] == "saude_d6_abertura"
        assert eval decisao_adequada("saude_d6_abertura") == caso[1]
        assert eval aprendizagem["saude_d6_abertura"] == (caso[1] and not caso[0])

    testcase conquista_foco_respeita_primeira_tentativa:
        parameter caso = ["sem_apoio", "apoio_antes", "apoio_depois", "erro_depois", "metrica_apoiada"]
        $ chosen_job = "startup"
        if eval caso == "apoio_antes":
            $ aprendizagem_orientar("st_d15_plano")
        $ planejamento_sel = [2, 3] if caso == "erro_depois" else [0, 1]
        $ planejamento_conferir("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS)
        $ st_registrar_plano(planejamentos["st_plano"]["primeira_cobertura"])
        if eval caso in ("apoio_depois", "erro_depois"):
            $ aprendizagem_orientar("st_d15_plano")
            $ planejamento_sel = [0, 1]
            $ planejamento_conferir("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS)
            $ st_registrar_plano(2)
        if eval caso == "metrica_apoiada":
            $ aprendizagem_orientar("st_d15_metrica")
        $ st_decidir("st_d15_metrica", True)
        $ st_checar_conquistas()
        assert eval st_conq_foco == (caso in ("sem_apoio", "apoio_depois"))
        assert eval planejamentos["st_plano"]["primeira_cobertura"] == (0 if caso == "erro_depois" else 2)
        assert eval planejamentos["st_plano"]["primeira_com_apoio"] == (caso == "apoio_antes")

    testcase guardiao_dos_dados_concorda_com_resumo:
        parameter apoios = [(), ("st_d17_token",), ("st_d17_exclusao",), ("st_d17_token", "st_d17_exclusao")]
        $ chosen_job = "startup"
        $ rw_decisoes_antes = resumo_decisoes()
        if eval "st_d17_token" in apoios:
            $ aprendizagem_orientar("st_d17_token")
        $ st_decidir("st_d17_token", True)
        if eval "st_d17_exclusao" in apoios:
            $ aprendizagem_orientar("st_d17_exclusao")
        $ st_decidir("st_d17_exclusao", True)
        $ st_checar_conquistas()
        assert eval st_d17_token and st_d17_exclusao
        assert eval resumo_decisoes() == (rw_decisoes_antes[0] + 2 - len(apoios), rw_decisoes_antes[1] + len(apoios))
        assert eval st_conq_guardiao == (not apoios)

    testcase guardiao_ja_concedido_no_save_permanece:
        $ chosen_job = "startup"
        $ st_conq_guardiao = True
        $ aprendizagem_orientar("st_d17_token")
        $ st_decidir("st_d17_token", True)
        $ st_decidir("st_d17_exclusao", True)
        $ st_checar_conquistas(final=True)
        assert eval st_conq_guardiao and not aprendizagem["st_d17_token"]

    testcase enter_mantido_nao_aplica_exemplo_de_oficina:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ pistas_usadas.add("saude_p_cpf")
        run Jump("rw_review_oficina")
        if eval rota == "saude":
            advance until screen "sa_oficina_cadastro_tela"
            $ rw_review_antes = (list(sa_cadastro_ordem), dict(sa_cadastro_resultados), dict(projeto_entregas))
            $ rw_review_screen, rw_review_ajudaid = "sa_oficina_cadastro_tela", "sa_cadastro_resolver"
        elif eval rota == "startup":
            advance until screen "st_gastos_tela"
            $ rw_review_antes = (st_oficina_gastos["revisao"], len(st_oficina_gastos["linhas"]), dict(projeto_entregas))
            $ rw_review_screen, rw_review_ajudaid = "st_gastos_tela", "st_gastos_resolver"
        else:
            advance until screen "co_oficina_farol"
            $ rw_review_antes = (dict(co_farol_evidencias), dict(projeto_entregas))
            $ rw_review_screen, rw_review_ajudaid = "co_oficina_farol", "co_farol_resolver"
        run Function(renpy.set_focus, rw_review_screen, rw_review_ajudaid)
        pause 0.1
        python hide:
            import renpy.pygame as pygame
            pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, scancode=pygame.K_RETURN, unicode="\r", mod=0, repeat=False, test=True))
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("review_oficina_teclado_" + rota, maior)
        python hide:
            import renpy.pygame as pygame
            for repeticao in range(4):
                pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, scancode=pygame.K_RETURN, unicode="\r", mod=0, repeat=True, test=True))
            pygame.event.post(pygame.event.Event(pygame.KEYUP, key=pygame.K_RETURN, scancode=pygame.K_RETURN, mod=0, repeat=False, test=True))
        pause 0.2
        if eval rota == "saude":
            assert eval rw_review_antes == (list(sa_cadastro_ordem), dict(sa_cadastro_resultados), dict(projeto_entregas))
            if not screen "aprendizagem_oficina_orientacao":
                click id "sa_cadastro_resolver"
        elif eval rota == "startup":
            assert eval rw_review_antes == (st_oficina_gastos["revisao"], len(st_oficina_gastos["linhas"]), dict(projeto_entregas))
            if not screen "aprendizagem_oficina_orientacao":
                click id "st_gastos_resolver"
        else:
            assert eval rw_review_antes == (dict(co_farol_evidencias), dict(projeto_entregas))
            if not screen "aprendizagem_oficina_orientacao":
                click id "co_farol_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        click id "oficina_orientacao_aplicar"
        if eval rota == "saude":
            advance until screen "sa_oficina_cadastro_tela"
            assert eval sa_cadastro_pronto()
        elif eval rota == "startup":
            pause until eval st_gastos_pronto()
        else:
            pause until eval co_farol_testes_prontos()

    testcase checklist_inicio_fim_e_resultado_fixo:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ escrita_atual = {"req": rw_insp.TEXTO_LONGO_REQ, "crit": rw_insp.TEXTO_LONGO_CRIT}
        $ escrita_marcas = [False, False, False, False]
        run Show("escrita_evidencias_tela")
        pause until screen "escrita_evidencias_tela"
        screenshot rw_insp.cap("review_evidencia_inicio", maior)
        keysym "K_PAGEDOWN"
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("review_evidencia_fim", maior)
        run Function(ui_manter_tela, escrita_conferir_associacao, 0, "A estudante")
        pause until eval renpy.get_screen("escrita_evidencias_tela").scope["retorno"]
        screenshot rw_insp.cap("review_evidencia_resultado", maior)
        assert eval escrita_marcas == [False, False, False, False]
        keysym "K_ESCAPE"
        pause until not screen "escrita_evidencias_tela"
        assert not screen "save"

# Duas execuções distintas do SDK, com o mesmo savedir sintético, exercitam
# restauração de slots anteriores e posteriores à orientação sem persistent.
testsuite revisao_apoio_salvar:
    enabled False
    testcase cria_slots_e_recarrega_anterior:
        run Start()
        pause until screen "say"
        run Jump("rw_teste_ajuda_menu")
        advance until screen "choice"
        run FileSave("rw_review_antes", confirm=False)
        pause 0.2
        click id "choice_resolver"
        assert eval "rw_ajuda" in aprendizagem_apoios
        run FileSave("rw_review_depois", confirm=False)
        pause 0.2
        run FileLoad("rw_review_antes", confirm=False)
        pause until screen "choice"
        assert eval "rw_ajuda" not in aprendizagem_apoios and "rw_ajuda" not in aprendizagem
        click "Uma resposta adequada"
        advance until "Fim do menu com ajuda."
        assert eval aprendizagem["rw_ajuda"] is True and decisao_adequada("rw_ajuda")
        $ rw_sol_review.gravar("save_anterior_mesmo_processo", {"apoio_restaurado": "rw_ajuda" in aprendizagem_apoios, "autonomia_no_slot_anterior": aprendizagem["rw_ajuda"]})

testsuite revisao_apoio_novo_processo:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval not aprendizagem_apoios

    testcase carrega_slot_e_isola_partida:
        parameter slot = ["antes", "depois"]
        if eval slot == "antes":
            run FileLoad("rw_review_antes", confirm=False)
        else:
            run FileLoad("rw_review_depois", confirm=False)
        pause until screen "choice"
        assert eval ("rw_ajuda" in aprendizagem_apoios) == (slot == "depois")
        assert eval renpy.get_screen("choice").scope["orientada"] == (slot == "depois")
        click "Uma resposta adequada"
        advance until "Fim do menu com ajuda."
        assert eval aprendizagem["rw_ajuda"] == (slot == "antes")
        $ rw_sol_review.gravar("save_" + slot + "_novo_processo", {"apoio_restaurado": "rw_ajuda" in aprendizagem_apoios, "autonomia": aprendizagem["rw_ajuda"]})
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval not aprendizagem_apoios and not aprendizagem and not aprendizagem_adequacao
