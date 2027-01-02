# "O robô sou eu": as duas tiras casa por casa, as três leituras de cada cartão vago, a prova do Bento, os caminhos
# com o Pingo deitado e de pé, sair e voltar, save, rollback, teclado, texto maior, sem movimento e leitura em voz alta.
# As capturas saem com RW_ROBO_DIR apontando para uma pasta.

init 999 python in rw_robo:
    import os, itertools, copy
    import store
    renpy = store.renpy

    PASTA = os.environ.get("RW_ROBO_DIR")

    # Tira mais comprida que o painel, para provar que a tela lê os dados.
    COMPRIDA = copy.deepcopy(dict(store.ROBO_TIRAS["sala"]))
    COMPRIDA["ordem"] = tuple("p%d" % i for i in range(9))
    COMPRIDA["cartoes"] = {"p%d" % i: {"texto": "ANDA x1" if i % 2 else "VIRA PRO LADO DO MURAL", "ordens": (("anda", 1),) if i in (1, 3) else (("vira", "O"),)} for i in range(8)}
    COMPRIDA["cartoes"]["p8"] = COMPRIDA["cartoes"]["p0"]
    COMPRIDA["cartoes"]["p6"] = store.ROBO_TIRAS["sala"]["cartoes"]["bota"]

    def foto(nome):
        return "%s/%s.png" % (PASTA, nome)

    def casas(e):
        """Casas da última corrida, sem repetir a casa em que o robô só virou ou acenou."""
        saida = []
        for r in e["rastro"]:
            c = store.robo_casa(r["pos"])
            if not saida or saida[-1] != c:
                saida.append(c)
        return " ".join(saida)

    def le(e):
        """Passa as falas e volta ao xis quando é o que resta. Para onde há escolha, conferência ou fim."""
        while True:
            if len(e["falas"]) > 1:
                store.robo_jogada(e, ("fala",))
            elif e["espera"] in ("volta", "pausa"):
                store.robo_jogada(e, (e["espera"],))
            else:
                return e["espera"]

    def ate(tira, leituras):
        """Joga com uma leitura por cartão vago ({id: leitura}, "travar" nos outros) até o fim. Devolve o estado
        e as corridas completas: [(quem, casas)]."""
        e = store.robo_partida(tira)
        corridas = []
        for _i in range(200):
            if len(e["falas"]) > 1:
                store.robo_jogada(e, ("fala",))
                continue
            if e["espera"] == "fim":
                assert store.robo_jogada(e, ("fim",)) == "fim"
                return e, corridas
            if e["espera"] == "pausa":
                assert store.robo_jogada(e, ("pausa",)) == "pausa"
                continue
            antes = e["p"]
            if e["espera"] == "volta":
                store.robo_jogada(e, ("volta",))
            elif e["espera"] == "confere":
                store.robo_jogada(e, ("confere",))
            else:
                store.robo_jogada(e, ("faz", leituras.get(e["ordem"][e["i"]], "travar")))
            if e["p"] != antes or e["espera"] == "fim":
                corridas.append((e["r"]["quem"], casas(e), list(e["ok"])))
        raise Exception("a tira %s não termina com %r" % (tira, leituras))

    def fala_tudo(e):
        """A partida depois das falas, que é quando a tira muda."""
        e = copy.deepcopy(e)
        while len(e["falas"]) > 1:
            store.robo_jogada(e, ("fala",))
        return e

    def todas():
        """Toda combinação que muda o percurso termina, com a lista inteira feita e a tira sem cartão vago."""
        n = 0
        for tira, vagos in (("sala", ("anda1", "vira", "anda2", "bota")), ("largo", ("vira", "tchau", "se"))):
            for combo in itertools.product(store.ROBO_BOTOES, repeat=len(vagos)):
                if tira == "sala" and combo[0] != "quis" and combo[2] != "travar":
                    continue  # Arrumar o primeiro ANDA arruma o segundo, que ninguém mais lê.
                e, corridas = ate(tira, dict(zip(vagos, combo)))
                assert sorted(e["ok"]) == sorted(e["lista"]), (tira, combo, e["ok"])
                assert not [m for m in e["modo"].values() if m in ("vago", "quis")], (tira, combo, e["modo"])
                assert any(quem == "bento" for quem, _c, _o in corridas), (tira, combo)
                n += 1
        return n

    def para_em(tira, cid, leituras=None):
        """Para na escolha do cartão pedido."""
        e = store.robo_partida(tira)
        for _i in range(100):
            espera = le(e)
            if espera == "confere":
                store.robo_jogada(e, ("confere",))
                continue
            assert espera == "escolhe", (tira, cid, espera)
            atual = e["ordem"][e["i"]]
            if atual == cid:
                return e
            store.robo_jogada(e, ("faz", (leituras or {}).get(atual, "travar")))
        raise Exception(cid)

    def acao(tira, cid, leitura, leituras=None):
        """(casas da animação, direção final, texto do cartão depois das falas) de uma leitura."""
        e = para_em(tira, cid, leituras)
        texto = lambda x: store.robo_cartao_texto(x, x["ordem"].index(cid))[0]
        antes = texto(e), len(e["ordem"]), len(e["lista"])
        store.robo_jogada(e, ("faz", leitura))
        if len(e["falas"]) > 1:
            assert (texto(e), len(e["ordem"]), len(e["lista"])) == antes, "a tira mudou antes da fala"
        return casas(e), e["r"]["dir"], texto(fala_tudo(e)), e

    def regras_sala():
        c, d, texto, e = acao("sala", "anda1", "literal")
        assert (c, d, texto) == ("B5 B4 B3 B2", "N", "ANDA x3") and e["r"]["caiu"], (c, d, texto)
        assert store.robo_cartao_texto(fala_tudo(e), 3)[0] == "ANDA x2"
        # Um som por casa e o da batida no fim.
        assert [r["som"] for r in e["rastro"]] == [None] + ["walk_tile"] * 3 + ["object_place", "pencil"], [r["som"] for r in e["rastro"]]
        c, d, texto, e = acao("sala", "anda1", "travar")
        assert (c, texto, e["falas"][0][1]) == ("B5", "ANDA x3", "Você não sai do lugar: “Andar quanto?”")
        c, d, texto, e = acao("sala", "anda1", "quis")
        # Fez o que ela quis: anda, pega o pote e segue até o próximo cartão vago, sem tinta nova na tira.
        assert (c, texto, e["r"]["coisa"], e["ordem"][e["i"]]) == ("B5 B4 B3 B2", "ANDA", "mao", "vira")
        c, d, texto, e = acao("sala", "vira", "literal")
        assert (c, d, texto) == ("B2", "N", "VIRA PRO LADO DO VARAL") and len(e["rastro"]) == 5
        c, d, texto, e = acao("sala", "vira", "travar")
        assert (c, d, e["falas"][0][1]) == ("B2", "N", "Você não sai do lugar: “Virar pra onde?”")
        c, d, texto, e = acao("sala", "vira", "quis")
        assert (d, texto, e["ordem"][e["i"]]) == ("L", "VIRA", "bota")
        # O segundo ANDA só continua vago para quem completou o primeiro.
        quis = {"anda1": "quis"}
        c, d, texto, e = acao("sala", "anda2", "literal", quis)
        assert (c, d, texto) == ("B2 C2 D2 E2 F2", "L", "ANDA x2"), c
        c, d, texto, e = acao("sala", "anda2", "travar", quis)
        assert (c, texto) == ("B2", "ANDA x2")
        c, d, texto, e = acao("sala", "anda2", "quis", quis)
        assert (c, texto) == ("B2 C2 D2", "ANDA")
        c, d, texto, e = acao("sala", "bota", "literal")
        assert (c, texto, e["r"]["coisa"]) == ("D2", "BOTA NA MESA", "chao")
        c, d, texto, e = acao("sala", "bota", "travar")
        assert (c, texto, e["r"]["coisa"]) == ("D2", "BOTA NA MESA", "mao")
        c, d, texto, e = acao("sala", "bota", "quis")
        assert (c, texto, e["r"]["coisa"], e["ok"]) == ("D2", "BOTA", "mesa", ["mesa", "bater"])
        e, corridas = ate("sala", {})
        assert corridas[-1][:2] == ("bento", "B5 B4 B3 B2 C2 D2") and e["ok"] == ["mesa", "bater", "outra"]
        return True

    def prova_do_bento():
        """Um cartão completado por quem joga para o Bento ali; o resto da tira ele faz."""
        for cid, casa in (("anda1", "B5"), ("vira", "B5 B4 B3 B2"), ("bota", "B5 B4 B3 B2 C2 D2")):
            e = store.robo_partida("sala")
            while not (e["p"] == 1 and e["espera"] == "volta" and len(e["falas"]) == 1):
                if len(e["falas"]) > 1:
                    store.robo_jogada(e, ("fala",))
                elif e["espera"] == "volta":
                    store.robo_jogada(e, ("volta",))
                else:
                    store.robo_jogada(e, ("faz", "quis" if e["ordem"][e["i"]] == cid else "travar"))
            assert "outra" not in e["ok"]
            store.robo_jogada(e, ("volta",))
            pergunta = store.ROBO_TIRAS["sala"]["cartoes"][cid]["travar"]["pergunta"]
            assert (e["r"]["quem"], casas(e), e["falas"][0]) == ("bento", casa, ("bento", pergunta)), (cid, casas(e), e["falas"][0])
            assert e["falas"][1] == ("yasmin", "Ué. Mas contigo deu certo…") and "outra" not in e["ok"]
            # A pergunta vem com o cartão ainda como estava; a tira toda só muda na última fala.
            assert "quis" in e["modo"].values() and set(fala_tudo(e)["modo"].values()) == {"claro", "consertado"}
            assert le(e) == "fim" and "outra" in e["ok"]
        return True

    def regras_largo():
        c, d, texto, e = acao("largo", "vira", "literal")
        assert (c, d, texto) == ("A3 A2 A1", "N", "VIRA PRO LADO DA SUBIDA"), (c, d)
        c, d, texto, e = acao("largo", "vira", "travar")
        assert (c, d, e["falas"][0][1]) == ("A3", "N", "Você não sai do lugar: “Qual varal?”")
        c, d, texto, e = acao("largo", "vira", "quis")
        assert (c, d, texto, e["ok"]) == ("A3 B3 C3 D3 E3", "L", "VIRA PRO LADO DO VARAL", ["birosca", "amarelinha"])
        # A tampinha só aparece quando o robô chega.
        assert [r["tampas"] for r in e["rastro"]][-2:] == [0, 1] and e["r"]["som"] == "tapa_lata"
        # A avó reclama: só então entram o cartão e a linha da lista.
        assert "tchau" not in e["ordem"] and "vo" not in e["lista"]
        e = fala_tudo(e)
        assert e["ordem"] == ["anda1", "tchau", "vira", "anda2"] and e["lista"][-1] == "vo"
        assert "vo" not in store.robo_partida("largo")["lista"]
        c, d, texto, e = acao("largo", "tchau", "literal")
        assert (c, texto, e["r"]["avo"], e["r"]["aviso"]) == ("A3", "DÁ TCHAU PRA VÓ", False, "tchau!")
        c, d, texto, e = acao("largo", "tchau", "travar")
        assert (c, e["falas"][0][1]) == ("A3", "Você não sai do lugar: “Tchau pra quem?”")
        c, d, texto, e = acao("largo", "tchau", "quis")
        assert texto == "DÁ TCHAU" and "vo" in e["ok"] and any(r["avo"] for r in e["rastro"])
        # Aqui o jogo devolve a vez à cena. O Pingo só está no chão na volta, e o robô para em C3 sem contar como batida.
        assert e["espera"] == "pausa" and store.robo_jogada(e, ("pausa",)) is None
        while len(e["falas"]) > 1:
            assert e["r"]["pingo"] is None and store.robo_jogada(e, ("fala",)) is None
        assert store.robo_jogada(e, ("pausa",)) == "pausa"
        assert (e["espera"], e["r"]["pingo"], len(e["tampas"])) == ("volta", "deitado", 2)
        while len(e["falas"]) > 1:
            store.robo_jogada(e, ("fala",))
        store.robo_jogada(e, ("volta",))
        assert len(e["tampas"]) == 2  # Quem não chegou não ganha tampinha.
        assert casas(e) == "A5 A4 A3 B3 C3" and e["marcas"] == ["vo"] and "birosca" not in e["ok"], (casas(e), e["marcas"])
        assert "se" not in e["ordem"]
        e = fala_tudo(e)
        assert e["ordem"] == ["anda1", "tchau", "se", "vira", "anda2"]
        assert le(e) == "confere" and store.robo_casa(e["r"]["pos"]) == "A3"
        store.robo_jogada(e, ("confere",))
        assert e["r"]["orelha"] and e["espera"] == "escolhe"
        c, d, texto, e = acao("largo", "se", "literal")
        assert (c, texto) == ("A3 A4 B4 C4 D4 E4", "SE O PINGO TÁ DEITADO: ANDA x1"), c
        assert "pisou" in e["marcas"] and not store.robo_encosta(e, "birosca")
        c, d, texto, e = acao("largo", "se", "travar")
        assert (c, e["falas"][0][1]) == ("A3", "Você não sai do lugar: “Desviar por onde?”")
        c, d, texto, e = acao("largo", "se", "quis")
        assert (c, texto) == ("A3 A2 B2 C2 D2 E2", "SE O PINGO TÁ AÍ, DESVIA") and "birosca" in e["ok"]
        # A versão pronta: a mesma tira, dois caminhos.
        e, corridas = ate("largo", {})
        assert corridas[-2][:2] == ("bento", "A5 A4 A3 A2 B2 C2 D2 E2"), corridas
        assert corridas[-1][:2] == ("ficha", "A3 B3 C3 D3 E3") and e["r"]["pingo"] == "de_pe", corridas
        assert [store.robo_casa(c) for c in e["tampas"]] == ["E3", "E3", "E2", "E2", "E3"], e["tampas"]
        assert store.robo_tira_texto(e, e["r"]).endswith("Tampinhas no chão: 1 na casa E3, 2 na casa E3, 3 na casa E2, 4 na casa E2 e 5 na casa E3."), store.robo_tira_texto(e, e["r"])
        assert not ate("sala", {})[0]["tampas"]
        assert e["ok"] == ["birosca", "amarelinha", "outra", "vo"] or sorted(e["ok"]) == sorted(e["lista"])
        return True

    def sem_rotulo_de_nota():
        """Nem a tira nem as falas dão nota à jogada."""
        def textos(x):
            if isinstance(x, str):
                yield x
            elif isinstance(x, dict):
                for v in x.values():
                    for y in textos(v): yield y
            elif isinstance(x, (tuple, list)):
                for v in x:
                    for y in textos(v): yield y
        # Yasmin se espanta com o robô que só funcionou da primeira vez. Ela não avalia a resposta.
        tudo = " ".join(textos(store.ROBO_TIRAS)).lower().replace("ué. mas contigo deu certo…", "")
        return not [p for p in ("adivinh", "certo", "errad", "ponto", "turma", "parabéns") if p in tudo]

    def proximo():
        """O botão que quem joga apertaria agora: completa VIRA e o segundo ANDA e faz o resto ao pé da letra."""
        e = store.robo_estado
        if len(e["falas"]) > 1:
            return "robo_continua"
        if e["espera"] == "escolhe":
            return "robo_faz_quis" if e["ordem"][e["i"]] in ("vira", "anda2") else "robo_faz_literal"
        return {"volta": "robo_volta", "pausa": "robo_pausa", "confere": "robo_toca_pingo", "fim": "robo_guarda"}[e["espera"]]

    def jogada():
        """A mesma jogada, como o botão a devolve: para o piloto das cenas."""
        if renpy.get_screen("robo_fim"):
            return True
        wid = proximo()
        if wid.startswith("robo_faz_"):
            return ("faz", wid[len("robo_faz_"):])
        return ({"robo_continua": "fala", "robo_volta": "volta", "robo_pausa": "pausa", "robo_toca_pingo": "confere", "robo_guarda": "fim"}[wid],)

    def lista_acompanha():
        """O quadradinho segue o quadro da tela: pisar tira o visto que veio da corrida anterior, e o xis recomeça."""
        e = para_em("largo", "se")
        assert "amarelinha" not in e["r"]["ok"], "visto antes de acabar a tira"
        e = acao("largo", "se", "literal")[3]
        assert (e["r"]["pos"] in ((3, 3), (4, 3)) or "pisou" in e["marcas"]) and "amarelinha" not in e["r"]["ok"]
        while len(e["falas"]) > 1:
            store.robo_jogada(e, ("fala",))
        store.robo_jogada(e, ("volta",))
        assert not set(e["rastro"][0]["ok"]) - {"outra"}, e["rastro"][0]["ok"]
        for tira in ("sala", "largo"):
            e = ate(tira, {})[0]
            assert sorted(e["r"]["ok"]) == sorted(e["lista"])
            for q in e["rastro"][:-1]:
                nunca = [a for a in q["ok"] if store.robo_dados(e)["aceite"][a][1][0] == "nunca"]
                assert not nunca, (tira, nunca)
        return True

    def previas():
        """A prévia mostra o caminho da ordem escolhida e não mexe na partida."""
        vistas = 0
        for tira in ("sala", "largo"):
            for cid in store.ROBO_TIRAS[tira]["cartoes"]:
                if "ordens" in store.ROBO_TIRAS[tira]["cartoes"][cid]:
                    continue
                # O segundo ANDA só fica vago para quem completou o primeiro.
                e = para_em(tira, cid, {"anda1": "quis"} if cid == "anda2" else None)
                antes = copy.deepcopy(e)
                for leitura, _nome in store.robo_botoes(e):
                    quadros, giz = store.robo_previa(e, leitura), store.robo_giz(e, leitura)
                    assert bool(giz) == bool(quadros) == (leitura != "travar"), (tira, cid, leitura)
                    vistas += 1
                assert e == antes, (tira, cid)
        e = para_em("sala", "anda1")
        assert [store.robo_casa(store.robo_previa(e, x)[-1]["pos"]) for x in ("literal", "quis")] == ["B2", "B2"]
        e = para_em("largo", "se")
        assert store.robo_previa(e, "literal")[-1]["pos"] != store.robo_previa(e, "quis")[-1]["pos"]
        return vistas

    def variante_small(ligar):
        v = [x for x in store.config.variants if x not in ("touch", "small")]
        v = (["touch", "small"] + v) if ligar else v
        if v != store.config.variants:
            store.config.variants = v
            renpy.restart_interaction()

    def cena(nome):
        """Estados que valem uma captura."""
        if nome == "sala_abre":
            return store.robo_partida("sala")
        if nome == "sala_escolhe":
            return para_em("sala", "anda1")
        if nome == "sala_lapis":
            return acao("sala", "anda1", "literal")[3]
        if nome == "sala_bento":
            e = store.robo_partida("sala")
            while e["r"]["quem"] != "bento":
                store.robo_jogada(e, ("fala",) if len(e["falas"]) > 1 else ("volta",) if e["espera"] == "volta" else ("faz", "quis" if e["ordem"][e["i"]] == "bota" else "travar"))
            return e
        if nome == "largo_tchau":
            return acao("largo", "tchau", "literal")[3]
        if nome == "largo_se":
            return para_em("largo", "se")
        if nome == "largo_amarelinha":
            return acao("largo", "se", "literal")[3]
        return ate("largo", {})[0]

    def botao(wid):
        """O botão inteiro: sem base=True, um textbutton devolve só o texto de dentro."""
        return renpy.display.screen.get_displayable("robo_tela", wid, base=True)

    def fala_alta(wid):
        """O que a leitura em voz alta diz do botão em foco, se for o esperado."""
        return botao(wid)._tts_all(False)

    def cabem():
        """Nenhum botão sai da tela nem fica por cima de outro."""
        ids = ["robo_" + n for n in ("pula", "continua", "pausa", "volta", "confere", "faz_literal", "faz_quis", "faz_travar", "guarda", "salva", "sai")]
        botoes = [(i, botao(i)) for i in ids if renpy.get_widget("robo_tela", i)]
        caixas = [(i, f.x, f.y, f.w, f.h) for i, w in botoes for f in renpy.display.focus.focus_list if f.widget is w and f.x is not None]
        assert len(caixas) == len(botoes) > 1, (botoes, caixas)
        for a, x, y, w, h in caixas:
            assert x >= 0 and y >= 0 and x + w <= 1920 and y + h <= 1080, (a, x, y, w, h)
            for b, x2, y2, w2, h2 in caixas:
                assert a == b or x + w <= x2 or x2 + w2 <= x or y + h <= y2 or y2 + h2 <= y, (a, b)
        return True

    def tem_botao(wid):
        return renpy.get_widget("robo_tela", wid) is not None

    def ouve(wid, trecho):
        lido = fala_alta(wid)
        if trecho not in lido:
            raise Exception("%s diz %r" % (wid, lido))
        return True

    def espera(**valores):
        """Compara a partida com o esperado e mostra a diferença."""
        e = store.robo_estado
        tem = {k: e[k] for k in valores}
        if tem != valores:
            raise Exception("%r, foco em %r" % (tem, getattr(renpy.display.focus.get_focused(), "id", None)))
        return True

