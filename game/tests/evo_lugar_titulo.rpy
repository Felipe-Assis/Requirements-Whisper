# M09: o nome do lugar na primeira visita da partida. A chegada com o cartão está em evo_lugar_chegada.
init 1 python:
    import time
    # As outras suítes esperam o cartão da chegada; o letreiro só aparece para quem o testa.
    if renpy.game.args.command == "test":
        LUGAR_TITULO_TEMPO = 0

    def rw_lt_foto():
        """A faixa do letreiro, como está na tela."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return [tela.get_at((w * x // 160, h * y // 90))[:3] for x in range(20, 140) for y in range(9, 26)]

    def rw_lt_larguras(maior):
        """Largura de cada linha, no maior corpo que a tela usa."""
        larguras = {}
        for lugar in MAPA_LUGARES:
            nome, apoio = lugar_titulo_textos(lugar)
            for texto, estilo, corpo in ((nome, "lugar_titulo_nome", 104 if maior else 96), (apoio, "lugar_titulo_apoio", 52 if maior else 42)):
                larguras[texto] = renpy.render(Text(texto, style=estilo, size=corpo), 4000, 400, 0, 0).get_size()[0]
        return larguras

    def rw_lt_ouvir():
        """Guarda o que a leitura por voz diria, sem falar nem mexer na área de transferência."""
        renpy._lt_tts = renpy.display.tts.tts
        renpy._lt_lido = []
        renpy.display.tts.tts = renpy._lt_lido.append
        _preferences.self_voicing = "debug"

    def rw_lt_calar():
        if hasattr(renpy, "_lt_tts"):
            renpy.display.tts.tts = renpy._lt_tts
            del renpy._lt_tts
        _preferences.self_voicing = False

    def rw_lt_ingles():
        # O lote de tradução é extraído pela coordenação.
        en = renpy.game.script.translator.strings["english"]
        renpy._lt_en = en.translations
        en.translations = dict(en.translations, **{"República das Amendoeiras": "Almond Tree House", "Sua casa, em Laranjeiras": "Your home, in Laranjeiras"})

label rw_lt_chegada:
    scene
    $ renpy.show("bg lugar", what=cenario_cobrir(rw_lt_fundo))
    $ rw_lt_inicio = time.time()
    $ lugar_titulo_chegar(rw_lt_lugar)
    $ rw_lt_durou = time.time() - rw_lt_inicio
    $ rw_lt_janela_depois = _window
    "Já na porta."
    "Um passo adiante."
    return

label rw_lt_passeio:
    window show
    "Antes de sair."
    $ rw_lt_janela = _window
    jump rw_lt_chegada

testsuite evo_lugar_titulo:
    enabled False

    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 45

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ LUGAR_TITULO_TEMPO = 3.6
        $ rw_lt_lugar, rw_lt_fundo = "republica", "images/bg/republica_exterior_manha.png"

    after testcase:
        $ LUGAR_TITULO_TEMPO = 0
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ _preferences.transitions = 0
        $ rw_lt_calar()
        if eval hasattr(renpy, "_lt_en"):
            $ renpy.game.script.translator.strings["english"].translations = renpy._lt_en
            $ del renpy._lt_en
            run Language(None)

    testcase nomes_de_todos_os_lugares:
        # Fora da lista, só a subestação, que ninguém visita.
        assert eval set(MAPA_LUGARES) - set(LUGAR_TITULOS) == {"subestacao"}
        # Os dois têm letreiro sem estar no mapa: a ladeira se sobe a pé e o campo só existe no sábado do jogo.
        assert eval set(LUGAR_TITULOS) - set(MAPA_LUGARES) == {"ladeira", "campo"}
        assert eval all([a and b and a != b and "(" not in a + b for a, b in [lugar_titulo_textos(l) for l in MAPA_LUGARES]])
        $ chosen_job = "saude"
        assert eval lugar_titulo_textos("predio_projeto") == ("Polo de Tecnologia", "Prédio da equipe")
        $ chosen_job = "startup"
        assert eval lugar_titulo_textos("predio_projeto") == ("Polo de Tecnologia", "Cidade Universitária")

    testcase fonte_dentro_do_jogo:
        # O distribuidor deixa de fora o que só existe no SDK.
        assert eval {LUGAR_TITULO_FONTE, "fonts/lugares/OFL.txt", "gui/lugares/onda.svg"} <= set(renpy.list_files(common=False))

    testcase cabe_na_tela:
        parameter maior = [False, True]
        $ rw_lt_l = rw_lt_larguras(maior)
        assert eval max(rw_lt_l.values()) < 1760

    testcase primeira_visita:
        assert eval lugar_titulos.vistos == ()
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        $ rw_lt_a = rw_lt_foto()
        pause 1.5
        assert screen "lugar_titulo"
        assert not screen "say"
        assert eval rw_lt_foto() != rw_lt_a
        pause until "Já na porta."
        assert not screen "lugar_titulo"
        assert eval 3.0 <= rw_lt_durou <= 4.5
        assert eval lugar_titulos.vistos == ("republica",)

    testcase nao_repete_nem_em_outro_horario:
        run Jump("rw_lt_chegada")
        pause until "Já na porta."
        $ set_time(21, 0)
        $ rw_lt_fundo = "images/bg/republica_exterior_noite.png"
        run Jump("rw_lt_chegada")
        pause until "Já na porta."
        assert eval rw_lt_durou < 1.0
        # Outro lugar tem o seu.
        $ rw_lt_lugar, rw_lt_fundo = "mercado", "images/bg/mercado_exterior_noite.png"
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        pause until "Já na porta."
        assert eval lugar_titulos.vistos == ("republica", "mercado")

    testcase avancar_encerra:
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        pause 0.4
        keysym "K_RETURN"
        pause until "Já na porta."
        assert not screen "lugar_titulo"
        assert eval rw_lt_durou < 3.0

    testcase voltar_a_fala:
        run Jump("rw_lt_passeio")
        pause until "Antes de sair."
        # "advance" repete a tecla até outra fala nascer e dispensaria o letreiro.
        keysym "K_RETURN"
        pause until screen "lugar_titulo"
        pause until "Já na porta."
        run Rollback()
        # Um passo só: o letreiro não prende quem volta.
        pause until "Antes de sair."
        assert not screen "lugar_titulo"
        assert eval lugar_titulos.vistos == ("republica",)
        $ rw_lt_durou = 9
        advance
        pause until "Já na porta."
        assert eval rw_lt_durou < 1.0

    testcase salvar_e_carregar:
        run Jump("rw_lt_passeio")
        pause until "Antes de sair."
        pause 0.3
        run FileSave("rw_lt_antes", confirm=False)
        keysym "K_RETURN"
        pause until screen "lugar_titulo"
        pause 0.4
        run FileSave("rw_lt_durante", confirm=False)
        pause until "Já na porta."
        # Salvo com o letreiro na tela: ele já foi visto e não volta.
        run FileLoad("rw_lt_durante", confirm=False)
        pause 1.0
        pause until "Já na porta."
        assert eval rw_lt_durou < 1.0
        assert eval lugar_titulos.vistos == ("republica",)
        # O save feito com o letreiro na tela devolve a caixa de fala como ela estava.
        assert eval rw_lt_janela
        assert eval rw_lt_janela_depois
        # Salvo antes de chegar: a primeira visita ainda está por vir.
        run FileLoad("rw_lt_antes", confirm=False)
        pause until "Antes de sair."
        assert eval lugar_titulos.vistos == ()
        keysym "K_RETURN"
        pause until screen "lugar_titulo"
        keysym "K_RETURN"
        pause until "Já na porta."
        # Partida nova começa sem lugar visto.
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval lugar_titulos.vistos == ()

    testcase movimento_desligado:
        parameter por = ["movimento", "transicoes"]
        if eval por == "movimento":
            $ persistent.vida_movimento = False
        if eval por == "transicoes":
            $ _preferences.transitions = 0
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        pause 0.2
        $ rw_lt_a = rw_lt_foto()
        pause 1.0
        assert eval rw_lt_foto() == rw_lt_a
        pause until "Já na porta."
        assert eval 3.0 <= rw_lt_durou <= 4.5

    testcase avanco_rapido:
        $ renpy.config.skipping = "slow"
        run Jump("rw_lt_chegada")
        pause until "Já na porta."
        $ renpy.config.skipping = None
        assert eval rw_lt_durou < 1.0 and lugar_titulos.vistos == ("republica",)

    testcase voz_diz_uma_vez:
        $ rw_lt_ouvir()
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        pause until "Já na porta."
        $ rw_lt_dito = " | ".join(renpy._lt_lido)
        assert eval rw_lt_dito.count("República das Amendoeiras") == 1
        assert eval "República das Amendoeiras. Sua casa, em Laranjeiras." in rw_lt_dito

    testcase ingles_e_texto_maior:
        parameter maior = [False, True]
        parameter ingles = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = False
        if eval ingles:
            $ rw_lt_ingles()
            run Language("english")
        assert eval lugar_titulo_textos("republica")[0] == ("Almond Tree House" if ingles else "República das Amendoeiras")
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        pause 0.4
        screenshot rw_insp.cap("republica_en" if ingles else "republica_pt", maior)
        pause until "Já na porta."

testsuite evo_lugar_titulo_capturas:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ hud_avisos_limpar()
        $ persistent.vida_movimento = False
        $ chosen_job = "saude"
        $ LUGAR_TITULO_TEMPO = 3.6

    after testcase:
        $ LUGAR_TITULO_TEMPO = 0
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False

    testcase todos:
        parameter caso = ["casarao|bg/casarao_exterior_manha", "mercado|bg/mercado_exterior_noite", "aterro|favores/bg/aterro_abrigo", "republica|bg/republica_exterior_manha", "predio_projeto|bg/empresa_exterior_manha", "instituto|bg/fachada_instituto_manha", "torre_vertice|bg/torre_vertice_exterior_tarde", "bandejao|bg/bandejao_exterior_noite", "cafe_esquina|bg/cafe_esquina_exterior_dia", "aceleradora|bg/aceleradora_exterior_dia", "cineclube|bg/cineclube_exterior_dia", "galeria|bg/galeria_exterior_dia", "academia|bg/academia_exterior_dia", "pontes|favores/bg/pontes_exterior", "praca_campus|favores/bg/praca_tarde", "orla|favores/bg/orla_tarde", "casa_joice|evolucao/joice/casa_tarde"]
        $ persistent.texto_maior = caso.startswith("instituto")
        $ rw_lt_lugar, rw_lt_fundo = caso.split("|")[0], "images/" + caso.split("|")[1] + ".png"
        run Jump("rw_lt_chegada")
        pause until screen "lugar_titulo"
        pause 0.4
        screenshot rw_insp.cap("titulo_" + rw_lt_lugar)
