# Opt-in. Usa a entrada real da sala e o diretório de capturas rw_insp no X:.
testsuite capturas_interiores_casa:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_casa_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 30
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
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_casa_prefs
            del renpy._rw_casa_prefs

    testcase objetos_caderno_e_referencias:
        parameter clima = ["dia", "noite", "chuva"]
        parameter maior = [False, True]
        $ rw_exploracao_sala = "joice_casa"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        $ persistent.texto_maior = maior
        $ set_time(19 if clima == "noite" else 10, 0)
        if eval clima == "chuva":
            $ im_semana_atual = 5
        $ im_mostrar_local({"poi": "joice_casa"})
        click id "interior_explorar_entrada"
        pause until screen "interior_explorar"
        pause 0.3
        screenshot rw_insp.cap("joice_casa_props_" + clima, maior)
        click id "interior_lista_referencias_cores"
        pause 0.3
        screenshot rw_insp.cap("joice_casa_referencias_" + clima, maior)
        click id "interior_hotspot_joice_caderno"
        pause until screen "joice_caderno"
        pause 0.3
        screenshot rw_insp.cap("joice_casa_caderno_" + clima, maior)
        click id "joice_caderno_fechar"
        pause until screen "interior_explorar"
        click id "interior_explorar_voltar"
        pause until screen "im_interior"
        assert eval im_local == "joice_casa"
