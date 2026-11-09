label rw_teste_entrega_ui:
    call screen projeto_painel(em_cena=True, publicar=True)
    "Painel de entrega encerrado."
    return

label rw_teste_entrega_save:
    $ st_gastos_iniciar()
    $ st_gastos_patch("confirmar")
    $ st_gastos_ensaiar()
    $ projeto_publicar("startup")
    $ rw_entrega = projeto_entrega("startup")
    "A revisão foi incorporada."
    "Demonstração pronta para salvar."
    return

testsuite avaliacao_projeto:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase save_antigo_sem_evidencia_nao_recebe_nota_inventada:
        parameter rota = ["saude", "startup", "corporativo"]
        assert eval projeto_avaliar(rota)["status"] == "nao_avaliado"
        assert eval route_final_grade(rota) is None
        assert eval not projeto_aprendizagem(rota)["demonstrada"]

    testcase amizade_nao_compensa_falha:
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("nome_ausente")
        $ projeto_publicar("saude")
        python:
            for cid in route_team("saude"):
                setattr(store, "amizade_" + cid, 10.0)
        assert eval projeto_avaliar("saude")["status"] == "revisao"
        assert eval projeto_avaliar("saude")["casos"]["duplicata"]["resultado"] == "nao_observado"

    testcase editar_invalida_ensaio_sem_apagar_entrega_anterior:
        $ sa_cadastro_aberta = True
        $ pistas_usadas.add("saude_p_cpf")
        $ sa_cadastro_selecionar("gravar")
        $ sa_cadastro_posicionar(2)
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        $ projeto_publicar("saude")
        $ rw_entrega = projeto_entrega("saude")
        $ sa_cadastro_posicionar(0)
        assert eval projeto_entrega("saude") == rw_entrega
        assert eval projeto_avaliar("saude")["status"] == "consistente"
        $ projeto_publicar("saude")
        assert eval projeto_avaliar("saude")["status"] == "pendente"
        assert eval projeto_historico["saude"][0] == rw_entrega

    testcase publicacao_nao_reusa_testes_de_outra_revisao:
        $ st_gastos_iniciar()
        $ st_gastos_patch("confirmar")
        $ st_gastos_ensaiar()
        $ projeto_publicar("startup")
        assert eval projeto_avaliar("startup")["status"] == "consistente"
        $ st_gastos_patch("abrir")
        $ projeto_publicar("startup")
        assert eval projeto_avaliar("startup")["status"] == "pendente"

    testcase projeto_corrigido_preserva_primeira_tentativa:
        $ decisao("st_d16_abordagem", False)
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ st_gastos_patch("confirmar")
        $ st_gastos_ensaiar()
        $ projeto_publicar("startup")
        assert eval aprendizagem["st_d16_abordagem"] is False
        assert eval projeto_aprendizagem("startup")["demonstrada"]
        assert eval projeto_aprendizagem("startup")["primeiro_status"] == "revisao"
        assert eval not projeto_publicar("startup")
        assert eval len(projeto_historico["startup"]) == 1

    testcase autoavaliacao_nao_e_demonstracao:
        $ escritas["saude_texto"] = {"status": "confirmado", "checks": 4}
        assert eval not projeto_aprendizagem("saude")["demonstrada"]

    testcase painel_publicar_e_voltar:
        $ chosen_job = "saude"
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("nome_ausente")
        $ renpy.pop_call()
        run Jump("rw_teste_entrega_ui")
        pause until screen "projeto_painel"
        click id "projeto_incorporar"
        assert eval projeto_avaliar("saude")["status"] == "revisao"
        click id "projeto_fechar"
        advance until "Painel de entrega encerrado."

    testcase save_reabre_mesma_demonstracao:
        run Jump("rw_teste_entrega_save")
        advance until "Demonstração pronta para salvar."
        run FileSave("rw_entrega_projeto", confirm=False)
        pause 0.3
        $ st_gastos_patch("abrir")
        $ projeto_publicar("startup")
        run FileLoad("rw_entrega_projeto", confirm=False)
        pause until eval projeto_avaliar("startup")["status"] == "consistente"
        assert eval projeto_entrega("startup") == rw_entrega
        assert eval projeto_avaliar("startup")["status"] == "consistente"

    testcase fonte_maior_escape_fecha_uma_camada:
        $ persistent.texto_maior = True
        $ sa_cadastro_aberta = True
        run Show("sa_oficina_cadastro_tela")
        pause until screen "sa_oficina_cadastro_tela"
        click id "sa_cadastro_entrega"
        pause until screen "projeto_painel"
        assert eval renpy.get_widget("projeto_painel", "projeto_status").style.size == 34
        keysym "K_ESCAPE"
        assert not screen "projeto_painel"
        assert screen "sa_oficina_cadastro_tela"
        keysym "K_ESCAPE"
        assert screen "say"
