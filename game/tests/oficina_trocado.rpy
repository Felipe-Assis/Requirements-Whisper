# A oficina não escreve nas decisões, amizades ou conquistas da rota.
# O runner avalia assert eval duas vezes; ações são executadas antes da asserção.
label rw_teste_oficina_trocado:
    call st_oficina_exclusao
    "Retorno da bancada GranaGo."
    return

label rw_teste_trocado_confirmacao_save:
    $ st_gastos_patch("confirmar")
    $ st_gastos_acao("abrir", "AL-18")
    "Há uma exclusão aguardando confirmação."
    "Confirmação GranaGo pronta para salvar."
    return

label rw_teste_trocado_layout_save:
    "A organização da lista foi preparada."
    "Layout GranaGo pronto para salvar."
    return

label rw_teste_trocado_interface:
    call st_oficina_interface
    "Retorno da organização GranaGo."
    return

testsuite oficina_trocado:
    testcase orientacao_preserva_ensaio_e_entrega:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ st_gastos_iniciar()
        $ rw_st_antes = (st_oficina_gastos["revisao"], len(st_oficina_gastos["linhas"]), dict(projeto_entregas), dict(aprendizagem))
        run Jump("rw_teste_oficina_trocado")
        advance until screen "st_gastos_tela"
        click id "st_gastos_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        assert eval rw_st_antes == (st_oficina_gastos["revisao"], len(st_oficina_gastos["linhas"]), dict(projeto_entregas), dict(aprendizagem))
        screenshot rw_insp.cap("orientacao_oficina_startup", maior)
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        assert screen "st_gastos_tela"

    before testcase:
        python hide:
            renpy._rw_trocado_texto = persistent.texto_maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ st_gastos_iniciar()

    after testcase:
        python hide:
            persistent.texto_maior = renpy._rw_trocado_texto
            del renpy._rw_trocado_texto

    testcase defeito_remove_antes_de_cancelar:
        $ rw_acao_resultado = st_gastos_acao("abrir", "AL-18")
        assert eval rw_acao_resultado
        assert eval st_gastos_total() == 8000
        $ rw_acao_resultado = st_gastos_acao("cancelar")
        assert eval rw_acao_resultado
        assert eval [r["id"] for r in st_oficina_gastos["linhas"]] == ["AL-17", "LI-04", "TR-09"]
        $ st_gastos_acao("repor")
        $ st_gastos_ensaiar()
        assert eval not st_oficina_gastos["antes"]["casos"]["cancelar"]["ok"]

    testcase criterio_da_aula_na_cena:
        parameter percurso = ["ausente", "guardada", "preparada", "falha", "sucesso"]
        $ energia_semana = 8
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ set_time(19, 10)
        $ im_iniciar(3, bloco="quinta")
        if eval percurso == "ausente":
            $ im_pular(3)
            assert eval im_registro_semana(3)["acoes"] == []
        else:
            run Jump("rw_universidade_executar")
            advance until "Ficar na mesa da sala de estudo"
            click "Ficar na mesa da sala de estudo"
            advance until screen "universidade_aula"
            click id "uni_tema_criterio"
            if eval percurso == "guardada":
                click id "uni_modo_exemplo"
            else:
                click id "uni_modo_experimentar"
                scroll amount 5 pos (1400, 500)
                click id "uni_trocar_versao"
                click id "uni_cancelar"
                assert eval universidade_atividade["depois"] == 2
            if eval percurso == "sucesso":
                click id "uni_ideia_resposta_visivel"
            else:
                click id "uni_ideia_antes_depois"
            if eval percurso == "guardada":
                click id "uni_concluir"
            else:
                click id "uni_concluir_apoiar"
            advance until "Retorno da aula."
            assert eval (game_hour, game_minute, im_minutos, energia_semana) == (20, 10, 30, 7)
            assert eval im_registro_semana(3)["acoes"] == [["campus_sala", "aula", "campus_sala"]]
        if eval percurso == "sucesso":
            run FileSave("rw_st16_antes", confirm=False)
            pause 0.3
            $ universidade_caderno.clear()
            run FileLoad("rw_st16_antes", confirm=False)
            pause until "Retorno da aula."
            assert eval universidade_estado_tema("criterio") == "preparada"
            assert eval (game_hour, game_minute, im_minutos, energia_semana) == (20, 10, 30, 7)
            assert eval im_registro_semana(3)["acoes"] == [["campus_sala", "aula", "campus_sala"]]
        $ im_encerrar(3)
        $ agenda_entrar_semana(6)
        assert eval im_semana_atual == 0 and agenda_semana_atual == 6
        run Jump("st_16_codificacao")
        advance until screen "choice"
        click "Escrevo primeiro os testes"
        advance until screen "teste_animado_tela"
        click id "ta_palpite_2"
        click id "ta_movimento"
        click id "ta_pular"
        click id "ta_fazer"
        click id "ta_decisao_0"
        click id "ta_seguir"
        assert eval st_candidata_original == "B"
        if eval percurso in ("preparada", "falha", "sucesso"):
            advance until "Reler a pergunta da aula"
            click "Reler a pergunta da aula"
            if eval percurso == "sucesso":
                advance until "A tela diz que cancelou"
            else:
                advance until "O que acontece com o almoço"
        advance until screen "st_gastos_tela"
        # O valor de referência precisa ficar fora do rollback exercitado pelo teste.
        $ renpy._rw_st16_credito = (set(registros), dict(aprendizagem), energia_semana, im_minutos)
        if eval percurso == "sucesso":
            click id "st_gastos_patch_confirmar"
        if eval percurso != "preparada":
            click id "st_gastos_testar"
            pause until eval bool(st_oficina_gastos["testes"])
        if eval percurso in ("ausente", "guardada"):
            click id "st_gastos_patch_confirmar"
            click id "st_gastos_testar"
            pause until eval st_gastos_pronto()
        click id "st_gastos_guardar"
        if eval percurso == "falha":
            advance until "AL-18 sumiu da lista"
            assert "R$ 100,00 pra R$ 80,00"
        if eval percurso == "sucesso":
            advance until "AL-18 ficou na lista"
            assert "O total antes era R$ 100,00, e depois, R$ 100,00"
            run FileSave("rw_st16_depois", confirm=False)
            pause 0.3
            $ universidade_caderno.clear()
            run FileLoad("rw_st16_depois", confirm=False)
            pause until "AL-18 ficou na lista"
            assert eval universidade_estado_tema("criterio") == "aplicada"
        if eval percurso in ("ausente", "guardada"):
            pause until "Aí sim"
            assert eval st_oficina_gastos["concluido"]
        elif eval percurso == "preparada":
            pause until "a bancada como pendente"
            assert eval not st_oficina_gastos["concluido"]
        else:
            advance until "a bancada como pendente"
            assert eval not st_oficina_gastos["concluido"]
        if eval percurso in ("ausente", "guardada", "preparada"):
            assert eval universidade_estado_tema("criterio") == {"ausente": "nova", "guardada": "guardada", "preparada": "preparada"}[percurso]
        else:
            assert eval universidade_caderno["startup"]["criterio"]["aplicacao"]["semana"] == 6
        assert eval (game_hour, game_minute) == (10, 40)
        assert eval renpy._rw_st16_credito == (registros, aprendizagem, energia_semana, im_minutos)
        $ del renpy._rw_st16_credito

    testcase candidato_preserva_cancelamento_e_identidade:
        $ st_gastos_patch("confirmar")
        $ rw_acao_resultado = st_gastos_acao("abrir", "AL-18")
        assert eval rw_acao_resultado
        assert eval st_gastos_total() == 10000
        $ rw_acao_resultado = st_gastos_acao("cancelar") and st_gastos_total() == 10000
        assert eval rw_acao_resultado
        $ st_gastos_acao("abrir", "AL-18")
        $ rw_acao_resultado = st_gastos_acao("confirmar") and st_gastos_total() == 8000
        assert eval rw_acao_resultado
        assert eval [r["id"] for r in st_oficina_gastos["linhas"]] == ["AL-17", "LI-04", "TR-09"]
        assert eval st_oficina_gastos["linhas"][-1]["valor"] == 2000
        $ rw_acao_resultado = st_gastos_acao("desfazer") and st_gastos_total() == 10000
        assert eval rw_acao_resultado
        $ st_gastos_acao("editar", "TR-09", 1500)
        assert eval st_oficina_gastos["desfazer"][-1]["valor"] == 2000

    testcase comparacao_exige_alvo_e_conserva_primeira_amostra:
        $ universidade_iniciar("criterio")
        $ universidade_modo("exemplo")
        $ universidade_ideia("antes_depois")
        $ universidade_concluir(preparar=True)
        $ st_gastos_acao("abrir", "AL-18")
        $ st_gastos_acao("cancelar")
        $ st_gastos_ensaiar()
        assert eval universidade_estado_tema("criterio") == "preparada"
        $ st_gastos_acao("repor")
        $ st_gastos_acao("editar", "TR-09", 1500)
        $ st_gastos_ensaiar()
        assert eval st_gastos_primeira_comparacao() == {"alvo": "AL-18", "presente": False, "total_antes": 9500, "total_depois": 7500}
        $ st_gastos_resolver()
        assert eval st_gastos_pronto()
        assert eval "AL-18 sumiu da lista. Total antes: R$ 95,00. Total depois: R$ 75,00." in st_gastos_documentos()[0]["corpo"]

    testcase entradas_invalidas_nao_mutam:
        $ st_gastos_patch("confirmar")
        $ rw_antes = repr(st_oficina_gastos)
        $ rw_acao_resultado = not st_gastos_acao("editar", "TR-09", True)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_gastos_acao("editar", "TR-09", 0)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_gastos_acao("editar", "TR-09", -1)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_gastos_acao("editar", "inexistente", 100)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_gastos_acao("abrir", "inexistente")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_gastos_acao("confirmar")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_gastos_acao("desfazer")
        assert eval rw_acao_resultado
        assert eval repr(st_oficina_gastos) == rw_antes

    testcase testes_da_revisao_e_dados:
        $ st_gastos_ensaiar()
        $ st_gastos_patch("confirmar")
        assert eval not st_oficina_gastos["testes"]
        $ st_gastos_ensaiar()
        assert eval st_gastos_pronto()
        $ st_gastos_acao("editar", "TR-09", 1500)
        assert eval not st_gastos_pronto() and not st_oficina_gastos["testes"]
        $ st_gastos_acao("desfazer")
        assert eval not st_gastos_pronto()
        $ st_gastos_ensaiar()
        assert eval st_gastos_pronto()
        $ st_gastos_patch("abrir")
        assert eval not st_gastos_pronto() and not st_oficina_gastos["testes"]

    testcase confirmar_nao_troca_id_quando_ja_aberto:
        $ st_gastos_patch("confirmar")
        $ st_gastos_acao("abrir", "AL-18")
        $ rw_acao_resultado = not st_gastos_acao("abrir", "TR-09")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = st_gastos_acao("confirmar")
        assert eval rw_acao_resultado
        assert eval [r["id"] for r in st_oficina_gastos["linhas"]] == ["AL-17", "LI-04", "TR-09"]

    testcase save_durante_confirmacao_retoma_mesmo_id:
        run Jump("rw_teste_trocado_confirmacao_save")
        advance until "Confirmação GranaGo pronta para salvar."
        run FileSave("rw_trocado_confirmacao", confirm=False)
        pause 0.3
        $ st_gastos_acao("cancelar")
        run FileLoad("rw_trocado_confirmacao", confirm=False)
        pause until screen "say"
        assert eval st_oficina_gastos["pendente"] == "AL-18"
        $ rw_acao_resultado = st_gastos_acao("confirmar") and st_gastos_total() == 8000
        assert eval rw_acao_resultado
        assert eval st_oficina_gastos["linhas"][-1]["id"] == "TR-09"

    testcase layout_preserva_resultado_e_save:
        $ st_gastos_ensaiar()
        $ st_gastos_patch("confirmar")
        $ st_gastos_ensaiar()
        assert eval st_gastos_pronto()
        $ rw_trocado_layout_antes = st_gastos_relatorio()
        $ rw_acao_resultado = st_interface_colocar("acoes", 0)
        assert eval rw_acao_resultado
        assert eval st_interface_ordem == ["acoes", "lancamentos", "total"]
        # Outra composição é outra revisão: conserva dados, mas exige novo ensaio.
        assert eval st_oficina_gastos == dict(rw_trocado_layout_antes, revisao=rw_trocado_layout_antes["revisao"] + 1, testes={}, concluido=False)
        assert eval not st_gastos_pronto()
        $ rw_trocado_layout_depois = st_gastos_relatorio()
        $ rw_acao_resultado = not st_interface_colocar("total", True)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_interface_colocar("total", 3)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not st_interface_colocar("outro", 0)
        assert eval rw_acao_resultado
        assert eval st_oficina_gastos == rw_trocado_layout_depois
        run Jump("rw_teste_trocado_layout_save")
        advance until "Layout GranaGo pronto para salvar."
        run FileSave("rw_trocado_layout", confirm=False)
        pause 0.3
        $ st_interface_colocar("total", 0)
        run FileLoad("rw_trocado_layout", confirm=False)
        pause until screen "say"
        assert eval st_interface_ordem == ["acoes", "lancamentos", "total"]
        assert eval st_oficina_gastos == rw_trocado_layout_depois

    testcase pendente_e_repeticao_retornam_sem_recompensa:
        $ rw_antes = (amizade_st_mobile, amizade_st_qualidade, dict(aprendizagem), st_final_grade())
        run Call("rw_teste_oficina_trocado")
        advance until screen "st_gastos_tela"
        click id "st_gastos_guardar"
        pause until "Retorno da bancada"
        assert eval not st_oficina_gastos["concluido"]
        $ st_gastos_iniciar()
        $ st_gastos_iniciar()
        assert eval rw_antes == (amizade_st_mobile, amizade_st_qualidade, dict(aprendizagem), st_final_grade())

    testcase tela_aplica_layout_e_teclado:
        $ persistent.texto_maior = True
        run Jump("rw_teste_trocado_interface")
        pause until screen "st_interface_tela"
        click id "st_interface_selecionar_acoes"
        click id "st_interface_posicao_0"
        assert screen "st_interface_tela"
        assert eval st_interface_ordem[0] == "acoes"
        keysym "K_ESCAPE"
        pause until "Retorno da organização GranaGo."
        run Call("rw_teste_oficina_trocado")
        advance until screen "st_gastos_tela"
        assert eval renpy.get_widget("st_gastos_tela", "st_gastos_feedback").style.size == 34
        keysym "K_ESCAPE"
        pause until "Retorno da bancada"

    # Folha "Quem é o próximo da fila?" preparada com a ideia da identidade (observação
    # só com evidência da amostra; ver st_gastos_ensaiar).
    testcase identidade_da_fila_registra_a_evidencia_do_ensaio_real:
        $ universidade_caderno.setdefault("startup", {})["fila"] = {"semana": 3, "modo": "exemplo", "ideia": "identidade", "experimento": {}, "aplicacao": None, "primeira_acao": "", "observacao": ""}
        $ universidade_apoiar("fila")
        $ st_gastos_patch("confirmar")
        $ st_gastos_ensaiar()
        assert eval universidade_caderno["startup"]["fila"]["aplicacao"]["operacao"] == "ensaio"
        assert eval "AL-18" in universidade_caderno["startup"]["fila"]["aplicacao"]["detalhe"]["observacao"]
        assert eval "AL-17" in universidade_caderno["startup"]["fila"]["aplicacao"]["detalhe"]["observacao"] and "TR-09" in universidade_caderno["startup"]["fila"]["aplicacao"]["detalhe"]["observacao"]
        assert eval "observacoes" not in universidade_caderno["startup"]["fila"]["aplicacao"]["detalhe"]

    testcase identidade_nao_credita_leitura_nem_exemplo_mostrado:
        $ universidade_caderno.setdefault("startup", {})["fila"] = {"semana": 3, "modo": "exemplo", "ideia": "identidade", "experimento": {}, "aplicacao": None, "primeira_acao": "", "observacao": ""}
        $ universidade_apoiar("fila")
        $ aprendizagem_orientar("oficina_startup_exclusao")
        assert eval universidade_caderno["startup"]["fila"]["aplicacao"] is None
        $ st_gastos_resolver()
        assert eval st_gastos_pronto()
        assert eval universidade_caderno["startup"]["fila"]["aplicacao"] is None

    testcase identidade_nao_credita_versao_anterior_configuracao_nem_resto_errado:
        parameter caso = ["versao_anterior", "preco_do_transporte", "outro_valor", "entrada_ausente"]
        $ universidade_caderno.setdefault("startup", {})["fila"] = {"semana": 3, "modo": "exemplo", "ideia": "identidade", "experimento": {}, "aplicacao": None, "primeira_acao": "", "observacao": ""}
        $ universidade_apoiar("fila")
        if eval caso != "versao_anterior":
            $ st_gastos_patch("confirmar")
        if eval caso == "preco_do_transporte":
            $ st_gastos_acao("editar", "TR-09", 1500)
        if eval caso == "outro_valor":
            $ st_gastos_acao("editar", "LI-04", 3500)
        if eval caso == "entrada_ausente":
            $ st_gastos_acao("abrir", "AL-18")
            $ st_gastos_acao("confirmar")
        $ st_gastos_ensaiar()
        assert eval universidade_caderno["startup"]["fila"]["aplicacao"] is None

    testcase identidade_guarda_so_a_primeira_aplicacao_e_nao_toma_o_lugar_do_criterio:
        $ universidade_caderno.setdefault("startup", {})["criterio"] = {"semana": 3, "modo": "exemplo", "ideia": "antes_depois", "experimento": {}, "aplicacao": None, "primeira_acao": "", "observacao": ""}
        $ universidade_caderno["startup"]["fila"] = {"semana": 3, "modo": "exemplo", "ideia": "identidade", "experimento": {}, "aplicacao": None, "primeira_acao": "", "observacao": ""}
        $ universidade_apoiar("criterio")
        $ universidade_apoiar("fila")
        $ st_gastos_ensaiar()
        assert eval universidade_caderno["startup"]["criterio"]["aplicacao"]["detalhe"]["patch"] == "abrir"
        assert eval universidade_caderno["startup"]["fila"]["aplicacao"] is None
        $ st_gastos_patch("confirmar")
        $ st_gastos_ensaiar()
        $ rw_primeira = repr(universidade_caderno["startup"]["fila"]["aplicacao"])
        assert eval "AL-18" in rw_primeira
        assert eval universidade_caderno["startup"]["criterio"]["aplicacao"]["detalhe"]["patch"] == "abrir"
        $ st_gastos_acao("repor")
        $ st_gastos_ensaiar()
        assert eval repr(universidade_caderno["startup"]["fila"]["aplicacao"]) == rw_primeira
