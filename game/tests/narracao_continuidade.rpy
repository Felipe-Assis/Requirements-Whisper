testsuite narracao_continuidade:
    enabled False
    before testcase:
        $ renpy._rw_narracao_prefs = (persistent.texto_maior, _preferences.transitions, _preferences.text_cps, _preferences.language)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.change_language(None)
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
    after testcase:
        $ persistent.texto_maior, _preferences.transitions, _preferences.text_cps, rw_narracao_idioma = renpy._rw_narracao_prefs
        $ renpy.change_language(rw_narracao_idioma)
    testcase cenas:
        parameter caso = [("saude", "scene_3_reuniao_inicial", "Mais tarde, a equipe se reúne"), ("startup", "st_11_inspecao", "Quarta à tarde. A luz entra"), ("corporativo", "co_11_inspecao", "Quinta-feira, duas da tarde.")]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        run Jump(caso[1])
        advance until eval renpy.get_screen("say") and caso[2] in renpy.get_screen("say").scope.get("what", "")
        screenshot rw_insp.cap("narracao_" + caso[0], maior)
