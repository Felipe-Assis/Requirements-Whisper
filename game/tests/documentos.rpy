# Complementa atividades/mecanicas com persistência e interação dos documentos.
label rw_checklist_teste:
    call screen av_documento_tela(sa_checklist_documento())
    "Fim da consulta do checklist."
    return

label rw_checklist_outras_rotas(doc_id):
    call screen av_documento_tela(notebook_documento(doc_id))
    "Fim da consulta do checklist."
    return

# O save precisa de uma fala anterior na mesma sequência, como nas cenas do jogo.
label rw_checklist_com_save(doc_id):
    "Abrir o documento."
    call rw_checklist_outras_rotas(doc_id) from _rw_checklist_com_save
    return

label rw_checklist_rollback(doc_id):
    "Antes da consulta."
    call screen av_documento_tela(notebook_documento(doc_id))
    "Depois da consulta."
    "Revisão concluída."
    return

testsuite documentos_legacy:
    enabled False
    before testcase:
        $ renpy._rw_doc_legacy_prefs = (persistent.im_pular, _preferences.transitions, _preferences.text_cps)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
    after testcase:
        $ persistent.im_pular, _preferences.transitions, _preferences.text_cps = renpy._rw_doc_legacy_prefs
    testcase exportar:
        run Jump("scene_4_retorno_casa")
        advance until "Etapas do ciclo de desenvolvimento" timeout 20
        run FileSave("rw_doc_legacy_lista", confirm=False)
        pause 0.3
    testcase carregar:
        run FileLoad("rw_doc_legacy_lista", confirm=False)
        pause until screen "av_documento_tela" timeout 15
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "sa_doc_anotacoes_sem1"
        keysym "K_ESCAPE"
        advance until "Enquanto termina de organizar"

