################################################################################
## Initialization
################################################################################

init offset = -1

## Acessibilidade: texto maior nas falas, nomes, escolhas, histórico e telas de
## atividade. Fica em persistent para valer em todos os saves. Vale também na
## variante "small": lá a base do celular já é maior, então falas, escolhas e
## histórico crescem a partir dela (tamanho_texto_maior).
default persistent.texto_maior = False

## Destacar quem fala (escurece os outros sprites; ui/styles/fala_destaque.rpy)
## e respiração dos personagens + câmera (ui/styles/vida_transforms.rpy).
default persistent.fala_destaque = True
default persistent.vida_movimento = True

init python:
    def texto_maior_ativo():
        return bool(persistent.texto_maior)

    def tamanho_texto_maior(base, maior):
        # No celular a base (gui.rpy, variante small) passa do tamanho "maior"
        # do computador; sem o max, ligar a opção diminuiria o texto.
        return max(maior, base + 5)

    def altura_dialogo(maior):
        if not maior:
            return gui.textbox_height
        return 440 if renpy.variant("small") else 390

    def altura_rodape():
        return 112 if renpy.variant("touch") else 42

    def altura_caixa_fala(maior):
        # As telas da história já reservam 42 px abaixo da caixa.
        return altura_dialogo(maior) + altura_rodape() - 42


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    $ maior = texto_maior_ativo()
    $ retrato = retrato_remoto_na_fala()
    $ inicio_texto = 340 if retrato else 180
    $ so_texto = fala_so_texto()
    $ borda = fala_borda()
    $ altura = altura_dialogo(maior)

    if so_texto and what:
        add fala_sombra(altura_caixa_fala(maior))

    window:
        id "window"
        xfill False
        xsize 1840
        yoffset (-altura_rodape())
        ysize altura
        background (None if so_texto else moldura_dialogo(altura))

        if retrato:
            add fala_retrato(retrato):
                id "retrato_remoto_fala"
                xpos 60
                yalign 0.5

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                xpos (inicio_texto - borda)
                ypos (26 - borda)
                background None
                padding (0, 0)
                text fala_nome(who) id "who" bold True size (40 if maior else 34) outlines fala_contorno()

            $ gravacao = rw_voz_arquivo(renpy.get_translation_identifier())
            if gravacao:
                key "K_r" action Play("voice", gravacao)
                textbutton _("Repetir fala  R"):
                    id "voz_repetir"
                    style "painel_botao"
                    text_size (32 if maior else 27)
                    padding (20, 10)
                    xalign 1.0
                    xoffset -32
                    ypos 18
                    alt _("Repetir fala. Tecla R.")
                    action Play("voice", gravacao)

        texto_fala what:
            id "what"
            fundo (FALA_FUNDO if so_texto else "#22343a")
            outlines fala_contorno()
            xpos (inicio_texto - borda)
            ypos ((92 if who is not None else 48) - borda)
            xsize ((1320 if retrato else 1480) + 2 * borda)
            size (tamanho_texto_maior(gui.text_size, 42) if maior else gui.text_size)
            line_spacing 6
            color "#f5f0e7"


    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    ## Com o teclado virtual (web com toque), a caixa sobe para o topo e ganha
    ## Cancelar/Concluir; o teclado ocupa a parte de baixo (teclado_toque.rpy).
    ## Cancelar devolve texto vazio, que as cenas tratam como "nada mudou".
    $ toque = teclado_virtual_ativo()

    window:
        if toque:
            yalign 0.0

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"
            if toque:
                hbox:
                    spacing 24
                    textbutton _("Cancelar") style "nb_botao" id "input_cancelar" action Return("")
                    textbutton _("Concluir") style "nb_botao" id "input_concluir" action Function(teclado_input_texto)

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

