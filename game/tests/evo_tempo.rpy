label rw_teste_evo_tempo:
    $ amizade_st_mentora = 3
    $ set_time(17, 30)
    "Antes de tempo."
    $ set_time(19, 40)
    "Depois de tempo."
    return

testsuite evo_tempo:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_evo_tempo")
        pause until "Antes de tempo."
        advance until "Depois de tempo."
        assert eval rw_tempo("saude", 6, "terca")["chove"]
        run FileSave("evo_tempo", confirm=False)
        run Rollback()
        pause until "Antes de tempo."
        assert eval not rw_tempo("saude", 6, "terca")["chove"]
        assert eval amizade_st_mentora == 3
        run FileLoad("evo_tempo", confirm=False)
        pause until "Depois de tempo."
        assert eval rw_tempo("saude", 6, "terca")["chove"]
        assert eval amizade_st_mentora == 3
        run FileDelete("evo_tempo", confirm=False)

    testcase dias_e_pancadas:
        python:
            for rota in ("startup", "corporativo", "saude"):
                for semana in range(1, 9):
                    livre = rw_tempo(rota, semana, "livre", 20)
                    assert livre["graus"] == (30, 27, 28, 30, 25, 26, 27, 24)[semana - 1]
                    assert livre == rw_tempo(rota, semana, livre["dia"], 20)
                    for dia in ("segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"):
                        previsao = rw_tempo(rota, semana, dia, 13)
                        assert previsao["icone"] and previsao["texto"]
                assert not rw_tempo(rota, 1, "sexta", 17)["chove"]
                assert rw_tempo(rota, 1, "sexta", 19)["chove"]
                assert rw_tempo(rota, 2, "terca", 8)["chove"]
                assert not rw_tempo(rota, 2, "sexta", 8)["chove"]
                assert rw_tempo(rota, 5, "livre", 16, "joice_casa")["chove"]
                for local in ("casa_joice", "joice_campus", "predio_projeto"):
                    assert rw_tempo(rota, 5, "livre", 19, local)["chove"]
                assert not rw_tempo(rota, 5, "livre", 16, "aterro")["chove"]
                assert not rw_tempo(rota, 5, "livre", 16, "praca_campus")["chove"]
                jardim = rw_tempo(rota, 5, "livre", 16, "jardim_joice")
                assert not jardim["chove"] and jardim["icone"] == "nuvem"
                assert rw_tempo(rota, 6, "livre", 20)["chove"] == (rota == "saude")
                assert rw_tempo(rota, 6, "segunda", 7)["chove"]
                assert rw_tempo(rota, 6, "terca", 17)["icone"] == ("sol" if rota == "startup" else "chuva")
                assert not rw_tempo(rota, 6, "terca", 17)["chove"]
                assert rw_tempo(rota, 6, "terca", 18)["chove"] == (rota != "startup")
                assert not rw_tempo(rota, 6, "quarta", 3)["chove"]
                assert not rw_tempo(rota, 8, "sabado", 3)["chove"]
            assert rw_tempo("saude", 1, "livre", 19)["chove"]
            assert not rw_tempo("saude", 1, "segunda", 19)["chove"]
            assert rw_tempo("startup", 5, "livre")["dia"] == "segunda"
            assert rw_tempo("saude", 7, "livre")["dia"] == "testes"
            assert rw_tempo("saude", 8, "livre")["dia"] == "ultimo_dia"
            assert rw_tempo("corporativo", 7, "livre")["dia"] == "quinta"
            assert rw_tempo("startup", 6, "sexta")["texto"] == _("Sol")

    testcase madrugada_da_terca:
        python:
            for rota in ("saude", "corporativo", "startup"):
                for hora in (0, 3, 5):
                    assert rw_tempo(rota, 6, "terca", hora)["chove"] == (rota != "startup")
                assert not rw_tempo(rota, 6, "terca", 6)["chove"]
