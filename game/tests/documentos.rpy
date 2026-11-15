# Complementa atividades/mecanicas com persistência e interação dos documentos.
label rw_checklist_teste:
    call screen av_documento_tela(sa_checklist_documento())
    "Fim da consulta do checklist."
    return

label rw_doc_insp_plano(rota):
    if rota == "startup":
        call atividade_planejamento("rw_doc_plano_st", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2)
    elif rota == "corporativo":
        call atividade_planejamento("rw_doc_plano_co", [_("Consulta do solicitante com estado, atendente e solução"), _("Bloquear resolução sem descrição, com a exceção registrada da rotina das 72 h"), _("Tema de cores personalizável no painel da supervisão"), _("Relatório mensal de chamados em PDF")], [0, 1], 2)
    else:
        call atividade_planejamento("rw_doc_plano_sa", [_("Autosave do histórico de saúde"), _("Cálculo automático da escala HAD, com aviso de resposta incompleta"), _("Gráficos 3D animados no painel"), _("Integração com o app Adeus Cigarro")], [0, 1], 2)
    "Fim da inspeção do plano."
    return

testsuite documentos:
    before testcase:
        $ renpy._rw_doc_maior = persistent.texto_maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior = renpy._rw_doc_maior

    testcase checklist_consulta_sem_credito:
        parameter maior = [False, True]
        $ chosen_job = "saude"
        $ persistent.texto_maior = maior
        $ sa_checklist_disponivel = True
        $ rw_antes = (dict(aprendizagem), set(registros))
        $ rw_checklist = notebook_documento("sa_doc_checklist_inspecao")
        assert eval rw_checklist is not None and len(rw_checklist["linhas"]) == 5
        run Call("rw_checklist_teste")
        pause until screen "av_documento_tela"
        click id "av_documento_voltar"
        pause until "Fim da consulta do checklist."
        assert eval (dict(aprendizagem), set(registros)) == rw_antes

    testcase editor_enter_nao_pula_e_save_restaura:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        type "Uma pessoa revisa o pedido."
        keysym "K_RETURN"
        keysym "K_RETURN"
        assert screen "escrita_input"
        assert eval renpy.get_screen("escrita_input").scope["etapa"] == 1
        assert eval not escrita_atual["req"]
        run FileSave("rw_documento_editor", confirm=False)
        pause 0.3
        type " Alterado."
        run FileLoad("rw_documento_editor", confirm=False)
        pause until screen "escrita_input"
        assert eval renpy.get_widget("escrita_input", "input").content == "Uma pessoa revisa o pedido."
        click id "escrita_avancar"
        pause until eval renpy.get_screen("escrita_input").scope["etapa"] == 2
        type "Dado um pedido, a revisao fica registrada."
        keysym "ctrl_K_RETURN"
        # O simulador inclui Ctrl no KEYUP do Enter; esta tecla solta o modificador.
        keysym "K_LCTRL"
        pause until screen "escrita_revisao"
        click id "escrita_marca_0"
        run FileSave("rw_documento_revisao", confirm=False)
        pause 0.3
        click id "escrita_marca_1"
        run FileLoad("rw_documento_revisao", confirm=False)
        pause until screen "escrita_revisao"
        assert eval escrita_marcas == [True, False, False, False]
        click id "escrita_pendente"
        advance until "Fim do teste de escrita"
        assert eval escritas["rw_teste"]["req"] == "Uma pessoa revisa o pedido."
        assert eval escritas["rw_teste"]["checks"] == 1

    testcase quadro_entrega_save_e_rollback:
        run Jump("rw_teste_planejamento")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        run FileSave("rw_documento_backlog", confirm=False)
        pause 0.3
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [0, 2]
        run FileLoad("rw_documento_backlog", confirm=False)
        pause until screen "planejamento_quadro"
        assert eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_resultado["cobertura"] == 2
        run Rollback()
        pause until eval renpy.get_screen("planejamento_quadro") is not None and not renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until "Fim do teste de planejamento"

    testcase matriz_preserva_vinculo_e_invalida_conferencia:
        run Jump("rw_rast_startup")
        pause until screen "rast_quadro"
        click id "rast_req_C1"
        pause until screen "rast_escolher"
        click id "rast_opcao_R1"
        pause until not screen "rast_escolher"
        run FileSave("rw_documento_matriz", confirm=False)
        pause 0.3
        $ rast_atribuir("C1", 0, "R2")
        run FileLoad("rw_documento_matriz", confirm=False)
        pause until screen "rast_quadro"
        assert eval rast_atual["ligacoes"]["C1"][0] == "R1"
        $ rast_atual["ligacoes"].update(rast_respostas("st_rast_exclusao"))
        $ rast_atual["ligacoes"]["C1"][0] = "R3"
        $ renpy.restart_interaction()
        click id "rast_conferir"
        pause until eval "C1" in rast_atual["confira"]
        assert eval rast_estado_linha("C1") == "Rever vínculo"
        click id "rast_req_C1"
        pause until screen "rast_escolher"
        click id "rast_opcao_R1"
        pause until not screen "rast_escolher"
        assert eval not rast_atual["msgs"] and "C1" not in rast_atual["confira"]
        assert eval rast_estado_linha("C1") == "A conferir"
        click id "rast_conferir"
        pause until eval rast_atual["fechado"]
        click id "rast_continuar"
        advance until "Fim do teste de rastreabilidade"

testsuite documentos_inspecao:
    enabled False
    before testcase:
        $ renpy._rw_doc_maior = persistent.texto_maior
        $ renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
    after testcase:
        $ persistent.texto_maior = renpy._rw_doc_maior

    testcase checklist:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        run Call("rw_checklist_teste")
        pause until screen "av_documento_tela"
        pause 0.3
        screenshot rw_insp.cap("checklist", maior)
        $ renpy.get_screen("av_documento_tela").scope["rolagem"].change(10000)
        pause 0.3
        screenshot rw_insp.cap("checklist_final", maior)
        click id "av_documento_voltar"
        pause until "Fim da consulta do checklist."

    testcase matriz_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        run Jump({"saude": "rw_rast_saude", "startup": "rw_rast_startup", "corporativo": "rw_rast_corporativo"}[rota])
        pause until screen "rast_quadro"
        pause 0.3
        screenshot rw_insp.cap("matriz_" + rota, maior)
        click id "rast_teste_C1"
        pause until screen "rast_escolher"
        pause 0.3
        screenshot rw_insp.cap("matriz_escolha_" + rota, maior)
        keysym "K_ESCAPE"
        $ rast_atual["ligacoes"].update(rast_respostas({"saude": "saude_rast_acesso", "startup": "st_rast_exclusao", "corporativo": "co_rast_farol"}[rota]))
        $ renpy.restart_interaction()
        click id "rast_conferir"
        pause until eval rast_atual["fechado"]
        pause 0.3
        screenshot rw_insp.cap("matriz_conferida_" + rota, maior)

    testcase backlog_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        run Call("rw_doc_insp_plano", rota)
        advance until screen "planejamento_quadro"
        pause 0.3
        screenshot rw_insp.cap("backlog_" + rota, maior)
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        pause 0.3
        screenshot rw_insp.cap("backlog_conferido_" + rota, maior)
