
init python:
    def rw_vn_estado():
        return (store.game_hour, store.game_minute, store.energia_semana,
            dict(store.aprendizagem), list(store.inventario),
            tuple(get_friendship_point(cid) for cid in
                ("developer_requirements", "developer_quality", "st_mentora", "st_qualidade", "co_mentora", "co_qualidade")))

    def rw_vn_preparar(rota):
        store.chosen_job = rota
        set_time(14, 0)
        renpy.hide_screen("quarto_ambiente")
        renpy.scene()
        fundo = {"saude": "escritorio_interior_tarde", "startup": "startup_coworking_manha",
                 "corporativo": "compasso_escritorio_tarde"}[rota]
        renpy.show("bg " + fundo)
        pares = {"saude": ("developer_requirements thinking", "developer_quality thinking"),
                 "startup": ("st_mentora thinking", "st_qualidade thinking"),
                 "corporativo": ("co_mentora neutral", "co_qualidade serious")}
        config.show(pares[rota][0], at_list=[compasso_posicao(left_zoom)])
        config.show(pares[rota][1], at_list=[compasso_posicao(right_zoom)])
        return tuple(nome.split()[0] for nome in pares[rota])

    def rw_vn_tamanho_preservado(tags):
        for tag in tags:
            limites = renpy.get_image_bounds(tag)
            minimo = 700 if tag.startswith("co_") else 800
            if limites is None or not minimo <= limites[3] <= 1000:
                return False
        return True

label rw_vn_teste:
    call expression "vn_reacao_" + rw_vn_rota
    "Fim do teste de reação."
    return

testsuite reacoes_visuais:
    before testcase:
        python hide:
            renpy._rw_vn_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_vn_prefs
            del renpy._rw_vn_prefs

    testcase folha_aparece_e_sai_sem_mudar_estado:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ _preferences.transitions = 0 if maior else 2
        $ rw_vn_rota = rota
        $ rw_vn_tags = rw_vn_preparar(rota)
        $ rw_vn_antes = rw_vn_estado()
        run Jump("rw_vn_teste")
        advance until screen "vn_folha"
        assert screen "vn_sinal_releitura"
        assert eval renpy.get_widget("vn_folha", "vn_folha_corpo") is not None
        assert eval rw_vn_tamanho_preservado(rw_vn_tags)
        assert eval rw_vn_estado() == rw_vn_antes
        advance until "Fim do teste de reação."
        assert not screen "vn_folha"
        assert not screen "vn_sinal_releitura"
        assert eval rw_vn_tamanho_preservado(rw_vn_tags)
        assert eval rw_vn_estado() == rw_vn_antes

testsuite inspecao_reacoes_visuais:
    enabled False
    before testcase:
        python hide:
            renpy._rw_vn_insp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_vn_insp_prefs
            del renpy._rw_vn_insp_prefs

    testcase documento_e_reacao:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_vn_rota = rota
        $ rw_vn_tags = rw_vn_preparar(rota)
        run Jump("rw_vn_teste")
        advance until screen "vn_folha"
        assert screen "vn_sinal_releitura"
        assert eval rw_vn_tamanho_preservado(rw_vn_tags)
        pause 0.3
        screenshot rw_insp.cap("reacao_" + rota, maior)
