# Régua das 72 horas e desafio do Kauã (J07 e J08), em cópias do 48215.
# O runner avalia `assert eval` duas vezes: toda ação roda antes, numa linha com $.
label rw_teste_limite:
    "Antes da régua."
    $ co_limite_palpitar(True)
    $ co_limite_testar()
    "Depois do teste de 72 horas."
    return

# Telas. Capturas em RW_INSPECAO_DIR, com texto normal e maior.
label rw_teste_farol_bancada:
    $ rw_visitas = 0
    call co_oficina_resolucao
    "Bancada do Compasso encerrada."
    return

testsuite evo_bancadas:
    testsuite limite:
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

        testcase fechamento_gravado_nao_segue_a_consulta:
            # A rotina roda de hora em hora e grava quando as 72 horas se completaram: 72h00, 72h01 e 73h têm o mesmo fechamento.
            python:
                for minutos in (4320, 4321, 73 * 60):
                    gravado = co_limite_fechamento(co_limite_executar(minutos)[1])
                    assert [co_limite_relogio(gravado, fuso) for nome, fuso in CO_LIMITE_FUSOS] == [("quinta", "11:00"), ("quinta", "10:00")]
            assert eval co_limite_fechamento(co_limite_executar(4319)[1]) is None
            assert eval co_limite_relogio(CO_LIMITE_AVISO + 4321, -180) == ("quinta", "11:01")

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
            assert eval co_limite_minutos() == 4319 and co_limite_palpite is None and co_limite_ultimo == {}
            $ co_limite_palpitar(False)
            $ co_limite_testar()
            assert eval co_limite_ultimo["previu"] and not co_limite_ultimo["fechou"]
            assert eval not co_limite_perto_testado()
            $ rw_ok = co_limite_desafiar()
            assert eval not rw_ok
            $ co_limite_passo(2)
            $ co_limite_palpitar(True)
            $ co_limite_testar()
            assert eval co_limite_perto_testado() and len(co_limite_testes) == 3
            $ co_limite_passo(4)
            $ rw_ok = co_limite_passo(1)
            assert eval not rw_ok and co_limite_minutos() == 76 * 60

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

    testsuite compasso:
        before testcase:
            python hide:
                import renpy.test.testsettings as ts
                ts._test.timeout = 60
                renpy._rw_eb_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
                _preferences.text_cps = 0
                _preferences.transitions = 0
            if not screen "main_menu":
                run MainMenu(confirm=False)
            pause until screen "main_menu"
            run Start()
            pause until screen "say"
            $ chosen_job = "corporativo"
            $ player_name = "Ana"

        after testcase:
            python hide:
                persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_eb_prefs

        testcase regua_e_convite:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            run Jump("rw_teste_farol_bancada")
            advance until screen "co_oficina_farol"
            screenshot rw_insp.cap("farol_1_abre", maior)
            scroll id "co_farol_rolagem" amount 20
            click id "co_farol_limite"
            pause until screen "co_limite_tela"
            # Sem palpite, o botão não roda o teste.
            click id "co_limite_executar"
            assert eval co_limite_testes == [] and co_limite_ultimo == {}
            assert eval renpy.get_widget("co_limite_tela", "co_limite_kaua") is None
            screenshot rw_insp.cap("limite_1_abre", maior)
            click id "co_limite_menos"
            click id "co_limite_palpite_aberto"
            click id "co_limite_executar"
            assert eval co_limite_testes == [(4319, False)] and co_limite_ultimo["previu"]
            click id "co_limite_mais"
            click id "co_limite_palpite_aberto"
            click id "co_limite_executar"
            assert eval co_limite_ultimo["fechou"] and not co_limite_ultimo["previu"]
            click id "co_limite_mais"
            click id "co_limite_palpite_fecha"
            click id "co_limite_executar"
            click id "co_limite_menos"
            click id "co_limite_palpite_fecha"
            click id "co_limite_executar"
            screenshot rw_insp.cap("limite_2_virou", maior)
            click id "co_limite_kaua"
            advance until screen "choice"
            assert not screen "co_oficina_farol"
            screenshot rw_insp.cap("limite_3_kaua", maior)
            click "Manda. Vou achar com poucos testes."
            pause until screen "co_limite_tela"
            click id "co_limite_executar"
            click id "co_limite_menos"
            click id "co_limite_executar"
            screenshot rw_insp.cap("limite_4_desafio", maior)
            run FileSave("evo_desafio", confirm=False)
            click id "co_limite_veredito_tarde"
            pause until screen "co_limite_quadro"
            pause 0.3
            screenshot rw_insp.cap("limite_5_veredito", maior)
            run FileLoad("evo_desafio", confirm=False)
            pause until screen "co_limite_tela"
            assert eval len(co_limite_desafio["testes"]) == 2 and co_limite_desafio["veredito"] is None
            run FileDelete("evo_desafio", confirm=False)
            click id "co_limite_parar"
            pause until screen "co_oficina_farol"
            assert eval co_limite_desafio == {}
            click id "co_farol_sair"
            advance until "Bancada do Compasso encerrada."

        testcase quarto_teste_so_conta_com_palpite:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ co_farol_iniciar()
            run Show("co_oficina_farol", etapa="resolucao", em_cena=False)
            click id "co_farol_legado"
            click id "co_farol_patch_atomico"
            # A bancada não tem outro botão para as 72 horas: três casos e a régua.
            assert eval renpy.get_widget("co_oficina_farol", "co_farol_caso_rotina72") is None
            $ co_farol_ensaiar("normal")
            $ co_farol_ensaiar("vazio")
            $ co_farol_ensaiar("outro")
            scroll id "co_farol_rolagem" amount 20
            click id "co_farol_limite"
            pause until screen "co_limite_tela"
            click id "co_limite_executar"
            assert eval "rotina72" not in co_farol_testes and not co_farol_testes_prontos()
            assert eval "com palpite vale como evidência" in co_limite_em_teste()[1]
            # 72h01 fecha, mas a evidência é o 72h00.
            click id "co_limite_mais"
            click id "co_limite_palpite_fecha"
            click id "co_limite_executar"
            assert eval co_limite_ultimo["fechou"] and "rotina72" not in co_farol_testes
            $ renpy.restart_interaction()
            pause 0.3
            $ rw_lida = renpy.get_screen("co_limite_tela")._tts_all(False)
            assert eval "Rio: quinta, 11:00" in rw_lida and "Rio: quinta, 11:01" in rw_lida and "Manaus: quinta, 10:00" in rw_lida
            screenshot rw_insp.cap("limite_6_fechamento", maior)
            click id "co_limite_menos"
            click id "co_limite_palpite_aberto"
            click id "co_limite_executar"
            # Palpite errado também vale: o que conta é ter previsto antes de ver.
            assert eval co_farol_testes["rotina72"] == "passou" and co_farol_testes_prontos()
            assert eval "já vale como evidência" in co_limite_em_teste()[1]
            click id "co_limite_voltar"
            assert not screen "co_limite_tela"

        testcase outra_mudanca_avisa_que_nao_vale:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ co_farol_iniciar()
            $ co_farol_escolher_patch("todos")
            run Show("co_oficina_farol", etapa="resolucao", em_cena=False)
            scroll id "co_farol_rolagem" amount 20
            click id "co_farol_limite"
            pause until screen "co_limite_tela"
            click id "co_limite_palpite_fecha"
            click id "co_limite_executar"
            assert eval co_limite_ultimo["fechou"] and co_farol_testes == {} and co_farol_evidencias == {}
            assert eval "Não vale como evidência" in co_limite_em_teste()[1] and "Aplicar a todos os chamados" in co_limite_em_teste()[1]
            assert eval renpy.get_widget("co_limite_tela", "co_limite_em_teste") is not None
            $ renpy.restart_interaction()
            pause 0.3
            screenshot rw_insp.cap("limite_7_nao_vale", maior)

        testcase regua_so_no_teclado:
            $ co_farol_iniciar()
            run Show("co_limite_tela")
            pause until screen "co_limite_tela"
            $ renpy.set_focus("co_limite_tela", "co_limite_menos")
            pause 0.2
            keysym "K_RETURN"
            assert eval co_limite_minutos() == 4319
            $ renpy.set_focus("co_limite_tela", "co_limite_palpite_aberto")
            pause 0.2
            keysym "K_RETURN"
            keysym "K_DOWN"
            keysym "K_RETURN"
            assert eval co_limite_testes == [(4319, False)]
            keysym "K_ESCAPE"
            assert not screen "co_limite_tela"

        testcase desafio_pelo_notebook:
            $ co_farol_iniciar()
            $ co_limite_testes = [(4319, False), (4320, True), (4321, True)]
            run Show("co_oficina_farol", etapa="resolucao", em_cena=False)
            scroll id "co_farol_rolagem" amount 20
            click id "co_farol_limite"
            click id "co_limite_kaua"
            click id "co_limite_executar"
            click id "co_limite_veredito_tarde"
            screenshot rw_insp.cap("limite_5_no_notebook")
            click id "co_limite_proxima"
            click id "co_limite_executar"
            click id "co_limite_veredito_certa"
            click id "co_limite_proxima"
            click id "co_limite_executar"
            click id "co_limite_veredito_cedo"
            click id "co_limite_guardar"
            assert eval co_limite_nota and co_limite_desafio == {}
            assert screen "co_limite_tela"
            keysym "K_ESCAPE"
            assert not screen "co_limite_tela"
            assert screen "co_oficina_farol"

        testcase historico_mostra_a_entrada_nova:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ co_farol_iniciar()
            run Show("co_oficina_farol", etapa="resolucao", em_cena=False)
            assert eval co_farol_novidade("48215") is None
            click id "co_farol_legado"
            assert eval co_farol_novidade("48213") is None
            click id "co_farol_patch_atomico"
            assert eval co_farol_novidade("48213") is None
            click id "co_farol_chamado_48215"
            $ co_farol_ensaiar("rotina72")
            assert eval co_farol_novidade("48215") == (1, 2) and co_farol_novidade("48213") == (1, 1)
            $ renpy.restart_interaction()
            pause 0.3
            assert eval renpy.get_widget("co_oficina_farol", "co_farol_entradas") is not None
            $ rw_lida = renpy.get_screen("co_oficina_farol")._tts_all(False)
            assert eval "O histórico foi de 1 para 2 entradas." in rw_lida and "Fechamento gravado: quinta, 11:00 no Rio e 10:00 em Manaus." in rw_lida
            scroll id "co_farol_chamado_rolagem" amount 8
            if eval maior:
                scroll id "co_farol_chamado_rolagem" amount 7
            pause 0.2
            screenshot rw_insp.cap("farol_2_entradas", maior)
            scroll id "co_farol_chamado_rolagem" amount 20
            pause 0.2
            screenshot rw_insp.cap("farol_3_fechamento", maior)
            click id "co_farol_chamado_48213"
            assert eval renpy.get_widget("co_oficina_farol", "co_farol_entradas") is None
            # Trocar a mudança tira a marca: ela era da revisão anterior.
            $ co_farol_escolher_patch("todos")
            assert eval co_farol_novidade("48215") is None

    testsuite saude:
        before testcase:
            if not screen "main_menu":
                run MainMenu(confirm=False)
            pause until screen "main_menu"
            run Start()
            pause until screen "say"
            $ chosen_job = "saude"

        after testcase:
            $ persistent.texto_maior = False

        testcase troca_de_ordem_avisa_o_que_repetir:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            run Show("sa_oficina_cadastro_tela", em_cena=False)
            screenshot rw_insp.cap("saude_1_abre", maior)
            click id "sa_cadastro_passo_validar"
            click id "sa_cadastro_posicao_0"
            # Sem teste anterior não há o que invalidar.
            assert eval sa_cadastro_revisao == 1 and sa_cadastro_aviso() == ""
            $ sa_cadastro_ensaiar("valido")
            $ sa_cadastro_ensaiar("nome_ausente")
            $ sa_cadastro_posicionar(0)
            assert eval sa_cadastro_revisao == 1 and sa_cadastro_aviso() == ""
            scroll id "sa_cadastro_rolagem" amount 4
            click id "sa_cadastro_posicao_1"
            assert eval sa_cadastro_resultados == {} and sa_cadastro_caso == ""
            assert eval sa_cadastro_aviso() == "Ordem alterada. Teste de novo “Nome em branco”. 2 testes perderam a validade."
            screenshot rw_insp.cap("saude_2_aviso", maior)
            # Trocar de novo sem testar mantém o mesmo aviso.
            $ sa_cadastro_posicionar(2)
            assert eval sa_cadastro_perdidos == ["valido", "nome_ausente"]
            $ sa_cadastro_ensaiar("nome_ausente")
            assert eval sa_cadastro_aviso() == "Ordem alterada. Teste de novo “Cadastro completo novo”."
            $ sa_cadastro_ensaiar("valido")
            assert eval sa_cadastro_aviso() == ""

        testcase arrumacao_automatica_nao_avisa:
            $ pistas_usadas.add("saude_p_cpf")
            $ sa_cadastro_ensaiar("nome_ausente")
            $ sa_cadastro_resolver()
            assert eval sa_cadastro_pronto() and sa_cadastro_aviso() == "" and sa_cadastro_passo() == 3

    testsuite granago:
        before testcase:
            if not screen "main_menu":
                run MainMenu(confirm=False)
            pause until screen "main_menu"
            run Start()
            pause until screen "say"
            $ chosen_job = "startup"
            $ st_gastos_iniciar()

        after testcase:
            $ persistent.texto_maior = False

        testcase versao_anterior_mostra_a_perda_na_abertura:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            run Show("st_gastos_tela", em_cena=False)
            screenshot rw_insp.cap("granago_1_abre", maior)
            click id "st_gastos_excluir_AL-18"
            assert eval (st_gastos_mudanca["antes"], st_gastos_mudanca["depois"]) == (10000, 8000)
            screenshot rw_insp.cap("granago_2_pergunta", maior)
            click id "st_gastos_cancelar"
            # Cancelar não devolve nada: a tela mostra a perda e não diz que nada mudou.
            assert eval not st_gastos_mudanca["igual"] and st_gastos_mudanca["voltou"] == []
            assert eval (st_gastos_mudanca["antes"], st_gastos_mudanca["depois"]) == (10000, 8000)
            screenshot rw_insp.cap("granago_3_cancelou", maior)
            $ st_gastos_acao("desfazer")
            assert eval st_gastos_mudanca["voltou"] == ["AL-18"] and st_gastos_mudanca["depois"] == 10000
            $ renpy.restart_interaction()
            pause 0.3
            assert eval "O total foi de R$ 80,00 para R$ 100,00." in renpy.get_screen("st_gastos_tela")._tts_all(False)
            screenshot rw_insp.cap("granago_4_voltou", maior)

        testcase candidata_mantem_ao_cancelar:
            run Show("st_gastos_tela", em_cena=False)
            $ st_gastos_patch("confirmar")
            assert eval st_gastos_mudanca == {}
            $ st_gastos_acao("abrir", "AL-18")
            assert eval st_gastos_mudanca["igual"]
            $ st_gastos_acao("cancelar")
            assert eval st_gastos_mudanca["igual"] and st_gastos_total() == 10000
            $ renpy.restart_interaction()
            pause 0.3
            screenshot rw_insp.cap("granago_5_nada_mudou")
            $ rw_antes = dict(st_gastos_mudanca)
            $ st_gastos_ensaiar()
            assert eval st_gastos_mudanca == rw_antes
            $ st_gastos_acao("abrir", "AL-18")
            $ st_gastos_acao("confirmar")
            assert eval st_gastos_total() == 8000
            $ st_gastos_acao("desfazer")
            assert eval st_gastos_total() == 10000 and st_gastos_mudanca["voltou"] == ["AL-18"]

        testcase motivo_do_pendente_ao_lado_do_botao:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            run Show("st_gastos_tela", em_cena=False)
            $ st_gastos_patch("confirmar")
            $ st_gastos_ensaiar()
            # Três acertos na candidata, sem a versão anterior: continua pendente e diz por quê.
            assert eval all(c["ok"] for c in st_oficina_gastos["testes"]["casos"].values()) and not st_gastos_pronto()
            assert eval st_gastos_falta() == "Falta executar os três casos na versão anterior." and st_gastos_passo() == 0
            $ renpy.restart_interaction()
            pause 0.3
            screenshot rw_insp.cap("granago_6_falta", maior)
            $ st_gastos_patch("abrir")
            $ st_gastos_ensaiar()
            assert eval st_gastos_falta() == "Falta trocar a versão e repetir os três casos." and st_gastos_passo() == 1
            $ st_gastos_patch("confirmar")
            assert eval st_gastos_falta() == "Falta executar os três casos nesta versão." and st_gastos_passo() == 2
            $ st_gastos_ensaiar()
            assert eval st_gastos_pronto() and st_gastos_falta() == "" and st_gastos_passo() == 3
            $ renpy.restart_interaction()
            pause 0.3
            assert eval renpy.get_widget("st_gastos_tela", "st_gastos_falta") is None
            screenshot rw_insp.cap("granago_7_pronto", maior)

        testcase organizar_com_verde_e_icones:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            run Show("st_interface_tela")
            screenshot rw_insp.cap("granago_8_organizar", maior)

        testcase demonstracao_no_notebook:
            parameter largura = [960, 1410]
            $ rw_sem = coworking_tela_material("demonstracao", largura)._tts_all(False)
            assert eval "Ainda não há revisão" in rw_sem and "R$" not in rw_sem
            $ projeto_publicar("startup")
            $ rw_material = coworking_tela_material("demonstracao", largura)
            assert eval renpy.render(rw_material, largura, 900, 0, 0).get_size() == (largura, 900)
            $ rw_com = rw_material._tts_all(False)
            assert eval "R$ 100,00" in rw_com and rw_com.count("Almoço") == 2 and "Livros" in rw_com
            # A tela segue a cópia incorporada, não o que se mexe depois.
            $ st_gastos_patch("confirmar")
            $ st_gastos_acao("abrir", "AL-18")
            $ st_gastos_acao("confirmar")
            assert eval st_gastos_total() == 8000
            assert eval coworking_tela_material("demonstracao", largura)._tts_all(False) == rw_com
            $ renpy.show("rw_demo", what=rw_material, layer="screens", zorder=999)
            $ renpy.restart_interaction()
            pause 0.3
            screenshot rw_insp.cap("granago_9_notebook_%d" % largura)
            $ renpy.hide("rw_demo", layer="screens")
