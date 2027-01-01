init python:
    # Entrar num label dispararia cg_guarda_de_label e apagaria a ilustração.
    def abrir_camera(bloqueio, pelo_app=False):
        renpy.context().foto_pelo_app = pelo_app
        foto_limpar_temporarios()
        if bloqueio:
            local = (foto_fundo(), bloqueio)
            fala = (bloqueio == "pedido"
                    or (bloqueio == "ficha" and renpy.showing("doutora_1"))
                    or (bloqueio == "restrita" and renpy.showing("co_solicitante")))
            if fala and not store.cg_ativa and local not in fotos_minhas.avisos:
                fotos_minhas.avisos |= frozenset([local])
                renpy.call_in_new_context("foto_aviso", bloqueio)
            if foto_tela("foto_limite", bloqueio) == "notas":
                renpy.call_screen("app_notas")
            return
        imagem = foto_capturar()
        rostos = foto_rostos()
        while True:
            foto = foto_enquadrar(imagem, rostos)
            if foto is None:
                return
            legenda = foto_tela("foto_legenda", foto)
            if not isinstance(legenda, str):
                continue
            troca = None
            if len(fotos_minhas.fotos) == FOTO_LIMITE:
                troca = foto_tela("foto_album", trocar=True)
                if troca is True:
                    continue
            fotos_minhas.guardar(dict(foto, legenda=legenda[:40]), troca)
            return

    def foto_enquadrar(imagem, rostos):
        aviso = False
        while True:
            acao = foto_tela("foto_visor", imagem, aviso)
            aviso = False
            if acao is True:
                return None
            if acao == "album":
                foto_tela("foto_album")
            elif acao == "codigo":
                foto_tela("foto_leitor", foto_codigo)
            else:
                foto = foto_revelar(imagem, *acao, rostos=rostos)
                if fotos_minhas.aceita_formato(foto):
                    return foto
                aviso = True

    def foto_da_cena():
        """A câmera aberta pela própria história: devolve a foto sem guardar, ou None se a pessoa voltou."""
        def tirar():
            foto_limpar_temporarios()
            return foto_enquadrar(foto_capturar(), foto_rostos())
        return foto_sem_interface(renpy.invoke_in_new_context, tirar)

    def foto_tela(tela, *args, **kwargs):
        renpy.shown_window()
        return renpy.call_screen(tela, *args, **kwargs)

    def foto_focar_legenda(indice):
        alvo = "foto_campo" if indice < 0 else "foto_sugestao_" + str(indice)
        return [SetScreenVariable("foco", indice), Function(renpy.set_focus, "foto_legenda", alvo)]

    def foto_escolher_legenda(texto):
        return [SetScreenVariable("legenda", texto[:40])] + foto_focar_legenda(-1)

    class FotoLegendaInputValue(ScreenVariableInputValue):
        def set_text(self, texto):
            super().set_text(texto)
            # O campo aceita digitação mesmo com uma sugestão em foco.
            renpy.set_screen_variable("foco", -1, screen="foto_legenda")
            renpy.set_focus("foto_legenda", "foto_campo")

    def foto_legenda_curta(legenda, tamanho, largura, fonte):
        if not legenda:
            return __("Sem legenda")
        def cabe(texto):
            t = Text(chat_texto_literal(texto), style="foto_text", font=fonte, size=tamanho, substitute=False)
            return renpy.render(t, 3000, 100, 0, 0).width <= largura
        if cabe(legenda):
            return chat_texto_literal(legenda)
        a, b = 0, len(legenda)
        while a+1 < b:
            meio = (a+b)//2
            if cabe(legenda[:meio] + "…"):
                a = meio
            else:
                b = meio
        return chat_texto_literal(legenda[:a].rstrip() + "…")

    class FotoArrastar(renpy.Displayable):
        def __init__(self):
            super().__init__()
            self.inicio = None
            self.dedos = {}

        def render(self, width, height, st, at):
            return renpy.Render(width, height)

        def event(self, ev, x, y, st):
            import renpy.pygame as pg
            if ev.type in (pg.FINGERDOWN, pg.FINGERMOTION, pg.FINGERUP):
                dedo = ev.touchid, ev.fingerid
                if ev.type == pg.FINGERUP:
                    self.dedos.pop(dedo, None)
                elif ev.type == pg.FINGERDOWN and ev.y < .68:
                    self.dedos[dedo] = (ev.x, ev.y)
                elif dedo in self.dedos:
                    if len(self.dedos) == 2:
                        from math import dist
                        outro = next(p for k, p in self.dedos.items() if k != dedo)
                        antes = dist(self.dedos[dedo], outro)
                        agora = dist((ev.x, ev.y), outro)
                        z = renpy.get_screen_variable("zoom_f")
                        renpy.set_screen_variable("zoom_f", min(3., max(1., z + 3*(agora-antes))))
                        renpy.restart_interaction()
                    self.dedos[dedo] = (ev.x, ev.y)
            if ev.type == pg.MOUSEBUTTONDOWN and ev.button == 1 and 0 <= y < 740:
                self.inicio = (x, y, renpy.get_screen_variable("px"), renpy.get_screen_variable("py"))
            elif ev.type == pg.MOUSEBUTTONUP:
                self.inicio = None
            elif ev.type == pg.MOUSEMOTION and self.inicio and ev.buttons[0] and len(self.dedos) < 2:
                a, b, px, py = self.inicio
                renpy.set_screen_variable("px", min(1., max(0., px + (a-x)/480.)))
                renpy.set_screen_variable("py", min(1., max(0., py + (b-y)/360.)))
                renpy.restart_interaction()

