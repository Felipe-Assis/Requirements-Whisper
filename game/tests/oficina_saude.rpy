# O ensaio usa cópias; não altera os resultados da codificação original.
label rw_teste_oficina_saude_save:
    $ sa_cadastro_aberta = True
    $ sa_cadastro_ensaiar("duplicata")
    "A ficha de teste foi preparada."
    "Ensaio de cadastro pronto para salvar."
    return

label rw_teste_oficina_saude_ui:
    call screen sa_oficina_cadastro_tela(em_cena=True)
    "Retorno da bancada de cadastro."
    return

testsuite oficina_saude:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ bugs_detectados = 2
        $ tempo_gasto = 4

    testcase orientacao_preserva_ensaio_e_entrega:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_sa_antes = (list(sa_cadastro_ordem), dict(sa_cadastro_resultados), dict(projeto_entregas), dict(aprendizagem))
        run Jump("rw_teste_oficina_saude_ui")
        advance until screen "sa_oficina_cadastro_tela"
        click id "sa_cadastro_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        assert eval rw_sa_antes == (list(sa_cadastro_ordem), dict(sa_cadastro_resultados), dict(projeto_entregas), dict(aprendizagem))
        screenshot rw_insp.cap("orientacao_oficina_saude", maior)
        keysym "K_ESCAPE"
        pause until not screen "aprendizagem_oficina_orientacao"
        assert screen "sa_oficina_cadastro_tela"

    testcase gravacao_antes_da_recusa:
        $ sa_teste = sa_cadastro_executar(["gravar", "validar", "duplicidade"], "nome_ausente")
        assert eval sa_teste["resultado"] == "nome_ausente"
        assert eval sa_teste["indevida"] and len(sa_teste["depois"]) == len(sa_teste["antes"]) + 1
        assert eval sa_teste["depois"][:-1] == sa_teste["antes"]

    testcase ordem_preserva_fichas:
        $ sa_teste = sa_cadastro_executar(["validar", "duplicidade", "gravar"], "duplicata")
        assert eval sa_teste["resultado"] == "duplicata" and not sa_teste["indevida"]
        assert eval sa_teste["antes"] == sa_teste["depois"]
        $ sa_teste = sa_cadastro_executar(["validar", "duplicidade", "gravar"], "nome_ausente")
        assert eval sa_teste["antes"] == sa_teste["depois"]
        $ sa_teste = sa_cadastro_executar(["validar", "duplicidade", "gravar"], "valido")
        assert eval sa_teste["resultado"] == "aceito" and not sa_teste["indevida"]
        assert eval len(sa_teste["depois"]) == len(sa_teste["antes"]) + 1

    testcase ausencia_nao_e_duplicata:
        $ sa_teste = sa_cadastro_executar(["duplicidade", "validar", "gravar"], "sem_documento", True)
        assert eval sa_teste["resultado"] == "aceito" and not sa_teste["indevida"]
        assert eval sum(not ficha["documento"] for ficha in sa_teste["depois"]) == 2
        $ sa_teste = sa_cadastro_executar(["validar", "duplicidade", "gravar"], "provisorio_incompleto", True)
        assert eval sa_teste["resultado"] == "dados_provisorios_ausentes"
        assert eval sa_teste["antes"] == sa_teste["depois"]

    testcase sem_requisito_fica_pendente:
        $ sa_teste = sa_cadastro_executar(["validar", "duplicidade", "gravar"], "sem_documento", False)
        assert eval sa_teste["resultado"] == "requisito_pendente"
        assert eval sa_teste["antes"] == sa_teste["depois"]
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        assert eval not sa_cadastro_pronto()
        assert eval "pendente" in sa_cadastro_resumo().lower()

    testcase mudar_ordem_invalida_evidencia:
        $ sa_cadastro_ensaiar("nome_ausente")
        $ sa_cadastro_selecionar("gravar")
        $ sa_cadastro_posicionar(2)
        assert eval sa_cadastro_resultados == {} and sa_cadastro_caso == ""
        assert eval sa_cadastro_revisao == 1
        $ sa_cadastro_ensaiar("valido")
        $ sa_cadastro_selecionar("gravar")
        $ sa_cadastro_posicionar(2)
        assert eval "valido" in sa_cadastro_resultados and sa_cadastro_revisao == 1

    testcase regra_evidencia_e_estado_original:
        $ sa_original = (bugs_detectados, tempo_gasto, amizade_developer_coding, amizade_developer_test, list(inventario), dict(aprendizagem), set(registros))
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ pistas_usadas.add("saude_p_cpf")
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        assert eval sa_cadastro_pronto()
        assert eval sa_original == (bugs_detectados, tempo_gasto, amizade_developer_coding, amizade_developer_test, list(inventario), dict(aprendizagem), set(registros))
        $ pistas_usadas.remove("saude_p_cpf")
        assert eval not sa_cadastro_pronto()
        $ sa_cadastro_ensaiar("valido")
        assert eval set(sa_cadastro_resultados) == {"valido"}

    testcase tela_retorno_e_save:
        run Jump("rw_teste_oficina_saude_save")
        advance until "Ensaio de cadastro pronto para salvar."
        run FileSave("rw_oficina_saude", confirm=False)
        pause 0.3
        $ sa_cadastro_resultados = {}
        run FileLoad("rw_oficina_saude", confirm=False)
        pause until screen "say"
        assert eval sa_cadastro_aberta and "duplicata" in sa_cadastro_resultados
        run Show("sa_oficina_cadastro_tela")
        pause until screen "sa_oficina_cadastro_tela"
        assert eval renpy.get_widget("sa_oficina_cadastro_tela", "sa_cadastro_resultado") is not None
        keysym "K_ESCAPE"
        assert not screen "sa_oficina_cadastro_tela"
        assert screen "say"

    testcase selecionar_e_mover_mantem_bancada:
        run Jump("rw_teste_oficina_saude_ui")
        pause until screen "sa_oficina_cadastro_tela"
        click id "sa_cadastro_passo_validar"
        assert screen "sa_oficina_cadastro_tela"
        assert eval sa_cadastro_selecionado == "validar"
        click id "sa_cadastro_posicao_0"
        assert screen "sa_oficina_cadastro_tela"
        assert eval sa_cadastro_ordem == ["validar", "gravar", "duplicidade"]
        keysym "K_ESCAPE"
        pause until "Retorno da bancada de cadastro."
        assert not screen "sa_oficina_cadastro_tela"
