# "Sombra na tela": formar imagens com a sombra de seis objetos. A distância até a luz muda o tamanho,
# e isso se vê no trilho embaixo da tela: o objeto fica de fato perto da luz ou perto da tela.

init python:
    SOMBRA_TELA = tuple(SOMBRA["tela"])
    # Trilho: onde ficam as três paradas (centro x) e a linha em que os objetos se apoiam.
    SOMBRA_PARADAS = {3: 400, 2: 680, 1: 960}
    SOMBRA_TRILHO_Y = 662
    SOMBRA_MESA_Y = 838

    def sombra_medida(objeto_tipo, lado, nivel):
        """Largura e altura da sombra na tela, em pixels. No meio do arraste, o nível é quebrado."""
        alturas, piso = SOMBRA["alturas"][objeto_tipo], min(int(nivel), 2)
        h = int(round(SOMBRA_TELA[3] * (alturas[piso - 1] + (alturas[piso] - alturas[piso - 1]) * (nivel - piso)) / 100.0))
        return int(round(h * SOMBRA["proporcao"]["%s_%d" % (objeto_tipo, lado)])), h

    def sombra_centro(alvo):
        return SOMBRA_TELA[0] + SOMBRA_TELA[2] * alvo[3] / 100.0, SOMBRA_TELA[1] + SOMBRA_TELA[3] * alvo[4] / 100.0

    def sombra_alvo_nome(alvo):
        return "alvo_" + "_".join("%s_%d_%d" % tuple(s) for s in [alvo[:3]] + alvo[5:])

    def sombra_alvo_medida(alvo):
        """Tamanho do contorno. Na parte de duas soluções, o maior dos dois."""
        medidas = [sombra_medida(*s) for s in [alvo[:3]] + alvo[5:]]
        return max(m[0] for m in medidas), max(m[1] for m in medidas)

    def sombra_canto(e, i, vivo=None):
        objeto, lado, nivel = e["vagas"][i]
        nivel = vivo or nivel
        x, y = sombra_centro(sombra_alvos(e)[i])
        w, h = sombra_medida(sombra_tipo(objeto), lado, nivel)
        return int(x - w / 2), int(y - h / 2)

    def sombra_na_tela(x, y):
        return SOMBRA_TELA[0] <= x <= SOMBRA_TELA[0] + SOMBRA_TELA[2] and SOMBRA_TELA[1] <= y <= SOMBRA_TELA[1] + SOMBRA_TELA[3] + 20

    def sombra_vaga_perto(e, x, y):
        alvos = sombra_alvos(e)
        return min(range(len(alvos)), key=lambda i: (sombra_centro(alvos[i])[0] - x) ** 2 + (sombra_centro(alvos[i])[1] - y) ** 2)

    def sombra_mesa_pos(objeto):
        return 40 + SOMBRA_ORDEM.index(objeto) * 207, SOMBRA_MESA_Y

    def sombra_trilho_pos(nivel):
        return SOMBRA_PARADAS[nivel] - 65, SOMBRA_TRILHO_Y

    def sombra_nivel_em(x):
        return min(SOMBRA_PARADAS, key=lambda n: abs(SOMBRA_PARADAS[n] - x))

    # Nomes dos Drags: "m_<objeto>" na mesa, "v_<parte>" na tela e "trilho" para o objeto selecionado.
    def sombra_arrastando(drags):
        x, y = jl_centro(drags[0])
        nome = drags[0].drag_name
        if nome == "trilho":
            # A sombra cresce e encolhe junto com o objeto, como na luz de verdade.
            vivo = round(max(1.0, min(3.0, 3 - (x - SOMBRA_PARADAS[3]) / 280.0)), 1)
            jl_muda_tela("jl_sombra_tela", mao=None, arrasta=nome, cur=sombra_nivel_em(x), previa=vivo)
        else:
            jl_muda_tela("jl_sombra_tela", mao=None, arrasta=nome, cur=sombra_vaga_perto(store.jl_sombra, x, y) if sombra_na_tela(x, y) else None)

    def sombra_soltou(drags, drop):
        e = store.jl_sombra
        x, y = jl_centro(drags[0])
        nome = drags[0].drag_name
        if nome == "trilho":
            nivel = sombra_nivel_em(x)
            if nivel != e["vagas"][e["sel"]][2]:
                return ("nivel", nivel)
            volta = sombra_trilho_pos(nivel)
        elif nome.startswith("m_"):
            if sombra_na_tela(x, y):
                return ("poe", nome[2:], sombra_vaga_perto(e, x, y))
            volta = sombra_mesa_pos(nome[2:])
        else:
            i = int(nome[2:])
            if not sombra_na_tela(x, y):
                return ("tira", i)
            nova = sombra_vaga_perto(e, x, y)
            if nova != i:
                return ("poe", e["vagas"][i][0], nova)
            volta = sombra_canto(e, i)
        jl_volta(drags[0], volta)
        jl_muda_tela("jl_sombra_tela", arrasta=None, cur=None, previa=None)

    def sombra_pega(e, objeto):
        vazia = next((i for i in range(len(sombra_alvos(e))) if i not in e["vagas"]), 0)
        return [SetScreenVariable("mao", objeto), SetScreenVariable("cur", vazia), Function(rw_audio_sfx, "card_place")]

    def sombra_por_cima(e, sel):
        """As partes na ordem de desenho: a escolhida fica por cima."""
        return sorted(e["vagas"], key=lambda i: i == sel)

    def sombra_camadas(e):
        """O guarda-chuva projeta por cima das outras sombras."""
        return sorted(e["vagas"], key=lambda i: sombra_tipo(e["vagas"][i][0]) == "guarda")

    def sombra_proximo(usados):
        return next((o for o in SOMBRA_ORDEM if o not in usados), None)

    def sombra_contornos(alvos):
        """Do mais alto ao mais baixo, para o pequeno continuar clicável."""
        return sorted(range(len(alvos)), key=lambda i: -sombra_alvo_medida(alvos[i])[1])

    # Etiqueta de cada parte e a ponta da linha que a liga ao contorno, em % da tela: ao lado, sem cobrir a sombra.
    SOMBRA_ETIQUETAS = (
        ((50, 14, 50, 27), (34, 94, 34, 82), (66, 94, 66, 82)),
        ((81, 24, 64, 24), (78, 82, 64, 82), (30, 58, 40.5, 58), (78, 58, 63.5, 58)),
        ((23, 70, 40, 70), (29, 33, 44.5, 33), (67, 15, 50, 15), (75, 76, 58, 76)))

    def sombra_ligacao(fase, i):
        """Canto e tamanho da linha entre a etiqueta e o contorno, sempre reta."""
        x, y, px, py = SOMBRA_ETIQUETAS[fase][i]
        (x, y), (px, py) = sombra_centro((0, 0, 0, x, y)), sombra_centro((0, 0, 0, px, py))
        return (int(min(x, px)) - 2, int(min(y, py)) - 2), (int(abs(x - px)) + 4, int(abs(y - py)) + 4)

    def sombra_falta_txt(e, i):
        """A primeira imagem diz o que fazer; nas outras, a etiqueta conta o que se vê."""
        estado = sombra_estado(e, i)
        if estado is None and len(sombra_alvos(e)[i]) > 5:
            return __("você escolhe")
        if estado == "lado":
            if e["vagas"][i][0] == "guarda":
                return __("está aberto") if e["vagas"][i][1] else __("está fechado")
            return __("outro lado")
        if e["fase"] == 0:
            return {None: "", "forma": __("outra forma"), "crescer": __("falta crescer"), "encolher": __("falta encolher"), "certa": "✓"}[estado]
        return {None: "", "forma": __("outra forma"), "crescer": __("pequena demais"), "encolher": __("grande demais"), "certa": "✓"}[estado]

    def sombra_moldura(w, h):
        """As quatro faixas da borda do contorno escolhido."""
        return (0, 0, w, 6), (0, h - 6, w, 6), (0, 0, 6, h), (w - 6, 0, 6, h)

