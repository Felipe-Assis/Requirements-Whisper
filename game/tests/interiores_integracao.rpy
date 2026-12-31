# Custos e recompensas pertencem à ação original; inspecionar só guarda a nota.
init python:
    RW_INTERIOR_CASOS = {
        "saude_ficha": {"rota": "saude", "semana": 4, "poi": "ambulatorio", "label": "im_saude_s4_observar_ambulatorio", "personagem": "doutora_1", "dia": "escritorio_medica_mesa", "noite": "saude_consultorio_mesa_noite"},
        "trocado_roteiro": {"rota": "startup", "semana": 2, "poi": "sala_vidro", "label": "im_startup_s2_estudar_sala_vidro", "personagem": "st_mentora", "dia": "startup_sala_vidro_dia", "noite": "startup_sala_vidro_noite"},
        "farol_atendimento": {"rota": "corporativo", "semana": 1, "poi": "central", "label": "im_corporativo_s1_observar_central", "personagem": "co_supervisora", "manha": "central_atendimento_manha", "dia": "central_atendimento_tarde", "noite": "central_atendimento_noite"},
    }

    def rw_interior_preparar(evidencia, noite=False):
        caso = RW_INTERIOR_CASOS[evidencia]
        # Start para na primeira fala da abertura, antes de limpar esta tela.
        renpy.hide_screen("quarto_ambiente")
        store.chosen_job = caso["rota"]
        store.im_semana_atual = caso["semana"]
        store.im_local = caso["poi"]
        set_time(19 if noite else 14, 0)
        im_mostrar_local({"poi": caso["poi"]})

    def rw_interior_estado():
        return (store.game_hour, store.game_minute, store.im_minutos,
                store.energia_semana, dict(store.aprendizagem),
                set(store.registros), list(store.inventario))

label rw_teste_interior_fluxo:
    call interior_examinar(rw_interior_evidencia)
    $ rw_interior_retornou = True
    $ rw_interior_documento = notebook_documento("interior_" + rw_interior_evidencia)
    "Retorno do interior."
    return

label rw_teste_interior_sublocal:
    call expression RW_INTERIOR_CASOS[rw_interior_evidencia]["label"]
    $ rw_interior_retornou = True
    "Retorno do sublocal."
    return

