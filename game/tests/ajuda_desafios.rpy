# Testes da ajuda pela interface, além das regras isoladas em tools/.
label rw_teste_ajuda_menu:
    menu (tipo="trabalho"):
        "Uma resposta que não atende ao pedido":
            $ rw_ajuda_menu = "distrator"
        "Uma resposta adequada" (ajuda=True):
            $ rw_ajuda_menu = "adequada"
    "Fim do menu com ajuda."
    return

label rw_teste_ajuda_saude:
    call sa_oficina_cadastro
    "Fim da ajuda clínica."
    return

label rw_teste_ajuda_prova:
    call screen prova_questao(_("Questão de ensaio"), [(_("Caso"), _("Quatro guarda-chuvas; uma retirada."))], [("registro_verificacao", _("Registrar e verificar"), _("Três disponíveis, conferidos no suporte."))], solucao="registro_verificacao")
    $ rw_ajuda_prova = _return
    "Fim da ajuda na prova."
    return

label rw_teste_ajuda_rast:
    $ rast_iniciar("st_rast_exclusao")
    $ rast_conferir("st_rast_exclusao")
    $ rw_ajuda_primeira = dict(rast_quadros["st_rast_exclusao"]["primeira"])
    call screen rast_quadro("st_rast_exclusao")
    if _return == "resolver":
        $ rast_resolver("st_rast_exclusao")
    call screen rast_quadro("st_rast_exclusao", "fechado")
    "Fim da ajuda na rastreabilidade."
    return

