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
            store.co_negociacao_opcao = "investigar_agora"
            janela = rw_fase_produto("corporativo", 8)
            assert janela["piloto"] and janela["vpn"]["historico"][1]["motivo"]
            assert janela["vpn"]["id"] == "48213" and janela["vpn"]["solicitante"] == NOME_CO_SOLICITANTE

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
