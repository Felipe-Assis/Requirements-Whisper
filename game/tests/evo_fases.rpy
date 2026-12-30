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
