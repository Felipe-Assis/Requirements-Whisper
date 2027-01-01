# "O tapa certo": descobrir batendo o jeito da máquina de expresso e limpar o bilhete até outra pessoa conseguir.

image co_dev anota = "images/characters/co_dev/anota.png"

init 3 python:
    # Lugar da máquina e zonas de tapa (x0, y0, x1, y1), em pixels da tela.
    TAPA_ZONAS = {"lado": (188, 197, 331, 821), "tampa": (243, 96, 996, 197), "bico": (522, 448, 766, 566)}
    TAPA_MAO = (24, 640)
    TAPA_PONTEIRO = (-120, -50, 20, 20, 20)

    def tapa_zona_em(x, y):
        return next((k for k, z in TAPA_ZONAS.items() if z[0] <= x <= z[2] and z[1] <= y <= z[3]), None)

    def tapa_soltou(drags, drop):
        d = drags[0]
        # A palma, no terço de cima da mão, é que acerta a máquina.
        zona = tapa_zona_em(d.x + d.w / 2.0, d.y + d.h * 0.35)
        if zona:
            return ("bate", zona)
        rw_audio_ui("ui_back")
        d.snap(TAPA_MAO[0], TAPA_MAO[1], 0.15 if jc_movimento() else 0)

transform tapa_sacode:
    subpixel True
    xoffset 0
    linear 0.04 xoffset -9
    linear 0.06 xoffset 8
    linear 0.05 xoffset -5
    linear 0.05 xoffset 0

transform tapa_golpe(x, y):
    subpixel True
    anchor (0.5, 0.35) pos (x, y) alpha 1.0 zoom 1.25 rotate 12
    easein 0.10 zoom 0.95 rotate -4
    pause 0.22
    ease 0.18 alpha 0.0

transform tapa_treme(dx, dy, intervalo):
    subpixel True
    offset (0, 0)
    ease 0.07 offset (dx, dy)
    ease 0.07 offset (0, 0)
    pause intervalo
    repeat

transform tapa_vapor:
    subpixel True
    alpha 0.0 yoffset 24
    ease 0.5 alpha 0.9 yoffset 0
    ease 0.9 alpha 0.0 yoffset -36
    repeat

label jc_tapa_jogo:
    $ renpy.dynamic("rw_audio_activity", "_jc_fim")
    $ rw_audio_activity = True
    $ jc_tapa = tapa_novo()
    $ _jc_fim = False
    window hide
    while not _jc_fim:
        $ jc_boca(jc_tapa["fala"])
        call screen jc_tapa_tela
        $ _jc_fim = tapa_jogada(jc_tapa, _return)
    $ jc_concluir("tapa", [jc_tapa["passos"][i]["acao"] for i in tapa_valem(jc_tapa)])
    call screen jc_tapa_fim
    window auto
    return

screen jc_tapa_maquina(e):
    $ mexe = jc_movimento()
    $ m = e["m"]
    fixed:
        pos (0, 92)
        xysize (1215, 810)
        at (tapa_sacode if mexe and e["golpe"] in TAPA_ZONAS else Transform())
        add jc_img("maquina")
        add jc_img("ponteiro") anchor (0.5, 0.5) pos (643, 230) at Transform(rotate=TAPA_PONTEIRO[m], rotate_pad=False)
        if m:
            add jc_img("luz_vermelha" if m == 1 else "luz_verde") anchor (0.5, 0.5) pos (827, 233)
        if m == 1:
            add jc_img("vapor") anchor (0.5, 1.0) pos (250, 110) at (tapa_vapor if mexe else Transform(alpha=0.6))
        elif m == 2:
            add jc_img("vapor") anchor (0.5, 1.0) pos (960, 60) at (tapa_vapor if mexe else Transform(alpha=0.6))
            if mexe:
                add Transform(jc_img("maquina"), crop=(230, 6, 770, 112)) pos (230, 6) at tapa_treme(0, -5, 0.35)
        elif m == 3 and mexe:
            add Transform(jc_img("maquina"), crop=(590, 380, 100, 86)) pos (590, 380) at tapa_treme(3, 0, 0.08)
        elif m == 4:
            # O café enche a boca da xícara e o fio cai até a superfície dele, sem passar na frente da louça.
            add Transform(jc_img("sombra_pe"), matrixcolor=TintMatrix("#5a3018") * InvertMatrix(1.0)) anchor (0.5, 0.5) pos (640, 496) xysize (150, 26)
            add Solid("#5a3018", xysize=(8, 46)) pos (636, 452)