testsuite documentos_lote_inspecao:
    enabled False
    before testcase:
        $ renpy._rw_doc_inspecao_maior = persistent.texto_maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
    after testcase:
        $ persistent.texto_maior = renpy._rw_doc_inspecao_maior
    testcase materiais:
        parameter caso = [("saude", "sa_doc_revisao_rf08a"), ("saude", "sa_doc_revisao_dr01"), ("startup", "st_doc_checklist_inspecao"), ("corporativo", "co_doc_checklist_inspecao"), ("saude", "sa_doc_anotacoes_sem2"), ("startup", "st_doc_anotacoes_sem2"), ("corporativo", "co_doc_anotacoes_sem2"), ("saude", "sa_doc_dicas_sem3"), ("startup", "st_doc_riscos"), ("corporativo", "co_doc_casos_uso")]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        $ sa_revisao_documentos = {caso[1]}
        $ anotacoes_disponiveis = {caso[1]}
        $ st_checklist_disponivel = True
        $ co_checklist_disponivel = True
        run Call("rw_checklist_outras_rotas", caso[1])
        pause until screen "av_documento_tela"
        screenshot rw_insp.cap("material_" + caso[1], maior)
        if eval caso[1] == "co_doc_checklist_inspecao" and maior:
            keysym "K_PAGEDOWN"
            screenshot rw_insp.cap("material_co_rolado", maior)
            assert eval renpy.get_screen("av_documento_tela").scope["rolagem"].value > 0
        keysym "K_ESCAPE"
        pause until "Fim da consulta do checklist."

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
        $ renpy._rw_doc_maior = (persistent.texto_maior, persistent.im_pular, _preferences.transitions, _preferences.text_cps)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior, persistent.im_pular, _preferences.transitions, _preferences.text_cps = renpy._rw_doc_maior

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

    testcase checklist_outras_rotas:
        parameter caso = [("startup", "st_doc_checklist_inspecao", 4), ("corporativo", "co_doc_checklist_inspecao", 5)]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        $ st_checklist_disponivel = caso[0] == "startup"
        $ co_checklist_disponivel = caso[0] == "corporativo"
        $ rw_antes = (dict(aprendizagem), set(registros))
        $ rw_checklist = notebook_documento(caso[1])
        assert eval rw_checklist is not None and len(rw_checklist["linhas"]) == caso[2]
        run Call("rw_checklist_com_save", caso[1])
        advance until screen "av_documento_tela"
        run FileSave("rw_checklist_rota", confirm=False)
        pause 0.3
        run FileLoad("rw_checklist_rota", confirm=False)
        pause until screen "av_documento_tela"
        keysym "K_ESCAPE"
        pause until "Fim da consulta do checklist."
        assert eval (dict(aprendizagem), set(registros)) == rw_antes
        assert eval notebook_documento(caso[1]) is not None

    testcase checklist_outras_rotas_save_antigo:
        parameter caso = [("startup", "st_doc_checklist_inspecao", "st_reg_inspecao"), ("corporativo", "co_doc_checklist_inspecao", "co_reg_inspecao")]
        $ chosen_job = caso[0]
        $ st_checklist_disponivel = False
        $ co_checklist_disponivel = False
        $ registros.add(caso[2])
        assert eval notebook_documento(caso[1]) is not None

    testcase checklist_cena_retorna_exercicio:
        parameter caso = [("startup", "st_11_inspecao", "st_doc_checklist_inspecao"), ("corporativo", "co_11_inspecao", "co_doc_checklist_inspecao")]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        $ _preferences.text_cps = 0
        run Jump(caso[1])
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == caso[2]
        keysym "K_ESCAPE"
        advance until screen "choice"
        assert eval notebook_documento(caso[2]) is not None

    testcase exemplos_saude_sao_consultaveis:
        parameter doc = ["sa_doc_revisao_rf01", "sa_doc_revisao_rf08a", "sa_doc_revisao_dr01"]
        parameter maior = [False, True]
        $ chosen_job = "saude"
        $ persistent.texto_maior = maior
        $ sa_revisao_documentos = {doc}
        $ rw_antes = (dict(aprendizagem), set(registros))
        assert eval notebook_documento(doc) is not None
        run Call("rw_checklist_com_save", doc)
        advance until screen "av_documento_tela"
        run FileSave("rw_exemplo_saude", confirm=False)
        pause 0.3
        run FileLoad("rw_exemplo_saude", confirm=False)
        pause until screen "av_documento_tela"
        keysym "K_ESCAPE"
        pause until "Fim da consulta do checklist."
        assert eval (dict(aprendizagem), set(registros)) == rw_antes
        assert eval notebook_documento(doc) is not None

    testcase anotacoes_de_semana_consultaveis:
        parameter caso = [("saude", "sa_doc_anotacoes_sem1"), ("startup", "st_doc_anotacoes_sem1"), ("corporativo", "co_doc_ciclo_legado"), ("corporativo", "co_doc_anotacoes_sem1"), ("saude", "sa_doc_anotacoes_sem2"), ("startup", "st_doc_anotacoes_sem2"), ("corporativo", "co_doc_anotacoes_sem2"), ("saude", "sa_doc_dicas_sem3"), ("startup", "st_doc_riscos"), ("corporativo", "co_doc_casos_uso")]
        $ chosen_job = caso[0]
        $ anotacoes_disponiveis = {caso[1]}
        $ rw_antes = (dict(aprendizagem), set(registros))
        assert eval notebook_documento(caso[1]) is not None
        run Call("rw_checklist_com_save", caso[1])
        advance until screen "av_documento_tela"
        run FileSave("rw_anotacoes_rota", confirm=False)
        pause 0.3
        run FileLoad("rw_anotacoes_rota", confirm=False)
        pause until screen "av_documento_tela"
        keysym "K_ESCAPE"
        pause until "Fim da consulta do checklist."
        assert eval (dict(aprendizagem), set(registros)) == rw_antes

    testcase anotacoes_na_cena:
        parameter caso = [("saude", "scene_4_retorno_casa", "sa_doc_anotacoes_sem1"), ("startup", "st_03_casa_sem1.chegou", "st_doc_anotacoes_sem1"), ("corporativo", "co_02_ciclo_legado", "co_doc_ciclo_legado"), ("corporativo", "co_03_casa_sem1", "co_doc_anotacoes_sem1"), ("saude", "scene_9_retorno_casa_sem2", "sa_doc_anotacoes_sem2"), ("startup", "st_08_casa_sem2", "st_doc_anotacoes_sem2"), ("corporativo", "co_08_casa_sem2", "co_doc_anotacoes_sem2"), ("saude", "scene_13_retorno_casa_sem3", "sa_doc_dicas_sem3"), ("corporativo", "co_09_historias", "co_doc_casos_uso")]
        $ chosen_job = caso[0]
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ persistent.im_pular = True
        run Jump(caso[1])
        if eval caso[1] == "co_03_casa_sem1":
            # Antes, a conversa sobre o nome dele.
            advance until screen "choice"
            click "Rafa"
            pause until not screen "choice"
            advance until screen "choice"
            click "Deixar a troca de contato para outra ocasião"
        advance until screen "av_documento_tela" timeout 20
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == caso[2]
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval notebook_documento(caso[2]) is not None
        $ persistent.im_pular = False

    testcase riscos_na_cena:
        $ chosen_job = "startup"
        $ _preferences.text_cps = 0
        $ planejamentos["st_plano"] = {"selecionados": [0, 1]}
        $ st_plano_cobertura = len(ST_PLANO_NECESSARIOS)
        run Jump("st_15_gestao.feedback_plano")
        # Sem o requisito da semana 3, a Bia pergunta antes dos riscos.
        advance until screen "choice"
        click "Hoje não. Guarda o caso no notebook."
        advance until screen "choice"
        click "Anotar quem cuida de cada risco, qual é o sinal de alerta e o que fazer nessa hora."
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "st_doc_riscos"
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval notebook_documento("st_doc_riscos") is not None

    testcase notebook_reabre_anotacoes:
        parameter caso = [("saude", "sa_doc_anotacoes_sem1"), ("startup", "st_doc_anotacoes_sem1"), ("corporativo", "co_doc_ciclo_legado")]
        $ chosen_job = caso[0]
        $ anotacoes_disponiveis = {caso[1]}
        $ rw_antes = (dict(aprendizagem), set(registros))
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id ("notebook_documento_" + caso[1])
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == caso[1]
        click id "notebook_documento_voltar"
        keysym "K_ESCAPE"
        assert eval (dict(aprendizagem), set(registros)) == rw_antes

    testcase anotacoes_nao_antecipam_a_cena:
        parameter caso = [("saude", "sa_doc_anotacoes_sem1", "saude_reg_ciclo"), ("startup", "st_doc_anotacoes_sem1", "st_reg_mvp"), ("corporativo", "co_doc_anotacoes_sem1", "co_reg_manutencao"), ("saude", "sa_doc_anotacoes_sem2", "saude_reg_entrevista"), ("startup", "st_doc_anotacoes_sem2", "st_reg_elicitacao"), ("corporativo", "co_doc_anotacoes_sem2", "co_reg_elicitacao"), ("saude", "sa_doc_dicas_sem3", "saude_reg_inspecao")]
        $ chosen_job = caso[0]
        $ registros = {caso[2]}
        $ anotacoes_disponiveis = set()
        assert eval notebook_documento(caso[1]) is None

    testcase anotacoes_save_antigo_com_marco_posterior:
        parameter caso = [("saude", "sa_doc_anotacoes_sem1", "saude_reg_entrevista"), ("startup", "st_doc_anotacoes_sem1", "st_reg_elicitacao"), ("corporativo", "co_doc_anotacoes_sem1", "co_reg_elicitacao"), ("saude", "sa_doc_anotacoes_sem2", "saude_reg_inspecao"), ("startup", "st_doc_anotacoes_sem2", "st_reg_inspecao"), ("corporativo", "co_doc_anotacoes_sem2", "co_reg_inspecao"), ("saude", "sa_doc_dicas_sem3", "saude_reg_arquitetura")]
        $ chosen_job = caso[0]
        $ registros = {caso[2]}
        $ anotacoes_disponiveis = set()
        assert eval notebook_documento(caso[1]) is not None

    testcase consulta_rollback_sem_credito:
        $ chosen_job = "corporativo"
        $ co_checklist_disponivel = True
        $ rw_antes = (dict(aprendizagem), set(registros))
        run Call("rw_checklist_rollback", "co_doc_checklist_inspecao")
        pause until "Antes da consulta."
        keysym "K_RETURN"
        pause until screen "av_documento_tela"
        keysym "K_ESCAPE"
        pause until "Depois da consulta."
        advance until "Revisão concluída."
        run Rollback()
        pause until "Depois da consulta."
        assert eval (dict(aprendizagem), set(registros)) == rw_antes
        run Rollback()
        pause until screen "av_documento_tela"
        keysym "K_ESCAPE"
        pause until "Depois da consulta."
        assert eval (dict(aprendizagem), set(registros)) == rw_antes

    testcase exemplos_saude_na_cena:
        $ chosen_job = "saude"
        $ _preferences.text_cps = 0
        run Jump("scene_12_especificacao_requisitos")
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "sa_doc_checklist_inspecao"
        keysym "K_ESCAPE"
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "sa_doc_revisao_rf01"
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "No paciente que para no meio da escala."
        advance until screen "choice"
        click "Ele manda ver o formulário."
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "sa_doc_revisao_rf08a"
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Pontuação 2, esperando muito baixa."
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "sa_doc_revisao_dr01"
        keysym "K_ESCAPE"
        advance until screen "choice"
        assert eval all(notebook_documento(doc) for doc in ("sa_doc_revisao_rf01", "sa_doc_revisao_rf08a", "sa_doc_revisao_dr01"))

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