default rw_robo_meio = False

label rw_robo_jogo(tira):
    "Antes do robô."
    $ rw_robo_volta = "pausa"
    while rw_robo_volta == "pausa":
        call robo_jogo(tira)
        $ rw_robo_volta = _return
        if rw_robo_volta == "pausa" and rw_robo_meio:
            "No meio do robô."
    "Depois do robô."
    return

testsuite evo_robo:
    before testcase:
        $ renpy._rw_robo_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ rw_robo_volta = None

    after testcase:
        $ rw_robo.variante_small(False)
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_robo_prefs
            _preferences.self_voicing = False

    testcase regras:
        assert eval rw_robo.regras_sala()
        assert eval rw_robo.prova_do_bento()
        assert eval rw_robo.regras_largo()
        assert eval rw_robo.todas() == 72
        assert eval rw_robo.lista_acompanha()
        assert eval rw_robo.previas() == 21
        assert eval rw_robo.sem_rotulo_de_nota()
        # O nome errado de uma imagem dentro de um Transform não aparece no lint: só some da tela.
        assert eval renpy.has_image("bg favor_pontes_sala_plantao", exact=True)
        assert eval all(renpy.loadable(robo_img(n)) for n in ("robo_sala", "robo_largo", "robo_ficha", "robo_bento", "robo_pote", "robo_lapis", "robo_pingo_deitado", "robo_pingo_orelha", "robo_pingo_de_pe", "robo_avo", "robo_avo_tchau"))

    # Tudo pelo teclado: Enter segue, setas escolhem, Esc sai e a partida continua de onde parou. A tecla simulada
    # mexe o mouse e desliga o foco inicial do Ren'Py; por isso ele é conferido à parte e posto pelo teste.
    testcase teclado_sair_e_voltar:
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        assert eval rw_robo.botao("robo_volta").default
        # Sem posição, a primeira tecla sorteia um lugar para o mouse, e o movimento dele tira o foco.
        click pos (5, 5)
        run Function(renpy.set_focus, "robo_tela", "robo_volta")
        keysym "K_RETURN"
        pause until eval robo_estado["espera"] == "escolhe"
        assert eval rw_robo.botao("robo_faz_literal").default
        run Function(renpy.set_focus, "robo_tela", "robo_faz_literal")
        keysym "K_DOWN"
        keysym "K_RETURN"
        pause until eval robo_estado["modo"]["anda1"] == "quis"
        assert eval robo_estado["r"]["pos"] == (1, 1)
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval rw_robo_volta == "sai" and not renpy.context()._menu
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        assert eval rw_robo.espera(espera="escolhe") and robo_estado["modo"]["anda1"] == "quis"
        run Function(renpy.set_focus, "robo_tela", "robo_faz_literal")
        keysym "K_DOWN"
        keysym "K_DOWN"
        keysym "K_RETURN"
        pause until eval robo_estado["modo"]["vira"] == "quis"

    # Na campanha a mochila já está na tela. A dica do botão do robô é um par de valores, não um texto.
    testcase com_a_mochila:
        $ inventory_enabled = True
        $ renpy.show_screen("inventory_button")
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        assert screen "inventory_button"
        click id "robo_volta"
        pause until eval robo_estado["espera"] == "escolhe"
        run Function(renpy.set_focus, "robo_tela", "robo_faz_literal")
        pause 0.3
        assert eval GetTooltip("robo_tela") == ("previa", "literal")
        assert not id "mochila_dica"
        assert screen "robo_tela"

    testcase salvar_no_meio_e_rollback:
        run Call("rw_robo_jogo", "largo")
        advance until screen "robo_tela" timeout 30
        click id "robo_continua"
        pause until eval len(robo_estado["falas"]) == 1
        click id "robo_volta"
        pause until eval robo_estado["espera"] == "escolhe"
        click id "robo_faz_literal"
        pause until eval robo_casa(robo_estado["r"]["pos"]) == "A1"
        assert eval robo_estado["modo"]["vira"] == "vago"
        run FileSave("evo_robo", confirm=False)
        run Rollback()
        pause until eval robo_casa(robo_estado["r"]["pos"]) == "A3"
        assert eval robo_estado["espera"] == "escolhe"
        run FileLoad("evo_robo", confirm=False)
        pause until eval robo_estado and robo_casa(robo_estado["r"]["pos"]) == "A1"
        assert screen "robo_tela"
        assert eval len(robo_estado["falas"]) == 3
        click id "robo_continua" until eval len(robo_estado["falas"]) == 1 timeout 10
        assert eval robo_estado["modo"]["vira"] == "consertado"
        $ renpy.unlink_save("evo_robo")

    # O tabuleiro cobre a barra de baixo: "Salvar" fica na coluna da tira, no mouse e no teclado, e não sai da etapa.
    testcase salvar_pelo_botao:
        parameter teclado = [False, True]
        $ renpy._rw_robo_nome, renpy._rw_robo_pagina = persistent._file_page_name, persistent._file_page
        $ persistent._file_page = "9"
        $ renpy.unlink_save("9-4")
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        click id "robo_volta"
        pause until eval robo_estado["espera"] == "escolhe"
        if eval teclado:
            run Function(renpy.set_focus, "robo_tela", "robo_salva")
            keysym "K_RETURN"
        else:
            click id "robo_salva"
        pause until screen "save" timeout 10
        click id "slot_4"
        pause until eval renpy.can_load("9-4") timeout 10
        keysym "K_ESCAPE"
        pause until screen "robo_tela" timeout 10
        # O jogo não saiu da etapa nem perdeu a jogada.
        assert eval rw_robo.espera(espera="escolhe") and robo_estado["vez"] == 1
        click id "robo_faz_quis"
        pause until eval robo_estado["modo"]["anda1"] == "quis"
        run FileLoad(4, confirm=False, page="9")
        pause until eval robo_estado and robo_estado["modo"]["anda1"] == "vago" timeout 10
        assert screen "robo_tela"
        $ renpy.unlink_save("9-4")
        $ persistent._file_page_name, persistent._file_page = renpy._rw_robo_nome, renpy._rw_robo_pagina

    # A cena do meio: salvar durante ela e carregar volta ao tabuleiro já com o Pingo deitado.
    testcase pausa_no_meio:
        $ rw_robo_meio = True
        run Call("rw_robo_jogo", "largo")
        advance until screen "robo_tela" timeout 30
        click id rw_robo.proximo() until eval robo_estado["p"] == 2 and robo_estado["espera"] == "volta" timeout 30
        pause until screen "say"
        assert not screen "robo_tela"
        run FileSave("evo_robo", confirm=False)
        advance until screen "robo_tela" timeout 30
        run FileLoad("evo_robo", confirm=False)
        pause until screen "say"
        assert eval rw_robo_volta == "pausa"
        advance until screen "robo_tela" timeout 30
        assert eval robo_estado["r"]["pingo"] == "deitado" and robo_estado["tampas"] == [(4, 2), (4, 2)]
        $ renpy.unlink_save("evo_robo")

    # Com movimento, o caminho aparece casa a casa e dá para pular; sem movimento, já aparece no fim.
    testcase movimento:
        parameter (vida, transicoes, pula) = [(True, 2, True), (True, 2, False), (False, 0, False), (True, 0, False), (False, 2, False)]
        $ persistent.vida_movimento = vida
        $ _preferences.transitions = transicoes
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        pause until eval renpy.get_widget("robo_tela", "robo_volta")
        click id "robo_volta"
        pause until eval robo_estado["espera"] == "escolhe"
        click id "robo_faz_quis"
        pause until eval robo_estado["modo"]["anda1"] == "quis"
        if eval vida and transicoes:
            pause until eval renpy.get_screen("robo_tela").scope["q"] >= 2
            assert eval renpy.get_widget("robo_tela", "robo_pula") is not None and renpy.get_widget("robo_tela", "robo_faz_quis") is None
            if eval pula:
                click id "robo_pula"
        pause until eval renpy.get_widget("robo_tela", "robo_faz_quis")
        assert eval renpy.get_widget("robo_tela", "robo_pula") is None

    testcase voz:
        $ _preferences.self_voicing = "debug"
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        click id "robo_volta"
        pause until eval robo_estado["espera"] == "escolhe"
        assert eval rw_robo.ouve("robo_faz_literal", "Cartão: ANDA. Casa B5, de frente para o fundo da sala. 3 pisos livres e depois a estante.")
        assert eval rw_robo.fala_alta("robo_peca").startswith("Casa B5")
        assert eval rw_robo.ouve("robo_ouve_tira", "A tira tem 5 cartões. 1: ANDA. 2: PEGA O POTE DE LÁPIS.")
        assert eval rw_robo.ouve("robo_lista_outra", "outra pessoa consegue. Falta.")
        $ _preferences.self_voicing = False

    # A gravação toca quando a fala aparece, para na seguinte e só vale para quem tem áudio.
    testcase gravacao_das_falas:
        $ renpy._rw_robo_voz = (persistent.rw_voz_cenas, RW_VOZ_CENAS, _preferences.volumes["voice"], _preferences.get_mute("voice"))
        $ persistent.rw_voz_cenas = True
        $ _preferences.set_volume("voice", 1.)
        $ _preferences.set_mute("voice", False)
        python hide:
            import hashlib
            primeira = ROBO_TIRAS["sala"]["abre"][0]
            store.rw_robo_ident = "robo_tira_" + hashlib.md5(primeira[1].encode("utf-8")).hexdigest()[:8]
            store.RW_VOZ_CENAS = {rw_robo_ident: dict(quem=primeira[0], arquivo="audio/local/sfx/typing_short.wav")}
        run Call("rw_robo_jogo", "sala")
        advance until screen "robo_tela" timeout 30
        pause until eval renpy.music.get_playing("voice") == "audio/local/sfx/typing_short.wav" timeout 5
        click id "robo_volta"
        pause until eval not renpy.music.get_playing("voice") timeout 5
        python hide:
            persistent.rw_voz_cenas, store.RW_VOZ_CENAS, volume, mudo = renpy._rw_robo_voz
            _preferences.set_mute("voice", mudo)
            _preferences.volumes["voice"] = volume

    # A leitura segue o quadro da tela: a tampinha só é dita depois que o robô chega, andando ou pulando o caminho.
    testcase tampinha_na_voz:
        parameter pula = [True, False]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ _preferences.self_voicing = "debug"
        run Call("rw_robo_jogo", "largo")
        advance until screen "robo_tela" timeout 30
        click id "robo_continua" until eval len(robo_estado["falas"]) == 1 timeout 10
        click id "robo_volta"
        pause until eval rw_robo.tem_botao("robo_faz_quis")
        assert eval "Tampinhas" not in rw_robo.fala_alta("robo_ouve_tira")
        click id "robo_faz_quis"
        pause until eval robo_estado["tampas"] and rw_robo.tem_botao("robo_pula")
        assert eval robo_estado["r"]["tampas"] == 1 and "Tampinhas" not in rw_robo.fala_alta("robo_ouve_tira")
        if eval pula:
            click id "robo_pula"
        pause until eval rw_robo.tem_botao("robo_continua") timeout 10
        assert eval rw_robo.ouve("robo_ouve_tira", "Tampinhas no chão: 1 na casa E3.")
        $ _preferences.self_voicing = False

    # Tira de nove cartões, só com dados: a coluna rola e o cartão da vez fica à vista.
    testcase outra_tira:
        $ ROBO_TIRAS["comprida"] = rw_robo.COMPRIDA
        run Call("rw_robo_jogo", "comprida")
        advance until screen "robo_tela" timeout 30
        click id "robo_volta"
        pause until eval robo_estado["espera"] == "escolhe"
        assert eval robo_estado["i"] == 6
        if eval rw_robo.PASTA:
            screenshot rw_robo.foto("tira_comprida")
        $ del ROBO_TIRAS["comprida"]

    testcase percurso:
        parameter tira = ["sala", "largo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Call("rw_robo_jogo", tira)
        advance until screen "robo_tela" timeout 30
        click id rw_robo.proximo() until screen "robo_fim" timeout 60
        if eval rw_robo.PASTA:
            screenshot rw_robo.foto("%s%s_painel" % (tira, "_maior" if maior else ""))
        click id "jl_continuar"
        pause until screen "say"
        assert eval rw_robo_volta == "fim" and robo_estado is None

    # No toque, a primeira batida mostra o caminho e a segunda faz.
    testcase toque_mostra_antes:
        $ robo_estado = rw_robo.cena("largo_se")
        run Function(rw_robo.variante_small, True)
        run Call("rw_robo_jogo", "largo")
        advance until screen "robo_tela" timeout 30
        click id "robo_faz_quis"
        pause until eval renpy.get_screen("robo_tela").scope["tocada"] == "quis"
        assert eval robo_estado["espera"] == "escolhe" and robo_estado["modo"]["se"] == "vago"
        click id "robo_faz_literal"
        pause until eval renpy.get_screen("robo_tela").scope["tocada"] == "literal"
        click id "robo_faz_literal"
        pause until eval len(robo_estado["falas"]) > 1
        assert eval robo_estado["espera"] == "volta"

    testcase capturas:
        parameter celular = [False, True]
        parameter maior = [False, True]
        parameter nome = ["sala_abre", "sala_escolhe", "sala_lapis", "sala_bento", "largo_tchau", "largo_se", "largo_amarelinha", "largo_fim"]
        $ persistent.texto_maior = maior
        if eval nome.startswith("largo_"):
            $ set_time(19, 0)
        $ robo_estado = rw_robo.cena(nome)
        run Function(rw_robo.variante_small, celular)
        run Call("rw_robo_jogo", robo_estado["tira"])
        advance until screen "robo_tela" timeout 30
        assert eval renpy.get_widget("robo_tela", rw_robo.proximo()) is not None
        assert eval rw_robo.cabem()
        if eval robo_estado["espera"] == "escolhe" and len(robo_estado["falas"]) == 1:
            run Function(renpy.set_focus, "robo_tela", "robo_faz_literal")
        if eval rw_robo.PASTA:
            pause 0.2
            screenshot rw_robo.foto(nome + ("_celular" if celular else "") + ("_maior" if maior else ""))