## Tipo de menu: menu (tipo="trabalho"): ... vale para todos os itens; um item
## pode trocar com "Opção" (tipo="pista"). Com tipo, o botão ganha à esquerda
## um selo com ícone + texto (o texto distingue os tipos mesmo sem cor) e o alt
## vira "Trabalho: <opção>". i.caption e i.action não mudam (autopiloto e
## testes clicam pelo texto). Ícones são glifos da DejaVuSans; a E3 pode
## trocar por imagens mudando "icone" para um displayable.
init python:
    MENU_TIPOS = {
        "trabalho": {"rotulo": _("TRABALHO"), "nome": _("Trabalho"), "icone": "▤", "cor": "#f2c14e"},
        "conversa": {"rotulo": _("CONVERSA"), "nome": _("Conversa"), "icone": "❝", "cor": "#8fd694"},
        "negociacao": {"rotulo": _("NEGOCIAÇÃO"), "nome": _("Negociação"), "icone": "⇄", "cor": "#ffa877"},
        "pista": {"rotulo": _("PISTA"), "nome": _("Pista"), "icone": "⚲", "cor": "#c4b5ff"},
    }

    # Largura do selo (cabe "NEGOCIAÇÃO") e da coluna do texto da opção, que
    # fica centralizado nela: botão de 1320 - margens 24 e 110 - espaço 12.
    CHOICE_SELO_LARGURA = {False: 206, True: 254}
    CHOICE_TEXTO_LARGURA = {False: 1320 - 24 - 206 - 12 - 110, True: 1320 - 24 - 254 - 12 - 110}

    def menu_tipo(item, tipo=None):
        # Tipo do item (argumento do item ou, sem ele, o do menu); None se não houver.
        t = item.kwargs.get("tipo", tipo) if getattr(item, "kwargs", None) else tipo
        return t if t in MENU_TIPOS else None

    def menu_ajudas(items):
        return [item for item in items if (getattr(item, "kwargs", None) or {}).get("ajuda") is True]

    def menu_legenda(item, destaque=False, tipo=None):
        if not destaque:
            return item.caption
        categoria = menu_tipo(item, tipo)
        acento = MENU_TIPOS[categoria]["cor"] if categoria else gui.accent_color
        return "{color=%s}{b}%s%s{/b}{/color}" % (acento, item.caption, __(" · Solução possível"))

screen choice_selo(t, maior=False):
    $ selo = MENU_TIPOS[t]
    frame:
        style "choice_selo"
        xsize (316 if renpy.variant("touch") else CHOICE_SELO_LARGURA[maior])
        yalign 0.5
        hbox:
            spacing 8
            add Solid(selo["cor"]) xsize 5 ysize (34 if maior else 28) yalign 0.5
            text selo["icone"] style "choice_selo_text" font "DejaVuSans.ttf" prefer_emoji False color selo["cor"] size (30 if maior else 24) yalign 0.5
            text selo["rotulo"] style "choice_selo_text" color selo["cor"] size ((34 if maior else 31) if renpy.variant("touch") else (24 if maior else 20)) yalign 0.5

screen choice_orientacao(items, maior, largura, estreita_maior=False):
    # estreita_maior: Texto maior numa coluna estreita, com letra entre a comum e a maior.
    $ corpo = 32 if maior else 28 if estreita_maior else 27
    frame:
        style "nb_documento"
        xsize largura
        padding (24, 18)
        vbox:
            style "vbox"
            ypos 0
            yanchor 0.0
            spacing 12
            text _("Orientação · compare antes de escolher") style "nb_documento_titulo" size (34 if maior else corpo + 1)
            for ajuda in menu_ajudas(items):
                text ajuda.kwargs.get("orientacao", _("Compare o efeito desta alternativa com o pedido.")) style "nb_documento_texto" id "choice_orientacao_texto" size corpo xmaximum (largura - 100 if largura > 1000 else largura - 48)
            text _("O apoio fica registrado nesta questão. Escolha uma alternativa para confirmar; você pode seguir outro caminho.") style "nb_documento_meta" size (28 if maior else corpo - 3) xmaximum (largura - 100 if largura > 1000 else largura - 48)

