# Os preparos reconstituem o passado. A ação precisa estar disponível no mapa
# e devolver o controle depois da cena, mesmo quando há outra escolha no fim.
label rw_ineditas_acao(cena, alvo):
    $ autopiloto.ligar(current_route(), forcar=("Pedir uma opinião", "Parar para conversar"))
    $ autopiloto.ap.ineditas = {cena}
    $ renpy.dynamic("rw_ine_op")
    $ rw_ine_op = autopiloto._preferir_ineditas(im_semana_atual)
    if rw_ine_op and rw_ine_op["alvo"] == alvo:
        call im_executar(im_semana_atual, rw_ine_op["valor"])
    $ autopiloto.concluir()
    "Fim da ação."
    return

label rw_ineditas_copa:
    $ autopiloto.ligar("saude")
    call copa_visita_publica
    $ autopiloto.concluir()
    "Fim da consulta."
    return

label rw_ineditas_fio(cid, cena):
    $ chosen_job = "saude"
    $ autopiloto.ligar(chosen_job)
    $ autopiloto.ap.ineditas = {cena}
    $ renpy.dynamic("rw_ine_op", "rw_ine_sem")
    $ rw_ine_sem = 1
    while rw_ine_sem <= 3:
        $ set_time(*im_dados(rw_ine_sem)["inicio"])
        $ im_iniciar(rw_ine_sem)
        $ rw_ine_op = autopiloto._preferir_ineditas(rw_ine_sem)
        if rw_ine_op and rw_ine_op["alvo"] == cid:
            call im_executar(rw_ine_sem, rw_ine_op["valor"])
        $ im_encerrar(rw_ine_sem)
        $ rw_ine_sem += 1
    $ autopiloto.concluir()
    "Fim das três semanas."
    return

testsuite evo_ineditas:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")

    after testcase:
        $ autopiloto.desligar()

    testcase descanso_bloqueia_o_outro_local:
        parameter local = ["cafe", "aterro"]
        $ chosen_job = "corporativo"
        $ im_iniciar(7)
        $ rw_ine_cena = "im_corporativo_s7_descansar_" + local
        $ rw_ine_outra = "im_corporativo_s7_descansar_" + ("aterro" if local == "cafe" else "cafe")
        assert eval {op["alvo"] for op in im_opcoes(7) if op["acao"] == "descansar"} >= {"cafe", "aterro"}
        run Call("rw_ineditas_acao", rw_ine_cena, local)
        pause until eval autopiloto.terminou() timeout 60
        assert eval rw_ine_cena in autopiloto.ap.labels and not autopiloto.ap.ineditas
        $ autopiloto.ap.ineditas.add(rw_ine_outra)
        assert eval autopiloto._preferir_ineditas(7) is None
        assert eval not autopiloto.relatorio()["erros"]

    testcase terceira_conversa:
        parameter pessoa = ["ai", "management", "project", "quality", "security"]
        $ rw_ine_cid = "developer_" + pessoa
        $ rw_ine_cena = "im_saude_fio_" + rw_ine_cid + "_3"
        run Call("rw_ineditas_fio", rw_ine_cid, rw_ine_cena)
        pause until eval autopiloto.terminou() timeout 60
        assert eval rw_ine_cena in autopiloto.ap.labels and not autopiloto.ap.ineditas
        assert eval saude_conversas(rw_ine_cid) == 3
        assert eval not autopiloto.relatorio()["erros"]

    testcase opiniao:
        parameter eid = ["primos_bandejao", "joana_sessao", "ademar_quadro", "nara_janela_1"]
        $ evo_gente_mundo(eid)
        if eval eid in ("joana_sessao", "ademar_quadro"):
            $ rw_mp_etapas("copa_aterro", 5, "combinar", "conferir")
        $ rw_ine_cid = CONVIVENCIA_ENCONTROS[eid]["cid"]
        $ rw_ine_cena = GENTE_OPINIOES[rw_ine_cid][1]
        run Call("rw_ineditas_acao", rw_ine_cena, eid)
        pause until eval autopiloto.terminou() timeout 60
        assert eval rw_ine_cena in autopiloto.ap.labels and gente_visto("opiniao_" + rw_ine_cid)
        assert eval convivencia_memoria.get(eid) == im_semana_atual
        assert eval not autopiloto.relatorio()["erros"]

    testcase consulta_sem_o_trio:
        $ chosen_job, joice_conhecida = "saude", True
        $ im_iniciar(7)
        $ rw_mp_etapas("copa_aterro", 3, "combinar")
        $ im_local = "copa_mesa"
        $ im_mostrar_local({"poi": im_local})
        assert eval not favor_presentes(im_local, 7)
        run Call("rw_ineditas_copa")
        pause until eval autopiloto.terminou() timeout 60
        assert eval {"copa_outra_voz", "copa_consultar"}.issubset(autopiloto.ap.labels)
        assert eval not autopiloto.relatorio()["erros"]

    testcase namoro_antes_do_passeio:
        parameter semana = [7, 8]
        $ chosen_job, namoro_estado = "saude", "namoro"
        $ joice_apresentar()
        $ im_iniciar(semana)
        $ im_local = joice_local(semana)
        $ rw_ine_cena = "namoro_palmeiras" if semana == 7 else "namoro_brinde"
        run Call("rw_ineditas_acao", rw_ine_cena, "joice")
        pause until eval autopiloto.terminou() timeout 60
        assert eval rw_ine_cena in autopiloto.ap.labels and semana in joice_encontros
        assert eval not autopiloto.relatorio()["erros"]

    testcase passeio_depois_do_compromisso:
        parameter eid = ["aline_galeria", "aline_orla", "ademar_galeria", "lia_praca", "celia_galeria", "joana_cafe", "italo_cafe"]
        $ rw_ine_encontro = CONVIVENCIA_ENCONTROS[eid]
        $ chosen_job = rw_ine_encontro.get("rota") or "saude"
        if eval eid.startswith("aline_"):
            $ rw_mp_etapas("voluntariado", 4, "preparar")
            $ rw_mp_etapas("voluntariado", 5, "retorno")
            $ rw_mp_etapas("voluntariado", 6, "continuidade")
        elif eval eid == "ademar_galeria":
            $ rw_mp_etapas("cineclube", 5, "preparar")
            $ rw_mp_etapas("cineclube", 6, "evento")
            $ rw_mp_etapas("cineclube", 7, "retorno", "continuidade")
        elif eval eid == "lia_praca":
            $ rw_cv_passado_jantar(cid="favor_lia", eid=eid)
        $ evo_gente_base(rw_ine_encontro["semana_max"], [rw_ine_encontro["cid"]])
        $ evo_gente_livres(())
        $ im_local = rw_ine_encontro["poi"]
        assert eval eid in convivencia_agenda()
        run Call("rw_ineditas_acao", rw_ine_encontro["label"], eid)
        pause until eval autopiloto.terminou() timeout 60
        assert eval rw_ine_encontro["label"] in autopiloto.ap.labels
        assert eval convivencia_memoria.get(eid) == im_semana_atual
        assert eval not autopiloto.relatorio()["erros"]
