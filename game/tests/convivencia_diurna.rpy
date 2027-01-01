# Simula a agenda com os conhecidos liberados e sem outro compromisso.
init python:
    def rw_cv_passeios_diurnos(rota):
        store.chosen_job = rota
        esperados = {"guto_praca", "rafa_praca", "nara_aterro", "bento_aterro", "tomas_orla"}
        if rota == "saude":
            esperados.add("ivo_praca")
            npc_encontro_registrar("saude_npc_ivo", 2)
            npc_retorno_concluir("saude_npc_ivo", 4)
        for eid in esperados:
            store.chat_conhecidos_semana[CONVIVENCIA_ENCONTROS[eid]["cid"]] = 3
        possiveis = {}
        for semana in range(4, 9):
            set_time(*im_dados(semana)["inicio"])
            im_iniciar(semana)
            for op in im_opcoes(semana):
                eid = op["alvo"]
                if op["acao"] == "convivencia" and eid in esperados:
                    chegada = _im_minutos_do_dia() + op["min_desloc"]
                    if chegada < 19 * 60:
                        possiveis.setdefault(eid, (semana, _im_hm(chegada)))
            # Deslocamento real a partir do ponto de partida do bloco. Com o
            # relógio ainda de dia, o mapa já deve retirar a chegada noturna.
            origem = store.im_local
            for eid in set(convivencia_agenda()) & esperados:
                poi = CONVIVENCIA_ENCONTROS[eid]["poi"]
                viagem = im_trajeto(origem, poi)["minutos"]
                assert viagem > 0, (rota, origem, poi)
                for chegada in (17 * 60 + 30, 18 * 60 + 59, 19 * 60, 19 * 60 + 1):
                    set_time(*_im_hm(chegada - viagem))
                    assert (eid in convivencia_agenda()) == (chegada < 19 * 60), (rota, semana, eid, chegada)
                set_time(*im_dados(semana)["inicio"])
        print("Chegadas", rota, possiveis)
        assert set(possiveis) == esperados, (rota, esperados - set(possiveis))

testsuite convivencia_diurna:
    testcase hora_da_chegada:
        parameter rota = ["saude", "startup", "corporativo"]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_cv_passeios_diurnos(rota)
