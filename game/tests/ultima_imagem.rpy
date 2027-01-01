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
    testcase hora_do_fundo:
        parameter caso = [
            ("sa_6", 7, 0, "planos/quarto_manha.webp"),
            ("sa_6", 15, 29, "planos/quarto_manha.webp"),
            ("sa_6", 19, 0, "profundidade/quarto_noite_mesa.webp"),
            ("co_5", 18, 0, "compasso_escritorio_poente.webp"),
            ("co_6", 18, 0, "compasso_escritorio_poente.webp"),
            ("co_6", 17, 29, "compasso_escritorio_tarde.png")]
        $ set_time(caso[1], caso[2])
        assert eval ultima_lugar(caso[0]) == "images/bg/" + caso[3]

    testcase cartao:
        parameter caso = [
            ("saude", "scene_18_2_codificacao_final", 6, "sa_6", "cadastro de pacientes", ""),
            ("saude", "scene_18_codificacao_implementacao", 6, "sa_6", "cadastro de pacientes", ""),
            ("saude", "scene_15_aniversario_surpresa", 4, "sa_4", "bolo de aniversário", ""),
            ("saude", "scene_13_retorno_casa_sem3", 3, "sa_3", "Recusar", ""),
            ("saude", "scene_9_retorno_casa_sem2", 2, "sa_2", "Histórico perdido", ""),
            ("corporativo", "co_16_codificacao", 6, "co_6", "Perfil errado", ""),
            ("startup", "st_15_gestao", 5, "st_5", "Retenção semanal", ""),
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
        if eval caso[3] == "co_6":
            $ co_registrar("co_reg_transicao")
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
        assert eval renpy.loadable(ultima_lugar(caso[3]))
        assert eval ("_noite" in ultima_lugar(caso[3])) == (time_period() == "noite")
        screenshot rw_insp.cap("ultima_imagem_" + caso[1])
        $ rw_ui_cartao = None

    # Cada imagem sozinha, com a letra normal e a maior: nada pode passar da caixa de texto.
    testcase desenhos:
        parameter nome = [r + "_" + str(n) for r in ("sa", "st", "co") for n in range(1, 8)]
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
