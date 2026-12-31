# "O robô sou eu": o tabuleiro visto de cima, a tira de cartões à esquerda e a lista da Yasmin à direita.
# Regras em logic/robo.rpy; a tira e o mapa em data/robo_tiras.rpy.

init python:
    ROBO_CASA = 130
    ROBO_CANTO = (80, 60)
    ROBO_GIRO = {"N": 0, "L": 90, "S": 180, "O": 270}
    ROBO_TINTA = "#23356b"

    def robo_px(pos):
        return ROBO_CANTO[0] + pos[0] * ROBO_CASA, ROBO_CANTO[1] + pos[1] * ROBO_CASA

    def robo_peca(nome, giro=0, lado=None):
        lado = lado or ROBO_CASA
        return Transform(robo_img(nome), xysize=(lado, lado), rotate=giro or None, rotate_pad=False, transform_anchor=True, anchor=(0.5, 0.5), pos=(0.5, 0.5))

    def robo_som(quadro):
        if quadro["som"]:
            rw_audio_sfx(quadro["som"])

    def robo_tira_texto(e):
        """A tira inteira por escrito, para a leitura em voz alta."""
        return __("A tira tem {n} cartões.").format(n=len(e["ordem"])) + " " + " ".join(
            "%d: %s." % (i + 1, robo_cartao_texto(e, i)[0]) for i in range(len(e["ordem"]))) + (
            " " + __("Tampinhas no chão: {lista}.").format(lista=jl_lista([__("{n} na casa {casa}").format(n=i + 1, casa=robo_casa(c)) for i, c in enumerate(e["tampas"])])) if e["tampas"] else "")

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

screen robo_tabuleiro(e, r, antes, q, movimento):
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
        for i, casa in enumerate(e["tampas"]):
            $ canto = e["tampas"][:i].count(casa) % 4
            frame:
                background Transform(robo_img("robo_tampa"), xysize=(36, 36))
                pos (robo_px(casa)[0] + (6 if canto % 2 else 88), robo_px(casa)[1] + (6 if canto > 1 else 88))
                xysize (36, 36)
                padding (0, 0)
                text str(i + 1) size 22 bold True color ROBO_TINTA align (0.5, 0.5)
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
            add robo_peca("robo_pingo_orelha" if r["orelha"] and r["pingo"] == "deitado" else "robo_pingo_" + ("deitado" if r["pingo"] == "deitado" else "sentado")) pos (pp[0] + 65, pp[1] + 65)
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
                text r["aviso"] style "jl_texto" size 28 bold True color "#ffe2a0"

