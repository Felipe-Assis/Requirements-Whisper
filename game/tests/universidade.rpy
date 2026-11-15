init python:
    def rw_universidade_semana(rota):
        # Na Saúde a semana 2 não tem noites de agenda (agenda_noite_disponivel; a semana mantém os
        # encontros do roteiro). A primeira com terça e quinta é a 3; nas outras rotas é a 2.
        return 3 if rota == "saude" else 2

    def rw_universidade_preparar(rota):
        semana = rw_universidade_semana(rota)
        store.chosen_job = rota
        renpy.hide_screen("quarto_ambiente")
        store.universidade_caderno.clear()
        store.universidade_atividade.clear()
        store.universidade_apoios.clear()
        store.im_feitas.clear()
        store.im_blocos.clear()
        store.im_noites_inicio.clear()
        store.agenda_semanas.clear()
        store.energia_semana = 8
        agenda_preparar_semana(semana)
        # Sem a reserva a aula nem é oferecida (im_opcoes) e o fluxo volta sem abrir a folha.
        if not agenda_reservar(semana, "quinta", "aula"):
            raise Exception("fixture da universidade: reserva da aula recusada na rota %s, semana %d" % (rota, semana))
        set_time(18, 30)
        im_iniciar(semana, bloco="quinta")

label rw_universidade_executar:
    call im_executar(im_semana_atual, ("acao", "campus_sala", "aula", "campus_sala")) from _rw_universidade_executar
    "Retorno da aula."
    return

testsuite universidade:
    before testcase:
        python hide:
            renpy._rw_uni_prefs = (persistent.texto_maior, _preferences.text_cps)
            persistent.texto_maior = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps = renpy._rw_uni_prefs
            del renpy._rw_uni_prefs

    testcase aula_usa_60_minutos_uma_vez:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_universidade_preparar(rota)
        run Jump("rw_universidade_executar")
        # Nas semanas 3 e 4, depois das 18h, a aula oferece antes a bancada do laboratório.
        advance until eval renpy.get_screen("choice") or renpy.get_screen("universidade_aula")
        if eval renpy.get_screen("choice"):
            click "Ficar na mesa da sala de estudo"
        advance until screen "universidade_aula"
        click id "uni_modo_exemplo"
        click id "uni_ideia_foco"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (19, 30, 30, 7)
        assert eval ("universidade_" + rota + "_hierarquia") in registros
        assert eval universidade_caderno[rota]["hierarquia"]["aplicacao"] is None
        assert eval im_registro_semana(rw_universidade_semana(rota))["acoes"] == [["campus_sala", "aula", "campus_sala"]]

    testcase criterio_compara_dados_e_sobrevive_save:
        $ rw_universidade_preparar("startup")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_tema_criterio"
        pause until eval universidade_atividade.get("tema") == "criterio"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        # A folha tem rolagem: o seletor por id também encontra itens recortados.
        scroll amount 5 pos (1400, 500)
        click id "uni_trocar_versao"
        pause until eval universidade_atividade.get("defeito")
        click id "uni_cancelar"
        pause until eval universidade_atividade.get("testado")
        assert eval universidade_atividade["depois"] == 2
        run FileSave("rw_uni_criterio", confirm=False)
        pause 0.3
        $ universidade_atividade["depois"] = 99
        run FileLoad("rw_uni_criterio", confirm=False)
        pause until screen "universidade_aula"
        pause until eval universidade_atividade.get("depois") == 2
        assert eval universidade_atividade["depois"] == 2
        scroll amount 5 pos (1400, 500)
        click id "uni_trocar_versao"
        pause until eval not universidade_atividade.get("defeito") and not universidade_atividade.get("testado")
        click id "uni_cancelar"
        pause until eval universidade_atividade.get("testado")
        assert eval universidade_atividade["depois"] == 3
        click id "uni_ideia_antes_depois"
        click id "uni_concluir_apoiar"
        advance until "Retorno da aula."
        assert eval "criterio" in universidade_apoios["startup"]
        assert eval universidade_caderno["startup"]["criterio"]["aplicacao"] is None

    testcase capacidade_mostra_sobrecarga_sem_mudar_prazo:
        $ rw_universidade_preparar("corporativo")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_tema_capacidade"
        click id "uni_modo_debater"
        click id "uni_cartao_amostra"
        click id "uni_cartao_rotulos"
        click id "uni_cartao_feedback"
        assert eval universidade_minutos_selecionados() == 105
        click id "uni_ideia_renegociar"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval universidade_caderno["corporativo"]["capacidade"]["aplicacao"] is None

    testcase fonte_maior_e_adiamento_nao_concedem_registro:
        $ rw_universidade_preparar("startup")
        $ persistent.texto_maior = True
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        assert eval renpy.get_widget("universidade_aula", "uni_adiar") is not None
        keysym "K_ESCAPE"
        advance until "Retorno da aula."
        assert eval not universidade_caderno