screen jc_tapa_bilhete(e):
    $ t = jc_tam()
    $ limpa = e["fase"] == "bilhete"
    $ vez = e["teste"]["fila"][e["teste"]["k"]] if e["teste"] and 0 <= e["teste"]["k"] < len(e["teste"]["fila"]) else None
    frame:
        background Solid("#f6e7a1")
        pos (1231, 108)
        xysize (673, 500)
        padding (24, 16)
        vbox:
            spacing 8
            text (_("Bilhete da máquina")) size (t + 5) bold True color "#3a2c10"
            text (__("Clique ou Enter em um passo risca ou desrisca.") if limpa else __("{nome} segue só o que não está riscado.").format(nome=jc_nome("co_dev")) if e["teste"] else __("Tudo o que você faz fica anotado aqui.")) size (t - 3) color "#5a4a22" id "jc_bilhete_modo"
            viewport:
                id "jc_bilhete_lista"
                mousewheel True
                draggable "touch"
                scrollbars ("vertical" if len(e["passos"]) > 6 else None)
                yinitial 1.0
                xysize (625, 370)
                vbox:
                    spacing 4
                    for i, p in enumerate(e["passos"]):
                        $ linha = "%d. %s: %s" % (i + 1, __(TAPA_ACOES[p["acao"]]), __(TAPA_REACOES[p["reacao"]]))
                        button:
                            id "jc_passo_%d" % i
                            xsize 600
                            padding (12, 6)
                            background Solid("#f3c14b" if i == vez else "#fff6cf" if limpa else "#f6e7a100")
                            hover_background Solid("#ffffff")
                            sensitive limpa
                            action Return(("risca", i))
                            alt linha + ". " + (__("Riscado") if p["risco"] else __("Vale"))
                            text (("{s}" + linha + "{/s}") if p["risco"] else linha) size t color ("#8a7a4c" if p["risco"] else "#2b2110") substitute False

