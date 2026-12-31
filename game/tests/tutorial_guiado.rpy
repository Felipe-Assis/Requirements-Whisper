# Guia de uso nas telas reais (E3): um alvo por etapa, pulável e reabrível,
# sem efeitos na partida (amizade, itens, contatos, minutos).
label rw_tutorial_teste(rever=False):
    call tutorial_guiado(rever)
    "Teste concluído."
    return

init python:
    def rw_tutorial_estado():
        return (store.game_hour, store.game_minute, sorted(store.contacts),
                [getattr(store, "item_" + i) for i in ITENS_ORDER + ["mochila"]],
                {c: getattr(store, "amizade_" + c) for c in route_contacts_order("saude")},
                sorted(store.registros), list(store.inventario),
                store.chosen_job)

    def rw_tutorial_sem_telas_reais():
        return not any(renpy.get_screen(n) for n in
                       ("tutorial_passo", "inventory_screen", "celular_inicio", "notebook_registros"))

testsuite tutorial_guiado:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ add_to_inventory("mochila")

    testcase passos_em_ordem_com_uma_frase_e_um_alvo:
        assert eval [p["id"] for p in TUTORIAL_PASSOS] == ["mochila", "kit", "celular", "disponibilidade", "notebook", "retorno"]
        assert eval all(p["titulo"] and p["texto"] for p in TUTORIAL_PASSOS)
        assert eval all(p["texto"].count(". ") == 0 and p["texto"].count(".") <= 1 for p in TUTORIAL_PASSOS)
        assert eval all(p["alvo"] is None or len(p["alvo"]) == 4 for p in TUTORIAL_PASSOS)
        # O celular abre na tela de início; Contatos é um dos aplicativos.
        assert eval "abre os contatos" not in TUTORIAL_PASSOS[2]["texto"] and "nos Contatos" not in TUTORIAL_PASSOS[5]["texto"]

    testcase percorrer_os_seis_passos_nas_telas_reais_sem_efeitos:
        $ rw_tut_antes = rw_tutorial_estado()
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        assert eval renpy.get_screen("tutorial_passo").scope["i"] == 0
        click id "tutorial_proximo"
        assert screen "inventory_screen"
        assert eval renpy.get_screen("tutorial_passo").scope["i"] == 1
        click id "tutorial_proximo"
        assert screen "celular_inicio"
        assert not screen "inventory_screen"
        click id "tutorial_proximo"
        assert eval renpy.get_widget("tutorial_passo", "tutorial_previa_aviso") is not None
        click id "tutorial_proximo"
        assert screen "notebook_registros"
        click id "tutorial_proximo"
        assert eval renpy.get_screen("tutorial_passo").scope["i"] == 5
        click id "tutorial_proximo"
        advance until "Teste concluído."
        assert eval rw_tutorial_sem_telas_reais()
        assert eval rw_tutorial_estado() == rw_tut_antes

    testcase voltar_retorna_uma_etapa:
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        click id "tutorial_proximo"
        click id "tutorial_proximo"
        click id "tutorial_voltar"
        assert eval renpy.get_screen("tutorial_passo").scope["i"] == 1
        assert screen "inventory_screen"
        assert not screen "celular_inicio"

    testcase pular_no_comeco_no_meio_e_no_fim:
        parameter ate = [0, 2, 5]
        $ rw_tut_antes = rw_tutorial_estado()
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        if eval ate >= 1:
            click id "tutorial_proximo"
        if eval ate >= 2:
            click id "tutorial_proximo"
        if eval ate >= 3:
            click id "tutorial_proximo"
        if eval ate >= 4:
            click id "tutorial_proximo"
        if eval ate >= 5:
            click id "tutorial_proximo"
        assert eval renpy.get_screen("tutorial_passo").scope["i"] == ate
        click id "tutorial_pular"
        advance until "Teste concluído."
        assert eval rw_tutorial_sem_telas_reais()
        assert eval rw_tutorial_estado() == rw_tut_antes

    testcase esc_pula_o_guia_sem_bloquear:
        $ rw_tut_antes = rw_tutorial_estado()
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        click id "tutorial_proximo"
        keysym "K_ESCAPE"
        advance until "Teste concluído."
        assert eval rw_tutorial_sem_telas_reais()
        assert eval rw_tutorial_estado() == rw_tut_antes

    testcase rever_pelas_preferencias_nao_altera_a_partida:
        $ rw_tut_antes = rw_tutorial_estado()
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        click id "tutorial_pular"
        advance until "Teste concluído."
        run Function(tutorial_rever_acao)
        pause until screen "tutorial_passo"
        assert eval renpy.get_screen("tutorial_passo").scope["rever"]
        click id "tutorial_proximo"
        click id "tutorial_pular"
        pause 0.3
        assert eval rw_tutorial_sem_telas_reais()
        assert eval rw_tutorial_estado() == rw_tut_antes

    testcase salvar_e_carregar_no_meio_do_guia:
        $ rw_tut_antes = rw_tutorial_estado()
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        click id "tutorial_proximo"
        click id "tutorial_proximo"
        run FileSave("tutorial-teste", confirm=False)
        click id "tutorial_proximo"
        click id "tutorial_proximo"
        run FileLoad("tutorial-teste", confirm=False)
        pause until screen "tutorial_passo"
        assert eval renpy.get_screen("tutorial_passo").scope["i"] == 2
        assert screen "celular_inicio"
        click id "tutorial_pular"
        advance until "Teste concluído."
        assert eval rw_tutorial_sem_telas_reais()
        assert eval rw_tutorial_estado() == rw_tut_antes

# Preferências (hook guardado em screens.rpy): o botão aparece, só atua com partida
# em curso e reabre o guia sem alterar a partida.
testsuite tutorial_preferencias:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase menu_inicial_mostra_o_botao_desativado:
        run ShowMenu("preferences", pagina="salvar")
        pause until screen "preferences"
        assert eval renpy.get_widget("preferences", "pref_rever_guia", base=True) is not None
        assert eval not renpy.get_widget("preferences", "pref_rever_guia", base=True).is_sensitive()
        keysym "K_ESCAPE"

    testcase partida_em_curso_reabre_o_guia_sem_efeitos:
        run Start()
        pause until screen "say"
        $ add_to_inventory("mochila")
        $ renpy._rw_tut_antes = rw_tutorial_estado()
        run ShowMenu("preferences", pagina="salvar")
        pause until screen "preferences"
        assert eval renpy.get_widget("preferences", "pref_rever_guia", base=True).is_sensitive()
        click id "pref_rever_guia"
        pause until screen "tutorial_passo"
        assert eval renpy.get_screen("tutorial_passo").scope["rever"]
        click id "tutorial_proximo"
        click id "tutorial_pular"
        pause until screen "preferences"
        assert not screen "tutorial_passo"
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval rw_tutorial_estado() == renpy._rw_tut_antes
