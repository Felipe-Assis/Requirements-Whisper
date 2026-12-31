# Inspeção explícita: capturas no X:, nunca nos saves do autor.
screen rw_inspecao_figurino(arquivo):
    zorder 10
    add Transform(arquivo, size=(640, 960)) xalign 0.5 yalign 1.0

screen rw_inspecao_interior_personagem(evidencia):
    zorder 10
    add (RW_INTERIOR_CASOS[evidencia]["personagem"] + " neutral") at right_zoom

testsuite inspecao_integracao:
    enabled False
    before testcase:
        python hide:
            renpy._rw_integracao_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_integracao_prefs
            del renpy._rw_integracao_prefs

    testcase objetos_do_quarto:
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        screenshot rw_insp.cap("quarto_celular")
        click id "quarto_pegar"
        advance until screen "choice"
        click "Levantar a lista"
        advance until screen "choice"
        click "Apontar o celular"
        advance until screen "quarto_objetos"
        screenshot rw_insp.cap("quarto_notebook")

    testcase documentos_das_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ contato, registro, documento = {"saude": ("developer_requirements", "saude_reg_ciclo", "sa_doc_acesso"), "startup": ("st_mentora", "st_reg_mvp", "st_doc_beta"), "corporativo": ("co_mentora", "co_reg_manutencao", "co_doc_acesso")}[rota]
        $ setattr(store, "contato_" + contato, True)
        $ registros.add(registro)
        $ persistent.texto_maior = True
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id ("notebook_documento_" + documento)
        screenshot rw_insp.cap("documento_" + rota, True)

    testcase objeto_garrafa:
        $ item_garrafinha = True
        $ persistent.texto_maior = True
        run Show("inventory_screen")
        click id "inv_garrafinha"
        pause until screen "objeto_uso"
        screenshot rw_insp.cap("garrafa_cheia", True)
        click id "objeto_beber"
        screenshot rw_insp.cap("garrafa_vazia", True)

    testcase oficinas:
        parameter maior = [False, True]
        run Hide("quarto_ambiente")
        run Hide("say")
        $ persistent.texto_maior = maior
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("nome_ausente")
        run Show("sa_oficina_cadastro_tela")
        pause until screen "sa_oficina_cadastro_tela"
        screenshot rw_insp.cap("oficina_saude", maior)
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("oficina_saude_rolada", maior)
        run Hide("sa_oficina_cadastro_tela")
        $ st_gastos_iniciar()
        run Show("st_gastos_tela")
        pause until screen "st_gastos_tela"
        screenshot rw_insp.cap("oficina_trocado", maior)
        run Hide("st_gastos_tela")
        run Show("st_interface_tela")
        pause until screen "st_interface_tela"
        screenshot rw_insp.cap("oficina_interface", maior)
        run Hide("st_interface_tela")
        run Show("st_produto_previa")
        pause until screen "st_produto_previa"
        screenshot rw_insp.cap("produto_trocado", maior)
        run Hide("st_produto_previa")
        $ co_farol_iniciar()
        $ co_farol_ensaiar("normal", legado=True)
        run Show("co_oficina_farol")
        pause until screen "co_oficina_farol"
        screenshot rw_insp.cap("oficina_farol", maior)
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("oficina_farol_rolada", maior)
        run Hide("co_oficina_farol")

    testcase figurinos:
        parameter arquivo = ["emily_campo_neutral", "lorena_pesquisa_neutral", "jorge_arquivo_neutral", "emily_campo_thinking", "lorena_pesquisa_thinking", "jorge_arquivo_thinking"]
        run Hide("quarto_ambiente")
        run Hide("say")
        run Show("rw_inspecao_figurino", arquivo=("images/evolucao/harmonizacao/" if arquivo.startswith("lorena_") else "images/evolucao/figurinos/") + arquivo + ".png")
        pause until screen "rw_inspecao_figurino"
        screenshot rw_insp.cap(arquivo)
        run Hide("rw_inspecao_figurino")

    testcase interiores_objetos:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        parameter noite = [False, True]
        $ rw_interior_preparar(evidencia, noite)
        run Hide("say")
        run Show("interior_observar", evidencia=evidencia)
        pause until screen "interior_observar"
        pause 0.3
        screenshot rw_insp.cap("interior_objeto_" + evidencia + ("_noite" if noite else "_dia"))
        run Hide("interior_observar")

    testcase interiores_folhas:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        parameter maior = [False, True]
        $ rw_interior_preparar(evidencia)
        $ persistent.texto_maior = maior
        run Hide("say")
        run Show("interior_observar", evidencia=evidencia)
        pause until screen "interior_observar"
        click id "interior_examinar"
        assert eval renpy.get_screen("interior_observar").scope["aberto"]
        assert eval renpy.get_screen("interior_observar").scope["tam"] == (34 if maior else 28)
        pause 0.3
        screenshot rw_insp.cap("interior_folha_" + evidencia, maior)
        keysym "K_PAGEDOWN"
        pause 0.3
        screenshot rw_insp.cap("interior_folha_" + evidencia + "_rolada", maior)
        run Hide("interior_observar")

    testcase interiores_personagens:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        parameter noite = [False, True]
        $ rw_interior_preparar(evidencia, noite)
        run Hide("say")
        run Show("rw_inspecao_interior_personagem", evidencia=evidencia)
        run Show("interior_observar", evidencia=evidencia)
        pause until screen "interior_observar"
        pause 0.3
        screenshot rw_insp.cap("interior_personagem_" + evidencia + ("_noite" if noite else "_dia"))
        run Hide("interior_observar")
        run Hide("rw_inspecao_interior_personagem")