testsuite interiores_integracao:
    before testcase:
        python hide:
            renpy._rw_interiores_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_interior_retornou = False

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_interiores_prefs
            del renpy._rw_interiores_prefs

    testcase rota_id_e_duplicata:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        $ rw_interior_preparar(evidencia)
        $ rw_interior_antes = rw_interior_estado()
        $ rw_interior_resultado = interior_anotar("inexistente")
        assert eval not rw_interior_resultado and not interior_inspecoes
        $ chosen_job = "startup" if chosen_job != "startup" else "saude"
        $ rw_interior_resultado = interior_anotar(evidencia)
        assert eval not rw_interior_resultado and not interior_inspecoes
        $ chosen_job = RW_INTERIOR_CASOS[evidencia]["rota"]
        $ rw_interior_resultado = interior_anotar(evidencia)
        assert eval rw_interior_resultado and interior_inspecoes == {evidencia}
        $ rw_interior_resultado = interior_anotar(evidencia)
        assert eval not rw_interior_resultado and interior_inspecoes == {evidencia}
        assert eval len([d for d in notebook_documentos() if d["id"] == "interior_" + evidencia]) == 1
        assert eval rw_interior_estado() == rw_interior_antes
        $ chosen_job = "startup" if chosen_job != "startup" else "saude"
        assert eval notebook_documento("interior_" + evidencia) is None

    testcase examinar_nao_avanca_e_guardar_confirma:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        $ rw_interior_preparar(evidencia)
        $ rw_interior_evidencia = evidencia
        $ rw_interior_antes = rw_interior_estado()
        run Jump("rw_teste_interior_fluxo")
        pause until screen "interior_observar"
        assert not screen "quarto_ambiente"
        click id "interior_objeto"
        assert screen "interior_observar"
        assert eval renpy.get_screen("interior_observar").scope["aberto"]
        assert eval not rw_interior_retornou and not interior_inspecoes
        assert eval rw_interior_estado() == rw_interior_antes
        click id "interior_anotar"
        advance until "Retorno do interior."
        assert not screen "interior_observar"
        assert eval rw_interior_retornou and interior_inspecoes == {evidencia}
        assert eval rw_interior_estado() == rw_interior_antes

    testcase esc_fecha_uma_camada_e_seguir_nao_anota:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        $ rw_interior_preparar(evidencia)
        $ rw_interior_evidencia = evidencia
        $ rw_interior_antes = rw_interior_estado()
        run Jump("rw_teste_interior_fluxo")
        pause until screen "interior_observar"
        keysym "K_RETURN"
        assert eval renpy.get_screen("interior_observar").scope["aberto"]
        keysym "K_ESCAPE"
        assert screen "interior_observar"
        assert eval not renpy.get_screen("interior_observar").scope["aberto"]
        assert eval not rw_interior_retornou and not interior_inspecoes
        keysym "K_ESCAPE"
        advance until "Retorno do interior."
        assert eval rw_interior_retornou and not interior_inspecoes
        $ rw_interior_retornou = False
        run Jump("rw_teste_interior_fluxo")
        pause until screen "interior_observar"
        click id "interior_seguir"
        advance until "Retorno do interior."
        assert eval rw_interior_retornou and not interior_inspecoes
        assert eval rw_interior_estado() == rw_interior_antes

    testcase documento_sobrevive_save_e_volta_ao_notebook:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        $ rw_interior_preparar(evidencia)
        $ rw_interior_evidencia = evidencia
        run Jump("rw_teste_interior_fluxo")
        pause until screen "interior_observar"
        click id "interior_examinar"
        click id "interior_anotar"
        advance until "Retorno do interior."
        run FileSave("rw_interiores", confirm=False)
        pause 0.3
        $ interior_inspecoes.clear()
        assert eval notebook_documento("interior_" + evidencia) is None
        run FileLoad("rw_interiores", confirm=False)
        pause until eval interior_inspecoes == {evidencia}
        assert eval notebook_documento("interior_" + evidencia) == rw_interior_documento
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id ("notebook_documento_interior_" + evidencia)
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo") is not None
        keysym "K_ESCAPE"
        assert not screen "notebook_registros"
        assert screen "say"

    testcase chamadas_dos_tres_sublocais_retornam:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        $ rw_interior_preparar(evidencia)
        $ rw_interior_evidencia = evidencia
        $ rw_interior_antes = rw_interior_estado()
        run Jump("rw_teste_interior_sublocal")
        if eval evidencia == "farol_atendimento":
            advance until screen "choice"
            click "Para que servem os risquinhos?"
        elif eval evidencia == "trocado_roteiro":
            advance until screen "choice"
            pause 0.5
            click id "choice_opcao_0"
        advance until screen "interior_observar"
        assert eval not rw_interior_retornou and not interior_inspecoes
        click id "interior_seguir"
        advance until "Retorno do sublocal."
        assert eval rw_interior_retornou and not interior_inspecoes
        assert eval rw_interior_estado() == rw_interior_antes

    testcase fundo_segue_relogio_existente:
        parameter evidencia = ["saude_ficha", "trocado_roteiro", "farol_atendimento"]
        parameter hora = [5, 6, 11, 12, 18, 19, 23]
        $ rw_interior_preparar(evidencia)
        $ set_time(hora, 0)
        $ rw_interior_caso = RW_INTERIOR_CASOS[evidencia]
        # A central tem um alias de manhã; os outros dois interiores usam
        # o mesmo alias diurno. A noite continua sendo uma imagem própria.
        $ rw_interior_esperado = rw_interior_caso["noite"] if hora >= 19 or hora < 6 else rw_interior_caso.get("manha", rw_interior_caso["dia"]) if hora < 12 else rw_interior_caso["dia"]
        assert eval im_poi_bg(rw_interior_caso["poi"], rw_interior_caso["semana"]) == rw_interior_esperado