screen choice(items, tipo=None, questao=None, coluna=None):
    style_prefix "choice"

    $ maior = texto_maior_ativo()
    $ altura_fala = altura_caixa_fala(maior) + 42
    $ toque = renpy.variant("touch")
    $ base = config.screen_height - (altura_fala + 10 if renpy.get_screen("say") else altura_rodape() + 18)
    $ largura = min(gui.choice_button_width, 1380) if toque and menu_ajudas(items) else gui.choice_button_width
    $ topo = 30
    if toque and coluna in (LEITURA_OPCOES, CO_OPCOES):
        # O papel e as opções usam a mesma coluna. Só a lista pode rolar.
        $ folha = renpy.get_widget("leitura_papel", "leitura_folha")
        if folha is not None:
            # Em ymaximum, um número decimal seria uma fração da tela.
            $ topo = 24 + int(renpy.render(folha, config.screen_width, config.screen_height, 0, 0).height) + 10
    default orientacao_visivel = False
    default orientacao_menu = None
    # Usa o identificador da instrução, não seu tipo ("menu"/"say").
    # O tipo pode ser o da interação anterior durante a restauração de um save.
    $ menu_atual = renpy.game.context().current
    $ orientada = (orientacao_visivel and orientacao_menu == menu_atual) or aprendizagem_orientacao_menu == (questao, menu_atual)

    ## Com texto maior ou muitas opções, a lista rola (roda do mouse ou
    ## Page Up/Page Down) em vez de ficar atrás da caixa de diálogo.
    ## viewport_xfill/yfill False: o estilo padrão do viewport ocupa toda a
    ## área, o que jogava a lista para o canto superior esquerdo. Assim ela fica
    ## do tamanho das opções, logo acima da caixa de diálogo. (Sem o
    ## prefixo, xfill/yfill iriam para o side que envolve viewport e barra.)
    ## coluna=(centro, largura): lista estreita no vão sem rostos. O selo do tipo sai uma vez,
    ## no alto, para o texto caber sem rolar.
    $ lados = {"xsize": coluna[1], "left_padding": 24, "right_padding": 24, "top_padding": 2, "bottom_padding": 2} if coluna else {}
    if toque and not coluna:
        $ lados = {"xsize": largura}

    viewport:
        id "choice_scroll"
        viewport_xfill False
        viewport_yfill False
        # Com "Ver uma orientação" à direita, a lista recua para o botão não cobrir a última opção.
        xpos (coluna[0] if coluna else config.screen_width - 455 if menu_ajudas(items) else config.screen_width // 2)
        xanchor (1.0 if menu_ajudas(items) and not coluna else 0.5)
        # Encostada na caixa de fala, ou no pé da tela quando não há fala: no meio, cobria os rostos.
        ypos base
        yanchor 1.0
        ymaximum (max(112, base - topo) if toque else base - 30)
        mousewheel True
        draggable True
        pagekeys True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"

        vbox:
            ypos 0
            yanchor 0.0
            spacing (6 if coluna else 10 if toque else gui.choice_spacing)
            if coluna and menu_tipo(items[0], tipo):
                fixed:
                    xsize coluna[1]
                    fit_first "height"
                    frame:
                        style "choice_selo"
                        background None
                        padding (0, 0)
                        xalign 0.5
                        use choice_selo(menu_tipo(items[0], tipo), maior)
            for indice, i in enumerate(items):
                $ t = menu_tipo(i, tipo)
                $ recomendada = orientada and i in menu_ajudas(items)
                if t and not coluna:
                    button:
                        style ("choice_orientada_button" if recomendada else "choice_button")
                        id ("choice_opcao_%d" % indice)
                        left_padding 24
                        right_padding 110
                        properties lados
                        action [Function(aprendizagem_submeter, questao), i.action]
                        alt (__(MENU_TIPOS[t]["nome"]) + ": " + renpy.filter_text_tags(__(i.caption), allow=[]) + (_(" · Solução possível") if orientada and i in menu_ajudas(items) else ""))
                        selected orientada and i in menu_ajudas(items)
                        hbox:
                            if toque:
                                yalign 0.5
                            spacing 12
                            use choice_selo(t, maior)
                            fixed:
                                xsize (largura - 24 - 316 - 12 - 110 if toque else CHOICE_TEXTO_LARGURA[maior])
                                fit_first "height"
                                yalign 0.5
                                text menu_legenda(i, recomendada, tipo):
                                    id ("choice_texto_%d" % indice)
                                    style "choice_button_text"
                                    size (tamanho_texto_maior(gui.choice_button_text_size, 42) if maior else gui.choice_button_text_size)
                                    xalign 0.5
                                    text_align 0.5
                else:
                    button:
                        style ("choice_orientada_button" if recomendada else "choice_button")
                        id ("choice_opcao_%d" % indice)
                        action [Function(aprendizagem_submeter, questao), i.action]
                        properties lados
                        selected recomendada
                        alt ((__(MENU_TIPOS[t]["nome"]) + ": " if t else "") + renpy.filter_text_tags(__(i.caption), allow=[]) + (_(" · Solução possível") if recomendada else ""))
                        text menu_legenda(i, recomendada):
                            id ("choice_texto_%d" % indice)
                            style "choice_button_text"
                            size ((36 if coluna else tamanho_texto_maior(gui.choice_button_text_size, 42)) if maior else gui.choice_button_text_size)
                            xalign 0.5
                            if toque:
                                yalign 0.5
                            text_align 0.5
            if orientada and menu_ajudas(items) and not coluna:
                use choice_orientacao(items, maior, 1300)

    # Com a lista em coluna, a orientação fica à esquerda dela: por cima, cobriria o papel em discussão.
    if orientada and menu_ajudas(items) and coluna:
        fixed:
            xpos max(16, coluna[0] - coluna[1] // 2 - 712)
            ypos base
            yanchor 1.0
            xysize (min(700, coluna[0] - coluna[1] // 2 - 28), base - 24)
            vbox:
                style "vbox"
                yalign 1.0
                use choice_orientacao(items, False, min(700, coluna[0] - coluna[1] // 2 - 28), maior)

    if menu_ajudas(items):
        textbutton _("Ver uma orientação"):
            style "doc_botao"
            text_size (34 if maior else 31 if toque else 28)
            if toque:
                yminimum 112
                text_yalign 0.5
            xsize 410
            xpos (config.screen_width - 30)
            xanchor 1.0
            ypos (config.screen_height - altura_fala - (122 if toque else 90))
            id "choice_resolver"
            alt _("Revela uma solução possível e explica o motivo, sem escolher por você.")
            # Mantém o foco aqui: Enter segurado só repete a revelação.
            action [Function(aprendizagem_orientar, questao, menu_atual), SetScreenVariable("orientacao_menu", menu_atual), SetScreenVariable("orientacao_visivel", True)]


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button:
    variant "touch"
    yminimum 112

style choice_button_text is default:
    properties gui.text_properties("choice_button")

# O texto marcado conserva acento e peso em todos os estados; o fundo escuro
# mantém contraste inclusive no foco, sem depender da faixa azul do botão comum.
style choice_orientada_button is choice_button:
    idle_background Solid("#17242f")
    hover_background Solid("#243746")
    selected_idle_background Solid("#17242f")
    selected_hover_background Solid("#243746")

## Selo do tipo de menu: fundo escuro próprio, para continuar legível sobre a
## faixa azul clara da opção em foco.
style choice_selo is frame:
    background Solid("#0b1117f0")
    padding (10, 5, 10, 5)

style choice_selo_text is text:
    font gui.text_font
    bold True

## Barra da lista de escolhas com cores sólidas (gui/scrollbar não tem as
## imagens dos estados selected/insensitive).
style choice_vscrollbar is vscrollbar:
    xsize 14
    base_bar Solid("#ffffff1a")
    thumb Solid(gui.accent_color)
    unscrollable "hide"


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu and not renpy.get_screen("im_transicao") and not renpy.get_screen("im_deslocamento"):

        add Solid("#142b30ed") yalign 1.0 xsize config.screen_width ysize 42

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Voltar") action Rollback()
            textbutton _("Histórico") action ShowMenu('history')
            textbutton _("Pular") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Salvar") action ShowMenu('save')
            textbutton _("Salvar rápido") action QuickSave(message=_("Jogo salvo.")) alt _("Salvar rápido")
            textbutton _("Carregar rápido") action QuickLoad() alt _("Carregar rápido")
            textbutton _("Preferências") action ShowMenu('preferences')
            if foto_disponivel():
                key "K_c" action Function(foto_abrir)
                textbutton (_("Câmera  C") if not foto_bloqueio() else __(FOTO_MOTIVOS[foto_bloqueio()])) action Function(foto_abrir)
                if foto_bloqueio() and renpy.has_screen("app_notas"):
                    textbutton _("Abrir Notas") action Call("celular_abrir", "notas")


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

# Foco = texto em latão sobre fundo levemente claro; ligado (Auto, Pular) =
# sublinhado de latão com texto claro. Antes os dois usavam a mesma cor.
style quick_button:
    properties gui.button_properties("quick_button")
    hover_background Solid("#ffffff1f")
    selected_background pal_sublinhado(PAL["latao"])
    selected_hover_background pal_sublinhado(PAL["latao"], "#ffffff1f")

style quick_button_text:
    properties gui.text_properties("quick_button")
    color "#dae7e7"
    hover_color "#f7cc7e"
    selected_color "#ffffff"
    selected_hover_color "#f7cc7e"
    insensitive_color "#819699"


################################################################################
## Main and Game Menu Screens
################################################################################

## Os mesmos itens servem à tela de título e à faixa de baixo dos painéis (menus.rpy).
## Pelo id, a tela de título sabe que objeto da mesa acender (ui/styles/titulo_vivo.rpy).
screen navegacao_itens():

    if main_menu:

        textbutton _("Começar") action titulo_acao("nav_comecar", Start()) hovered titulo_avisa unhovered titulo_avisa id "nav_comecar"

    else:

        textbutton _("Histórico") action ShowMenu("history")

        textbutton _("Salvar") action ShowMenu("save")

    textbutton _("Carregar") action titulo_acao("nav_carregar", ShowMenu("load")) hovered titulo_avisa unhovered titulo_avisa id "nav_carregar"

    textbutton _("Preferências") action titulo_acao("nav_preferencias", ShowMenu("preferences")) hovered titulo_avisa unhovered titulo_avisa id "nav_preferencias"

    ## Só depois do primeiro final, para não anunciar nada a quem está começando.
    if main_menu and finais_album_total()[0]:

        textbutton _("Finais vistos") action titulo_acao("nav_finais", Show("finais_album")) hovered titulo_avisa unhovered titulo_avisa id "nav_finais"

    if _in_replay:

        textbutton _("End Replay") action EndReplay(confirm=True)

    elif not main_menu:

        textbutton _("Menu principal") action MainMenu()

    textbutton _("Sobre") action titulo_acao("nav_sobre", ShowMenu("about")) hovered titulo_avisa unhovered titulo_avisa id "nav_sobre"

    if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

        ## Help isn't necessary or relevant to mobile devices.
        textbutton _("Ajuda") action titulo_acao("nav_ajuda", ShowMenu("help")) hovered titulo_avisa unhovered titulo_avisa id "nav_ajuda"

    if renpy.variant("pc"):

        ## The quit button is banned on iOS and unnecessary on Android and
        ## Web.
        textbutton _("Sair") action titulo_acao("nav_sair", Quit(confirm=not main_menu)) hovered titulo_avisa unhovered titulo_avisa id "nav_sair"


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    $ maior = texto_maior_ativo()

    on ("show", "replace") action SetField(titulo_vida, "toque", None)
    if titulo_vida.toque:
        timer TITULO_TOQUE action Function(titulo_abre)

    add titulo_varanda
    add TITULO_VEU xysize (config.screen_width, config.screen_height)

    if gui.show_name:

        fixed:
            pos (48, 50)
            fit_first True
            alt "[config.name]"
            id "titulo_nome"
            add titulo_letreiro

        text _("Oito semanas para se virar no Rio"):
            style "titulo_apoio"
            id "titulo_apoio"
            size (33 if maior else 29)

    fixed:
        ypos 292
        ysize 760
        vbox:
            style_prefix ("titulo_maior" if maior else "titulo")
            id "titulo_opcoes"
            # No navegador, a borda esquerda é do botão ≡ da página (tools/web_retoma.py).
            xpos titulo_margem()
            yalign 0.42
            use navegacao_itens

    text "[config.version]":
        style "titulo_versao"
        id "titulo_versao"
        size (30 if maior else 24)
        # No navegador, o canto é do botão de tela cheia do itch.io: 38 pontos da página, num quadro de 960.
        xoffset (-100 if renpy.variant("web") else -28)


style titulo_apoio is text:
    font LETREIRO_FONTE
    italic True
    color "#fbf0d6"
    outlines [(2, "#04191f99", 0, 1)]
    pos (57, 228)

style titulo_versao is gui_text:
    color "#efe6cf"
    outlines [(2, "#04191f99", 0, 1)]
    align (1.0, 1.0)
    offset (-28, -18)

## O foco é a cor e uma pincelada como a do letreiro, embaixo da palavra.
style titulo_button is button:
    padding (10, 8, 10, 8)
    yminimum 60
    hover_foreground Transform("gui/titulo/pincelada.webp", xsize=1.0, ysize=9, yalign=1.0, yoffset=-3)

style titulo_button:
    variant "touch"
    yminimum 112
    hover_foreground Transform("gui/titulo/pincelada.webp", xsize=1.0, ysize=9, yalign=1.0, yoffset=-22)
    selected_foreground Transform("gui/titulo/pincelada.webp", xsize=1.0, ysize=9, yalign=1.0, yoffset=-22)

style titulo_button_text is text:
    font gui.interface_text_font
    color "#f6edd8"
    hover_color "#ffdc82"
    selected_color "#ffdc82"
    outlines [(2, "#04191fb0", 0, 1)]
    size 36
    yalign 0.5

style titulo_button_text:
    variant "touch"
    size 45

style titulo_maior_button is titulo_button
style titulo_maior_button_text is titulo_button_text

style titulo_maior_button:
    yminimum 68

style titulo_maior_button:
    variant "touch"
    yminimum 112
    hover_foreground Transform("gui/titulo/pincelada.webp", xsize=1.0, ysize=9, yalign=1.0, yoffset=-18)
    selected_foreground Transform("gui/titulo/pincelada.webp", xsize=1.0, ysize=9, yalign=1.0, yoffset=-18)

style titulo_maior_button_text:
    size 44

style titulo_maior_button_text:
    variant "touch"
    size 52


# Sobre e Ajuda dividem a moldura e a rolagem. O Histórico reserva espaço
# no mesmo painel para abrir as frases guardadas fora da lista.
screen game_menu(title):
    use menu_painel(title):
        viewport:
            style_prefix "nb"
            ysize 820
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            transclude


## Sobre. O conteúdo está em data/creditos.rpy.

screen about():
    tag menu
    default pagina = "jogo"
    $ tam = menu_tam()
    use menu_painel(_("Sobre")):
        hbox:
            spacing 8
            for chave, nome, _linhas in CREDITOS:
                textbutton nome:
                    style "painel_botao"
                    text_size tam
                    id ("sobre_" + chave)
                    selected pagina == chave
                    action SetScreenVariable("pagina", chave)
                    alt (__(nome) + ((__(", escolhido") + ". " + creditos_alt(chave)) if pagina == chave else ""))
        fixed:
            yfill False
            ysize 752
            vbox:
                id "sobre_conteudo"
                ypos 12
                spacing (18 if texto_maior_ativo() else 26)
                if pagina == "jogo":
                    text ("[config.name!t] [config.version] · " + (__("versão leve, no navegador") if renpy.variant("web") else __("versão completa"))) style "nb_secao" size (tam + 4)
                if pagina in ("jogo", "vozes"):
                    frame:
                        style "nb_cartao"
                        foreground Solid(gui.accent_color, xsize=8)
                        vbox:
                            spacing 6
                            text CREDITOS_BOSON[0] style "nb_texto" size (tam + 2) bold True
                            text CREDITOS_BOSON[1] style "nb_texto" size tam
                            if pagina == "vozes":
                                text CREDITOS_BOSON[2] style "nb_dica" size tam
                for rotulo, texto in creditos_linhas(pagina):
                    hbox:
                        spacing 30
                        text rotulo style "nb_texto" size tam bold True xsize 380 min_width 380
                        text texto style "nb_texto" size tam xsize 1250


## Salvar e Carregar ficam em scripts/mechanics/partidas.rpy.


## A tela de Preferências fica em scripts/mechanics/menus.rpy.


define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

screen history():
    tag menu
    predict False

    $ tam = menu_tam()
    use menu_painel(_("Histórico")):
        viewport:
            id "historico_lista"
            style_prefix "nb"
            ysize 730
            yinitial 1.0
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vbox:
                spacing 12
                if not _history_list:
                    text _("Nenhuma fala ainda.") style "nb_texto" size tam
                for i, h in enumerate(_history_list):
                    frame:
                        style "nb_cartao"
                        xsize 1632
                        padding (22, 18)
                        hbox:
                            id ("historico_linha_%d" % i)
                            spacing 22
                            if h.who:
                                text h.who:
                                    style "nb_texto"
                                    size tam
                                    bold True
                                    substitute False
                                    color destaque_cor(h.who_args.get("color") or gui.accent_color, "#1f2730")
                                    xsize 244
                                    min_width 244
                                    yalign 0.5
                            else:
                                null width 244

                            $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                            texto_destaque what:
                                style "nb_texto"
                                fundo "#1f2730"
                                substitute False
                                size tam
                                xsize (842 if h.who else 1322)
                                min_width 842
                                yalign 0.5

                            if h.who:
                                use livro_marca(h, tam)
                                $ gravacao = rw_voz_arquivo(h.voice.tlid, pedido=True) if h.voice else None
                                if gravacao:
                                    textbutton _("Repetir"):
                                        id ("historico_repetir_%d" % i)
                                        style "painel_botao"
                                        text_size tam
                                        padding (20, 8)
                                        yalign 0.5
                                        alt (__("Repetir fala") + ". " + renpy.filter_text_tags(h.who, allow=[]) + ": " + livro_trecho(_livro_texto(h)))
                                        action Play("voice", gravacao)

        if rw_falas_marcadas:
            textbutton _("Ver minhas frases"):
                style "painel_principal"
                text_size tam
                id "historico_frases"
                action [Function(livro_abrir_no_notebook), ShowMenu("notebook_registros")]


## Ajuda

screen help():
    tag menu
    default device = "keyboard"
    $ tam = menu_tam()
    use menu_painel(_("Ajuda")):
        hbox:
            spacing 8
            for chave, nome in (("keyboard", _("Teclado")), ("mouse", _("Mouse")), ("gamepad", _("Controle"))):
                if chave != "gamepad" or GamepadExists():
                    textbutton nome:
                        style "painel_botao"
                        text_size tam
                        id ("ajuda_" + chave)
                        selected device == chave
                        action SetScreenVariable("device", chave)
        viewport:
            style_prefix "nb"
            ysize 720
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_keyboard_focus True
            vbox:
                spacing 16
                if device == "keyboard":
                    use keyboard_help
                elif device == "mouse":
                    use mouse_help
                elif device == "gamepad":
                    use gamepad_help


screen ajuda_linha(tecla, descricao):
    hbox:
        spacing 28
        text tecla style "nb_secao" size menu_tam() xsize 480 min_width 480 textalign 1.0
        text descricao style "nb_texto" size menu_tam() xmaximum 1100


screen keyboard_help():
    use ajuda_linha(_("Enter"), _("Avança a fala ou confirma a escolha."))
    use ajuda_linha(_("Espaço"), _("Avança a fala sem escolher uma opção."))
    use ajuda_linha(_("Setas"), _("Movem o foco entre os controles."))
    use ajuda_linha(_("Esc"), _("Volta ou abre o menu do jogo."))
    use ajuda_linha(_("Ctrl"), _("Pula as falas enquanto você segura a tecla."))
    use ajuda_linha(_("Tab"), _("Liga ou desliga o avanço rápido das falas."))
    use ajuda_linha(_("Page Up"), _("Volta às falas anteriores."))
    use ajuda_linha(_("Page Down"), _("Avança pelas falas já vistas."))
    use ajuda_linha("H", _("Oculta ou mostra a interface."))
    use ajuda_linha("S", _("Faz uma captura de tela."))
    use ajuda_linha("V", _("Liga ou desliga a {a=https://www.renpy.org/l/voicing}leitura em voz alta{/a}."))
    use ajuda_linha("Shift+A", _("Abre o menu de acessibilidade."))


screen mouse_help():
    use ajuda_linha(_("Botão esquerdo"), _("Avança a fala ou confirma a escolha."))
    use ajuda_linha(_("Botão do meio"), _("Oculta ou mostra a interface."))
    use ajuda_linha(_("Botão direito"), _("Volta ou abre o menu do jogo."))
    use ajuda_linha(_("Roda para cima"), _("Volta às falas anteriores."))
    use ajuda_linha(_("Roda para baixo"), _("Avança pelas falas já vistas."))


screen gamepad_help():
    use ajuda_linha(_("Gatilho direito\nA ou botão inferior"), _("Avança a fala ou confirma a escolha."))
    use ajuda_linha(_("Gatilho ou botão\nsuperior esquerdo"), _("Volta às falas anteriores."))
    use ajuda_linha(_("Botão superior direito"), _("Avança pelas falas já vistas."))
    use ajuda_linha(_("Direcional e analógicos"), _("Movem o foco entre os controles."))
    use ajuda_linha(_("Start, Guia, B ou botão direito"), _("Volta ou abre o menu do jogo."))
    use ajuda_linha(_("Y ou botão superior"), _("Oculta ou mostra a interface."))

    textbutton _("Calibrar") style "painel_botao" text_size menu_tam() action GamepadCalibrate()


## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

init python:
    # Mensagens do SDK em salvar, carregar e sair; as demais seguem como vêm.
    CONFIRMACOES_PT = {
        layout.ARE_YOU_SURE: _("Tem certeza?"),
        layout.DELETE_SAVE: _("Apagar este salvamento? Não será possível recuperá-lo."),
        layout.OVERWRITE_SAVE: _("Substituir o salvamento deste espaço?"),
        layout.LOADING: _("Ao carregar, o progresso que não foi salvo se perde.\nDeseja continuar?"),
        layout.QUIT: _("Deseja sair do jogo?"),
        layout.MAIN_MENU: _("Ao voltar ao menu principal, o progresso que não foi salvo se perde.\nDeseja continuar?"),
    }

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    add PAINEL_VEU
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 760
        vbox:
            xfill True
            spacing 32
            text _(CONFIRMACOES_PT.get(message, message)):
                style "nb_texto"
                size menu_tam()
                textalign 0.5
                xalign 0.5
                layout "subtitle"
            hbox:
                xalign 0.5
                spacing 24
                textbutton _("Sim") style "painel_botao" text_size menu_tam() xminimum 220 text_xalign 0.5 action yes_action
                textbutton _("Não") style "painel_botao" text_size menu_tam() xminimum 220 text_xalign 0.5 default_focus True action no_action

    key "game_menu" action no_action


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Pulando")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    # O centro deixa livres a mochila/progresso à esquerda e o relógio à direita.
    xalign 0.5
    ypos 152
    xmaximum 960
    background Solid("#15363df2")
    padding (26, 16)

style notify_text:
    properties gui.text_properties("notify")
    color "#fff6df"
    size 26
    textalign 0.5
    xmaximum 908


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Bubble screen ###############################################################
##
## The bubble screen is used to display dialogue to the player when using speech
## bubbles. The bubble screen takes the same parameters as the say screen, must
## create a displayable with the id of "what", and can create displayables with
## the "namebox", "who", and "window" ids.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Mobile Variants
################################################################################

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu and not renpy.get_screen("im_transicao") and not renpy.get_screen("im_deslocamento") and not sala_modal_por_cima(ignorar=()):

        $ com_camera = foto_disponivel()
        $ motivo = foto_bloqueio() if com_camera else None
        add Solid("#142b30ed") yalign 1.0 xsize config.screen_width ysize altura_rodape()

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Voltar") action Rollback()
            textbutton _("Pular") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()
            if com_camera:
                key "K_c" action Function(foto_abrir)
                textbutton (_("Câmera  C") if not motivo else __(FOTO_MOTIVOS[motivo])) action Function(foto_abrir)
                if motivo and renpy.has_screen("app_notas"):
                    textbutton _("Abrir Notas") action Call("celular_abrir", "notas")


style quick_button:
    variant "touch"
    padding (32, 0)
    yminimum 112

style quick_button_text:
    variant "touch"
    size 34
    yalign 0.5

style window:
    variant "small"
    background "gui/phone/textbox.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"


init -1 python:
    config.overlay_screens.append("top_right_clock")

# O Ren'Py acrescenta esta palavra à leitura de botões selecionados sem texto alternativo próprio.
translate None strings:
    old "selected"
    new "selecionado"