style foto_button is painel_botao:
    padding (24, 12)
    selected_padding (46, 12, 16, 12)
    background rw_placa("#213d46", "#719098")
    hover_background rw_placa("#ffe39a", "#482d12", foco=True)
    selected_background rw_placa("#ffd478", "#a2631f")
    selected_hover_background rw_placa("#fff5c7", "#482d12", foco=True)
    insensitive_background rw_placa("#43535e")
    selected_foreground rw_marcas("#172129", marcado=True)
    hover_foreground rw_marcas("#172129", foco=True)
    selected_hover_foreground rw_marcas("#172129", foco=True, marcado=True)

style foto_button_text is default:
    color "#ffffff"
    hover_color "#142630"
    selected_color "#142630"
    insensitive_color "#c3cbd0"
    align (.5, .5)
    text_align .5
    size 26

style foto_text is default:
    color "#ffffff"
    size 26

screen foto_visor(imagem, aviso=False):
    modal True
    zorder 200
    style_prefix "foto"
    default zoom_f = 1.0
    default px = .5
    default py = .5
    default alto = False
    default filtro = 0
    default gesto = FotoArrastar()
    $ tam = 30 if texto_maior_ativo() else 25
    $ w, h = (360, 640) if alto else (1136, 639)
    $ corte = foto_quadro(zoom_f, alto, px, py)
    $ tirar = Return((corte, alto, FOTO_FILTROS[filtro][0]))
    $ mais = SetScreenVariable("zoom_f", min(3., zoom_f + .2))
    $ menos = SetScreenVariable("zoom_f", max(1., zoom_f - .2))
    $ virar = ToggleScreenVariable("alto")
    key "game_menu" action Return()
    key ["K_RETURN", "K_KP_ENTER"] action tirar
    key ["K_EQUALS", "K_PLUS", "K_KP_PLUS", "mousedown_4"] action mais
    key ["K_MINUS", "K_KP_MINUS", "mousedown_5"] action menos
    key "K_a" action Return("album")
    if foto_codigo in FOTO_CODIGOS:
        key "K_l" action Return("codigo")
    key "K_v" action virar
    key "K_f" action SetScreenVariable("filtro", (filtro+1)%6)
    key "K_LEFT" action SetScreenVariable("px", max(0., px-.1))
    key "K_RIGHT" action SetScreenVariable("px", min(1., px+.1))
    key "K_UP" action SetScreenVariable("py", max(0., py-.1))
    key "K_DOWN" action SetScreenVariable("py", min(1., py+.1))
    add im.Data(imagem, "visor.png") xysize (1920,1080)
    add Solid("#081820c9")
    if aviso:
        text _("Não deu para guardar esta foto agora.") xalign .5 ypos 8 size tam color "#ffdc90"
    fixed:
        xalign .5 ypos 58 xysize (w,h)
        add Transform(im.Data(imagem, "visor.png"), crop=corte, xysize=(w,h), matrixcolor=FOTO_FILTROS[filtro][2])
        for n in (1, 2):
            add Solid("#ffffff75") xpos (n*w//3) xsize 2
            add Solid("#ffffff75") ypos (n*h//3) ysize 2
    add gesto
    hbox:
        xalign .5 ypos 718 spacing 10
        for i, (chave, nome, matriz) in enumerate(FOTO_FILTROS):
            button:
                action SetScreenVariable("filtro", i)
                selected i == filtro
                alt (__(nome) + (__(", selecionado") if i == filtro else ""))
                xysize (296, 100) padding (26, 8, 12, 8)
                selected_padding (46, 8, 8, 8)
                hbox:
                    spacing 8 yalign .5
                    add Transform(im.Data(imagem, "visor.png"), crop=corte, xysize=(72,74), fit="contain", matrixcolor=matriz) yalign .5
                    text __(nome) style "foto_button_text" size (tam-2) xmaximum 162 yalign .5
    hbox:
        xalign .5 ypos 826 spacing 16
        textbutton _("Voltar à cena") action Return() yalign .5 text_size tam
        textbutton "−" action menos selected False alt _("Afastar") text_size 37 yalign .5
        text ("%.1f×" % zoom_f).replace(".", ",") yalign .5 size tam
        textbutton "+" action mais selected False alt _("Aproximar") text_size 37 yalign .5
        button:
            xysize (116, 116) padding (0, 0)
            selected_padding (0, 0)
            id "foto_disparar"
            alt _("Tirar foto")
            action tirar
            background rw_icone("circulo", "#ffffff", 116)
            hover_background rw_icone("circulo", "#ffd478", 116)
            add rw_icone("circulo", "#132a32", 104) align (.5,.5)
            add rw_icone("circulo", "#ffffff", 92) align (.5,.5)
        textbutton (_("Virar: deitada") if alto else _("Virar: em pé")) action virar selected False text_size tam yalign .5
        textbutton (__("Fotos · %d") % len(fotos_minhas.fotos)) action Return("album") id "foto_album" text_size tam yalign .5
        if foto_codigo in FOTO_CODIGOS:
            textbutton _("Ler código") action Return("codigo") text_size tam yalign .5
    vbox:
        xalign .5 ypos 950 spacing 3
        text _("Arraste ou use as setas para apontar. Use dois dedos, a roda ou + e − para ajustar o zoom.") size tam xalign .5
        $ ajuda = _("A abre Fotos. F troca o filtro. V vira. Enter tira a foto. Esc volta.")
        if foto_codigo in FOTO_CODIGOS:
            $ ajuda = _("A abre Fotos. L para Ler código. F troca o filtro. V vira. Enter tira a foto. Esc volta.")
        text __(ajuda) size tam xalign .5

screen foto_legenda(foto):
    modal True
    zorder 200
    style_prefix "foto"
    default legenda = ""
    default foco = -1
    $ sugestoes = [__(s) for s in foto_sugestoes(foto)]
    $ tam = 32 if texto_maior_ativo() else 27
    add Solid("#071821c9")
    $ largura = 387 if foto["vertical"] else 610
    frame:
        background Solid("#fffaf1") padding (20,20)
        xcenter 433 yalign .5
        at Transform(rotate=-2, rotate_pad=False)
        vbox:
            spacing 12
            add foto_imagem(foto, largura, 688 if foto["vertical"] else 344) xalign .5
            text foto_descricao(foto) color "#293444" size (tam-4) xmaximum largura substitute False
    fixed:
        xpos 820 xsize 1010
        frame:
            background rw_placa("#122e37") padding (32,32)
            xsize 1010 yalign .5
            vbox:
                spacing 22
                text _("Quer escrever uma legenda?") bold True size (tam+12)
                if teclado_virtual_ativo():
                    button:
                        id "foto_campo"
                        action Show("editor_toque", alvo=ScreenVariableInputValue("legenda", default=False), titulo=_("Legenda"), limite=40, excluir=None)
                        text (chat_texto_literal(legenda) or _("Escrever")) substitute False size tam
                else:
                    frame:
                        id "foto_campo"
                        background Solid("#fffdf8") padding (18,12) xfill True
                        input value FotoLegendaInputValue("legenda") length 40 exclude "" size tam color "#172129" xmaximum 920
                hbox:
                    spacing 34
                    text (__("%d de 40") % len(legenda)) size (tam-4)
                    if not teclado_virtual_ativo():
                        text (_("Enter usa a sugestão. Seta para cima volta ao campo.") if foco >= 0 else _("Enter guarda. Tab ou seta para baixo abre as sugestões.")) size (tam-4)
                hbox:
                    spacing 12
                    for i, sugestao in enumerate(sugestoes):
                        textbutton sugestao:
                            id ("foto_sugestao_" + str(i))
                            action foto_escolher_legenda(sugestao)
                            selected legenda == sugestao[:40]
                            padding (34, 12, 20, 12) selected_padding (46, 12, 16, 12)
                            text_size (tam-3) xmaximum 306 yminimum 76
                            hover_foreground Transform(rw_marcas("#172129", foco=True), xoffset=7)
                            selected_foreground Transform(rw_marcas("#172129", marcado=True), xoffset=7)
                            selected_hover_foreground Transform(rw_marcas("#172129", foco=True, marcado=True), xoffset=7)
                hbox:
                    spacing 18
                    textbutton _("Guardar") action Return(legenda) text_size tam background rw_placa("#ffd478") text_color "#132831"
                    textbutton _("Tirar outra") action Return() text_size tam
                text _("Sem legenda também pode. A data e o lugar vão sozinhos.") size (tam-3)
    # O campo de texto também pode consumir Esc quando a legenda está em edição.
    key "game_menu" action Return()
    key ["K_TAB", "K_DOWN"] action foto_focar_legenda(foco+1 if foco+1 < len(sugestoes) else -1)
    if foco >= 0:
        key "K_UP" action foto_focar_legenda(-1)
        key "K_LEFT" action foto_focar_legenda((foco-1) % len(sugestoes))
        key "K_RIGHT" action foto_focar_legenda((foco+1) % len(sugestoes))
        key ["K_RETURN", "K_KP_ENTER"] action foto_escolher_legenda(sugestoes[foco])
    else:
        key ["K_RETURN", "K_KP_ENTER"] action Return(legenda)

# No alto à esquerda, longe da foto e de quem fala.
define FOTO_COLUNA = (420, 680)

screen foto_na_mao(foto, voltar=True):
    zorder 5
    $ tam = 25 if texto_maior_ativo() else 21
    # Com rostos no canto direito, o papel desce até a caixa de fala. As medidas de foto_rostos são de 1280 por 720.
    default baixo = any(x > 900 and y < 300 for x, y, *_ in foto_rostos().values())
    $ largura = 236 if foto["vertical"] and not baixo else 416
    # Entre os rostos e a caixa do texto maior sobra menos altura.
    $ altura = (150 if texto_maior_ativo() else 234) if baixo else 420 if foto["vertical"] else 234
    if voltar:
        textbutton _("Voltar para as fotos"):
            style "foto_button"
            text_style "foto_button_text"
            text_size (32 if texto_maior_ativo() else 27)
            pos (74, 74) action Jump("foto_retorno_fim")
    frame:
        xcenter 1600
        ypos (config.screen_height - altura_caixa_fala(texto_maior_ativo()) - 66 if baixo else 74)
        yanchor (1.0 if baixo else 0.0)
        at Transform(rotate=3, rotate_pad=False)
        padding (14,14) background Solid("#fffaf1")
        vbox:
            spacing 6
            add foto_imagem(foto, largura, altura) xalign .5
            # A pessoa lê aqui a legenda, o lugar e a hora que comenta.
            if foto["legenda"]:
                text chat_texto_literal(foto["legenda"]) substitute False color "#202a37" size tam bold True xmaximum largura
            text (foto["lugar"] + " · " + foto["data"] + " · " + foto["hora"]) substitute False color "#49474a" size (tam-2) xmaximum largura

screen foto_limite(motivo):
    modal True
    zorder 200
    style_prefix "foto"
    key "game_menu" action Return()
    frame:
        background rw_placa("#152b34") padding (28,24)
        xalign .5 ypos 805
        vbox:
            spacing 14
            text __(FOTO_MOTIVOS[motivo]) size (36 if texto_maior_ativo() else 30)
            hbox:
                spacing 16
                if renpy.has_screen("app_notas"):
                    textbutton _("Abrir Notas") action Return("notas") text_size menu_tam()
                textbutton _("Voltar à cena") action Return() text_size menu_tam()

screen foto_leitor(codigo):
    modal True
    zorder 200
    style_prefix "foto"
    default aberto = False
    add PAINEL_VEU
    frame:
        background rw_placa("#122e37") padding (38,34)
        align (.5,.5) xsize 900
        vbox:
            spacing 24
            key "game_menu" action Return()
            fixed:
                ysize 72
                text _("Ler código") size 42 bold True yalign .5
                textbutton _("Voltar (Esc)"):
                    align (1., .5)
                    text_size menu_tam()
                    id "foto_leitor_voltar"
                    default_focus aberto
                    action Return()
            text FOTO_CODIGOS[codigo][0] size 36 color "#ffda8b"
            if aberto:
                text __(FOTO_CODIGOS[codigo][1]) size (36 if texto_maior_ativo() else 30)
            else:
                textbutton _("Abrir"):
                    text_size menu_tam()
                    action [SetScreenVariable("aberto", True), Function(renpy.set_focus, "foto_leitor", "foto_leitor_voltar")]

screen app_fotos(aparelho="celular"):
    modal True
    zorder 115
    style_prefix "foto"
    default cenas = False
    $ tam = 30 if texto_maior_ativo() else 25
    $ cor = {"startup": "#5b3bc4", "saude": "#2563eb", "corporativo": "#42283f"}.get(cel_rota(), "#3b4a5c")
    use celular_moldura(_("Fotos"), cor):
        vbox:
            pos (14, 14) xsize 584 spacing 12
            button:
                action Function(foto_abrir, pelo_app=True)
                xfill True
                hbox:
                    xalign .5 spacing 14
                    add rw_icone("foto", "#ec9e38", 36) yalign .5
                    text (_("Abrir a câmera") if not foto_bloqueio() else __(FOTO_MOTIVOS[foto_bloqueio()])) style "foto_button_text" font gui.aparelho_text_font size tam xmaximum 450
            hbox:
                spacing 8
                textbutton _("Suas fotos") selected not cenas action SetScreenVariable("cenas", False) text_font gui.aparelho_text_font text_size tam
                textbutton _("Cenas") selected cenas action SetScreenVariable("cenas", True) text_font gui.aparelho_text_font text_size tam
            if cenas:
                $ vistas = [cid for cid in cg_vistas if cid in CGS and cg_disponivel(cid)]
                if not vistas:
                    text _("As ilustrações que você vir vão aparecer aqui.") font gui.aparelho_text_font size tam color "#25303f"
                else:
                    vpgrid:
                        cols 2 spacing 10 mousewheel True draggable True ysize 614
                        for cid in vistas:
                            $ dados = finais_foto_dados(cid)
                            button:
                                id ("cena_" + cid)
                                padding (8,8) selected_padding (8,8) xysize (284,228)
                                action Show("foto_cena", cid=cid)
                                background rw_placa("#ffffff", "#c0c9cf")
                                vbox:
                                    add Transform("cg_" + cid, xysize=(268,150), fit="cover")
                                    text (dados[1] if dados else _("Cena ilustrada")) font gui.aparelho_text_font color "#142630" size (tam-4) xsize 268 layout "subtitle"
            else:
                text (__("%d de %d · Só nesta partida") % (len(fotos_minhas.fotos), FOTO_LIMITE)) font gui.aparelho_text_font color "#273443" size (tam-2)
                if fotos_minhas.fotos:
                    use foto_grade(2, 270, 550, False, gui.aparelho_text_font)
                else:
                    text _("Abra a câmera para tirar a primeira foto.") font gui.aparelho_text_font color "#273443" size tam

screen foto_album(trocar=False):
    modal True
    zorder 200
    style_prefix "foto"
    key "game_menu" action Return()
    $ tam = 32 if texto_maior_ativo() else 27
    add Solid("#091924b5")
    frame:
        align (.5,.5) xysize (1810,948)
        background rw_placa("#102931") padding (34,28)
        vbox:
            spacing 20
            hbox:
                spacing 36
                text (_("Qual foto sai?") if trocar else _("Suas fotos")) size (tam+16) bold True yalign .5
                text (__("%d de %d") % (len(fotos_minhas.fotos), FOTO_LIMITE)) size (tam+2) yalign .5
                textbutton (_("Cancelar") if trocar else _("Voltar à câmera")) action Return() text_size tam
            use foto_grade(4, 414, 690, trocar)
            text _("O álbum nunca apaga sozinho. Você escolhe qual foto sai. As cenas ilustradas ficam na outra aba.") size (tam-2)

screen foto_grade(colunas, largura, altura, trocar, fonte=gui.interface_text_font):
    $ tam = 28 if texto_maior_ativo() else 23
    $ h = (largura-24)*9//16
    vpgrid:
        cols colunas spacing 12 ysize altura mousewheel True draggable True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"
        if colunas == 4 and not trocar:
            button:
                xysize (largura, h+114)
                action Return()
                vbox:
                    align (.5,.5) spacing 16
                    add rw_icone("foto", "#ec9e38", 64) xalign .5
                    text _("Tirar foto") style "foto_button_text" size (tam+4)
        for i, foto in enumerate(fotos_minhas.fotos):
            button:
                xysize (largura, h+114) padding (12,12) selected_padding (12,12)
                alt (foto_descricao(foto) + " · " + chat_texto_literal(foto["legenda"]).replace("[", "[["))
                id (("foto_trocar_" if trocar else "foto_") + str(i))
                background rw_placa("#fffaf1", "#d3cfc3")
                hover_background rw_placa("#ffdf96", "#9a5110", foco=True)
                action (Show("foto_substituir", indice=i) if trocar else Show("foto_detalhes", indice=i))
                vbox:
                    spacing 5
                    fixed:
                        xysize (largura-24, h)
                        add foto_imagem(foto, largura-24, h) align (.5, .5)
                    text foto_legenda_curta(foto["legenda"], tam, largura-24, fonte) font fonte substitute False color "#202a37" size tam xmaximum (largura-24)
                    text (__("Semana %d") % foto["semana"]) font fonte color "#49474a" size (tam-3)

screen foto_cena(cid):
    modal True
    zorder 215
    style_prefix "foto"
    key "game_menu" action Hide("foto_cena")
    add Solid("#111d28")
    add Transform("cg_" + cid, xysize=(1664,936), fit="contain") xalign .5 ypos 12
    hbox:
        xalign .5 ypos 974 spacing 18
        textbutton _("Voltar") action Hide("foto_cena") text_size menu_tam()
        textbutton _("Papel de parede") action [SetVariable("rw_papel_parede", cid), Hide("foto_cena")] text_size menu_tam()

screen foto_detalhes(indice):
    modal True
    zorder 215
    style_prefix "foto"
    default apagar = False
    $ foto = fotos_minhas.fotos[indice]
    $ tam = 32 if texto_maior_ativo() else 27
    key "game_menu" action (SetScreenVariable("apagar", False) if apagar else Hide("foto_detalhes"))
    add Solid("#0d242cfb")
    hbox:
        align (.5,.5) spacing 54
        frame:
            background Solid("#fffaf1") padding (18,18) yalign .5
            add foto_imagem(foto, 486 if foto["vertical"] else 930, 864 if foto["vertical"] else 523)
        vbox:
            xsize 792 yalign .5 spacing 20
            text (chat_texto_literal(foto["legenda"]) or _("Sem legenda")) substitute False size (tam+9) bold True
            text foto_descricao(foto) substitute False size tam
            if apagar:
                text _("Apagar esta foto do álbum?") size tam
                hbox:
                    spacing 18
                    textbutton _("Cancelar") action SetScreenVariable("apagar", False) text_size tam
                    textbutton _("Apagar foto") action [Hide("foto_detalhes"), Function(fotos_minhas.apagar, indice)] text_size tam
            else:
                grid 2 3:
                    spacing 12
                    for chave, nome, matriz in FOTO_FILTROS:
                        textbutton __(nome):
                            xsize 370 text_size tam
                            selected foto["filtro"] == chave
                            action Function(fotos_minhas.alterar, indice, filtro=chave)
                $ destinos = foto_destinos(foto)
                if destinos:
                    # No almoço cabem oito pessoas em cena.
                    vpgrid:
                        cols 2 spacing 12 allow_underfull True
                        for tag in destinos:
                            textbutton (__("Mostrar a %s") % foto_nome(tag)) xsize 370 text_size tam action Function(foto_mostrar, indice, tag)
                textbutton _("Papel de parede") action Function(foto_usar_papel, indice) text_size tam selected (fotos_minhas.papel == indice and rw_papel_parede == "foto_camera")
                hbox:
                    spacing 18
                    textbutton _("Voltar") action Hide("foto_detalhes") text_size tam
                    textbutton _("Apagar") action SetScreenVariable("apagar", True) text_size tam

screen foto_substituir(indice):
    modal True
    zorder 220
    style_prefix "foto"
    key "game_menu" action Hide("foto_substituir")
    add Solid("#071821cc")
    frame:
        align (.5,.5) background rw_placa("#142e37") padding (32,32)
        vbox:
            spacing 22
            text _("Substituir esta foto?") size 38
            add foto_imagem(fotos_minhas.fotos[indice], 640, 480) xalign .5
            hbox:
                spacing 14
                textbutton _("Cancelar") action Hide("foto_substituir") text_size menu_tam()
                textbutton _("Substituir") action [Hide("foto_substituir"), Return(indice)] text_size menu_tam()
