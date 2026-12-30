# Régua das 72 horas e desafio do Kauã (J07 e J08), em cópias do 48215.
# O runner avalia `assert eval` duas vezes: toda ação roda antes, numa linha com $.
label rw_teste_limite:
    "Antes da régua."
    $ co_limite_palpitar(True)
    $ co_limite_testar()
    "Depois do teste de 72 horas."
    return

testsuite evo_bancadas_limite:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()

    testcase so_o_primeiro_minuto_e_recusado:
        python:
            for minutos, fecha in ((4319, False), (4320, True), (4321, True)):
                fechou, chamado = co_limite_executar(minutos)
                assert fechou == fecha
                assert chamado["estado"] == chamado["estado_publico"] == ("Resolvido" if fecha else "Em atendimento")
                assert chamado["solucao"] == (CO_FAROL_RN07 if fecha else "")
                assert len(chamado["historico"]) == (2 if fecha else 1)
        assert eval [co_limite_horas(m) for m in CO_LIMITE_PERTO] == ["71h59", "72h00", "72h01"]

    testcase rio_e_manaus_no_mesmo_instante:
        python:
            esperado = {4319: ("10:59", "09:59"), 4320: ("11:00", "10:00"), 4321: ("11:01", "10:01")}
            for minutos, horas in esperado.items():
                agora = CO_LIMITE_AVISO + minutos
                locais = [co_limite_relogio(agora, fuso) for nome, fuso in CO_LIMITE_FUSOS]
                assert tuple(l[1] for l in locais) == horas
                assert [l[0] for l in locais] == ["quinta", "quinta"]
                # O prazo sai da diferença entre instantes, então cada cidade conta o mesmo tempo.
                for nome, fuso in CO_LIMITE_FUSOS:
                    assert (agora + fuso) - (CO_LIMITE_AVISO + fuso) == minutos
        assert eval co_limite_relogio(CO_LIMITE_AVISO, -180) == ("segunda", "11:00")
        assert eval co_limite_relogio(CO_LIMITE_AVISO, -240) == ("segunda", "10:00")

    testcase tres_copias_do_kaua:
        python:
            vistos = {}
            for nome, limite, motivo in CO_LIMITE_COPIAS:
                vistos[nome] = (co_limite_executar(4319, limite)[0], co_limite_executar(4320, limite)[0], co_limite_executar(4321, limite)[0])
        assert eval vistos == {"cedo": (True, True, True), "certa": (False, True, True), "tarde": (False, False, True)}
        # 71 horas redondas não separa a cópia que fecha cedo da certa.
        assert eval not co_limite_executar(71 * 60, 4319)[0]

    testcase palpite_antes_e_regua_acumula:
        $ rw_ok = co_limite_testar()
        assert eval not rw_ok and co_limite_testes == []
        $ co_limite_palpitar(False)
        $ co_limite_testar()
        assert eval co_limite_ultimo["fechou"] and not co_limite_ultimo["previu"]
        $ co_limite_passo(-1)
        assert eval co_limite_minutos == 4319 and co_limite_palpite is None and co_limite_ultimo == {}
        $ co_limite_palpitar(False)
        $ co_limite_testar()
        assert eval co_limite_ultimo["previu"] and not co_limite_ultimo["fechou"]
        assert eval not co_limite_perto_testado()
        $ rw_ok = co_limite_desafiar()
        assert eval not rw_ok
        $ co_limite_escolher(4321)
        $ co_limite_palpitar(True)
        $ co_limite_testar()
        assert eval co_limite_perto_testado() and len(co_limite_testes) == 3
        $ co_limite_escolher(78 * 60)
        $ rw_ok = co_limite_passo(1)
        assert eval not rw_ok and co_limite_minutos == 78 * 60

    testcase evidencia_rotina72_preservada:
        $ antes = co_farol_dados_iniciais()
        $ co_limite_palpitar(True)
        $ co_limite_testar()
        assert eval co_farol_evidencias == {} and co_farol_testes == {}
        $ co_farol_escolher_patch("atomico")
        $ co_farol_ensaiar("rotina72")
        $ direta = dict(co_farol_evidencias["rotina72"])
        $ co_farol_evidencias = {}
        $ co_limite_palpitar(True)
        $ co_limite_testar()
        assert eval co_farol_evidencias["rotina72"] == direta and direta["resultado"] == "passou"
        assert eval direta["antes"] == antes and direta["depois"]["48215"]["historico"][:-1] == antes["48215"]["historico"]
        $ co_limite_passo(-1)
        $ co_limite_palpitar(True)
        $ co_limite_testar()
        assert eval co_farol_evidencias["rotina72"] == direta and co_farol_registros == antes
        # O erro de fuso do relatório antigo continua fora desta mudança.
        assert eval "bug de fuso fora desta mudança" in co_farol_registros["48215"]["nota_interna"]

    testcase desafio_inteiro_sem_pontos:
        $ co_limite_testes = [(4319, False), (4320, True), (4321, True)]
        $ rw_antes = (dict(aprendizagem), amizade_co_dev)
        $ co_limite_desafiar()
        $ rw_ok = co_limite_julgar("tarde")
        assert eval not rw_ok
        $ co_limite_desafio_testar()
        $ co_limite_julgar("tarde")
        assert eval co_limite_explicacao().startswith("Achou!") and "72h00" in co_limite_explicacao()
        $ co_limite_proxima()
        assert eval co_limite_desafio["copia"] == 1 and co_limite_desafio["testes"] == []
        $ co_limite_desafio_testar()
        $ co_limite_julgar("certa")
        assert eval "faltou testar 71h59." in co_limite_explicacao()
        $ co_limite_proxima()
        $ co_limite_desafio_testar()
        $ co_limite_julgar("certa")
        assert eval co_limite_explicacao().startswith("Quase.") and "71h59" in co_limite_explicacao()
        $ rw_ok = co_limite_proxima()
        assert eval not rw_ok
        $ co_limite_encerrar(guardar=True)
        assert eval co_limite_nota and co_limite_rodada == 1 and co_limite_desafio == {}
        assert eval "análise de valor limite" in co_farol_documento()
        assert eval rw_antes == (dict(aprendizagem), amizade_co_dev)
        $ co_limite_desafiar()
        assert eval co_limite_copia()[0] == "cedo"

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_limite")
        pause until "Antes da régua."
        advance until "Depois do teste de 72 horas."
        assert eval co_limite_testes == [(4320, True)]
        run FileSave("evo_limite", confirm=False)
        run Rollback()
        pause until "Antes da régua."
        assert eval co_limite_testes == [] and co_limite_ultimo == {}
        run FileLoad("evo_limite", confirm=False)
        pause until "Depois do teste de 72 horas."
        assert eval co_limite_testes == [(4320, True)] and co_limite_ultimo["fechou"]
        run FileDelete("evo_limite", confirm=False)