screen jc_tapa_tela():
    modal True
    zorder 120
    $ e = jc_tapa
    $ t = jc_tam()
    $ bate = e["fase"] == "bate"
    default foco = None

    add Solid("#0b2522")
    use jc_tapa_maquina(e)

    if bate:
        for k, z in TAPA_ZONAS.items():
            button:
                id "jc_" + k
                pos (z[0], z[1])
                xysize (z[2] - z[0], z[3] - z[1])
                background Solid("#ffe2a01e")
                hover_background Solid("#ffe2a055")
                default_focus (k == "lado")
                hovered SetScreenVariable("foco", k)
                unhovered SetScreenVariable("foco", None)
                action Return(("bate", k))
                alt TAPA_ACOES[k]
        if foco:
            $ z = TAPA_ZONAS[foco]
            frame:
                background Solid("#ffe2a0")
                padding (12, 4)
                pos (int((z[0] + z[2]) / 2), int((z[1] + z[3]) / 2))
                anchor (0.5, 0.5)
                text TAPA_ACOES[foco] size t bold True color "#0b2522"
        textbutton TAPA_ACOES["espera"]:
            style "jc_principal"
            text_size t
            id "jc_espera"
            anchor (1.0, 1.0)
            pos (1199, 896)
            action Return(("bate", "espera"))

    if e["golpe"] in TAPA_ZONAS and jc_movimento():
        $ z = TAPA_ZONAS[e["golpe"]]
        add jc_img("mao") at tapa_golpe(int((z[0] + z[2]) / 2), int((z[1] + z[3]) / 2))

    frame:
        style "jc_painel"
        pos (160, 896)
        yanchor 1.0
        padding (14, 6)
        text TAPA_VE[e["m"]] style "jc_texto" size t xmaximum 670 id "jc_estado"

    use jc_missao(_("O tapa certo"), __("Descubra o jeito da máquina de {jorge} e deixe um bilhete que {kaua} consiga seguir sozinho.").format(jorge=jc_nome("co_legado"), kaua=jc_nome("co_dev")))
    use jc_tapa_bilhete(e)
    frame:
        style "jc_painel"
        pos (1231, 624)
        xysize (673, 278)
        vbox:
            spacing 8
            use jc_criterios(tapa_criterios(e))
            if bate:
                text _("Bata do lado, na tampa ou no bico: arraste a mão ou clique. No teclado, setas e Enter. Às vezes é melhor esperar.") style "jc_texto" size (t - 3) color "#cfe3dc" id "jc_como"
            elif e["fase"] == "bilhete":
                text __("Risque os passos que não ajudaram e entregue o bilhete. {kaua} testa do zero.").format(kaua=jc_nome("co_dev")) style "jc_texto" size (t - 3) color "#cfe3dc" id "jc_como"
    fixed:
        pos (0, 902)
        use jc_voz(e["fala"], 1215)
    frame:
        style "jc_painel"
        pos (1231, 918)
        xysize (673, 146)
        padding (12, 10)
        if e["fase"] == "feito":
            textbutton _("Colar o bilhete na máquina"):
                style "jc_principal"
                text_size t
                id "jc_segue"
                align (0.5, 0.5)
                default_focus True
                action Return(("segue",))
        else:
            vbox:
                spacing 8
                hbox:
                    spacing 8
                    textbutton _("Desfazer"):
                        style "jc_botao"
                        text_size t
                        id "jc_desfaz"
                        sensitive bool(e["pilha"]) and not e["teste"]
                        action Return(("desfaz",))
                    textbutton _("Dica"):
                        style "jc_botao"
                        text_size t
                        id "jc_dica"
                        sensitive not e["teste"]
                        action Return(("dica",))
                    if bate:
                        textbutton __("Deixar com {jorge}").format(jorge=jc_nome("co_legado")):
                            style "jc_botao"
                            text_size t
                            id "jc_equipe"
                            action Return(("equipe",))
                if not bate:
                    $ n = len(tapa_valem(e))
                    textbutton (__("Entregar a {kaua} (1 passo)") if n == 1 else __("Entregar a {kaua} ({n} passos)")).format(kaua=jc_nome("co_dev"), n=n):
                        style "jc_principal"
                        text_size t
                        id "jc_entrega"
                        sensitive e["fase"] == "bilhete" and n > 0
                        default_focus True
                        action Return(("entrega",))

    if bate:
        draggroup:
            drag:
                drag_name "mao"
                id "jc_mao"
                pos TAPA_MAO
                droppable False
                drag_offscreen True
                focus_mask None
                dragged tapa_soltou
                alt _("Mão: arraste até a máquina")
                add jc_img("mao") ysize 230 fit "contain"
    if e["fase"] == "testa":
        # Kauã faz um passo por vez; clicar ou apertar Enter adianta.
        timer 1.0 action Return(("passo",))
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE", "mouseup_1"] action Return(("passo",))

screen jc_tapa_fim():
    modal True
    zorder 120
    $ n = len(jc_feitos["tapa"])
    add Solid("#0b2522")
    use jc_tapa_maquina(jc_tapa)
    use jc_fim_painel(__("Tapa documentado"), [
        __("O bilhete fica colado na máquina: do lado, espera, na tampa, no bico.") if n == 4 else __("O bilhete fica colado na máquina, com {n} passos. Alguém ainda vai perguntar para que serve o que sobra.").format(n=n),
        __("{jorge} sabia fazer. Agora está escrito, e {kaua} conseguiu sem ninguém do lado.").format(jorge=jc_nome("co_legado"), kaua=jc_nome("co_dev")),
        __("Conquista: Tapa documentado. O bilhete também está no seu notebook.")])
