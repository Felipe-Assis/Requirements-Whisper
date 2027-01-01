# "O robô sou eu": o tabuleiro visto de cima, a tira de cartões à esquerda e a lista da Yasmin à direita.
# Regras em logic/robo.rpy; a tira e o mapa em data/robo_tiras.rpy.

init python:
    import hashlib as _robo_hash

    ROBO_CASA = 130
    ROBO_CANTO = (80, 60)
    ROBO_GIRO = {"N": 0, "L": 90, "S": 180, "O": 270}
    ROBO_TINTA = "#23356b"

    def robo_px(pos):
        return ROBO_CANTO[0] + pos[0] * ROBO_CASA, ROBO_CANTO[1] + pos[1] * ROBO_CASA

    def robo_peca(nome, giro=0, lado=None):
        lado = lado or ROBO_CASA
        return Transform(robo_img(nome), xysize=(lado, lado), rotate=giro or None, rotate_pad=False, transform_anchor=True, anchor=(0.5, 0.5), pos=(0.5, 0.5))

    def robo_medidas():
        """(ampliação do tabuleiro, letra, largura da tira, largura da lista). A soma fecha os 1920 da tela."""
        if renpy.variant("small"):
            escala, t = (0.96, 40) if texto_maior_ativo() else (1.0, 36)
        else:
            escala, t = (1.1, 33) if texto_maior_ativo() else (1.2, 27)
        livre = 1920 - int(940 * escala) - 64
        return escala, t, int(livre * 0.44), livre - int(livre * 0.44)

    def robo_folha(borda=ROBO_TINTA):
        """Papel quadriculado, que se repete em qualquer tamanho."""
        lado = Composite((28, 28), (0, 0), Solid("#fbf7ea"), (0, 0), Solid("#cfdbe4", xysize=(28, 1)), (0, 0), Solid("#cfdbe4", xysize=(1, 28)))
        return Fixed(Solid(borda), Frame(lado, 0, 0, tile=True, xysize=(1.0, 1.0)))

    def robo_fita(giro=-4):
        return Transform(Solid("#ead9a0d9"), xysize=(120, 32), rotate=giro)

    def robo_cartolina(i, vez):
        """Tira recortada à tesoura, cada uma um pouco torta. Só o papel inclina; a letra fica reta."""
        papel = Frame(robo_img("robo_cartolina" + ("_vez" if vez else "")), 24, 24, 24, 24)
        return Transform(papel, rotate=(-0.8, 0.6, -0.4, 0.9)[i % 4], rotate_pad=False, align=(0.5, 0.5))

    def robo_fundo(tira):
        """O chão do lugar, fora de foco e escurecido, em volta do material de escola."""
        if tira == "sala":
            chao = "bg favor_pontes_sala_plantao"
        else:
            luz = ladeira_luz()
            cimento = "images/planos_g2/ladeira/rente/cimento%s.webp" % ("_dourada" if luz == "_dourada" else "")
            chao = Transform(cimento, crop=(0, 110, 1536, 864), xysize=(1920, 1080))
            if luz == "_noite":
                chao = ladeira_anoitecer(chao)
        # O desfoque deixa a borda da tela transparente; o fundo liso fecha.
        return Fixed(Solid("#39423d"), Transform(chao, blur=22), Solid("#14201dA8"))

    def robo_mural():
        """A cortiça do Pontes de perto, com a tira consertada e o bilhete. Fica acima da caixa de fala."""
        largo = ROBO_TIRAS["largo"]["cartoes"]["vira"]
        parede = "images/favores/bg/pontes_exterior%s.png" % ("_noite" if time_period() == "noite" else "")
        t = 40 if texto_maior_ativo() else 34
        pecas = [Transform(parede, crop=(752, 474, 190, 107), xysize=(1920, 1080), blur=3)]
        cartoes = ROBO_TIRAS["sala"]["cartoes"]
        for i, cid in enumerate(ROBO_TIRAS["sala"]["ordem"]):
            c = cartoes[cid]
            linhas = [Text(__(c.get("conserto", c)["texto"]), font=gui.interface_text_font, size=t, bold=True, color=ROBO_TINTA)]
            if cid == "vira":
                linhas = [Text("{s}" + __(c["conserto"]["texto"]) + "{/s}", font=gui.interface_text_font, size=t - 6, color="#6a5f4a"),
                          Text(__(largo["conserto"]["texto"]), font=gui.interface_text_font, size=t, bold=True, color=ROBO_TINTA)]
            altura = 120 if cid == "vira" else 84
            topo = 108 + 92 * i + (36 if i > 2 else 0)
            pecas.append(Transform(Fixed(robo_cartolina(i, False), VBox(*linhas, xpos=34, yalign=0.5), xysize=(700, altura)), pos=(250, topo)))
        bilhete = Fixed(robo_folha(), Text(__(robo_bilhete), font=gui.interface_text_font, size=t + 2, color=ROBO_TINTA, xmaximum=520, pos=(34, 46)), xysize=(588, 330))
        pecas += [Transform(bilhete, pos=(1070, 150)), Transform(robo_fita(3), pos=(1364, 150), anchor=(0.5, 0.5)),
                  Transform(robo_fita(), pos=(600, 108), anchor=(0.5, 0.5))]
        return Fixed(*pecas)

    def robo_giz(e, leitura):
        """[(imagem, centro x, centro y, giro)] do pontilhado: para onde o robô iria com esta leitura."""
        quadros, marcas = robo_previa(e, leitura), []
        centro = lambda pos: (robo_px(pos)[0] + 65, robo_px(pos)[1] + 65)
        def linha(de, ate, n):
            for k in range(1, n + 1):
                marcas.append(("robo_giz_ponto", de[0] + (ate[0] - de[0]) * k // n, de[1] + (ate[1] - de[1]) * k // n, 0))
        viradas = 0
        for antes, r in zip(quadros, quadros[1:]):
            if r["pos"] != antes["pos"]:
                linha(centro(antes["pos"]), centro(r["pos"]), 3)
            viradas += r["dir"] != antes["dir"]
            if r["aviso"] and r["avo"]:
                linha(centro(r["pos"]), (40, centro(r["pos"])[1]), 3)
            elif r["aviso"] and r["pos"] == antes["pos"] and not r["som"]:
                linha(centro(r["pos"]), centro(robo_vizinha(r["pos"], r["dir"])), 2)
            if r["coisa"] != antes["coisa"]:
                alvo = r["pos"] if r["coisa"] == "chao" else next(robo_vizinha(r["pos"], v) for v in ROBO_VOLTA if robo_obstaculo(e, robo_vizinha(r["pos"], v), r) == r["coisa"])
                marcas.append(("robo_giz_alvo",) + centro(alvo) + (0,))
        if viradas > 1:
            marcas.append(("robo_giz_volta",) + centro(e["r"]["pos"]) + (0,))
        elif viradas or len(marcas) > 2 and quadros[-1]["pos"] != e["r"]["pos"]:
            r = quadros[-1]
            x, y = centro(r["pos"])
            passo = 65 if viradas else 0
            frente = r["dir"] if viradas or quadros[1]["pos"] == robo_vizinha(e["r"]["pos"], r["dir"]) else ROBO_VOLTA[(ROBO_VOLTA.index(r["dir"]) + 2) % 4]
            marcas.append(("robo_giz_seta", x + ROBO_ANDA[frente][0] * passo, y + ROBO_ANDA[frente][1] * passo, ROBO_GIRO[frente]))
        return marcas

    def robo_previa_texto(e, leitura):
        """O mesmo pontilhado, para a leitura em voz."""
        quadros = robo_previa(e, leitura)
        if quadros and quadros[-1]["pos"] != e["r"]["pos"]:
            return " " + __("Iria até a casa {casa}.").format(casa=robo_casa(quadros[-1]["pos"]))
        return ""

    def robo_voz(fala):
        """A gravação da fala, quando ela aparece na faixa. A chave sai do texto, como em tools/voz_cena.py."""
        if fala[0] and rw_audio_allowed() and not renpy.is_skipping():
            arquivo = rw_voz_arquivo("robo_tira_" + _robo_hash.md5(fala[1].encode("utf-8")).hexdigest()[:8], baixar=True)
            if arquivo:
                renpy.music.play(arquivo, channel="voice", loop=False)

    def robo_som(quadro):
        som = quadro["som"]
        if som and som.startswith("walk_"):
            # As caminhadas têm vários passos: cada casa toca só o primeiro.
            if rw_audio_allowed():
                renpy.sound.play("<from 0 to 0.3>" + RW_AUDIO_ASSETS["sfx"][som], relative_volume=.4)
        elif som:
            rw_audio_sfx(som)

    def robo_tira_texto(e, r):
        """A tira inteira por escrito, para a leitura em voz alta. `r` é o quadro que está na tela."""
        tampas = e["tampas"][:r["tampas"]]
        return __("A tira tem {n} cartões.").format(n=len(e["ordem"])) + " " + " ".join(
            "%d: %s." % (i + 1, robo_cartao_texto(e, i)[0]) for i in range(len(e["ordem"]))) + (
            " " + __("Tampinhas no chão: {lista}.").format(lista=jl_lista([__("{n} na casa {casa}").format(n=i + 1, casa=robo_casa(c)) for i, c in enumerate(tampas)])) if tampas else "")

style robo_botao is jl_botao:
    background pal_caixa("#fbf7ea", ROBO_TINTA, 3)
    hover_background pal_caixa("#ffe2a0", ROBO_TINTA, 5)
    padding (16, 14)
style robo_texto is text:
    font gui.interface_text_font

style robo_etiqueta_texto is jl_texto:
    font gui.interface_text_font

style robo_botao_text is jl_botao_text:
    font gui.interface_text_font
    color ROBO_TINTA
    hover_color ROBO_TINTA
    bold True
style robo_principal is robo_botao:
    background pal_caixa("#f3c14b", ROBO_TINTA, 3)
style robo_principal_text is robo_botao_text

# A peça chega vinda da casa anterior. `n` faz cada quadro recomeçar, mesmo quando o passo é igual ao de antes.
transform robo_passo(dx, dy, t, n):
    subpixel True
    offset (dx, dy)
    ease t offset (0, 0)

# Devolve "fim", "sai" (robo_estado guarda onde parou) ou "pausa": a cena faz a parte dela e chama de novo.
label robo_jogo(tira):
    $ renpy.dynamic("rw_audio_activity", "_robo_fim")
    $ rw_audio_activity = True
    if robo_estado is None or robo_estado["tira"] != tira:
        $ robo_estado = robo_partida(tira)
    $ _robo_fim = None
    window hide
    while not _robo_fim:
        $ jl_boca(robo_estado["falas"][0])
        call screen robo_tela
        $ _robo_fim = robo_jogada(robo_estado, _return)
    if _robo_fim == "fim":
        call screen robo_fim(tira)
        $ robo_estado = None
    window auto
    return _robo_fim

screen robo_tabuleiro(e, r, antes, q, movimento, olha=None):
    $ d = robo_dados(e)
    $ px = robo_px(r["pos"])
    $ ax = robo_px(antes["pos"])
    fixed:
        xysize (940, 770)
        add robo_img(d["quadro"]) xysize (940, 770)
        # Casas por onde o robô passou nesta corrida.
        for casa in {tuple(x["pos"]) for x in e["rastro"][:q]}:
            add Solid("#ffffffb0") pos (robo_px(casa)[0] + 58, robo_px(casa)[1] + 58) size (14, 14)
        # Até quatro tampinhas por casa, uma em cada canto, para a mesma chegada não esconder a anterior.
        for i, casa in enumerate(e["tampas"][:r["tampas"]]):
            $ canto = e["tampas"][:i].count(casa) % 4
            frame:
                background Transform(robo_img("robo_tampa"), xysize=(36, 36))
                pos (robo_px(casa)[0] + (6 if canto % 2 else 88), robo_px(casa)[1] + (6 if canto > 1 else 88))
                xysize (36, 36)
                padding (0, 0)
                text str(i + 1) style "robo_texto" size 22 bold True color ROBO_TINTA align (0.5, 0.5)
        if d["coisa"] and r["coisa"] != "mao":
            if r["coisa"] == "chao":
                add robo_peca(d["coisa"]["peca"], lado=84) pos (px[0] + 65, px[1] + 65)
            else:
                $ movel = robo_px(next(c for c, nome in d["moveis"].items() if nome == r["coisa"]))
                add robo_peca(d["coisa"]["peca"], lado=84) pos (movel[0] + 65, movel[1] + 65)
        if r["caiu"]:
            add robo_peca("robo_lapis") pos (px[0] + 65, px[1] + 40)
        if "avo" in d:
            add robo_peca("robo_avo_tchau" if r["avo"] else "robo_avo", lado=110) pos (40, robo_px((0, d["avo"]))[1] + 65)
        if r["pingo"]:
            $ pp = robo_px(d["pingo"][r["pingo"]])
            add robo_peca("robo_pingo_orelha" if r["orelha"] and r["pingo"] == "deitado" else "robo_pingo_" + r["pingo"]) pos (pp[0] + 65, pp[1] + 65)
            if e["espera"] == "confere" and q == len(e["rastro"]) - 1:
                button:
                    pos pp
                    xysize (130, 130)
                    padding (0, 0)
                    background pal_caixa("#ffe2a055", "#ffe2a0", 6)
                    hover_background pal_caixa("#ffe2a099", "#ffffff", 8)
                    id "robo_toca_pingo"
                    alt _("Tocar no Pingo para conferir")
                    action Return(("confere",))
        if olha:
            for nome, x, y, giro in robo_giz(e, olha):
                add Transform(robo_img(nome), rotate=giro or None, rotate_pad=False, transform_anchor=True, anchor=(0.5, 0.5)) pos (x, y)
            if not robo_previa(e, olha):
                text "?" style "robo_etiqueta_texto" size 64 bold True color "#fffdf4" outlines [(4, ROBO_TINTA, 0, 0)] pos (px[0] + 65, px[1] - 6) anchor (0.5, 0.5)
        fixed:
            pos px
            xysize (130, 130)
            at (robo_passo(ax[0] - px[0], ax[1] - px[1], r["dt"], (e["vez"], q)) if movimento and q else jl_parado)
            button:
                xysize (130, 130)
                padding (0, 0)
                background None
                hover_background pal_caixa("#00000000", "#ffe2a0", 5)
                id "robo_peca"
                alt robo_onde(e, r)
                action NullAction()
                tooltip robo_onde(e, r)
                add robo_peca("robo_bento" if r["quem"] == "bento" else "robo_ficha", ROBO_GIRO[r["dir"]])
                if r["coisa"] == "mao":
                    add robo_peca(d["coisa"]["peca"], lado=60) pos (100, 100)
        if r["aviso"]:
            frame:
                style "jl_etiqueta"
                pos (px[0] + 65, px[1] + (134 if px[1] < 100 else -4))
                anchor (0.5, 0.0 if px[1] < 100 else 1.0)
                text r["aviso"] style "robo_etiqueta_texto" size 28 bold True color "#ffe2a0"

screen robo_tira(e, atual, t, largura):
    # Cartolina escrita à mão; o cartão da vez tem a borda grossa e a seta.
    $ n = len(e["ordem"])
    $ pe = 96 if renpy.variant("small") else 68
    fixed:
        pos (16, 16)
        xysize (largura, 1048)
        text robo_txt(_("A tira da {yasmin}")) style "robo_etiqueta_texto" size (t + 1) bold True color "#fffdf4"
        viewport:
            id "robo_tira_vista"
            pos (0, t + 18)
            xysize (largura, 1048 - t - 18 - 2 * pe - 28)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vscrollbar_xsize 10
            vscrollbar_base_bar "#fffdf440"
            vscrollbar_thumb "#fffdf4"
            # Tira mais comprida que a tela acompanha o cartão da vez.
            yinitial (0.0 if atual is None or n < 2 else atual / float(n - 1))
            vbox:
                spacing 8
                for i in range(n):
                    $ texto, riscado = robo_cartao_texto(e, i)
                    frame:
                        xsize largura - 14
                        yminimum (112 if n > 5 else 146)
                        padding (14, 16, 14, 16)
                        background robo_cartolina(i, i == atual)
                        id "robo_cartao_%d" % i
                        hbox:
                            yalign 0.5
                            spacing 10
                            if i == atual:
                                add rw_icone("foco", ROBO_TINTA, 18) yalign 0.5
                            else:
                                null width 18
                            vbox:
                                yalign 0.5
                                xsize largura - 72
                                spacing 4
                                if riscado:
                                    text "{s}" + riscado + "{/s}" style "robo_texto" size (t - 3) color "#6a5f4a" line_spacing -2
                                text texto style "robo_texto" size (t + 2) bold True color ROBO_TINTA line_spacing -2
        vbox:
            yalign 1.0
            spacing 12
            # O tabuleiro cobre a barra de baixo, onde fica o Salvar do resto do jogo.
            textbutton _("Salvar"):
                style "robo_botao"
                text_size (t - 2)
                xsize largura
                yminimum pe
                id "robo_salva"
                action ShowMenu("save")
            textbutton _("Parar por agora"):
                style "robo_botao"
                text_size (t - 2)
                xsize largura
                yminimum pe
                id "robo_sai"
                action Return(("sai",))

screen robo_lista(e, r, t, largura):
    # A folha da Yasmin, com a missão em cima. Os quadradinhos seguem o quadro que está na tela.
    $ d = robo_dados(e)
    fixed:
        fit_first True
        frame:
            xsize largura
            padding (26, 30, 20, 20)
            background robo_folha()
            vbox:
                spacing 10
                text __(d["missao"]) style "robo_texto" size t color ROBO_TINTA id "jl_missao"
                text _("PRA FUNCIONAR TEM QUE:") style "robo_texto" size (t - 2) bold True color ROBO_TINTA
                for aid in e["lista"]:
                    $ ok = aid in r["ok"]
                    hbox:
                        spacing 12
                        frame:
                            background pal_caixa("#ffffff", ROBO_TINTA, 3)
                            padding (0, 0)
                            xysize (t + 8, t + 8)
                            if ok:
                                text "✓" style "robo_texto" size (t + 2) color "#1c6b3f" bold True align (0.5, 0.5)
                        text __(d["aceite"][aid][0]) style "robo_texto":
                            size t
                            color ROBO_TINTA
                            xmaximum largura - 66 - t
                            id "robo_lista_" + aid
                            alt __(d["aceite"][aid][0]) + ". " + (_("Feito.") if ok else _("Falta."))
        add robo_fita() pos (largura // 2, 4) anchor (0.5, 0.5)

# A fala fica colada no tabuleiro.
screen robo_fala(fala, t, x, y, largura, altura):
    $ quem, dito = fala
    $ rosto = min(150, altura - 16)
    frame:
        pos (x, y)
        xysize (largura, altura)
        padding ((10 if quem else 26), 8)
        background pal_caixa("#fbf7ea", ROBO_TINTA, 3)
        hbox:
            spacing 18
            yalign 0.5
            if quem:
                fixed:
                    xysize (rosto, rosto)
                    add Solid("#5a7876")
                    add Transform(JL_RETRATOS[quem], zoom=rosto / 150.0)
            vbox:
                yalign 0.5
                xsize largura - (30 if quem else 52) - (rosto + 18 if quem else 0)
                if quem:
                    text jl_nome_de(quem) style "robo_texto" size (t - 3) bold True color "#7a3b12"
                text dito style "robo_texto" size t color ROBO_TINTA line_spacing -2 id "jl_fala" substitute False

screen robo_botao_acao(nome, acao, i, t, largura, principal=True, foco=True, voz=None, olha=None):
    textbutton nome:
        style ("robo_principal" if principal else "robo_botao")
        text_style ("robo_principal_text" if principal else "robo_botao_text")
        text_size t
        xsize largura
        yminimum (96 if renpy.variant("small") else 68)
        id i
        default_focus foco
        alt (voz or nome)
        tooltip olha
        action acao

screen robo_tela():
    modal True
    zorder 120
    $ e = robo_estado
    $ d = robo_dados(e)
    $ escala, t, esq, dire = robo_medidas()
    $ movimento = jl_movimento()
    $ ultimo = len(e["rastro"]) - 1
    default q = 0
    # No toque não existe "passar por cima": o primeiro toque mostra o caminho e o segundo faz.
    default tocada = None
    $ passo = q if movimento else ultimo
    $ r = e["rastro"][passo]
    $ parado = passo == ultimo
    $ varias = len(e["falas"]) > 1
    $ onde = robo_onde(e, r)
    $ escolhendo = parado and not varias and e["espera"] == "escolhe"
    $ dica = GetTooltip("robo_tela")
    $ olha = (tocada or (dica[1] if isinstance(dica, tuple) else None)) if escolhendo else None
    $ larg, alt_t = int(940 * escala), int(770 * escala)
    $ meio = esq + 32

    add robo_fundo(e["tira"])
    fixed:
        pos (meio, 16)
        xysize (940, 770)
        at Transform(zoom=escala)
        use robo_tabuleiro(e, r, e["rastro"][max(0, passo - 1)], passo, movimento, olha)
    use robo_tira(e, e["i"], t, esq)

    if not parado:
        # Um só relógio, que se repete: o Ren'Py não rearma o que já disparou. A espera é a do próximo quadro.
        timer e["rastro"][q + 1]["dt"] repeat True action [SetScreenVariable("q", q + 1), Function(robo_som, e["rastro"][q + 1])]
    elif not movimento and ultimo:
        timer 0.01 action [Function(robo_som, r)]
    if parado:
        timer 0.02 action Function(robo_voz, e["falas"][0], _update_screens=False)

    vbox:
        pos (meio + larg + 16, 28)
        xsize dire
        spacing 18
        use robo_lista(e, r, t, dire)
        vbox:
            spacing 12
            if not parado:
                use robo_botao_acao(_("Pular o caminho"), SetScreenVariable("q", ultimo), "robo_pula", t, dire, principal=False)
            elif varias:
                use robo_botao_acao(_("Continuar"), Return(("fala",)), "robo_continua", t, dire)
            elif e["espera"] == "pausa":
                use robo_botao_acao(_("Continuar"), Return(("pausa",)), "robo_pausa", t, dire)
            elif e["espera"] == "volta":
                use robo_botao_acao((robo_txt(robo_passada(e)["botao"]) if e["i"] is None else _("Voltar pro xis")), Return(("volta",)), "robo_volta", t, dire)
            elif e["espera"] == "confere":
                use robo_botao_acao(_("Conferir o Pingo"), Return(("confere",)), "robo_confere", t, dire, voz=__("Conferir o Pingo") + ". " + onde)
            elif e["espera"] == "escolhe":
                for k, (leitura, nome) in enumerate(robo_botoes(e)):
                    $ voz = nome + "." + robo_previa_texto(e, leitura) + (" " + __("Cartão: {texto}.").format(texto=robo_cartao_texto(e, e["i"])[0]) + " " + onde if k == 0 else "")
                    use robo_botao_acao(nome, (SetScreenVariable("tocada", leitura) if renpy.variant("touch") and tocada != leitura else Return(("faz", leitura))), "robo_faz_" + leitura, t, dire, principal=(tocada == leitura), foco=(k == 0), voz=voz, olha=("previa", leitura))
            elif e["espera"] == "fim":
                use robo_botao_acao(_("Guardar a tira"), Return(("fim",)), "robo_guarda", t, dire)
    if not parado:
        $ fala = ("", __("O robô faz o que está escrito."))
    elif tocada:
        $ fala = ("", __("Toque de novo para o robô fazer."))
    else:
        $ fala = (e["falas"][0][0], robo_txt(e["falas"][0][1]))
    use robo_fala(fala, t, meio, alt_t + 28, larg, 1064 - alt_t - 28)
    if _preferences.self_voicing:
        button:
            pos (16, 12)
            xysize (esq, 46)
            background None
            hover_background pal_caixa("#00000000", "#ffe2a0", 5)
            id "robo_ouve_tira"
            alt robo_tira_texto(e, r)
            action NullAction()
    if dica and parado and not isinstance(dica, tuple):
        frame:
            style "jl_etiqueta"
            pos (meio + larg // 2, alt_t + 10)
            anchor (0.5, 1.0)
            padding (14, 6)
            text dica style "robo_etiqueta_texto" size (t - 2) xmaximum 860 text_align 0.5 id "robo_dica" alt ""
    key "game_menu" action Return(("sai",))

screen robo_fim(tira):
    key "game_menu" action Return("continuar")
    modal True
    zorder 120
    $ titulo, linhas = ROBO_TIRAS[tira]["fim"]
    $ t = robo_medidas()[1]
    add robo_fundo(tira)
    fixed:
        at (jl_surge(0.20) if jl_movimento() else jl_parado)
        align (0.5, 0.45)
        fit_first True
        frame:
            xsize 1100
            padding (60, 60, 60, 44)
            background robo_folha()
            vbox:
                spacing 24
                text __(titulo) style "robo_texto" size (t + 18) bold True color "#7a3b12" id "jl_fim_titulo"
                for linha in linhas:
                    text robo_txt(linha) style "robo_texto" size (t + 4) color ROBO_TINTA line_spacing 4
                null height 6
                use robo_botao_acao(_("Voltar à história"), Return("continuar"), "jl_continuar", t, 460)
        add robo_fita() pos (550, 2) anchor (0.5, 0.5)