screen robo_tira(e, atual, t):
    $ n = len(e["ordem"])
    $ altura = max(100, min(132, (690 - 8 * (n - 1)) // n))
    frame:
        style "jl_painel"
        pos (24, 104)
        xysize (410, 770)
        padding (14, 12)
        vbox:
            spacing 10
            text robo_txt(_("A tira da {yasmin}")) style "jl_texto" size 26 bold True color "#ffe2a0"
            viewport:
                id "robo_tira_vista"
                xysize (382, 696)
                mousewheel True
                draggable True
                # Tira mais comprida que o painel acompanha o cartão da vez.
                yinitial (0.0 if atual is None or n < 2 else atual / float(n - 1))
                vbox:
                    spacing 8
                    for i in range(n):
                        $ texto, riscado = robo_cartao_texto(e, i)
                        frame:
                            xysize (382, altura)
                            padding (34, 4, 10, 4)
                            background pal_caixa("#fff6d8" if i == atual else "#eee6d0", "#f3c14b" if i == atual else "#b9ac8b", 6 if i == atual else 2)
                            id "robo_cartao_%d" % i
                            if i == atual:
                                add rw_icone("foco", "#23356b", 14, xpos=-22, yalign=0.5)
                            vbox:
                                yalign 0.5
                                if riscado:
                                    text "{s}" + riscado + "{/s}" size 19 color "#7a6f5a" layout "nobreak"
                                text texto size (min(t, 28)) bold True color ROBO_TINTA line_spacing -2

screen robo_lista(e, t):
    # A folha da Yasmin: papel, e não painel do jogo.
    $ d = robo_dados(e)
    frame:
        pos (1406, 104)
        xysize (490, 318)
        padding (24, 18)
        background pal_caixa("#fbf7ea", "#b9ac8b", 2)
        vbox:
            spacing 10
            text _("PRA FUNCIONAR TEM QUE:") size (t - 1) bold True color ROBO_TINTA
            for aid in e["lista"]:
                $ ok = aid in e["ok"]
                hbox:
                    spacing 12
                    frame:
                        background pal_caixa("#ffffff", ROBO_TINTA, 3)
                        padding (0, 0)
                        xysize (34, 34)
                        if ok:
                            text "✓" size 28 color "#1c6b3f" bold True align (0.5, 0.5)
                    text __(d["aceite"][aid][0]):
                        size t
                        color ROBO_TINTA
                        xmaximum 390
                        id "robo_lista_" + aid
                        alt __(d["aceite"][aid][0]) + ". " + (_("Feito.") if ok else _("Falta."))

screen robo_tela():
    modal True
    zorder 120
    $ e = robo_estado
    $ d = robo_dados(e)
    $ t = 30 if texto_maior_ativo() else 25
    $ movimento = jl_movimento()
    $ ultimo = len(e["rastro"]) - 1
    default q = 0
    $ passo = q if movimento else ultimo
    $ r = e["rastro"][passo]
    $ parado = passo == ultimo
    $ varias = len(e["falas"]) > 1
    $ onde = robo_onde(e, r)

    add Solid("#2a3f3b")
    use jl_missao(__(d["titulo"]), __(d["missao"]))
    fixed:
        pos (450, 104)
        xysize (940, 770)
        use robo_tabuleiro(e, r, e["rastro"][max(0, passo - 1)], passo, movimento)
    use robo_tira(e, e["i"], t)
    use robo_lista(e, t)

    if not parado:
        # Um só relógio, que se repete: o Ren'Py não rearma o que já disparou. A espera é a do próximo quadro.
        timer e["rastro"][q + 1]["dt"] repeat True action [SetScreenVariable("q", q + 1), Function(robo_som, e["rastro"][q + 1])]
    elif not movimento and ultimo:
        timer 0.01 action [Function(robo_som, r)]

    frame:
        style "jl_painel"
        pos (1406, 438)
        xysize (490, 436)
        padding (18, 16)
        vbox:
            spacing 12
            if not parado:
                textbutton _("Pular o caminho"):
                    style "jl_botao"
                    text_size t
                    xsize 454
                    id "robo_pula"
                    default_focus True
                    action SetScreenVariable("q", ultimo)
            elif varias:
                textbutton _("Continuar"):
                    style "jl_principal"
                    text_size t
                    xsize 454
                    id "robo_continua"
                    default_focus True
                    action Return(("fala",))
            elif e["espera"] == "pausa":
                textbutton _("Continuar"):
                    style "jl_principal"
                    text_size t
                    xsize 454
                    id "robo_pausa"
                    default_focus True
                    action Return(("pausa",))
            elif e["espera"] == "volta":
                textbutton (robo_txt(robo_passada(e)["botao"]) if e["i"] is None else _("Voltar pro xis")):
                    style "jl_principal"
                    text_size t
                    xsize 454
                    id "robo_volta"
                    default_focus True
                    action Return(("volta",))
            elif e["espera"] == "confere":
                textbutton _("Conferir o Pingo"):
                    style "jl_principal"
                    text_size t
                    xsize 454
                    id "robo_confere"
                    default_focus True
                    alt _("Conferir o Pingo") + ". " + onde
                    action Return(("confere",))
            elif e["espera"] == "escolhe":
                for k, (leitura, nome) in enumerate(robo_botoes(e)):
                    textbutton nome:
                        style "jl_botao"
                        text_size t
                        xsize 454
                        id "robo_faz_" + leitura
                        default_focus (k == 0)
                        alt nome + (". " + __("Cartão: {texto}.").format(texto=robo_cartao_texto(e, e["i"])[0]) + " " + onde if k == 0 else "")
                        action Return(("faz", leitura))
            elif e["espera"] == "fim":
                textbutton _("Guardar a tira"):
                    style "jl_principal"
                    text_size t
                    xsize 454
                    id "robo_guarda"
                    default_focus True
                    action Return(("fim",))
        textbutton _("Parar por agora"):
            style "jl_botao"
            text_size t
            xsize 454
            yalign 1.0
            id "robo_sai"
            action Return(("sai",))

    fixed:
        pos (24, 886)
        if parado:
            $ quem, dito = e["falas"][0]
            use jl_voz((quem, robo_txt(dito)), t, 1872, 180)
        else:
            use jl_voz(("", __("O robô faz o que está escrito.")), t, 1872, 180)
    if _preferences.self_voicing:
        button:
            pos (24, 104)
            xysize (410, 46)
            background None
            hover_background pal_caixa("#00000000", "#ffe2a0", 5)
            id "robo_ouve_tira"
            alt robo_tira_texto(e)
            action NullAction()
    $ dica = GetTooltip()
    if dica and parado:
        frame:
            style "jl_etiqueta"
            pos (920, 862)
            anchor (0.5, 1.0)
            padding (14, 6)
            text dica style "jl_texto" size (t - 2) xmaximum 860 text_align 0.5 id "robo_dica" alt ""
    key "game_menu" action Return(("sai",))

screen robo_fim(tira):
    modal True
    zorder 120
    $ titulo, linhas = ROBO_TIRAS[tira]["fim"]
    add Transform(robo_img(ROBO_TIRAS[tira]["quadro"]), xysize=(1920, 1572), yalign=0.5)
    use jl_fim_painel(__(titulo), [robo_txt(x) for x in linhas])
