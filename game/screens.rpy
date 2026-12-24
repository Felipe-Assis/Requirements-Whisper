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

    def altura_caixa_fala(maior):
        if not maior:
            return gui.textbox_height
        return 440 if renpy.variant("small") else 390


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

    window:
        id "window"
        xfill False
        xsize 1840
        yoffset -42
        ysize altura_caixa_fala(maior)
        background moldura_dialogo(altura_caixa_fala(maior))

        if retrato:
            add Transform(retrato, xysize=(220, 220), fit="contain"):
                id "retrato_remoto_fala"
                xpos 60
                yalign 0.5

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                xpos inicio_texto
                ypos 26
                background None
                padding (0, 0)
                text who id "who" size (40 if maior else 34)

        texto_destaque what:
            id "what"
            xpos inicio_texto
            ypos (92 if who is not None else 48)
            xsize (1320 if retrato else 1480)
            size (tamanho_texto_maior(gui.text_size, 42) if maior else gui.text_size)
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
        xsize CHOICE_SELO_LARGURA[maior]
        yalign 0.5
        hbox:
            spacing 8
            add Solid(selo["cor"]) xsize 5 ysize (34 if maior else 28) yalign 0.5
            text selo["icone"] style "choice_selo_text" color selo["cor"] size (30 if maior else 24) yalign 0.5
            text selo["rotulo"] style "choice_selo_text" color selo["cor"] size (24 if maior else 20) yalign 0.5

screen choice(items, tipo=None, questao=None, coluna=None):
    style_prefix "choice"

    $ maior = texto_maior_ativo()
    $ altura_fala = altura_caixa_fala(maior) + 42
    $ base = config.screen_height - (altura_fala + 10 if renpy.get_screen("say") else 60)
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
        ymaximum (base - 30)
        mousewheel True
        draggable True
        pagekeys True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"

        vbox:
            ypos 0
            yanchor 0.0
            spacing (6 if coluna else gui.choice_spacing)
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
                        action [Function(aprendizagem_submeter, questao), i.action]
                        alt (__(MENU_TIPOS[t]["nome"]) + ": " + renpy.filter_text_tags(__(i.caption), allow=[]) + (_(" · Solução possível") if orientada and i in menu_ajudas(items) else ""))
                        selected orientada and i in menu_ajudas(items)
                        hbox:
                            spacing 12
                            use choice_selo(t, maior)
                            fixed:
                                xsize CHOICE_TEXTO_LARGURA[maior]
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
                            size (tamanho_texto_maior(gui.choice_button_text_size, 42) if maior else gui.choice_button_text_size)
                            xalign 0.5
                            text_align 0.5
            if orientada and menu_ajudas(items):
                frame:
                    style "nb_documento"
                    xsize 1300
                    padding (24, 18)
                    vbox:
                        style "vbox"
                        ypos 0
                        yanchor 0.0
                        spacing 12
                        text _("Orientação · compare antes de escolher") style "nb_documento_titulo" size (34 if maior else 28)
                        for ajuda in menu_ajudas(items):
                            text ajuda.kwargs.get("orientacao", _("Compare o efeito desta alternativa com o pedido.")) style "nb_documento_texto" size (32 if maior else 27) xmaximum 1200
                        text _("O apoio fica registrado nesta questão. Escolha uma alternativa para confirmar; você pode seguir outro caminho.") style "nb_documento_meta" size (28 if maior else 24) xmaximum 1200

    if menu_ajudas(items):
        textbutton _("Ver uma orientação"):
            style "doc_botao"
            text_size (34 if maior else 28)
            xsize 410
            xpos (config.screen_width - 30)
            xanchor 1.0
            ypos (config.screen_height - altura_fala - 90)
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
            textbutton _("Salvar rápido") action QuickSave()
            textbutton _("Carregar rápido") action QuickLoad()
            textbutton _("Preferências") action ShowMenu('preferences')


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

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Começar") action Start()

        else:

            textbutton _("Histórico") action ShowMenu("history")

            textbutton _("Salvar") action ShowMenu("save")

        textbutton _("Carregar") action ShowMenu("load")

        textbutton _("Preferências") action ShowMenu("preferences")

        ## Só depois do primeiro final, para não anunciar nada a quem está começando.
        if main_menu and finais_album_total()[0]:

            textbutton _("Finais vistos") action Show("finais_album")

        if _in_replay:

            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Menu principal") action MainMenu()

        textbutton _("Sobre") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Help isn't necessary or relevant to mobile devices.
            textbutton _("Ajuda") action ShowMenu("help")

        if renpy.variant("pc"):

            ## The quit button is banned on iOS and unnecessary on Android and
            ## Web.
            textbutton _("Sair") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    add gui.main_menu_background:
        xalign 0.5
        yalign 0.5
        fit "cover"

    ## This empty frame darkens the main menu.
    frame:
        style "main_menu_frame"

    ## The use statement includes another screen inside this one. The actual
    ## contents of the main menu are in the navigation screen.
    use navigation

    if gui.show_name:

        frame:
            xalign 1.0
            yalign 1.0
            xoffset -30
            yoffset -30
            padding (24, 16)
            background Solid("#0f1a22ed")

            vbox:
                xmaximum 1020
                xalign 1.0

                text "[config.name!t]":
                    style "main_menu_title"
                    size 56
                    color "#f2efe6"

                text "[config.version]":
                    style "main_menu_version"
                    color "#b9c6cd"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Voltar"):
        style "return_button"
        id "menu_voltar"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

# Voltar com contorno: a saída dos menus se reconhece sem ler a lista inteira.
style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45
    background pal_caixa("#0f1a1e", PAL["contorno_voltar"], 2)
    hover_background pal_caixa("#0f1a1e", PAL["latao"], 4)
    padding (24, 8, 24, 8)