testsuite ajuda_desafios:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_ajuda_prefs = (_preferences.text_cps, persistent.texto_maior)
            _preferences.text_cps = 0
            persistent.texto_maior = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ _preferences.text_cps, persistent.texto_maior = renpy._rw_ajuda_prefs
        $ del renpy._rw_ajuda_prefs

    testcase menu_reutiliza_ramo_adequado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_teste_ajuda_menu")
        advance until screen "choice"
        screenshot rw_insp.cap("ajuda_menu", maior)
        click id "choice_resolver"
        advance until "Fim do menu com ajuda."
        assert eval rw_ajuda_menu == "adequada"

    testcase ambiguidade_desde_inicio:
        run Jump("rw_amb_saude")
        advance until screen "amb_marcar"
        click id "amb_resolver"
        pause until eval renpy.get_screen("amb_marcar").scope.get("fase") == "resultado"
        assert eval amb_resultados["saude_amb_historico"]["concluido"]
        click id "amb_continuar"
        advance until "Fim do teste de ambiguidade."

    testcase rastreabilidade_apos_erro:
        run Jump("rw_teste_ajuda_rast")
        advance until screen "rast_quadro"
        click id "rast_resolver"
        pause until eval renpy.get_screen("rast_quadro").scope.get("fase") == "fechado"
        assert eval rast_quadros["st_rast_exclusao"]["primeira"] == rw_ajuda_primeira
        assert eval rast_lacuna_achada("st_rast_exclusao")
        click id "rast_continuar"
        advance until "Fim da ajuda na rastreabilidade."

    testcase planejamento_parcial:
        run Jump("rw_teste_planejamento")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [2]
        click id "planejamento_resolver"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_sel == [0, 1] and planejamento_resultado["cobertura"] == 2
        click id "planejamento_concluir"
        advance until "Fim do teste de planejamento."

    testcase saude_obtem_confirmacao_em_conversa:
        $ chosen_job = "saude"
        $ pistas_usadas.discard("saude_p_cpf")
        run Jump("rw_teste_ajuda_saude")
        advance until screen "sa_oficina_cadastro_tela"
        click id "sa_cadastro_resolver"
        advance until screen "sa_oficina_cadastro_tela"
        assert eval sa_cadastro_provisorio_confirmado() and sa_cadastro_pronto()
        click id "sa_cadastro_resolver"
        advance until screen "sa_oficina_cadastro_tela"
        assert eval set(sa_cadastro_resultados) == set(SA_CADASTRO_CASOS)
        click id "sa_cadastro_continuar"
        advance until "Fim da ajuda clínica."

    testcase granago_recupera_pergunta_aberta:
        parameter parcial = ["pergunta_aberta", "ensaio_sem_alvo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ st_gastos_iniciar()
        $ st_gastos_acao("abrir", "AL-18")
        if eval parcial == "ensaio_sem_alvo":
            $ st_gastos_acao("cancelar")
            $ st_gastos_ensaiar()
            assert eval len(st_oficina_gastos["antes"]["amostra"]) == 3
        run Jump("rw_teste_oficina_trocado")
        advance until screen "st_gastos_tela"
        screenshot rw_insp.cap("ajuda_granago_" + parcial, maior)
        click id "st_gastos_resolver"
        pause until eval st_gastos_pronto()
        assert eval st_gastos_antes_valido(st_oficina_gastos["antes"])
        $ rw_ajuda_revisao = st_oficina_gastos["revisao"]
        click id "st_gastos_resolver"
        assert eval st_oficina_gastos["revisao"] == rw_ajuda_revisao
        click id "st_gastos_guardar"
        advance until "Retorno da bancada GranaGo."

    testcase saude_notebook_suspende_modal_e_preserva_documento:
        parameter origem = ["hud", "inventario"]
        parameter confirmado = [False, True]
        $ chosen_job = "saude"
        $ sa_cadastro_aberta = True
        $ item_notebook = True
        if eval confirmado:
            $ pistas_usadas.add("saude_p_cpf")
        else:
            $ pistas_usadas.discard("saude_p_cpf")
        if eval origem == "inventario":
            run ShowMenu("inventory_screen")
            pause until screen "inventory_screen"
            click id "inv_notebook"
        else:
            run Show("hud_mensagens")
            pause until screen "hud_mensagens"
            click id "mundo_notebook"
            run Hide("hud_mensagens")
        pause until screen "notebook_registros"
        assert not screen "inventory_screen"
        $ renpy.set_screen_variable("aba", "documentos", screen="notebook_registros")
        $ renpy.set_screen_variable("documento_id", "sa_doc_oficina_cadastro", screen="notebook_registros")
        run Function(renpy.restart_interaction)
        pause until eval renpy.get_widget("notebook_registros", "notebook_revisitar_bancada") is not None
        $ rw_ajuda_rolagem = renpy.get_screen_variable("rolagem", screen="notebook_registros")
        click id "notebook_revisitar_bancada"
        pause until screen "sa_oficina_cadastro_tela"
        click id "sa_cadastro_resolver"
        pause until eval not renpy.get_screen("sa_oficina_cadastro_tela")
        assert not screen "notebook_registros"
        assert screen "say"
        advance until screen "sa_oficina_cadastro_tela"
        assert eval sa_cadastro_pronto() and sa_cadastro_provisorio_confirmado()
        assert eval renpy.get_screen_variable("aba", screen="notebook_registros") == "documentos"
        assert eval renpy.get_screen_variable("documento_id", screen="notebook_registros") == "sa_doc_oficina_cadastro"
        assert eval renpy.get_screen_variable("rolagem", screen="notebook_registros") is rw_ajuda_rolagem
        click id "sa_cadastro_continuar"
        pause until not screen "sa_oficina_cadastro_tela"
        assert screen "notebook_registros"
        assert eval renpy.get_widget("notebook_registros", "notebook_revisitar_bancada") is not None

    testcase prova_retorna_resposta_normal:
        run Jump("rw_teste_ajuda_prova")
        advance until screen "prova_questao"
        click id "prova_resolver"
        advance until "Fim da ajuda na prova."
        assert eval rw_ajuda_prova == "registro_verificacao"

    testcase sugestao_preserva_texto_ate_adotar:
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        $ escrita_texto_editor = "Meu requisito original"
        click id "escrita_sugestao"
        pause until screen "escrita_exemplo"
        assert eval escrita_texto_editor == "Meu requisito original"
        click id "escrita_adotar_sugestao"
        pause until not screen "escrita_exemplo"
        assert eval escrita_texto_editor != "Meu requisito original"
