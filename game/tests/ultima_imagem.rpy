# Fim de semana (P10 e P16): o cartão não traz lição, e quatro semanas fecham com uma imagem.
# O autopiloto joga a cena e para no cartão. Capturas em RW_INSPECAO_DIR.
init python:
    rw_ui_cartao = None

    def _rw_ui_parar(event, interact=True, what="", **kw):
        global rw_ui_cartao
        if event == "begin" and rw_ui_cartao == "" and "Fim da Semana" in (what or ""):
            rw_ui_cartao = what
            autopiloto.desligar()

    config.all_character_callbacks.append(_rw_ui_parar)

testsuite ultima_imagem:
    testcase cartao:
        parameter caso = [
            ("startup", "st_03_casa_sem1", 1, "ultima_imagem"),
            ("startup", "st_14_comemoracao", 4, "ultima_imagem"),
            ("corporativo", "co_03_casa_sem1", 1, "ultima_imagem"),
            ("saude", "scene_17_tarde_estudos_tecnicos", 5, "ultima_imagem")]
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 180
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ player_name = "Alex"
        $ chosen_job = caso[0]
        $ rw_ui_cartao = ""
        $ autopiloto.ligar(caso[0], "primeira", mapa="pular")
        run Jump(caso[1])
        pause until eval rw_ui_cartao timeout 170
        pause 1.5
        assert eval "Fim da Semana %d" % caso[2] in rw_ui_cartao and "\n" not in rw_ui_cartao
        assert eval renpy.showing(caso[3])
        screenshot rw_insp.cap("ultima_imagem_" + caso[1])
        $ rw_ui_cartao = None
