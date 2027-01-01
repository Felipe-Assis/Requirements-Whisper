## Digitação por toque na versão web.
##
## No RenPyWeb com toque o SDK desenha a tela _touch_keyboard sempre que algum
## input está ativo. A grade original fica por cima do formulário, não tem
## acentos e o Enter dela não fecha o campo. Aqui:
## - a variante "touch" de _touch_keyboard substitui a grade por um teclado
##   opaco, preso à parte de baixo, com acentos e a tecla Concluir;
## - os formulários mostram o texto como um botão; tocar abre editor_toque,
##   que fica na metade de cima com Cancelar e Concluir sempre visíveis.
##   Fora do teclado virtual os formulários continuam com o input embutido.
## - na web com toque, renpy.input usa a tela input do jogo (screens.rpy) em
##   vez do campo HTML, que não tem como cancelar. No navegador sem toque o
##   campo HTML continua (teclado físico, acentos e colar do sistema).

init python:
    # As variantes já estão definidas no init; mesmo critério do teclado virtual.
    if renpy.variant("web") and renpy.variant("touch"):
        config.web_input = False

    def teclado_virtual_ativo():
        # Mesmo critério do SDK para mostrar _touch_keyboard (renpy/display/core.py).
        interface = getattr(renpy.game, "interface", None)
        if interface is not None and hasattr(interface, "touch_keyboard"):
            return bool(interface.touch_keyboard)
        return renpy.variant("touch") and renpy.variant("web")

    TECLADO_ACENTOS = list("áàâãéêíóôõú")
    TECLADO_LINHAS = {
        "letras": [list("qwertyuiop"), list("asdfghjklç"), list("zxcvbnm,.")],
        "simbolos": [list("1234567890"), list("-/:;()$&@\""), list(".,?!'%+=#*")],
    }

    def teclado_tecla(c, maiusc):
        return c.upper() if maiusc else c

    def teclado_input_texto():
        # Concluir na tela input: devolve o conteúdo atual do campo de renpy.input.
        campo = renpy.get_displayable("input", "input")
        return campo.content if campo is not None else ""


style teclado_painel is default:
    background Solid("#0d151cf5")
    padding (16, 14)

style teclado_tecla is button:
    background Solid("#2b3a46")
    hover_background Solid("#4f6b80")
    xsize 150
    ysize 84
    padding (0, 0)

style teclado_tecla_text is default:
    font gui.interface_text_font
    size 40
    color "#ffffff"
    xalign 0.5
    yalign 0.5
    textalign 0.5

style teclado_especial is teclado_tecla:
    background Solid("#1c2731")
    selected_background Solid("#c9a227")
    selected_hover_background Solid("#d8b84a")

style teclado_especial_text is teclado_tecla_text:
    size 32