# O filme de sombras se mexe por alguns segundos quando fica pronto.
transform jl_sombra_anda:
    xoffset 0
    pause 0.5
    ease 2.2 xoffset 1300
    xoffset -1300
    ease 2.2 xoffset 0
transform jl_sombra_pula(espera=0.0):
    yoffset 0
    pause 0.5 + espera
    block:
        easeout_quad 0.22 yoffset -46
        easein_quad 0.22 yoffset 0
        pause 0.35
        repeat 4
transform jl_sombra_acena:
    subpixel True
    yoffset 0 rotate 0 transform_anchor True
    pause 0.6
    block:
        ease 0.4 yoffset -44 rotate -14
        pause 0.25
        ease 0.4 yoffset 0 rotate 0
        pause 0.5
        repeat 3

label jl_sombra_jogo:
    $ renpy.dynamic("rw_audio_activity", "_jl_fim")
    $ rw_audio_activity = True
    $ jl_sombra = sombra_novo()
    $ _jl_fim = False
    window hide
    $ rw_audio_sfx("cable_connect")
    while not _jl_fim:
        $ jl_boca(jl_sombra["fala"])
        call screen jl_sombra_tela
        $ _jl_fim = sombra_jogada(jl_sombra, _return)
    $ jl_concluir("sombra", favor_historia_valor("cineclube", "formato") or "curta")
    $ rw_audio_sfx("applause_small")
    call screen jl_sombra_fim
    window auto
    return