style return_button_text:
    color PAL["papel_texto"]
    hover_color PAL["latao_claro"]


## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            ## gui.about is usually set in options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Salvar"))


screen load():

    tag menu

    use file_slots(_("Carregar"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Página {}"), auto=_("Salvamentos automáticos"), quick=_("Salvamentos rápidos"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        id ("slot_" + str(slot))
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        # Data numérica: o SDK escreveria dia e mês em inglês.
                        text FileTime(slot, format=_("{#file_time}%d/%m/%Y, %H:%M"), empty=_("Espaço vazio")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}Automáticos") action FilePage("auto") id "pagina_automaticos"

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Rápidos") action FilePage("quick") id "pagina_rapidos"

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Enviar ao Ren'Py Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Baixar do Ren'Py Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Preferências"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Tela")
                        textbutton _("Janela") action Preference("display", "window")
                        textbutton _("Tela cheia") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Pular")
                    textbutton _("Texto não lido") action Preference("skip", "toggle")
                    textbutton _("Após escolhas") action Preference("after choices", "toggle")

                vbox:
                    style_prefix "radio"
                    label _("Idioma")
                    textbutton _("Português") action Language(None)
                    textbutton _("English (parcial)") action Language("english")
                    text _("As três rotas ainda não foram revisadas em inglês.") size 22 xmaximum 410

                vbox:
                    style_prefix "check"
                    label _("Salvamento")
                    textbutton (_("Salvamento automático ligado") if persistent.autosave_marcos else _("Salvamento automático desligado")):
                        id "pref_autosave_marcos"
                        action ToggleField(persistent, "autosave_marcos")
                    text _("Guarda conquistas e semanas concluídas na página Automáticos.") size 22 xmaximum 420

                ## Acessibilidade: o estado vem escrito no botão, não só na cor.
                ## A explicação fica ao lado dos botões, visível sem rolar.
                vbox:
                    style_prefix "check"
                    xsize 1300
                    label _("Acessibilidade")
                    hbox:
                        spacing 40
                        vbox:
                            xsize 520
                            textbutton (_("Texto maior: sim") if persistent.texto_maior else _("Texto maior: não")):
                                id "pref_texto_maior"
                                action ToggleField(persistent, "texto_maior")
                            textbutton (_("Texto instantâneo: sim") if _preferences.text_cps == 0 else _("Texto instantâneo: não")):
                                id "pref_texto_instantaneo"
                                selected (_preferences.text_cps == 0)
                                action If(_preferences.text_cps == 0, Preference("text speed", 40), Preference("text speed", 0))
                            textbutton (_("Transições: desligadas") if _preferences.transitions == 0 else _("Transições: ligadas")):
                                id "pref_sem_transicoes"
                                action InvertSelected(Preference("transitions", "toggle"))
                            textbutton (_("Destacar quem fala: sim") if persistent.fala_destaque else _("Destacar quem fala: não")):
                                id "pref_fala_destaque"
                                action ToggleField(persistent, "fala_destaque")
                            textbutton (_("Destacar nomes e lugares: sim") if persistent.destaque_nomes else _("Destacar nomes e lugares: não")):
                                id "pref_destaque_nomes"
                                action ToggleField(persistent, "destaque_nomes")
                            textbutton (_("Movimento dos personagens: sim") if persistent.vida_movimento else _("Movimento dos personagens: não")):
                                id "pref_vida_movimento"
                                action ToggleField(persistent, "vida_movimento")
                            if renpy.has_screen("vn_emote_preferencia"):
                                use expression "vn_emote_preferencia"
                            if renpy.has_screen("tutorial_rever_botao"):
                                use expression "tutorial_rever_botao"
                        text _("Texto maior aumenta falas, nomes, escolhas, histórico e as telas de atividades. Sem transições desliga as transições do Ren'Py; algumas animações das cenas podem continuar. Destacar quem fala escurece um pouco quem está em silêncio. Movimento dos personagens liga a respiração e a câmera; vale a partir do próximo personagem que entrar em cena. Teclado: setas movem o foco, Enter confirma, Esc abre e fecha menus."):
                            size 24
                            color "#cccccc"
                            xsize 700
                            yalign 0.0

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Velocidade do texto")

                    bar value Preference("text speed")

                    label _("Tempo do avanço automático")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Volume da música")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Volume dos efeitos")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Testar") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Volume da voz")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Testar") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Silenciar tudo"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"



style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    ## Texto maior: cada fala ocupa a altura que precisar (viewport em vez de
    ## vpgrid com altura fixa).
    $ maior = texto_maior_ativo()

    use game_menu(_("Histórico"), scroll=("vpgrid" if gui.history_height and not maior else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:
                ysize (None if maior else gui.history_height)

                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False
                        text_size (tamanho_texto_maior(gui.label_text_size, 44) if maior else gui.label_text_size)

                        ## Take the color of the who text from the Character, if
                        ## set.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                texto_destaque what:
                    substitute False
                    size (tamanho_texto_maior(gui.interface_text_size, 40) if maior else gui.interface_text_size)

        if not _history_list:
            label _("Nenhuma fala ainda.")


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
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

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(CONFIRMACOES_PT.get(message, message)):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Sim") action yes_action
                textbutton _("Não") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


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

style pref_vbox:
    variant "medium"
    xsize 675

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu and not renpy.get_screen("im_transicao") and not renpy.get_screen("im_deslocamento"):

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Voltar") action Rollback()
            textbutton _("Pular") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style pref_vbox:
    variant "small"
    xsize 600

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

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900


init -1 python:
    config.overlay_screens.append("top_right_clock")
