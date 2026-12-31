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

    testcase dias_das_cenas:
        # Cada virada da tabela é uma hora que a cena, ou o trecho que ela chama, marca mesmo, e na mesma ordem.
        python:
            for rw_t_cena, rw_t_dias in RW_TEMPO_CENAS.items():
                assert renpy.has_label(rw_t_cena), rw_t_cena
                assert all([d is None or d in CEL_DIAS for d in rw_t_dias[:1] + tuple([v[1] for v in rw_t_dias[1:]])]), rw_t_cena
                if len(rw_t_dias) > 1:
                    rw_t_no = renpy.game.script.lookup(rw_t_cena)
                    rw_t_texto = renpy.file(rw_t_no.filename.replace("\\", "/").split("game/", 1)[1]).read().decode("utf-8")
                    rw_t_texto = rw_t_texto.split("label " + rw_t_cena, 1)[1].replace("call co_17b_arquivo ", "set_time(17, 0)")
                    rw_t_onde = [rw_t_texto.find("set_time(%d, %d)" % v[0]) for v in rw_t_dias[1:]]
                    assert -1 not in rw_t_onde and rw_t_onde == sorted(rw_t_onde), (rw_t_cena, rw_t_onde)

    testcase celular_sabe_o_dia_da_cena:
        # Na semana 6 a segunda chove e a terça não: sem o dia, o alto do celular ficava sem previsão.
        $ chosen_job = "startup"
        $ agenda_entrar_semana(6)
        $ _preferences.transitions = 0
        run Jump("st_16_codificacao")
        pause until "Semana 6, terça-feira."
        assert eval cel_dia == (6, "terca") and cel_tempo()["texto"] == "Sol" and cel_dia_texto() == "terça, semana 6"
        # Uma cena que passa por três dias, com o tempo livre no meio.
        $ agenda_entrar_semana(8)
        $ rw_tempo_label("st_18_lancamento", False)
        assert eval cel_dia_texto() == "segunda, semana 8"
        $ set_time(9, 0)
        assert eval cel_dia_texto() == "segunda, semana 8"
        $ set_time(12, 0)
        assert eval cel_dia_texto() == "quarta, semana 8"
        $ im_iniciar(8)
        $ set_time(14, 20)
        assert eval cel_dia_texto() == "quarta, semana 8"
        $ im_encerrar(8)
        $ set_time(14, 20)
        assert eval cel_dia_texto() == "quinta, semana 8" and rw_tempo_viradas == ()
        $ rw_tempo_label("im_ponto_parada", False)
        assert eval cel_dia_texto() == "semana 8"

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