screen jl_sombra_tela():
    modal True
    zorder 120
    $ e = jl_sombra
    $ alvos = sombra_alvos(e)
    $ t = 30 if texto_maior_ativo() else 25
    $ mexe = jl_movimento()
    $ roda = favor_historia_valor("cineclube", "formato") == "roda"
    $ sel = e["sel"] if e["sel"] in e["vagas"] else None
    $ usados = {v[0] for v in e["vagas"].values()}
    default mao = None
    default cur = None
    default foco = None
    default arrasta = None
    default previa = None

    add JL_PASTA + "bg/cine_sala_perto.webp"
    # A luz ligada: a tela clara e quente.
    add Solid("#fff1cc" if not e["feito"] else "#ffe7ad") pos SOMBRA_TELA[:2] size SOMBRA_TELA[2:] alpha 0.72
    use jl_missao(_("Sombra na tela"), _("O filme acabou e a tela sobrou: cubra os contornos com a sombra dos objetos da mesa."))

    # Contornos numerados: o que falta para formar a imagem.
    if not e["feito"]:
        for i, alvo in enumerate(alvos):
            $ estado = sombra_estado(e, i)
            $ x, y = sombra_centro(alvo)
            $ escolhida = cur == i and (mao or (arrasta and arrasta != "trilho"))
            if estado != "certa":
                add jl_img(sombra_alvo_nome(alvo)) anchor (0.5, 0.5) pos (int(x), int(y)) matrixcolor (BrightnessMatrix(0.35) if escolhida else IdentityMatrix())
            if escolhida:
                $ w, h = sombra_alvo_medida(alvo)
                $ w, h = max(w, 60) + 24, max(h, 60) + 24
                fixed:
                    anchor (0.5, 0.5)
                    pos (int(x), int(y))
                    xysize (w, h)
                    for bx, by, bw, bh in sombra_moldura(w, h):
                        add Solid("#0f6b3e") pos (bx, by) size (bw, bh)

    if e["feito"]:
        fixed:
            pos SOMBRA_TELA[:2]
            xysize SOMBRA_TELA[2:]
            at Transform(crop=(0, 0, SOMBRA_TELA[2], SOMBRA_TELA[3]))
            for i in sombra_camadas(e):
                $ objeto, lado, nivel = e["vagas"][i]
                $ x, y = sombra_canto(e, i)
                $ anima = jl_parado if not mexe else jl_sombra_anda if e["fase"] == 0 else jl_sombra_pula(i * 0.15) if (e["fase"] == 1 and sombra_tipo(objeto) == "rolo") else jl_sombra_acena if (e["fase"] == 2 and i == 2) else jl_parado
                add jl_img("sombra_%s_%d" % (sombra_tipo(objeto), lado)):
                    xysize sombra_medida(sombra_tipo(objeto), lado, nivel)
                    pos (x - SOMBRA_TELA[0], y - SOMBRA_TELA[1])
                    at anima
        frame:
            background Solid("#0b2522")
            padding (22, 8)
            pos (56, 122)
            text (__(SOMBRA_TITULOS[e["fase"]]) + "  ✓") size (t + 8) bold True color "#b9f0c9"

    # Trilho da luz, na mesma ordem do mundo: lâmpada, objeto, tela.
    frame:
        style "jl_painel"
        pos (40, 652)
        xysize (1240, 178)
        padding (0, 0)
        add jl_img("cine_feixe") pos (180, 14)
        add jl_img("cine_luminaria" if roda else "cine_projetor") xysize (150, 130) fit "contain" pos (24, 18)
        add Solid("#fff1cc") pos (1206, 10) size (16, 146)
        if sel is None:
            text (_("Leve um objeto da mesa até um contorno.") if not e["feito"] else _("Filme pronto.")) style "jl_texto" size (t + 2) xpos 640 xanchor 0.5 yalign 0.4 color "#0b2522" outlines [(3, "#fff1cc", 0, 0)]
    if sel is not None:
        $ objeto, lado, nivel = e["vagas"][sel]
        for n, onde, tamanho in SOMBRA_DISTANCIAS:
            $ alvo_drag = arrasta == "trilho" and cur == n
            button:
                pos (SOMBRA_PARADAS[n] - 132, 656)
                xysize (264, 170)
                padding (0, 0)
                id "jl_nivel_%d" % n
                background Solid("#ffe2a066" if alvo_drag else "#00000000")
                hover_background Solid("#ffe2a099")
                selected_background Solid("#ffe2a044")
                selected_hover_background Solid("#ffe2a099")
                selected nivel == n
                sensitive not mao
                action Return(("nivel", n))
                alt __(onde) + ", " + __(tamanho)
                add Solid("#0b2522") size (90, 5) xalign 0.5 ypos 112
                frame:
                    background Solid("#ffe2a0" if nivel == n else "#0b2522")
                    padding (6, 0)
                    align (0.5, 1.0)
                    text onde size (t - 2) bold (nivel == n) color ("#0b2522" if nivel == n else "#f4f0e2")

    # Mesa.
    frame:
        style "jl_painel"
        background Solid("#4a3022f2")
        pos (40, 834)
        xysize (1240, 234)

    # Lado direito.
    frame:
        style "jl_painel"
        pos (1300, 108)
        xysize (596, 180 if t < 30 else 200)
        use jl_criterios(sombra_criterios(e), t)
    fixed:
        pos (1300, 316)
        use jl_voz(e["fala"], t, 596, 292)
    frame:
        style "jl_painel"
        pos (1300, 620)
        xysize (596, 448)
        vbox:
            spacing 12
            if e["feito"]:
                textbutton (_("Próxima imagem") if e["fase"] < 2 else _("Acender a luz da sala")):
                    style "jl_principal"
                    text_size (t + 4)
                    xysize (556, 80)
                    id "jl_segue"
                    default_focus True
                    action Return(("segue",))
            else:
                if mao:
                    text __("Na mão: {nome}").format(nome=sombra_nome(mao)) style "jl_texto" size t bold True color "#ffe2a0" id "jl_selecionado"
                elif sel is not None:
                    $ tipo = sombra_tipo(objeto)
                    $ estado = sombra_estado(e, sel)
                    text (__("Parte {i}: {nome}").format(i=sel + 1, nome=sombra_nome(objeto)) + (", " + __(SOMBRA_LADOS[tipo][lado]) if tipo in SOMBRA_LADOS else "")) style "jl_texto" size t bold True color "#ffe2a0" id "jl_selecionado"
                else:
                    text _("Nenhuma sombra escolhida") style "jl_texto" size t color "#cfe3dc" id "jl_selecionado"
                hbox:
                    spacing 12
                    textbutton ((_("Abrir") if lado == 0 else _("Fechar")) if not mao and sel is not None and tipo == "guarda" else _("Virar")):
                        style "jl_botao"
                        text_size t
                        xysize (272, 62)
                        id "jl_vira"
                        sensitive not mao and sel is not None and tipo in SOMBRA_LADOS
                        action Return(("lado",))
                    textbutton _("Tirar da luz"):
                        style "jl_botao"
                        text_size t
                        xysize (272, 62)
                        id "jl_tira"
                        sensitive sel is not None and not mao
                        action Return(("tira", sel))
                hbox:
                    spacing 12
                    textbutton _("Desfazer"):
                        style "jl_botao"
                        text_size t
                        xysize (272, 62)
                        id "jl_desfaz"
                        sensitive bool(e["pilha"]) and not mao
                        action Return(("desfaz",))
                    textbutton _("Dica"):
                        style "jl_botao"
                        text_size t
                        xysize (272, 62)
                        id "jl_dica"
                        sensitive not mao
                        action Return(("dica",))
                textbutton _("Celina coloca uma parte"):
                    style "jl_botao"
                    text_size t
                    xysize (556, 62)
                    id "jl_equipe"
                    sensitive not mao
                    action Return(("equipe",))
                text (_("Setas escolhem o contorno, Enter coloca, Esc desiste.") if mao else _("Arraste da mesa para um contorno. Ou clique no objeto e depois no contorno. No teclado: setas e Enter.")) style "jl_texto" size (t - 2) color "#cfe3dc" id "jl_como"

    if not e["feito"]:
        draggroup:
            for objeto in SOMBRA_ORDEM:
                if objeto not in usados:
                    drag:
                        drag_name "m_" + objeto
                        id "jl_mesa_" + objeto
                        pos sombra_mesa_pos(objeto)
                        droppable False
                        drag_offscreen True
                        default_focus (sel is None and objeto == sombra_proximo(usados))
                        dragging sombra_arrastando
                        dragged sombra_soltou
                        clicked ([SetScreenVariable("mao", None), SetScreenVariable("cur", None)] if mao == objeto else sombra_pega(e, objeto))
                        hovered SetScreenVariable("foco", objeto)
                        unhovered SetScreenVariable("foco", None)
                        alt sombra_nome(objeto) + ". " + __("Na mesa")
                        frame:
                            xysize (200, 226)
                            padding (6, 6)
                            background Solid("#ffe2a0" if mao == objeto else "#00000000")
                            hover_background Solid("#ffe2a0")
                            add jl_img("cine_" + sombra_tipo(objeto) + "_0") xysize (170, 160) fit "contain" align (0.5, 0.25)
                            frame:
                                background Solid("#0b2522")
                                padding (6, 0)
                                align (0.5, 1.0)
                                text sombra_nome(objeto) size min(t - 3, 24) color "#ffffff" layout "nobreak"
            for i in sombra_por_cima(e, sel):
                $ objeto, lado, nivel = e["vagas"][i]
                $ estado = sombra_estado(e, i)
                $ vivo = previa if arrasta == "trilho" and i == sel and previa else nivel
                $ w, h = sombra_medida(sombra_tipo(objeto), lado, vivo)
                drag:
                    drag_name "v_%d" % i
                    id "jl_parte_%d" % i
                    pos sombra_canto(e, i, vivo)
                    droppable False
                    drag_offscreen True
                    dragging sombra_arrastando
                    dragged sombra_soltou
                    clicked Return(("sel", i))
                    hovered SetScreenVariable("foco", i)
                    unhovered SetScreenVariable("foco", None)
                    alt __("Parte {i}: {nome}").format(i=i + 1, nome=sombra_nome(objeto)) + ". " + (__("no lugar") if estado == "certa" else sombra_falta_txt(e, i))
                    fixed:
                        xysize (w, h)
                        at (jl_encaixa if e["ultima"] == i and mexe and not arrasta else jl_parado)
                        add jl_img("sombra_%s_%d" % (sombra_tipo(objeto), lado)) xysize (w, h) alpha (1.0 if estado == "certa" else 0.92)
                        frame:
                            xysize (w, h)
                            background None
                            hover_background Solid("#ffe2a055")
            if sel is not None:
                $ objeto, lado, nivel = e["vagas"][sel]
                drag:
                    drag_name "trilho"
                    id "jl_trilho"
                    pos sombra_trilho_pos(nivel)
                    droppable False
                    drag_offscreen "horizontal"
                    dragging sombra_arrastando
                    dragged sombra_soltou
                    clicked NullAction()
                    alt __("{nome} no trilho da luz").format(nome=sombra_nome(objeto))
                    fixed:
                        xysize (130, 110)
                        add jl_img("cine_%s_%d" % (sombra_tipo(objeto), lado)) xysize (124, 106) fit "contain" align (0.5, 1.0)

        # Número de cada parte e o que falta nela, por cima de tudo.
        for i, alvo in enumerate(alvos):
            $ estado = sombra_estado(e, i)
            $ x, y = sombra_centro((0, 0, 0) + SOMBRA_ETIQUETAS[e["fase"]][i][:2])
            $ certa = estado == "certa"
            $ acesa = i == sel or (cur == i and arrasta != "trilho")
            if not certa:
                $ onde, tamanho = sombra_ligacao(e["fase"], i)
                add Solid("#0b2522") pos onde size tamanho
            frame:
                background Solid("#1f6b4a" if certa else "#ffe2a0" if acesa else "#0b2522")
                padding (9, 1)
                anchor (0.5, 0.5)
                pos (int(x), int(y))
                text ("%d  %s" % (i + 1, sombra_falta_txt(e, i))).strip() size (t - 2) bold True color ("#ffffff" if certa or not acesa else "#0b2522")

    if mao:
        for i in sombra_contornos(alvos):
            $ x, y = sombra_centro(alvos[i])
            $ w, h = sombra_alvo_medida(alvos[i])
            button:
                anchor (0.5, 0.5)
                pos (int(x), int(y))
                xysize (max(w, 90), max(h, 90))
                background None
                keyboard_focus False
                hovered SetScreenVariable("cur", i)
                action Return(("poe", mao, i))
                alt ""

    if mao and cur is not None:
        key ["K_LEFT", "repeat_K_LEFT", "K_UP"] action SetScreenVariable("cur", (cur - 1) % len(alvos))
        key ["K_RIGHT", "repeat_K_RIGHT", "K_DOWN"] action SetScreenVariable("cur", (cur + 1) % len(alvos))
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action Return(("poe", mao, cur))
        key "game_menu" action [SetScreenVariable("mao", None), SetScreenVariable("cur", None)]
    elif foco is not None and not e["feito"]:
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action (Return(("sel", foco)) if isinstance(foco, int) else sombra_pega(e, foco))

screen jl_sombra_fim():
    modal True
    zorder 120
    add JL_PASTA + "bg/cine_sala_perto.webp"
    use jl_fim_painel(__("Fim da sessão extra"), [
        __("Um ônibus, uma banca e uma pessoa, tudo com os mesmos seis objetos. Celina escreve no programa: “Depois dos créditos, sombras de quem ficou”."),
        __("Conquista: Depois dos créditos. O programa que Celina entrega ganha a silhueta de Ademar no verso.")])
