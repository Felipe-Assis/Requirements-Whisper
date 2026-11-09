# Convivência opcional pelo mesmo motor de ações usado no mapa.
label rw_joice_oito_semanas(rota, modo):
    $ chosen_job = rota
    $ joice_apresentar()
    $ item_caneta = True
    $ caneta_emprestada_para = ""
    $ autopiloto.ligar(rota, modo)
    $ renpy.dynamic("rw_joice_semana")
    $ rw_joice_semana = 1
    while rw_joice_semana <= 8:
        $ set_time(*im_dados(rw_joice_semana)["inicio"])
        $ energia_semana = 10
        $ im_iniciar(rw_joice_semana)
        $ im_local = joice_local(rw_joice_semana)
        call im_executar(rw_joice_semana, ("acao", im_local, "conversar", "joice")) from _rw_joice_acoes
        $ im_encerrar(rw_joice_semana)
        $ rw_joice_semana += 1
    $ autopiloto.concluir("ok")
    "Fim dos encontros com Joice."
    return

testsuite joice_percurso:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")

    after testcase:
        $ autopiloto.desligar()

    testcase oito_encontros_nas_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter modo = ["primeira", "ultima"]
        run Call("rw_joice_oito_semanas", rota, modo)
        pause until eval autopiloto.terminou() timeout 180
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        assert eval autopiloto.relatorio()["imagens_nao_encontradas"] == []
        assert eval set(joice_encontros) == set(range(1, 9))
        assert eval all(e["rota"] == rota for e in joice_encontros.values())
        assert eval registros_contagem()[0] == 0 and aprendizagem == {}
        assert eval projeto_entrega(rota) is None
        assert eval (joice_convite_casa if modo == "primeira" else not joice_convite_casa)
        if eval modo == "primeira":
            assert eval joice_encontros[3]["local"] == "joice_casa"
            assert eval item_caneta and caneta_emprestada_para == ""
        else:
            assert eval joice_encontros[3]["local"] == "joice_campus"
        run FileSave("rw_joice_percurso", confirm=False)
        pause 0.2
        $ joice_encontros = {}
        run FileLoad("rw_joice_percurso", confirm=False)
        pause until eval len(joice_encontros) == 8
        assert eval joice_encontros[8]["rota"] == rota
