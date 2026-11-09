label rw_joice_previa_ui:
    $ rw_joice_previa_copia = joice_previa_disponivel()
    "A cópia para conversar está separada."
    window hide
    call screen joice_previa_projeto(rw_joice_previa_copia)
    $ rw_joice_previa_mostrou = _return
    window auto
    "A prévia voltou à conversa."
    return

testsuite joice_previa:
    before testcase:
        python hide:
            renpy._rw_previa_prefs = (persistent.texto_maior, _preferences.text_cps)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_previas = {}
        $ im_semana_atual = 6

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps = renpy._rw_previa_prefs
            del renpy._rw_previa_prefs
            if hasattr(renpy, "_rw_previa_copia"):
                del renpy._rw_previa_copia

    testcase ausencia_nao_inicializa:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        assert eval joice_previa_disponivel() is None
        assert eval not joice_previas and projeto_entrega() is None

    testcase mostrar_copia_sem_operar:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        if eval rota == "saude":
            $ sa_cadastro_aberta = True
            $ sa_cadastro_ensaiar("nome_ausente")
        elif eval rota == "startup":
            $ st_gastos_iniciar()
            $ st_interface_ordem = ["acoes", "lancamentos", "total"]
        else:
            $ co_farol_iniciar()
        $ rw_previa_estado = (game_hour, game_minute, energia_semana, amizade_joice, deepcopy(aprendizagem), set(registros), projeto_candidato(), projeto_entrega())
        run Jump("rw_joice_previa_ui")
        advance until screen "joice_previa_projeto"
        assert eval joice_previa_memoria() is None
        click id "joice_previa_mostrar"
        advance until "A prévia voltou à conversa."
        assert eval rw_joice_previa_mostrou is True
        assert eval joice_previa_memoria()["recorte"] == rw_joice_previa_copia
        assert eval (game_hour, game_minute, energia_semana, amizade_joice, aprendizagem, registros, projeto_candidato(), projeto_entrega()) == rw_previa_estado

    testcase escape_nao_compartilha:
        $ chosen_job = "startup"
        $ st_gastos_iniciar()
        run Jump("rw_joice_previa_ui")
        advance until screen "joice_previa_projeto"
        keysym "K_ESCAPE"
        advance until "A prévia voltou à conversa."
        assert eval rw_joice_previa_mostrou is False
        assert eval joice_previa_memoria() is None

    testcase teclado_mostrar:
        $ chosen_job = "startup"
        $ st_gastos_iniciar()
        run Jump("rw_joice_previa_ui")
        advance until screen "joice_previa_projeto"
        run Function(renpy.set_focus, "joice_previa_projeto", "joice_previa_mostrar")
        keysym "K_RETURN"
        advance until "A prévia voltou à conversa."
        assert eval rw_joice_previa_mostrou and joice_previa_memoria() is not None

    testcase save_load_conserva_copia_antes_de_mostrar:
        $ chosen_job = "startup"
        $ persistent.texto_maior = True
        $ st_gastos_iniciar()
        $ st_interface_ordem = ["acoes", "lancamentos", "total"]
        run Jump("rw_joice_previa_ui")
        advance until screen "joice_previa_projeto"
        $ renpy._rw_previa_copia = deepcopy(rw_joice_previa_copia)
        run FileSave("rw_joice_previa", confirm=False)
        pause 0.3
        $ st_interface_ordem = ["total", "acoes", "lancamentos"]
        run FileLoad("rw_joice_previa", confirm=False)
        pause until screen "joice_previa_projeto"
        assert eval joice_previa_memoria() is None
        $ st_interface_ordem = ["total", "acoes", "lancamentos"]
        click id "joice_previa_mostrar"
        advance until "A prévia voltou à conversa."
        assert eval joice_previa_memoria()["recorte"] == renpy._rw_previa_copia
        assert eval joice_previa_memoria()["recorte"]["dados"]["ordem"] != st_interface_ordem
