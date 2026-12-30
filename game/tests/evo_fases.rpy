label rw_teste_evo_fases:
    $ amizade_st_mentora = 3
    $ st_escolher_candidata("A")
    "Antes de fases."
    $ st_resultado_rafa("conserto")
    $ st_enviar_revisao()
    $ st_liberar_granago()
    "Depois de fases."
    return

testsuite evo_fases:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_evo_fases")
        pause until "Antes de fases."
        advance until "Depois de fases."
        assert eval st_candidata_original == "A" and st_versao_bia() == "B" and st_granago_percentual == 10
        run FileSave("evo_fases", confirm=False)
        run Rollback()
        pause until "Antes de fases."
        assert eval st_candidata_efetiva() == "A" and st_versao_bia() is None and not st_granago_percentual
        assert eval amizade_st_mentora == 3
        run FileLoad("evo_fases", confirm=False)
        pause until "Depois de fases."
        assert eval rw_fase_produto("startup", 8)["patch"] == "confirmar"
        assert eval st_candidata_original == "A" and st_versao_bia() == "B" and st_granago_percentual == 10
        assert eval amizade_st_mentora == 3
        run FileDelete("evo_fases", confirm=False)

    testcase matriz_plantao:
        python:
            for original in (None, "A", "B"):
                for rafa in ("recusou", "testou", "conserto"):
                    store.st_candidata_original = store.st_rafa_resultado = store.st_granago_revisao = None
                    store.st_granago_percentual = 0
                    if original:
                        st_escolher_candidata(original)
                        assert not st_escolher_candidata("B")
                    if original == "B" and rafa == "conserto":
                        assert not st_resultado_rafa(rafa)
                        continue
                    assert st_resultado_rafa(rafa)
                    assert not st_resultado_rafa("recusou")
                    assert not st_liberar_granago()
                    assert st_enviar_revisao() and not st_enviar_revisao()
                    assert st_versao_bia() is None
                    assert st_liberar_granago() and not st_liberar_granago()
                    assert st_candidata_original == original
                    assert st_versao_bia() == ("B" if original == "B" or rafa == "conserto" else "A")
                    assert st_granago_percentual == 10 and not st_escolher_candidata("B")
            assert st_amizade_equipe() == 0

    testcase doze_momentos:
        python:
            for rota in ("startup", "saude", "corporativo"):
                assert rw_fase_produto(rota, 8)["desde"] == 6
            store.st_granago_revisao, store.st_granago_percentual = "A", 10
            rw_app_apresentar("publicacao_byebyefumo", "saude", 8)
            rw_app_apresentar("implantacao_compasso", "corporativo", 8)
            for rota in ("startup", "saude", "corporativo"):
                for semana, inicio in enumerate((1, 1, 3, 3, 3, 6, 6, 8), 1):
                    fase = rw_fase_produto(rota, semana)
                    assert fase["desde"] == inicio
                    assert fase["autor"] and fase["mudanca"] and fase["pendencia"] and fase["acoes"]
            assert rw_fase_produto("startup", 1)["patch"] is None
            assert st_rascunho_granago()["patch"] == "abrir"
            store.chosen_job = "saude"
            assert rw_fase_produto("startup", 7)["versao"] is None
            store.chosen_job = "startup"
            assert rw_fase_produto("startup", 7)["versao"] == "A"
            assert rw_fase_produto("startup", 3)["patch"] == "confirmar"
            assert rw_fase_produto("saude", 1)["legado"]
            assert not rw_fase_produto("saude", 3)["provisorio"]
            store.pistas_usadas = {"saude_p_cpf"}
            assert rw_fase_produto("saude", 6)["provisorio"]
            assert rw_fase_produto("saude", 7)["ficha"]["documento"] == ""
            assert rw_fase_produto("corporativo", 1)["vpn"]["solucao"] == ""
            assert rw_fase_produto("corporativo", 6)["senha"]["id"] == "48215"

    testcase compasso_antes_e_depois_da_implantacao:
        python:
            rw_app_apresentar("chegada_corporativo", "corporativo", 1)
            sexta = rw_fase_produto("corporativo", 8)
            assert sexta["desde"] == 6 and "reabrir" not in sexta["acoes"]
            assert rw_apps("celular", "corporativo", 8)["compasso"] == "consulta"
            assert rw_app_apresentar("implantacao_compasso", "corporativo", 8)
            janela = rw_fase_produto("corporativo", 8)
            assert janela["desde"] == 8 and janela["selo"] == _("Publicado")
            assert "reabrir" in janela["acoes"]
            assert rw_apps("celular", "corporativo", 8)["compasso"] == "reabrir"
            assert rw_apps("celular", "corporativo", 7)["compasso"] == "consulta"
            store.co_negociacao_opcao = "investigar_agora"
            assert rw_fase_produto("corporativo", 8)["piloto"]

    testcase chamado_nas_quatro_fases:
        python:
            chaves = set(rw_fase_produto("corporativo", 1)["vpn"])
            for semana in (1, 3, 6, 7, 8):
                if semana == 8:
                    rw_app_apresentar("implantacao_compasso", "corporativo", 8)
                fase = rw_fase_produto("corporativo", semana)
                vpn, sgc = fase["vpn"], fase["sgc"]
                assert set(vpn) == set(sgc) == chaves and vpn is not sgc
                assert vpn["id"] == "48213" and vpn["solicitante"] == NOME_CO_SOLICITANTE
                if semana in (6, 7):
                    assert vpn == sgc and vpn["estado"] == _("Em atendimento")
                if semana == 8:
                    assert vpn == sgc and vpn["estado"] == _("Resolvido")
                    assert vpn["solucao"] and vpn["atendente"] == NOME_CO_DEV
                    assert "historico" not in vpn

    testcase outro_lado_sem_mudar_a_candidata:
        python:
            store.chosen_job = "startup"
            for original, outra in (("A", "B"), ("B", "A")):
                store.st_candidata_original = original
                for semana in (6, 7):
                    lado = rw_fase_produto("startup", semana, outro_lado=True)
                    assert lado["versao"] == outra and st_candidata_efetiva() == original
                    assert lado["patch"] != rw_fase_produto("startup", semana)["patch"]
            st_enviar_revisao()
            st_liberar_granago()
            lado = rw_fase_produto("startup", 8, outro_lado=True)
            assert lado["percentual"] == 90 and lado["patch"] is None and lado["versao"] is None
            assert lado["acoes"] == ("lancar", "excluir_conta") and lado["reenvio_unico"]
            assert rw_fase_produto("startup", 8)["percentual"] == 10 and st_versao_bia() == "B"

    testcase amostras_em_centavos:
        python:
            for caso, total in (("beta", 3380), ("tunel", 1400), ("rafa", 10500),
                                ("cafe", 1200), ("duplicado", 1900), ("bia", 10000), ("reenvio", 10500)):
                linhas = st_amostra_granago(caso)
                assert len({l["id"] for l in linhas}) == len(linhas)
                assert all(type(l["valor"]) is int and l["icone"] for l in linhas)
                assert sum(l["valor"] for l in linhas) == total
            for versao, cancelado in (("A", 8000), ("B", 10000)):
                store.st_candidata_original = versao
                estado = rw_fase_produto("startup", 6)
                for acao, total in (("abrir", cancelado), ("cancelar", cancelado)):
                    assert _st_gastos_operar(estado, acao, "AL-18")
                    assert sum(l["valor"] for l in estado["linhas"]) == total
            for acao, total in (("abrir", 10000), ("confirmar", 8000), ("desfazer", 10000)):
                assert _st_gastos_operar(estado, acao, "AL-18")
                assert sum(l["valor"] for l in estado["linhas"]) == total
            assert not st_oficina_gastos and not st_granago_percentual
