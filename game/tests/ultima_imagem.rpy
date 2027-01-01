# Fim de semana (P10 e P16): o cartão não traz lição e fecha com uma imagem quando há pergunta em aberto.
# O autopiloto joga a cena e para no cartão. Capturas em RW_INSPECAO_DIR.
init python:
    rw_ui_cartao = None

    def _rw_ui_parar(event, interact=True, what="", **kw):
        global rw_ui_cartao
        if event == "begin" and rw_ui_cartao == "" and "Fim da Semana" in (what or ""):
            rw_ui_cartao = what
            autopiloto.desligar()

    config.all_character_callbacks.append(_rw_ui_parar)

    def rw_ui_leitura():
        """O que o leitor de tela lê na imagem que está em cena."""
        return renpy.game.context().scene_lists.get_displayable_by_tag("master", "ultima_imagem")._tts_all(False)

testsuite ultima_imagem:
    testcase cartao:
        parameter caso = [
            ("startup", "st_03_casa_sem1", 1, "st_1", "Lanche · 19h40", ""),
            ("startup", "st_08_casa_sem2", 2, "st_2", "Caderno da Bia", "confere no caderno"),
            ("startup", "st_12_casa_sem3", 3, "st_3", "Registros do servidor", "nos registros do servidor"),
            ("startup", "st_14_comemoracao", 4, "st_4", "22% de retenção", ""),
            ("startup", "st_16_codificacao", 6, "st_6", "Teste de carga", "calouros todos de uma vez"),
            ("startup", "st_17_testes_seguranca", 7, "st_7", "Em análise", "esperar a aprovação"),
            ("corporativo", "co_03_casa_sem1", 1, "co_1", "chamado 48213", ""),
            ("corporativo", "co_08_casa_sem2", 2, "co_2", "Como resolveram?", "ligou três vezes"),
            ("corporativo", "co_12_casa_sem3", 3, "co_3", "", "desenhando um sistema novo"),
            ("corporativo", "co_14_comemoracao", 4, "co_4", "Rotinas noturnas", "se aposenta em março"),
            ("corporativo", "co_15_gestao", 5, "co_5", "Aprovação do CAB", "Quem decide é o CAB"),
            ("corporativo", "co_17_testes_seguranca", 7, "co_7", "Janela de mudança", "lista do vigia"),
            ("saude", "scene_4_retorno_casa", 1, "sa_1", "Entrevista", "ainda está em branco"),
            ("saude", "scene_17_tarde_estudos_tecnicos", 5, "sa_5", "resumos do grupo", ""),
            ("saude", "scene_19_testes_seguranca", 7, "sa_7", "Memória do servidor", "reinicia toda madrugada")]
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
        if eval caso[3] == "sa_7":
            $ pista_ganhar("saude_p_memoria")
        $ autopiloto.ligar(caso[0], "primeira", mapa="pular")
        run Jump(caso[1])
        pause until eval rw_ui_cartao timeout 170
        pause 1.5
        assert eval "Fim da Semana %d" % caso[2] in rw_ui_cartao
        assert eval renpy.showing("ultima_imagem") and (not caso[3] or caso[3] in renpy.get_attributes("ultima_imagem"))
        # A imagem e a frase são as desta semana, e o leitor de tela lê a pista.
        assert eval caso[4] in rw_ui_leitura()
        assert eval caso[5] in rw_ui_cartao
        assert eval not caso[3] or ("_noite" in ultima_lugar(caso[3])) == (caso[3] not in ("st_6", "co_5"))
        screenshot rw_insp.cap("ultima_imagem_" + caso[1])
        $ rw_ui_cartao = None

    # Cada imagem sozinha, com a letra normal e a maior: nada pode passar da caixa de texto.
    testcase desenhos:
        parameter nome = ["sa_1", "sa_5", "sa_7", "st_1", "st_2", "st_3", "st_4", "st_6", "st_7", "co_1", "co_2", "co_3", "co_4", "co_5", "co_7"]
        parameter maior = [False, True]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Maria Aparecida Silva"
        $ persistent.texto_maior = maior
        $ rw_ui_nome = nome
        run Jump("rw_ultima_imagem_uma")
        pause until eval renpy.showing("ultima_imagem")
        pause 0.8
        screenshot rw_insp.cap("desenho_%s_%s" % (nome, "maior" if maior else "normal"))
        $ persistent.texto_maior = False

label rw_ultima_imagem_uma:
    scene black
    $ renpy.show("ultima_imagem " + rw_ui_nome)
    "Fim da Semana 3\n\nUma frase curta, só para ver onde a caixa de texto fica."
    return
