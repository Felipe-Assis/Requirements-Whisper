label rw_teste_evo_bastao:
    $ chosen_job = "startup"
    $ amizade_st_mentora = 3
    "Antes do bastão."
    $ rw_bastao_guardar("tunel", "bia")
    "Depois do bastão."
    return

testsuite evo_bastao:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_evo_bastao")
        pause until "Antes do bastão."
        assert eval not rw_bastao_ler()
        advance until "Depois do bastão."
        assert eval rw_bastao_ler() == ("tunel", "bia")
        run FileSave("evo_bastao", confirm=False)
        run Rollback()
        pause until "Antes do bastão."
        assert eval not rw_bastao_ler() and amizade_st_mentora == 3
        run FileLoad("evo_bastao", confirm=False)
        pause until "Depois do bastão."
        assert eval not rw_bastao_guardar("bia", "tunel")
        assert eval rw_bastao_ler() == ("tunel", "bia") and amizade_st_mentora == 3
        run FileDelete("evo_bastao", confirm=False)

    testcase dois_avisos_na_ordem_por_rota:
        python:
            for rota in ("saude", "startup", "corporativo"):
                store.chosen_job = rota
                assert not rw_bastao_ler()
                assert not rw_bastao_guardar("segundo", "")
                assert not rw_bastao_guardar("segundo", "segundo")
                assert rw_bastao_guardar("segundo", "primeiro")
                assert not rw_bastao_guardar("segundo", "primeiro")
                assert rw_bastao_ler() == ("segundo", "primeiro")
            assert len(rw_bastao_avisos) == 3
