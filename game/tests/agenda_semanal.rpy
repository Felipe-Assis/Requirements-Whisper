# A suíte opt-in exercita o mesmo estado usado pelo calendário e notebook.
label rw_agenda_save:
    $ chosen_job = "startup"
    $ agenda_preparar_semana(2)
    $ agenda_reservar(2, "quinta", "aula")
    $ agenda_confirmar(2)
    $ agenda_liberar(2, "quinta")
    "Agenda alterada depois da conversa com a mentora."
    show screen agenda_semanal(semana=2)
    "Calendário pronto para salvar."
    return
label rw_agenda_interacao:
    $ chosen_job = "startup"
    $ agenda_preparar_semana(2)
    "Planejamento aberto antes da próxima semana."
    call screen agenda_semanal(semana=2, fechar_com_return=True)
    "Agenda fechada pelo jogador."
    return

label rw_agenda_inspecao:
    window hide
    call screen agenda_semanal(semana=rw_agenda_semana, fechar_com_return=True)
    window auto
    "Fim da consulta à agenda."
    return

label rw_agenda_virada:
    call agenda_planejar_proxima(rw_agenda_semana)
    "Fim da virada."
    return

label rw_agenda_noite_inspecao:
    call agenda_noite(3, "terca", mesmo_dia=True)
    "Fim da noite de inspeção."
    return

label rw_agenda_quinta_inspecao:
    call agenda_noite(3, "quinta", mesmo_dia=True)
    "Fim da quinta de inspeção."
    return

