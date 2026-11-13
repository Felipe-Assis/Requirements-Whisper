# Variações visuais somente com estado já produzido pelas oficinas.
label rw_av_consulta(rota):
    call screen artefatos_vivos_tela(rota=rota, em_cena=True)
    "Fim da consulta do artefato."
    return

testsuite artefatos_vivos:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_av_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_av_prefs
            del renpy._rw_av_prefs

    testcase kanban_escolhas_ensaios_e_save:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        assert eval not artefato_vivo()
        $ planejamentos["st_plano"] = {"selecionados": [2, 3], "cobertura": 0, "total": 2, "primeira_cobertura": 0}
        $ rw_av_antes = deepcopy(planejamentos)
        run Show("artefatos_vivos_tela", rota="startup")
        pause until screen "artefatos_vivos_tela"
        assert eval artefato_vivo()["ocupadas"] == 2
        assert eval renpy.get_widget("artefatos_vivos_tela", "av_sem_ensaio") is not None
        screenshot rw_insp.cap("av_kanban_extras", maior)
        assert eval planejamentos == rw_av_antes and not st_oficina_gastos
        keysym "K_ESCAPE"
        assert not screen "artefatos_vivos_tela"
        $ planejamentos["st_plano"]["selecionados"] = [0, 1]
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        run Call("rw_av_consulta", rota="startup")
        pause until screen "artefatos_vivos_tela"
        assert eval not dict(artefato_vivo()["casos"])["cancelar"]
        screenshot rw_insp.cap("av_kanban_cancelar_falha", maior)
        run FileSave("rw_artefato_kanban", confirm=False)
        pause 0.3
        run Function(ui_manter_tela, st_gastos_patch, "confirmar")
        run Function(ui_manter_tela, st_gastos_ensaiar)
        pause 0.2
        assert eval all(ok for caso, ok in artefato_vivo()["casos"])
        screenshot rw_insp.cap("av_kanban_revisado", maior)
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("av_trocado_atual", maior)
        run FileLoad("rw_artefato_kanban", confirm=False)
        pause until screen "artefatos_vivos_tela"
        assert eval not dict(artefato_vivo()["casos"])["cancelar"]
        click id "av_voltar"
        assert not screen "artefatos_vivos_tela"

    testcase cadastro_efeito_da_ordem:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ sa_cadastro_aberta = True
        run Show("artefatos_vivos_tela", rota="saude")
        pause until screen "artefatos_vivos_tela"
        assert eval artefato_vivo()["ensaio"] is None
        screenshot rw_insp.cap("av_cadastro_sem_ensaio", maior)
        run Function(ui_manter_tela, sa_cadastro_ensaiar, "nome_ausente")
        pause 0.2
        assert eval artefato_vivo()["ensaio"]["indevida"]
        screenshot rw_insp.cap("av_cadastro_gravacao_prematura", maior)
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("av_cadastro_gravacao_prematura_abaixo", maior)
        run Function(ui_manter_tela, sa_cadastro_selecionar, "validar")
        run Function(ui_manter_tela, sa_cadastro_posicionar, 0)
        pause 0.2
        assert eval artefato_vivo()["ensaio"] is None
        run Function(ui_manter_tela, sa_cadastro_ensaiar, "nome_ausente")
        $ renpy.get_screen("artefatos_vivos_tela").scope["rolagem"].change(0)
        pause 0.2
        assert eval not artefato_vivo()["ensaio"]["indevida"]
        screenshot rw_insp.cap("av_cadastro_ordem_corrigida", maior)
        keysym "K_n"
        assert not screen "artefatos_vivos_tela"

    testcase farol_consulta_e_notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()
        $ co_farol_ensaiar("normal")
        $ rw_av_antes = deepcopy(co_farol_registros)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        if eval maior:
            keysym "K_PAGEDOWN"
            pause 0.2
        click id "notebook_documento_corporativo_doc_artefato"
        pause 0.2
        screenshot rw_insp.cap("av_notebook_antes_artefato", maior)
        click id "notebook_ver_artefato"
        pause until screen "artefatos_vivos_tela"
        assert eval co_farol_registros == rw_av_antes
        assert eval artefato_vivo()["atual"]["48213"]["estado_publico"] == "Em atendimento"
        assert eval renpy.get_widget("artefatos_vivos_tela", "av_farol_divergencia") is not None
        screenshot rw_insp.cap("av_farol_divergente", maior)
        run Function(ui_manter_tela, co_farol_escolher_patch, "atomico")
        run Function(ui_manter_tela, co_farol_ensaiar, "normal")
        pause 0.2
        assert eval artefato_vivo()["atual"]["48213"]["estado_publico"] == "Resolvido"
        assert eval renpy.get_widget("artefatos_vivos_tela", "av_farol_divergencia") is None
        screenshot rw_insp.cap("av_farol_publicado", maior)
        click id "av_chamado_48214"
        assert eval renpy.get_screen("artefatos_vivos_tela").scope["chamado_id"] == "48214"
        click id "av_voltar"
        assert not screen "artefatos_vivos_tela"
        assert screen "notebook_registros"
        keysym "K_ESCAPE"
        assert not screen "notebook_registros"
