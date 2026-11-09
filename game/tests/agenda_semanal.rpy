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

testsuite agenda_semanal:
    before testcase:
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