testsuite agenda_semanal:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_agenda_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.im_pular, persistent.vida_movimento, _preferences.get_mute("sfx"))
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.im_pular = False
            persistent.vida_movimento = False
            _preferences.set_mute("sfx", True)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ agenda_semanas.clear()
        $ im_feitas.clear()
        $ im_blocos.clear()
        $ im_noites_inicio.clear()
        $ chosen_job = "startup"
        $ agenda_semana_atual = 2
        $ im_semana_atual = 0
        $ agenda_preparar_semana(2)

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.im_pular, persistent.vida_movimento, rw_agenda_mute = renpy._rw_agenda_prefs
        $ _preferences.set_mute("sfx", rw_agenda_mute)

    testcase oportunidade_visivel_sem_reserva_ficticia:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter semana = [2, 3, 5]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ agenda_preparar_semana(2)
        $ rw_agenda_semana = semana
        $ rw_agenda_antes = dict(agenda_semanas.get(rota, {}))
        run Jump("rw_agenda_inspecao")
        advance until screen "agenda_semanal"
        assert not screen "say"
        assert eval agenda_semanas.get(rota, {}) == rw_agenda_antes
        screenshot rw_insp.cap("agenda_" + rota + "_s" + str(semana), maior)
        if eval semana == 5 or (rota == "saude" and semana == 2):
            assert eval renpy.get_widget("agenda_semanal", "agenda_grupo_terca") is None
            assert eval not agenda_reservar(semana, "terca", "grupo")
        else:
            assert eval renpy.get_widget("agenda_semanal", "agenda_grupo_terca") is not None
        keysym "K_ESCAPE"
        advance until "Fim da consulta à agenda."

    testcase virada_sem_decisao_passa_de_uma_vez:
        parameter caso = [("saude", 2), ("startup", 6), ("corporativo", 8)]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        $ rw_agenda_semana = caso[1]
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        assert not screen "choice"
        assert eval renpy.get_widget("agenda_virada", "agenda_virada_rever") is None
        assert eval renpy.get_widget("agenda_virada", "agenda_virada_mentora") is None
        assert eval renpy.get_screen("agenda_virada").scope["abertura"]["titulo"].startswith("Semana %d · " % caso[1])
        screenshot rw_insp.cap("virada_%s_s%d" % caso, maior)
        click id "agenda_virada_comecar"
        advance until "Fim da virada."
        assert eval not agenda_estado(caso[1])["reservas"] and agenda_estado(caso[1])["acordo"] is None

    testcase virada_com_noite_reserva_e_confirma:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ rw_agenda_semana = 3
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        assert eval renpy.get_widget("agenda_virada", "agenda_virada_mentora") is None
        click id "agenda_virada_rever"
        pause until screen "agenda_semanal"
        click id "agenda_aula_quinta"
        click id "agenda_fechar"
        pause until screen "choice"
        click "Confirmar a semana"
        advance until screen "agenda_virada"
        assert eval agenda_estado(3)["acordo"] == {"quinta": "aula"} and not agenda_pendente(3)
        assert eval any(AGENDA_FALAS_MENTORA[rota]["aula"] in h.what for h in _history_list)
        click id "agenda_virada_comecar"
        advance until "Fim da virada."
        assert eval not agenda_estado(3)["realizadas"]

    testcase quinta_startup_pedido_aceito_vira_grupo:
        $ rw_agenda_semana = 2
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        assert eval "19:30–21:00" in renpy.get_screen("agenda_virada").scope["abertura"]["noites"]
        screenshot rw_insp.cap("virada_startup_s2_decisao")
        click id "agenda_virada_rever"
        pause until screen "agenda_semanal"
        click id "agenda_aula_quinta"
        click id "agenda_pedir_quinta"
        click id "agenda_fechar"
        pause until screen "choice"
        assert screen "say"
        screenshot rw_insp.cap("pedido_quinta_startup")
        click "Quero poder escolher o grupo na quinta"
        advance until screen "agenda_semanal"
        assert eval agenda_estado(2)["quinta_autorizada"] and agenda_estado(2)["reservas"] == {"quinta": "aula"}
        click id "agenda_liberar_quinta"
        click id "agenda_grupo_quinta"
        click id "agenda_fechar"
        pause until screen "choice"
        click "Confirmar a semana"
        advance until screen "agenda_virada"
        assert eval agenda_estado(2)["acordo"] == {"quinta": "grupo"}
        assert eval any("quinta é da turma" in h.what for h in _history_list)
        click id "agenda_virada_comecar"
        advance until "Fim da virada."

    testcase quinta_pedido_retirado_preserva_tudo:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ agenda_confirmar(3)
        $ rw_agenda_amizade = dict((c, get_friendship_point(c)) for c in route_contact_ids())
        $ rw_agenda_semana = 3
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        click id "agenda_virada_rever"
        pause until screen "agenda_semanal"
        click id "agenda_pedir_quinta"
        click id "agenda_fechar"
        pause until screen "choice"
        click "Retirar o pedido"
        advance until screen "agenda_virada"
        assert eval agenda_estado(3)["reservas"] == agenda_estado(3)["acordo"] == {"quinta": "aula"}
        assert eval not agenda_estado(3)["quinta_autorizada"] and not agenda_pendente(3)
        assert eval rw_agenda_amizade == dict((c, get_friendship_point(c)) for c in route_contact_ids())
        click id "agenda_virada_comecar"
        advance until "Fim da virada."

    testcase combinar_depois_mantem_acordo_e_oferece_conversa:
        $ rw_agenda_semana = 3
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        click id "agenda_virada_rever"
        pause until screen "agenda_semanal"
        click id "agenda_grupo_terca"
        click id "agenda_fechar"
        pause until screen "choice"
        click "Combinar depois"
        advance until screen "agenda_virada"
        assert eval agenda_estado(3)["acordo"] is None and agenda_pendente(3)
        assert eval renpy.get_widget("agenda_virada", "agenda_virada_mentora") is not None
        click id "agenda_virada_mentora"
        pause until screen "choice"
        click "Confirmar a semana"
        advance until screen "agenda_virada"
        assert eval agenda_estado(3)["acordo"] == {"terca": "grupo"}
        click id "agenda_virada_comecar"
        advance until "Fim da virada."

    testcase adiar_liberacao_mantem_aula_e_registra_falta:
        $ rw_agenda_semana = 3
        $ energia_semana = 8
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        click id "agenda_virada_rever"
        pause until screen "agenda_semanal"
        click id "agenda_aula_quinta"
        click id "agenda_fechar"
        pause until screen "choice"
        click "Confirmar a semana"
        advance until screen "agenda_virada"
        click id "agenda_virada_rever"
        pause until screen "agenda_semanal"
        click id "agenda_liberar_quinta"
        click id "agenda_fechar"
        pause until screen "choice"
        click "Combinar depois"
        advance until screen "agenda_virada"
        assert eval agenda_estado(3)["reservas"] == {} and agenda_estado(3)["acordo"] == {"quinta": "aula"}
        click id "agenda_virada_comecar"
        advance until "Fim da virada."
        $ set_time(18, 30)
        run Jump("rw_agenda_quinta_inspecao")
        advance until screen "im_noite_escolha"
        assert eval renpy.get_widget("im_noite_escolha", "noite_aula") is not None
        click id "noite_encerrar"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_encerrar_confirmar") is not None
        click id "noite_encerrar_confirmar"
        advance until "Fim da quinta de inspeção."
        assert eval agenda_falta_noite(3, "quinta") == "aula" and not agenda_estado(3)["realizadas"]
        assert eval not im_registro_semana(3)["acoes"] and energia_semana == 8
        $ rw_agenda_semana = 4
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        assert eval renpy.get_screen("agenda_virada").scope["abertura"]["aviso"] == AGENDA_FALAS_MENTORA["startup"]["falta"]

    testcase falta_lembrada_com_nova_janela:
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ agenda_confirmar(3)
        $ agenda_fechar_noite(3, "quinta")
        $ energia_semana = 8
        $ rw_agenda_semana = 4
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        assert eval renpy.get_screen("agenda_virada").scope["abertura"]["aviso"] == AGENDA_FALAS_MENTORA["startup"]["falta"]
        assert eval energia_semana == 8 and not agenda_estado(3)["realizadas"]
        click id "agenda_virada_comecar"
        advance until "Fim da virada."

    testcase virada_save_load_comeca_uma_vez:
        $ rw_agenda_semana = 3
        run Jump("rw_agenda_virada")
        pause until screen "agenda_virada"
        run FileSave("rw_agenda_virada", confirm=False)
        pause 0.3
        run FileLoad("rw_agenda_virada", confirm=False)
        pause until screen "agenda_virada"
        click id "agenda_virada_comecar"
        advance until "Fim da virada."
        assert not screen "agenda_virada"

    testcase noite_oculta_fala_e_retorna:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "terca", "grupo")
        $ set_time(18, 30)
        run Jump("rw_agenda_noite_inspecao")
        advance until screen "im_noite_escolha"
        assert not screen "say"
        screenshot rw_insp.cap("noite_" + rota, maior)
        # Esc abre o menu do jogo; voltar conserva minutos, reserva e a noite aberta.
        keysym "K_ESCAPE"
        pause until screen "save"
        keysym "K_ESCAPE"
        pause until screen "im_noite_escolha"
        assert eval im_minutos == 90 and agenda_estado(3)["reservas"] == {"terca": "grupo"}
        assert eval "terca" not in agenda_estado(3)["fechadas"]
        # Mesmo caminho por toque: botão Menu e Voltar do menu.
        click id "noite_menu"
        pause until screen "save"
        click "Voltar"
        pause until screen "im_noite_escolha"
        assert eval im_minutos == 90 and agenda_estado(3)["reservas"] == {"terca": "grupo"}
        assert eval "terca" not in agenda_estado(3)["fechadas"]
        click id "noite_encerrar"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_encerrar_confirmar") is not None
        screenshot rw_insp.cap("noite_sair_" + rota, maior)
        click id "noite_continuar"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_encerrar") is not None
        assert eval "terca" not in agenda_estado(3)["fechadas"]
        click id "noite_encerrar"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_encerrar_confirmar") is not None
        click id "noite_encerrar_confirmar"
        advance until "Fim da noite de inspeção."
        assert screen "say"
        assert eval "terca" in agenda_estado(3)["fechadas"] and not agenda_estado(3)["realizadas"]
        assert eval agenda_estado(3)["reservas"] == {"terca": "grupo"}

    testcase aula_revisitada_confirma_e_consulta_sem_custo:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ energia_semana = 8
        python:
            for tema, dado in UNIVERSIDADE_TEMAS.items():
                universidade_caderno.setdefault(rota, {})[tema] = {"semana": 2, "modo": "debater",
                    "ideia": dado["ideias"][0][0], "experimento": {}, "aplicacao": None}
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ set_time(18, 30)
        run Jump("rw_agenda_quinta_inspecao")
        advance until screen "im_noite_escolha"
        click id "noite_aula"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_aula_confirmar") is not None
        screenshot rw_insp.cap("noite_aula_revisita_" + rota, maior)
        click id "noite_aula_consultar"
        pause until screen "universidade_apoio"
        pause 0.3
        screenshot rw_insp.cap("noite_consulta_" + rota, maior)
        click id "uni_apoio_hierarquia"
        pause until eval "hierarquia" in universidade_apoios.get(rota, set())
        assert eval (im_minutos, energia_semana) == (90, 8)
        click id "uni_apoio_voltar"
        pause until not screen "universidade_apoio"
        click id "noite_aula_voltar"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_consultar") is not None
        click id "noite_encerrar"
        pause until eval renpy.get_widget("im_noite_escolha", "noite_encerrar_confirmar") is not None
        click id "noite_encerrar_confirmar"
        advance until "Fim da quinta de inspeção."
        assert eval energia_semana == 8
        assert eval not agenda_estado(3)["realizadas"] and "quinta" in agenda_estado(3)["fechadas"]
        assert eval not im_registro_semana(3)["acoes"]

    testcase participar_cobra_custo_e_guarda_presenca_uma_vez:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter atividade = ["grupo", "aula"]
        $ chosen_job = rota
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", atividade) if atividade == "aula" else agenda_reservar(3, "terca", atividade)
        $ set_time(18, 30)
        $ energia_semana = 8
        $ im_iniciar(3, bloco="quinta" if atividade == "aula" else "terca")
        $ rw_agenda_op = im_preparar(3, ("acao", "campus_sala", atividade, "campus_sala"))
        $ im_pagar_acao(rw_agenda_op)
        $ im_pagar_acao(rw_agenda_op)
        $ im_aplicar_recompensa(rw_agenda_op)
        $ im_aplicar_recompensa(rw_agenda_op)
        assert eval energia_semana == 7 and im_minutos == (30 if atividade == "aula" else 45)
        assert eval agenda_estado(3)["realizadas"][im_bloco_atual] == atividade
        assert eval (game_hour, game_minute) == ((19, 30) if atividade == "aula" else (19, 15))
        assert eval any(d["id"] == "agenda_%s_3" % rota and "Presença" not in d["estado"] for d in agenda_documentos())

    testcase conflito_preserva_reserva:
        $ agenda_reservar(2, "terca", "grupo")
        $ agenda_reservar(2, "terca", "aula")
        assert eval agenda_estado(2)["reservas"] == {"terca": "grupo"}
        assert eval not agenda_estado(2)["realizadas"]

    testcase renegociacao_preserva_copia:
        $ agenda_reservar(2, "quinta", "aula")
        $ agenda_confirmar(2)
        $ agenda_liberar(2, "quinta")
        assert eval agenda_pendente(2)
        assert eval agenda_estado(2)["acordo"] == {"quinta": "aula"}
        $ agenda_solicitar_quinta(2)
        $ agenda_renegociar_quinta(2, False)
        assert eval agenda_pendente(2)
        assert eval agenda_estado(2)["acordo"] == {"quinta": "aula"}

    testcase realizada_nao_editavel:
        $ agenda_reservar(2, "quinta", "aula")
        $ agenda_realizar(2, "quinta", "aula")
        $ agenda_liberar(2, "quinta")
        assert eval agenda_estado(2)["reservas"] == {"quinta": "aula"}
        assert eval not agenda_editavel(2, "quinta")

    testcase quinta_preserva_terca_e_teto:
        $ agenda_preparar_semana(2)
        $ set_time(18, 30)
        $ im_iniciar(2, bloco="terca")
        $ im_amizade("st_mobile", 1)
        $ im_encerrar(2)
        $ set_time(18, 30)
        $ im_iniciar(2, bloco="quinta")
        $ im_amizade("st_mobile", 1)
        assert eval set(im_blocos["startup"][2]) == {"terca", "quinta"}
        assert eval im_registro_semana(2)["amizade"] == {"st_mobile": 1}
        assert eval im_minutos == 90

    testcase legado_nao_insere_noite_passada:
        $ im_semana_atual = 7
        assert eval not agenda_noite_disponivel(7, "terca")
        assert eval not agenda_editavel(7, "terca")
        $ agenda_preparar_semana(8)
        assert eval not agenda_noite_disponivel(8, "quinta")

    testcase calendario_teclado_save_load:
        run Jump("rw_agenda_save")
        advance until screen "agenda_semanal"
        pause until screen "agenda_semanal"
        run FileSave("rw_agenda_renegociacao", confirm=False)
        pause 0.3
        $ agenda_confirmar(2)
        run FileLoad("rw_agenda_renegociacao", confirm=False)
        pause until eval agenda_pendente(2)
        assert screen "agenda_semanal"
        assert eval agenda_pendente(2) and agenda_estado(2)["acordo"] == {"quinta": "aula"}
        keysym "K_ESCAPE"
        pause until not screen "agenda_semanal"

    testcase reservar_por_clique_nao_fecha_calendario:
        run Jump("rw_agenda_interacao")
        advance until screen "agenda_semanal"
        click id "agenda_grupo_terca"
        assert screen "agenda_semanal"
        assert eval agenda_estado(2)["reservas"] == {"terca": "grupo"}

    testcase salvar_reserva_feita_pela_interface:
        run Jump("rw_agenda_interacao")
        advance until screen "agenda_semanal"
        click id "agenda_grupo_terca"
        run FileSave("rw_agenda_clique", confirm=False)
        pause 0.3
        click id "agenda_liberar_terca"
        assert eval not agenda_estado(2)["reservas"]
        run FileLoad("rw_agenda_clique", confirm=False)
        pause until eval agenda_estado(2)["reservas"] == {"terca": "grupo"}
        assert screen "agenda_semanal"
        keysym "K_ESCAPE"
        advance until "Agenda fechada pelo jogador."