## Substitui a grade do SDK só na variante de toque. Fica no rodapé e ocupa
## menos da metade da altura, de modo que o editor por cima continua visível.
screen _touch_keyboard():
    variant "touch"
    layer config.interface_layer
    zorder 1100
    default maiusc = False
    default simbolos = False
    $ linhas = TECLADO_LINHAS["simbolos" if simbolos else "letras"]

    frame:
        style "teclado_painel"
        xfill True
        yalign 1.0
        vbox:
            xalign 0.5
            spacing 8
            hbox:
                spacing 8
                for c in linhas[0]:
                    $ ch = teclado_tecla(c, maiusc)
                    textbutton ch style "teclado_tecla" id ("teclado_tecla_%d" % ord(c)) selected False action [_TouchKeyboardTextInput(ch), SetScreenVariable("maiusc", False)]
                textbutton _("Apagar") style "teclado_especial" xsize 240 id "teclado_apagar" action _TouchKeyboardBackspace()
            hbox:
                spacing 8
                for c in linhas[1]:
                    $ ch = teclado_tecla(c, maiusc)
                    textbutton ch style "teclado_tecla" id ("teclado_tecla_%d" % ord(c)) selected False action [_TouchKeyboardTextInput(ch), SetScreenVariable("maiusc", False)]
                if renpy.get_screen("editor_toque") and renpy.get_screen_variable("multilinha", screen="editor_toque"):
                    textbutton _("Nova linha") style "teclado_especial" xsize 240 id "teclado_nova_linha" action _TouchKeyboardTextInput("\n")
            hbox:
                spacing 8
                if simbolos:
                    null width 240
                else:
                    textbutton _("Maiúsc.") style "teclado_especial" xsize 240 id "teclado_maiusc" selected maiusc action ToggleScreenVariable("maiusc")
                for c in linhas[2]:
                    $ ch = teclado_tecla(c, maiusc)
                    textbutton ch style "teclado_tecla" id ("teclado_tecla_%d" % ord(c)) selected False action [_TouchKeyboardTextInput(ch), SetScreenVariable("maiusc", False)]
            hbox:
                spacing 8
                for c in TECLADO_ACENTOS:
                    $ ch = teclado_tecla(c, maiusc)
                    textbutton ch style "teclado_tecla" id ("teclado_tecla_%d" % ord(c)) selected False action [_TouchKeyboardTextInput(ch), SetScreenVariable("maiusc", False)]
            hbox:
                spacing 8
                textbutton (_("ABC") if simbolos else _("?123")) style "teclado_especial" xsize 240 id "teclado_simbolos" action ToggleScreenVariable("simbolos")
                textbutton _("Espaço") style "teclado_especial" xsize 960 id "teclado_espaco" action _TouchKeyboardTextInput(" ")
                textbutton _("Concluir") style "teclado_especial" xsize 420 id "teclado_concluir" action _TouchKeyboardReturn()


## Editor usado pelos formulários quando o teclado virtual está na tela.
## `alvo` é o InputValue do formulário; o texto só volta para ele em Concluir.
screen editor_toque(alvo, titulo, limite=400, excluir=None, multilinha=False):
    modal True
    zorder 1000
    default rascunho = alvo.get_text() or ""
    $ tam = (52 if texto_maior_ativo() else 46) if renpy.variant("small") else (40 if texto_maior_ativo() else 34)
    # O SDK só recolhe o teclado depois de desenhar o quadro e não redesenha:
    # as teclas ficariam no mapa de foco e o próximo toque naquela área iria
    # para uma tecla invisível. Fechar o teclado junto força o novo quadro.
    $ fechar = [Hide("_touch_keyboard"), Hide("editor_toque")]
    $ concluir = [Function(alvo.set_text, rascunho)] + fechar
    key "game_menu" action fechar

    add Solid("#05090ded")
    frame:
        style "nb_painel"
        xalign 0.5
        ypos 16
        xsize 1860
        padding (28, 20)
        vbox:
            spacing 12
            hbox:
                spacing 18
                text titulo style "nb_secao" size tam yalign 0.5 xsize 1240
                textbutton _("Cancelar"):
                    style "nb_botao"
                    text_size tam
                    id "editor_toque_cancelar"
                    action fechar
                textbutton _("Concluir"):
                    style "nb_botao"
                    text_size tam
                    id "editor_toque_concluir"
                    action concluir
            frame:
                background Solid("#f4f7f9")
                padding (16, 12)
                xfill True
                viewport:
                    # Campos curtos (nome) não precisam de uma folha inteira.
                    ysize ((tam + 40) if limite <= 40 else (300 if texto_maior_ativo() else 250))
                    yinitial 1.0
                    draggable True
                    mousewheel True
                    input:
                        id "editor_toque_input"
                        value ScreenVariableInputValue("rascunho")
                        length limite
                        exclude excluir
                        multiline multilinha
                        size tam
                        color "#14202a"
                        xmaximum 1760
                        action concluir
            text _("[len(rascunho)] / [limite] caracteres · Concluir guarda o texto; Cancelar mantém o anterior.") style "nb_dica" size (tam - 8)
