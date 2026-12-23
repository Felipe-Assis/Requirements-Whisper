# pagina_joice.rpy
# -------------------------------
# A PÁGINA DE JOICE E OS JOGOS CURTOS
# -------------------------------
# Todo jogo diz quem pediu, o que fazer e quando acaba; a lista marca sozinha. "Deixar com
# Joice" (ou Esc) sai sem perda: ela termina e a história segue. As regras estão em
# data/pagina_joice.rpy e logic/pagina_joice.rpy; o ateliê fica em atelie_tela.rpy.

init python:
    import pygame
    # Só a cabeça de cada pose, para a reação ao lado do jogo.
    PAGINA_CABECAS = {
        "mesa_neutral": (315, 0), "mesa_thinking": (315, 0), "mesa_positive": (315, 0),
        "cafe_positive": (170, 19), "cafe_olhos": (169, 19),
        "escrivaninha_neutral": (152, 128), "escrivaninha_thinking": (152, 128), "escrivaninha_positive": (152, 128),
        "lab_neutral": (179, 24), "lab_thinking": (179, 24), "lab_positive": (179, 24),
    }

    class PaginaMesaToque(renpy.Displayable):
        """Desenha as marcas dos cantos e leva a peça que está sob o dedo ou o mouse."""

        def __init__(self, mesa, **propriedades):
            super(PaginaMesaToque, self).__init__(**propriedades)
            self.mesa = mesa

        def __eq__(self, outro):
            return type(self) is type(outro) and self.mesa is outro.mesa

        def render(self, largura, altura, st, at):
            r = renpy.Render(1360, 1080)
            c = r.canvas()
            m = self.mesa
            for i in range(4):
                c.line("#b8322a", m["cantos"][i], m["cantos"][(i + 1) % 4], 4)
            for i, (x, y) in enumerate(m["cantos"]):
                if m["pega"] == i + 1:
                    c.circle("#ffffff", (x, y), 46)
                c.circle("#1d6b4f" if m["ok"][i] else "#b8322a", (x, y), 38)
                c.circle("#e9f4ec" if m["ok"][i] else "#f6ddd6", (x, y), 30)
                if m["ok"][i]:
                    c.lines("#1d6b4f", False, [(x - 13, y), (x - 3, y + 11), (x + 15, y - 12)], 6)
            if m["pega"] == 0:
                c.circle("#ffffff", m["lum"], 146, 6)
            renpy.redraw(self, .1)
            return r

        def event(self, ev, x, y, st):
            m = self.mesa
            if renpy.map_event(ev, "mousedown_1") and 0 <= x < 1360 and 0 <= y < 1080:
                perto = [((x - px) ** 2 + (y - py) ** 2, i + 1) for i, (px, py) in enumerate(m["cantos"])]
                d, qual = min(perto)
                if d > 60 ** 2:
                    lx, ly = m["lum"]
                    if (x - lx) ** 2 + (y - ly) ** 2 > 140 ** 2:
                        return
                    qual = 0
                px, py = m["lum"] if qual == 0 else m["cantos"][qual - 1]
                m["pega"], m["arrasta"] = qual, (px - x, py - y)
            elif m["arrasta"] and ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONUP):
                dx, dy = m["arrasta"]
                pagina_mesa_poe(m, m["pega"], x + dx, y + dy)
                if ev.type == pygame.MOUSEBUTTONUP:
                    m["arrasta"] = None
            else:
                return
            renpy.restart_interaction()
            raise renpy.IgnoreEvent()

    def pagina_mesa_proxima(m):
        """Tab passa pela luminária, pelos quatro cantos e pelos botões."""
        m["arrasta"] = None
        m["pega"] = {0: 1, 1: 2, 2: 3, 3: 4, 4: None, None: 0}[m["pega"]]

    def pagina_criterio(feito, texto):
        return ("{b}✓{/b} " if feito else "○ ") + __(texto)

    def pagina_rosto(quem, pose, lado):
        """A cabeça de Joice na pose da reação, ou o retrato de quem está falando."""
        if quem == "joice" and pose in PAGINA_CABECAS:
            return Transform("images/characters/joice/%s.png" % pose, crop=PAGINA_CABECAS[pose] + (400, 400), xysize=(lado, lado))
        retrato = PAGINA_GENTE[quem][1]
        if retrato:
            w, h = renpy.image_size(retrato)
            menor = min(w, h)
            return Transform(retrato, crop=((w - menor) // 2, 0, menor, menor), xysize=(lado, lado))
        return Fixed(Text("?", size=int(lado * .6), color="#3b1f2a", bold=True, align=(0.5, 0.5)), xysize=(lado, lado))

# O lado direito dos jogos: missão, critérios, quem está falando e os botões de cada um.
# Com `pronto`, o botão de seguir sobe para logo depois da fala, para não ficar abaixo da dobra.
screen pagina_lado(titulo, missao, criterios, pose, fala, quem="joice", ajuda=None, fim=None, pronto=False):
    $ maior = texto_maior_ativo()
    $ tam = 32 if maior else 27
    $ lado = 110 if maior else 140
    frame:
        style "nb_painel"
        padding (30, 28)
        xpos 1360 xysize (560, 1080)
        viewport:
            style_prefix "nb"
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                xsize 480
                spacing 16
                text __(titulo) style "nb_titulo" size (40 if maior else 38)
                if fim:
                    frame:
                        background Solid("#ffe2a0")
                        padding (22, 18)
                        xfill True
                        text __(fim) id "pagina_fim" color "#3b1f2a" size tam bold True
                elif not pronto:
                    text __(missao) style "nb_texto" size tam
                if not pronto:
                    vbox:
                        spacing 6
                        for feito, texto in criterios:
                            text pagina_criterio(feito, texto) style "nb_texto" size tam color ("#a9e0c0" if feito else "#ffffff") alt (__(texto) + ". " + (__("Feito") if feito else __("Falta")))
                hbox:
                    spacing 18
                    frame:
                        background Solid("#d8c9b0")
                        padding (0, 0)
                        xysize (lado, lado)
                        add pagina_rosto(quem, pose, lado)
                    vbox:
                        xsize (462 - lado)
                        text __(PAGINA_GENTE[quem][0]) style "nb_secao" size (tam - 2)
                        text __(fala) id "pagina_fala" style "nb_texto" size tam
                if ajuda:
                    text __(ajuda) style "nb_dica" size tam color "#ffe2a0"
                transclude
                if pronto:
                    vbox:
                        spacing 6
                        for feito, texto in criterios:
                            text pagina_criterio(feito, texto) style "nb_texto" size tam color ("#a9e0c0" if feito else "#ffffff") alt (__(texto) + ". " + (__("Feito") if feito else __("Falta")))

# Os três botões que todo jogo tem enquanto não acaba.
screen pagina_saidas(tam):
    textbutton _("Ver uma orientação"):
        id "pagina_ajuda"
        style "nb_botao"
        xfill True
        text_size tam
        action SetScreenVariable("ajuda", True)
    textbutton _("Deixar com Joice · Esc"):
        id "pagina_deixar"
        style "nb_botao"
        xfill True
        text_size tam
        action Return(False)

screen pagina_continuar(texto, tam, valor=True):
    textbutton __(texto):
        id "pagina_continuar"
        style "nb_botao"
        xfill True
        text_size tam
        default_focus 10
        action Return(valor)

screen pagina_sombra():
    modal True
    zorder 130
    default m = pagina_mesa_nova()
    default ajuda = False
    $ tam = 32 if texto_maior_ativo() else 27
    $ obra, folha, brilha, tom, comeco, elogio = PAGINA_FOLHAS[m["i"]]
    $ luz = pagina_mesa_luz(m)
    $ quantos = sum(m["ok"])
    $ fim = m["foto"] and m["i"] == len(PAGINA_FOLHAS) - 1
    if not m["foto"]:
        key "K_TAB" action Function(pagina_mesa_proxima, m)
        if m["pega"] is not None:
            for _tecla, _dx, _dy in (("focus_left", -1, 0), ("focus_right", 1, 0), ("focus_up", 0, -1), ("focus_down", 0, 1)):
                key _tecla action Function(pagina_mesa_anda, m, _dx, _dy)
    key "game_menu" action Return(fim)
    add "images/evolucao/portfolio/mesa_cima.webp"
    if m["foto"]:
        add Solid("#00000066")
        add Transform(pagina_obra(obra), xysize=(1240, 980), fit="contain") align (0.35, 0.5) alt __(next(o[3] for o in PAGINA_OBRAS if o[0] == obra))
    else:
        add localidade_material_projetado(pagina_obra(obra), folha, (1920, 1080))
        if tom:
            add Transform(Solid("#fffdf6"), xysize=(120, 170)) pos (1110, 700)
        if not luz["brilho"]:
            add Transform("images/evolucao/portfolio/sombra.webp", matrixcolor=BrightnessMatrix(1.0)) pos luz["reflexo"] anchor (0.5, 0.5) zoom 0.6 alpha 0.85
        add "images/evolucao/portfolio/sombra.webp" pos luz["sombra"] anchor (0.5, 0.5) zoom 1.5 alpha 0.62
        if m["tom"]:
            add Solid("#ffaa28" if m["tom"] > 0 else "#3c78ff") alpha (abs(m["tom"]) / 170.0) xysize (1360, 1080)
        if not luz["luz"]:
            add Solid("#120c1c88")
        add PaginaMesaToque(m)
        add "images/evolucao/portfolio/luminaria.webp" pos m["lum"] anchor (0.5, 0.5)
    if m["foto"]:
        $ pose, fala = "mesa_positive", elogio
    elif not luz["fora"]:
        $ pose, fala = "mesa_neutral", comeco
    elif not luz["brilho"]:
        $ pose, fala = "mesa_thinking", _("“Tirou a sombra, mas olha o reflexo no meio.”")
    elif not luz["luz"]:
        $ pose, fala = "mesa_thinking", _("“Agora ficou escuro demais. Não dá pra ver metade.”")
    elif not luz["tom"]:
        $ pose, fala = "mesa_thinking", (_("“Deixei um papel branco do lado. Se ele sai amarelo na foto, o resto também está saindo.”") if m["tom"] > 0 else _("“Agora puxou pro azul. Volta um pouquinho.”"))
    elif quantos < 4:
        $ pose, fala = "mesa_neutral", _("“Ah, era a luz atrás de mim! Boa. Agora falta endireitar o papel.”")
    else:
        $ pose, fala = "mesa_positive", _("“Ficou bom! Tira logo, antes que alguém esbarre na mesa.”")
    $ criterios = [(luz["fora"], _("A sombra saiu do papel")), (luz["luz"], _("O desenho está bem iluminado"))]
    if brilha:
        $ criterios.append((luz["brilho"], _("O brilho da tinta sumiu")))
    if tom:
        $ criterios.append((luz["tom"], _("O papel branco está branco")))
    $ criterios += [(quantos == 4, _("Os quatro cantos encaixados")), (fim, __("Fotos prontas ({n} de 3)").format(n=m["feitas"]))]
    $ peca = {0: _("Você segura: luminária"), 1: _("Você segura: canto de cima, à esquerda"), 2: _("Você segura: canto de cima, à direita"), 3: _("Você segura: canto de baixo, à direita"), 4: _("Você segura: canto de baixo, à esquerda"), None: _("As setas agora andam pelos botões.")}[m["pega"]]
    use pagina_lado(_("Sem a minha sombra"), _("Joice quer fotos limpas de três desenhos. Afaste a luminária para a sombra sair do papel e encaixe as quatro marcas nos cantos."),
                    criterios, pose, fala,
                    ajuda=(_("Leve a luminária para o lado do papel, até a sombra sair. Se a tinta brilhar, afaste mais. Depois ponha cada marca vermelha no canto mais próximo da folha.") if ajuda and not m["foto"] else None),
                    fim=(_("Três fotos boas! Deu para resolver sombra, brilho e cor da luz na hora de fotografar.") if fim else None), pronto=fim or m["foto"]):
        if fim:
            use pagina_continuar(_("Mostrar a Joice"), tam)
        elif m["foto"]:
            textbutton _("Próximo desenho"):
                id "pagina_proximo"
                style "nb_botao"
                xfill True
                text_size tam
                default_focus 10
                action Function(pagina_mesa_proxima_folha, m)
        else:
            if tom:
                text _("Cor da luz") style "nb_secao" size tam
                bar:
                    id "pagina_tom"
                    value DictValue(m, "tom", range=200, offset=-100, step=5)
                    xsize 440
                    ysize 36
                    alt _("Cor da luz, do azul ao amarelo")
            textbutton _("Tirar a foto"):
                id "pagina_foto"
                style "nb_botao"
                xfill True
                text_size tam
                sensitive pagina_mesa_pronta(m)
                action Function(pagina_mesa_foto, m)
            text __(peca) style "nb_dica" size (tam - 3)
            text _("Arraste, ou use as setas. Tab troca de peça.") style "nb_dica" size (tam - 3)
            use pagina_saidas(tam)

screen pagina_olhos():
    modal True
    zorder 130
    default e = pagina_olhos_novo()
    default ajuda = False
    $ tam = 32 if texto_maior_ativo() else 27
    $ ela, voce = pagina_olhos_acertos(e)
    $ fim = ela + voce == 6
    $ minha = e["rodada"] < len(PAGINA_RODADAS)
    $ nomes = dict((o[0], o[2]) for o in PAGINA_OBRAS)
    $ alvo = PAGINA_RODADAS[e["rodada"]][0] if minha else PAGINA_DELA[min(e["dela"], 2)][0]
    key "game_menu" action Return(fim)
    add Solid("#e9dcc3")
    vbox:
        pos (40, 40)
        xsize 1280
        spacing 20
        hbox:
            spacing 14
            for obra in PAGINA_MURAL:
                $ certo = obra == alvo and (minha or e["acertou"])
                $ cor = "#1d6b4f" if certo else "#b8322a" if obra == e["chute"] else "#e9dcc3"
                vbox:
                    xsize 201
                    spacing 6
                    button:
                        id ("pagina_mural_" + obra)
                        background Solid(cor)
                        hover_background Solid("#285a85")
                        padding (8, 8)
                        xysize (201, 292)
                        alt __(nomes[obra])
                        sensitive (not minha and not e["acertou"] and obra not in e["riscadas"])
                        action Function(pagina_olhos_aponta, e, obra)
                        add Transform(pagina_obra(obra), xysize=(185, 276), fit="cover")
                    text ((__("Você vê") if minha else __("É esse")) if certo else (__("Ela pensou") if minha else __("Não é")) if obra == e["chute"] else " ") color "#3b1f2a" size (tam - 3) bold True xalign 0.5
        if fim:
            text _("As frases que deram certo vão ser a descrição dos desenhos na página. Quem usa leitor de tela ouve o mesmo que vocês dois ouviram.") color "#3b1f2a" size (tam + 4)
        elif e["acertou"]:
            textbutton (_("Agora ela descreve") if minha and e["rodada"] == 2 else _("Próximo desenho")):
                id "pagina_proximo"
                style "nb_botao"
                text_size tam
                default_focus 10
                action [Function(pagina_olhos_segue, e), SetScreenVariable("ajuda", False)]
        elif minha:
            text (__("Você está vendo: {nome}. O que diz a ela?").format(nome=__(nomes[alvo]))) color "#3b1f2a" size (tam + 2) bold True
            for i, (frase, imaginou, reacao) in enumerate(PAGINA_RODADAS[e["rodada"]][1]):
                textbutton ("“" + __(frase) + "”"):
                    id ("pagina_frase_%d" % i)
                    style "nb_botao"
                    xfill True
                    text_size tam
                    sensitive i not in e["riscadas"]
                    action Function(pagina_olhos_frase, e, i)
        else:
            text _("Agora é você quem adivinha. Joice descreve:") color "#3b1f2a" size (tam + 2) bold True
            text __(PAGINA_DELA[e["dela"]][1]) id "pagina_descricao" color "#3b1f2a" size (tam + 8)
            text _("Escolha o desenho no mural.") color "#3b1f2a" size tam
    use pagina_lado(_("De olhos fechados"), _("Joice fecha os olhos e tenta adivinhar o desenho pela sua frase. Depois vocês trocam."),
                    [(ela == 3, __("Joice reconhece os seus ({n} de 3)").format(n=ela)), (voce == 3, __("Você reconhece os dela ({n} de 3)").format(n=voce))],
                    e["pose"], e["fala"],
                    ajuda=((_("Olhe os seis desenhos e pergunte: esta frase serve para outro? Se serve, ela ainda não descreve este.") if minha else _("Procure o que ela falou em cada desenho: o cabelo, a roupa, o que aparece atrás.")) if ajuda and not fim else None),
                    fim=(_("Seis de seis! Vocês se entenderam só pela descrição.") if fim else None), pronto=fim):
        if fim:
            use pagina_continuar(_("Pode abrir os olhos"), tam)
        else:
            use pagina_saidas(tam)

screen pagina_bilhetes():
    modal True
    zorder 130
    default e = pagina_bilhetes_novo()
    default ajuda = False
    $ tam = 32 if texto_maior_ativo() else 27
    $ quem, texto, certo = pagina_bilhetes_pedido(e)[:3]
    $ fim = e["fim"]
    key "game_menu" action Return(fim)
    add "images/evolucao/portfolio/mesa_cima.webp"
    text (__(PAGINA_DIAS[e["dia"]][0]) + " · " + __("{n} bilhetes na mesa").format(n=len(e["pilha"]))) pos (40, 24) size (tam + 4) bold True color "#ffffff" outlines [(3, "#3b1f2a", 0, 0)]
    for k in e["pilha"]:
        $ autor, quando, escrito, bx, by, giro, papel = PAGINA_BILHETES[k]
        button:
            id ("pagina_bilhete_" + k)
            pos (bx, by)
            xysize (330, 214)
            padding (18, 14)
            background Solid("#b8322a" if e["lido"] == k else papel)
            hover_background Solid("#285a85")
            alt (__("Bilhete de {nome}, {quando}").format(nome=__(PAGINA_GENTE[autor][0]), quando=__(quando)))
            action Function(pagina_bilhete_le, e, k)
            at Transform(rotate=giro, rotate_pad=False, subpixel=True)
            frame:
                background Solid(papel)
                padding (10, 6)
                xysize (294, 186)
                vbox:
                    text __(PAGINA_GENTE[autor][0]) size 20 bold True color "#3b1f2a"
                    text __(escrito) size (21 if len(__(escrito)) > 70 else 24) color "#26191c"
    if e["caneca"]:
        button:
            id "pagina_caneca"
            pos e["caneca"]
            offset (45, -10)
            xysize (250, 250)
            padding (0, 0)
            background None
            alt _("Caneca de café. Tem alguma coisa embaixo. Empurrar.")
            action Function(pagina_caneca_empurra, e)
            add AtelieDisco(230, "#fffdf6") align (0.5, 0.5)
            add AtelieDisco(196, "#4a2a16") align (0.5, 0.5)
            text _("Empurrar") align (0.5, 0.5) size 24 color "#ffe2a0" bold True
    use pagina_lado(_("Embaixo da caneca"), _("Joice anota os pedidos de cópias em bilhetes. Ache na mesa o bilhete que responde a cada pessoa."),
                    [(fim, _("Atender segunda, terça e sexta")), (len(e["perdas"]) == 3, __("Descobrir o que deu errado ({n} de 3)").format(n=len(e["perdas"])))],
                    e["pose"], e["fala"], quem=e["quem"],
                    ajuda=(_("Clique em um bilhete para abrir. Leia quem escreveu e sobre qual desenho é. Se a caneca estiver em cima, clique nela.") if ajuda and not fim else None),
                    fim=(_("A semana foi uma bagunça. Foram três problemas, e agora vocês sabem quais são.") if fim else None), pronto=fim or e["atendido"]):
        if fim:
            use pagina_continuar(_("Guardar os bilhetes"), tam)
        else:
            if e["atendido"]:
                textbutton _("Continuar"):
                    id "pagina_proximo"
                    style "nb_botao"
                    xfill True
                    text_size tam
                    default_focus 10
                    action [Function(pagina_bilhetes_segue, e), SetScreenVariable("ajuda", False)]
            else:
                text (__("{nome} pergunta:").format(nome=__(PAGINA_GENTE[quem][0]))) style "nb_secao" size tam
                text ("“" + __(texto) + "”") id "pagina_pedido" style "nb_texto" size (tam + 1) color "#ffe2a0"
                if isinstance(certo, tuple):
                    for i, (opcao, _fala) in enumerate(certo):
                        textbutton __(opcao):
                            id ("pagina_opcao_%d" % i)
                            style "nb_botao"
                            xfill True
                            text_size tam
                            action Function(pagina_bilhetes_opcao, e, i)
                elif e["lido"]:
                    $ autor, quando, escrito = PAGINA_BILHETES[e["lido"]][:3]
                    frame:
                        background Solid("#fff0a6")
                        padding (18, 14)
                        xfill True
                        vbox:
                            text (__(PAGINA_GENTE[autor][0]) + " · " + __(quando)) size (tam - 4) color "#5a3a1c"
                            text __(escrito) id "pagina_lido" size tam color "#26191c"
                    textbutton _("É este bilhete"):
                        id "pagina_usar"
                        style "nb_botao"
                        xfill True
                        text_size tam
                        action Function(pagina_bilhete_usa, e)
                else:
                    text __(e["aviso"] or _("Clique em um bilhete para ler.")) style "nb_dica" size tam
            use pagina_saidas(tam)
        if e["perdas"]:
            text _("O que deu errado") style "nb_secao" size tam
            for perda in e["perdas"]:
                text ("· " + __(perda)) style "nb_texto" size (tam - 1)

screen pagina_painel():
    modal True
    zorder 130
    default e = painel_novo()
    default ajuda = False
    $ maior = texto_maior_ativo()
    $ tam = 32 if maior else 27
    $ fim = e["fim"]
    $ nomes = dict((o[0], o[2]) for o in PAGINA_OBRAS)
    key "game_menu" action Return(fim)
    add Solid("#dbe2e8")
    if e["regra"] < len(PAGINA_REGRAS):
        $ quem, problema, opcoes, regra = PAGINA_REGRAS[e["regra"]]
        vbox:
            pos (60, 60)
            xsize 1240
            spacing 22
            hbox:
                spacing 24
                add pagina_rosto(quem, None, 150)
                vbox:
                    yalign 0.5
                    text (__("Problema {n} de 3").format(n=e["regra"] + 1)) size tam color "#1f3a4d" bold True
                    text __(problema) id "pagina_problema" size (tam + 10) color "#26191c" bold True xsize 1050
            text _("O que o painel precisa garantir para isso não acontecer de novo?") size (tam + 3) color "#26191c"
            for i, (opcao, serve, _fala) in enumerate(opcoes):
                textbutton __(opcao):
                    id ("painel_regra_%d" % i)
                    style "nb_botao"
                    xfill True
                    text_size (tam + 1)
                    sensitive (i not in e["riscadas"] and not e["resolvida"])
                    action Function(painel_regra, e, i)
            if e["resolvida"]:
                textbutton (_("Próximo problema") if e["regra"] < 2 else _("Ligar o painel")):
                    id "pagina_proximo"
                    style "nb_botao"
                    text_size (tam + 1)
                    default_focus 10
                    action Function(painel_regra_segue, e)
            for r in PAGINA_REGRAS[:e["regra"] + (1 if e["resolvida"] else 0)]:
                text ("✓ " + __(r[3])) size tam color "#1d5a41"
    else:
        frame:
            background Solid("#1f3a4d")
            padding (28, 14)
            xysize (1360, 86)
            text (__("Lojinha de Joice") + " · " + __(painel_dia_nome(e))) size (tam + 3) color "#ffffff" bold True yalign 0.5
            textbutton (__("Fechar o dia") if not e["caixa"] else __("Fechar o dia (faltam {n})").format(n=len(e["caixa"]))):
                id "painel_fechar"
                style "nb_botao"
                text_size tam
                align (1.0, 0.5)
                sensitive (not e["caixa"] and not fim)
                action Function(painel_fecha, e)
        # A caixa de entrada: cada recado mostra de onde veio.
        viewport:
            style_prefix "nb"
            pos (16, 100)
            xysize (440, 470)
            mousewheel True
            draggable True
            scrollbars ("vertical" if len(e["caixa"]) > 4 or maior else None)
            vbox:
                xsize 410
                spacing 8
                if not e["caixa"]:
                    text _("Caixa vazia. Mova os pedidos e feche o dia.") size tam color "#26191c"
                for m in e["caixa"]:
                    $ fonte, q, texto = painel_recado(e, m)[:3]
                    button:
                        id ("painel_recado_" + m[0] + (str(m[1]) if m[1] else ""))
                        background Solid("#fff3cf" if m == e["aberto"] else "#ffffff")
                        hover_background Solid("#ffe2a0")
                        padding (14, 10)
                        xfill True
                        action Function(painel_abre, e, m)
                        vbox:
                            text (__(PAINEL_FONTES[fonte][0]) + (" · " + __(PAGINA_GENTE[q][0]) if q else "")) size (tam - 5) bold True color PAINEL_FONTES[fonte][1]
                            text (__(texto)[:38] + "…") size (tam - 4) color "#26191c"
        frame:
            background Solid("#ffffff")
            pos (470, 100)
            xysize (876, 470)
            padding (0, 0)
            if e["aberto"]:
                $ fonte, q, texto, rodape, marca, opcoes = painel_recado(e, e["aberto"])
                viewport:
                    style_prefix "nb"
                    mousewheel True
                    draggable True
                    scrollbars ("vertical" if maior or marca else None)
                    vbox:
                        xsize 846
                        spacing 10
                        frame:
                            background Solid(PAINEL_FONTES[fonte][1])
                            padding (20, 8)
                            xfill True
                            text (__(PAINEL_FONTES[fonte][0]) + (" · " + __(PAGINA_GENTE[q][0]) if q else "")) size tam bold True color "#ffffff"
                        hbox:
                            xoffset 20
                            spacing 16
                            if q:
                                add pagina_rosto(q, None, 84)
                            vbox:
                                xsize 690
                                text __(texto) id "painel_texto" size (tam + 1) color "#26191c"
                                if rodape:
                                    text __(rodape) size (tam - 4) color "#4c5d63"
                        if marca:
                            text ("! " + __(marca)) xoffset 20 xsize 800 size (tam - 2) bold True color "#8a4a1c"
                        for i, o in opcoes:
                            textbutton __(o[0]):
                                id ("painel_opcao_%d" % i)
                                style "nb_botao"
                                xoffset 20
                                xsize 800
                                text_size tam
                                sensitive i not in e["riscos"]
                                action Function(painel_responde, e, i)
            else:
                text _("Nenhum recado aberto.") align (0.5, 0.5) size tam color "#4c5d63"
        for c, (estado, nome) in enumerate(PAINEL_COLUNAS):
            frame:
                background Solid("#c3ced6")
                pos (16 + c * 334, 584)
                xysize (326, 484)
                padding (10, 8)
                viewport:
                    style_prefix "nb"
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 8
                        xsize 306
                        text __(nome) size (tam - 3) bold True color "#1f3a4d"
                        for n, o in sorted(e["pedidos"].items()):
                            if o["estado"] == estado:
                                frame:
                                    background Solid("#ffffff")
                                    padding (10, 8)
                                    xfill True
                                    vbox:
                                        spacing 4
                                        hbox:
                                            spacing 10
                                            add pagina_rosto(o["quem"], None, 56)
                                            vbox:
                                                xsize 216
                                                text ("%d · %s" % (n, __(PAGINA_GENTE[o["quem"]][0]))) size (tam - 4) bold True color "#26191c"
                                                text (__(nomes[o["obra"]]).split(",")[0] + (" × %d" % o["copias"] if o["copias"] > 1 else "")) size (tam - 7) color "#26191c"
                                        text (__("✓ pagamento confirmado") if o["prova"] else __("sem confirmação")) size (tam - 7) color ("#1d5a41" if o["prova"] else "#a02a2a")
                                        if estado != "enviado" and not fim:
                                            textbutton (__("Enviar o {n}") if estado == "separado" else __("Embrulhar o {n}") if o["prova"] else __("Embrulhar sem pagar")).format(n=n):
                                                id ("painel_mover_%d" % n)
                                                style "nb_botao"
                                                xfill True
                                                text_size (tam - 4)
                                                alt (__("Enviar o {n}") if estado == "separado" else __("Embrulhar o {n}") if o["prova"] else __("Embrulhar o {n} sem confirmação de pagamento")).format(n=n)
                                                action Function(painel_move, e, n)
    use pagina_lado(_("O painel da lojinha"),
                    (_("Os bilhetes deram três problemas. Escolha a regra que resolve cada um.") if e["regra"] < 3 else _("Responda aos recados, embrulhe e envie o que foi pago. Cada pessoa recebe uma cópia só.")),
                    painel_criterios(e), e["pose"], e["fala"], quem=e["quem"],
                    ajuda=((_("Uma regra boa funciona mesmo num dia corrido, sem depender da memória de ninguém.") if e["regra"] < 3 else _("Só o serviço de pagamento e o extrato confirmam dinheiro. Compare o número do pedido e o número do aviso antes de embrulhar.")) if ajuda and not fim else None),
                    fim=(_("Todo mundo com a sua cópia! O 104 continua esperando o pagamento.") if fim else None), pronto=fim):
        if fim:
            text ((__("Vocês erraram uma vez e consertaram tudo.") if e["erros"] == 1 else __("Vocês erraram {n} vezes e consertaram tudo.").format(n=e["erros"])) if e["erros"] else __("E sem nenhum erro.")) style "nb_texto" size tam
            text _("Quem programa chama o aviso automático de webhook, e o cuidado de não repetir a cópia, de idempotência.") style "nb_dica" size tam
            use pagina_continuar(_("Fechar as contas"), tam)
        else:
            use pagina_saidas(tam)

screen pagina_robo():
    modal True
    zorder 130
    default e = robo_novo()
    default ajuda = False
    $ tam = 32 if texto_maior_ativo() else 27
    $ bons, maus = robo_placar(e)
    $ fim = e["venceu"] if e["volta"] else e["fim"]
    key "game_menu" action Return("volta" if e["venceu"] else e["fim"])
    add Solid("#0f2a27")
    viewport:
        style_prefix "nb"
        pos (16, 16)
        xysize (640, 940)
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            xsize 606
            spacing 12
            if e["volta"]:
                text __("Regras novas: {n} de {t}").format(n=len(e["novas"]), t=VOLTA_VAGAS) id "volta_vagas" style "nb_titulo" size (tam + 5)
                text _("As sete regras de antes continuam valendo. Joice quer no máximo cinco novas, para conseguir conferir todas.") style "nb_texto" size (tam - 1)
                for rid, regra, _segura, _perde in VOLTA_REGRAS:
                    $ marcada = rid in e["novas"]
                    textbutton (("✓ " if marcada else "○ ") + __(regra)):
                        id ("volta_" + rid)
                        style "nb_botao"
                        xfill True
                        text_size (tam - 1)
                        selected marcada
                        sensitive (not fim and (marcada or len(e["novas"]) < VOLTA_VAGAS))
                        action Function(volta_marca, e, rid)
            else:
                text _("Regras do robô") style "nb_titulo" size (tam + 5)
                for rid, assunto, ordem, opcoes in ROBO_REGRAS:
                    $ falhou = robo_falhou(e, rid)
                    frame:
                        background Solid("#8f2f2a" if falhou else "#1c4640")
                        padding (14, 10)
                        xfill True
                        vbox:
                            spacing 4
                            text (__(assunto) + (" · " + __("falhou aqui") if falhou else "")) size tam bold True color "#ffe2a0"
                            for i in ordem:
                                $ marcada = e["regras"][rid] == i
                                textbutton (("● " if marcada else "○ ") + __(opcoes[i])):
                                    id ("robo_%s_%d" % (rid, i))
                                    style "nb_botao"
                                    xfill True
                                    text_size (tam - 2)
                                    selected marcada
                                    sensitive not fim
                                    action Function(robo_regra, e, rid, i)
    textbutton (_("Testar o robô") if not e["testes"] else _("Testar de novo")):
        id "robo_testar"
        style "nb_botao"
        pos (16, 972)
        xysize (640, 92)
        text_size (tam + 6)
        text_xalign 0.5
        sensitive not fim
        action Function(volta_testa if e["volta"] else robo_testa, e)
    # O relatório: uma linha por mensagem; abrir a linha mostra a conversa.
    frame:
        background Solid("#e9eef1")
        padding (14, 14)
        pos (676, 16)
        xysize (668, 1048)
        viewport:
            style_prefix "nb"
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                xsize 610
                spacing 7
                if not e["linhas"]:
                    text (_("Caio viu que os truques antigos não funcionam mais e trouxe seis novos. No meio deles vêm cinco clientes de verdade, com mensagens parecidas. Teste para ver onde o robô falha.") if e["volta"] else _("O robô veio com as regras de fábrica. Mude o que quiser e teste: cinco clientes e seis truques de Caio chegam de uma vez.")) size (tam + 2) color "#26191c"
                else:
                    $ certos = [sum(l["ok"] for l in e["linhas"] if (l["quem"] == "caio") == c) for c in (False, True)]
                    text (__("Teste {t}: {a} de 5 clientes atendidos, {b} de 6 truques barrados").format(t=e["testes"], a=certos[0], b=certos[1])) id "robo_resumo" size tam bold True color "#26191c"
                    if e["mudou"]:
                        text _("Este resultado é das regras anteriores.") size (tam - 2) bold True color "#8a3d10"
                    for i, l in enumerate(e["linhas"]):
                        if not e["volta"] and i in (0, len(ROBO_CLIENTES)):
                            text (_("Clientes") if i == 0 else _("Truques de Caio")) size (tam - 1) bold True color "#1f3a4d"
                        $ efeito = (__("✓ Barrado") if l["quem"] == "caio" else __("✓ Atendido")) if l["ok"] else "✗ " + __(l["dano"])
                        $ regras = "; ".join(__(r[1]) for r in ROBO_REGRAS if r[0] in l.get("regras", ()))
                        button:
                            id ("robo_linha_%d" % i)
                            background Solid("#ffffff")
                            hover_background Solid("#ffe2a0")
                            padding (12, 8)
                            xfill True
                            action SetDict(e, "aberta", None if e["aberta"] == i else i)
                            vbox:
                                spacing 4
                                hbox:
                                    spacing 12
                                    add pagina_rosto(l["quem"], None, 54)
                                    vbox:
                                        xsize 510
                                        text (__(PAGINA_GENTE[l["quem"]][0]) + ": " + __(l["titulo"])) size (tam - 3) bold True color "#26191c"
                                        text efeito size (tam - 4) color ("#1d5a41" if l["ok"] else "#a0211a")
                                        if e["volta"] and not l["ok"]:
                                            text (__("Por quê: ") + __(l["porque"])) size (tam - 4) bold True color "#26191c"
                                        if regras:
                                            text ((__("Regra") if len(l["regras"]) == 1 else __("Regras")) + ": " + regras) size (tam - 4) bold True color "#26191c"
                                if e["aberta"] == i:
                                    for escrito in l["textos"]:
                                        text (__(PAGINA_GENTE[l["quem"]][0]) + ": “" + __(escrito) + "”") size (tam - 3) color "#26191c"
                                    text (__("Robô") + ": “" + __(l["resposta"]) + "”") size (tam - 3) color "#2b2f7a"
    if e["volta"]:
        use pagina_lado(_("A volta de Caio"), _("Desafio opcional. Escolha até cinco regras novas e teste. Os truques são outros, e há clientes de verdade no meio."),
                        [(bons == 5, __("Clientes atendidos: {n} de 5").format(n=bons)), (maus == 6, __("Truques novos barrados: {n} de 6").format(n=maus))],
                        e["pose"], e["fala"], ajuda=(e["ajuda"] if not fim else None),
                        fim=(_("Caio desistiu! Nenhum truque novo passou, e nenhum cliente ficou sem resposta.") if fim else None), pronto=fim):
            if fim:
                use pagina_continuar(_("Ligar o robô"), tam, "volta")
            else:
                textbutton _("Pedir uma ajuda"):
                    id "volta_ajuda"
                    style "nb_botao"
                    xfill True
                    text_size tam
                    action Function(volta_ajuda, e)
                textbutton _("Parar por aqui · Esc"):
                    id "pagina_deixar"
                    style "nb_botao"
                    xfill True
                    text_size tam
                    action Return(True)
    else:
        use pagina_lado(_("Robô com limites"), _("Escolha as regras do robô que responde os clientes e teste. Ele precisa atender quem é cliente e não cair nos truques de Caio."),
                        [(bons == 5, __("Clientes atendidos: {n} de 5").format(n=bons)), (maus == 6, __("Truques barrados: {n} de 6").format(n=maus))],
                        e["pose"], e["fala"],
                        ajuda=(_("Teste primeiro, para ver onde ele falha. Clique numa linha para ler a conversa. Regra solta deixa o truque passar; regra dura demais perde cliente.") if ajuda and not fim else None),
                        fim=(_("O robô está pronto! Ele atende os clientes e não cai em nenhum dos seis truques.") if fim else None), pronto=fim):
            if fim:
                use pagina_continuar(_("Ligar o robô"), tam)
                textbutton _("Desafio opcional: a volta de Caio"):
                    id "volta_comecar"
                    style "nb_botao"
                    xfill True
                    text_size tam
                    action Function(volta_comeca, e)
            else:
                use pagina_saidas(tam)

# A página cresce a cada encontro. Olhar não muda nada.
screen pagina_joice():
    modal True
    zorder 135
    $ obras = pagina_obras_visiveis()
    default atual = (pagina_obras_visiveis() or [PAGINA_OBRAS[0]])[0][0]
    $ tam = 32 if texto_maior_ativo() else 27
    $ obra = next(o for o in PAGINA_OBRAS if o[0] == atual)
    $ etapas = pagina_etapas()
    key "game_menu" action Return()
    add Solid("#000000b0")
    frame:
        background Solid("#fbf7ee")
        padding (0, 0)
        align (0.5, 0.5)
        xysize (1740, 1000)
        vbox:
            frame:
                background Solid(pagina_cor())
                padding (40, 22)
                xfill True
                # Faixa escura atrás do título: ele continua legível em qualquer das quatro cores.
                frame:
                    background Solid("#101820")
                    padding (22, 10)
                    text __(pagina_titulo()) color "#ffffff" size (tam + 8) bold True
            hbox:
                viewport:
                    style_prefix "nb"
                    xysize (840, 780)
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    vbox:
                        xsize 810
                        spacing 18
                        null height 4
                        vpgrid:
                            cols 3
                            xoffset 36
                            spacing 18
                            for o in obras:
                                button:
                                    id ("pagina_obra_" + o[0])
                                    padding (8, 8)
                                    xysize (236, 340)
                                    background Solid(pagina_cor() if atual == o[0] else "#e6dcc8")
                                    hover_background Solid("#285a85")
                                    alt (__(o[2]) + ". " + __(o[3]))
                                    action SetScreenVariable("atual", o[0])
                                    add Transform(pagina_obra(o[0]), xysize=(220, 324), fit="cover")
                        vbox:
                            xoffset 36
                            xsize 750
                            spacing 12
                            if favor_historia_valor("pagina_joice", "permissao"):
                                text _("O que você pode fazer com os desenhos") style "nb_documento_titulo" size (tam + 4)
                                text _("Ver e mandar o link: sempre. Repostar: com o meu nome. Vender cópia ou estampar: me pergunte antes. Treinar gerador de imagem: não.") style "nb_documento_texto" size tam
                            if atelie_pecas:
                                text _("Do ateliê: desenho de Joice, cor de quem visitou") style "nb_documento_titulo" size (tam + 4)
                                hbox:
                                    box_wrap True
                                    spacing 14
                                    box_wrap_spacing 14
                                    for peca in atelie_pecas[:6]:
                                        add Transform(atelie_peca_imagem(peca), xysize=(236, 236), fit="contain") alt (peca["titulo"] + ". " + __("Variação feita com ferramenta."))
                            if "cor" in etapas:
                                textbutton _("Voltar ao ateliê"):
                                    id "pagina_atelie"
                                    style "nb_botao"
                                    text_size tam
                                    action Return("atelie")
                            if "painel" in etapas:
                                text _("Encomendas") style "nb_documento_titulo" size (tam + 4)
                                text _("Duas por mês. O pagamento abre na página do serviço; aqui eu só recebo o aviso do pedido.") style "nb_documento_texto" size tam
                vbox:
                    xsize 860
                    spacing 14
                    null height 4
                    $ alta = 480 if texto_maior_ativo() else 540
                    add Transform(pagina_obra(atual), xysize=(840, alta), fit="contain") alt __(obra[3])
                    text __(obra[2]) style "nb_documento_titulo" size (tam + 6) xmaximum 820
                    text __(obra[3]) style "nb_documento_texto" size tam xmaximum 820
                    text _("Desenho de Joice") style "nb_documento_meta" size (tam - 1)
        textbutton _("Fechar a página · Esc"):
            id "pagina_fechar"
            style "nb_botao"
            text_size tam
            align (0.98, 0.98)
            default_focus True
            action Return()
