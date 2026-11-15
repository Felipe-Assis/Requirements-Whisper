# Opt-in: capturas das três oficinas, sem mutar resultados da campanha.
# Saída PNG: RW_INSPECAO_DIR/RW_INSPECAO_FASE. Use Ren'Py test
# catalogo_interacoes_capturas e savedir isolado em X:.
label rw_catalogo_farol_captura:
    call screen co_oficina_farol("resolucao", em_cena=False)
    return

testsuite catalogo_interacoes_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_catalogo_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 90
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.texto_maior = False
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ player_gender = "Feminino"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_catalogo_prefs
            del renpy._rw_catalogo_prefs

    testcase saude_entrada_interacao_ajuda_resultado:
        $ chosen_job = "saude"
        $ bugs_detectados = 2
        $ tempo_gasto = 4
        run Jump("rw_teste_oficina_saude_ui")
        pause until screen "sa_oficina_cadastro_tela"
        screenshot rw_insp.cap("catalogo_saude_entrada")
        click id "sa_cadastro_passo_gravar"
        click id "sa_cadastro_posicao_0"
        pause 0.2
        screenshot rw_insp.cap("catalogo_saude_ordem")
        click id "sa_cadastro_teste_duplicata"
        pause 0.2
        screenshot rw_insp.cap("catalogo_saude_resultado")
        click id "sa_cadastro_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("catalogo_saude_ajuda")
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        keysym "K_ESCAPE"

    testcase startup_entrada_interacao_ajuda_resultado:
        $ chosen_job = "startup"
        $ st_gastos_iniciar()
        run Jump("rw_teste_oficina_trocado")
        pause until screen "st_gastos_tela"
        screenshot rw_insp.cap("catalogo_startup_entrada")
        click id "st_gastos_excluir_AL-18"
        pause 0.2
        screenshot rw_insp.cap("catalogo_startup_confirmacao")
        click id "st_gastos_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("catalogo_startup_ajuda")
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        click id "st_gastos_confirmar"
        pause 0.2
        screenshot rw_insp.cap("catalogo_startup_resultado")
        keysym "K_ESCAPE"

    testcase corporativo_entrada_interacao_ajuda_resultado:
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()
        run Jump("rw_catalogo_farol_captura")
        pause until screen "co_oficina_farol"
        screenshot rw_insp.cap("catalogo_corporativo_entrada")
        click id "co_farol_patch_atomico"
        pause 0.2
        screenshot rw_insp.cap("catalogo_corporativo_patch")
        click id "co_farol_legado"
        pause 0.2
        screenshot rw_insp.cap("catalogo_corporativo_resultado")
        click id "co_farol_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("catalogo_corporativo_ajuda")
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        keysym "K_ESCAPE"
