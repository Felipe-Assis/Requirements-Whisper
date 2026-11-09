init python:
    INTERIOR_OBJETOS = {
        "saude_ficha": {"arquivo": "images/evolucao/interiores/saude_prancheta.png", "recorte": (140, 55, 1885, 625), "tamanho": (260, 86), "pos": (490, 746)},
        "trocado_roteiro": {"arquivo": "images/evolucao/interiores/trocado_pasta_recibo.png", "recorte": (105, 133, 1940, 505), "tamanho": (240, 63), "pos": (460, 680)},
        "farol_atendimento": {"arquivo": "images/evolucao/interiores/farol_terminal.png", "recorte": (178, 169, 1145, 712), "tamanho": (160, 100), "pos": (80, 695)},
    }

    def interior_objeto_imagem(evidencia, foco=False):
        objeto = INTERIOR_OBJETOS[evidencia]
        noite = store.game_hour >= 18 or store.game_hour < 6
        luz = (-0.12 if noite else 0.0) + (0.16 if foco else 0.0)
        return Transform(objeto["arquivo"], crop=objeto["recorte"], xysize=objeto["tamanho"], matrixcolor=BrightnessMatrix(luz))

label interior_examinar(evidencia):
    if evidencia not in INTERIOR_EVIDENCIAS or INTERIOR_EVIDENCIAS[evidencia]["rota"] != current_route():
        return
    window hide
    call screen interior_observar(evidencia)
    if _return == "anotar":
        if interior_anotar(evidencia):
            $ renpy.notify(_("Observação guardada no notebook · Documentos"))
    window auto
    return

screen interior_observar(evidencia):
    modal True
    zorder 130
    default aberto = False
    default foco = False
    $ dado = INTERIOR_EVIDENCIAS[evidencia]
    $ objeto = INTERIOR_OBJETOS[evidencia]
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action (SetScreenVariable("aberto", False) if aberto else Return("seguir"))
    key "K_RETURN" action (Return("anotar") if aberto else SetScreenVariable("aberto", True))
    key "K_KP_ENTER" action (Return("anotar") if aberto else SetScreenVariable("aberto", True))
    imagebutton:
        id "interior_objeto"
        pos objeto["pos"]
        idle interior_objeto_imagem(evidencia)
        hover interior_objeto_imagem(evidencia, True)
        focus_mask True
        hovered SetScreenVariable("foco", True)
        unhovered SetScreenVariable("foco", False)
        alt (_("Examinar {nome}").format(nome=dado["nome"]))
        action SetScreenVariable("aberto", True)
    if foco and not aberto:
        frame:
            pos (objeto["pos"][0], objeto["pos"][1] - 52)
            background Solid("#152e38df")
            padding (12, 7)
            text dado["nome"] size 24 color "#f4eee3"
    if not aberto:
        frame:
            align (0.5, 0.94)
            xsize 1100
            background Solid("#f4eee3f5")
            padding (26, 18)
            vbox:
                spacing 12
                text _("Antes de voltar ao mapa") style "nb_documento_titulo" size 34
                text _("Confira o material de demonstração e guarde sua observação.") style "nb_documento_texto" size tam
                hbox:
                    spacing 24
                    textbutton _("Examinar · Enter"):
                        id "interior_examinar"
                        style "nb_botao"
                        action SetScreenVariable("aberto", True)
                    textbutton _("Seguir sem anotar"):
                        id "interior_seguir"
                        style "nb_botao"
                        action Return("seguir")
    else:
        add Solid("#000000b0")
        frame:
            style "nb_painel"
            align (0.5, 0.5)
            xsize 1540 ysize 970
            vbox:
                spacing 18
                text dado["nome"] style "nb_titulo"
                viewport:
                    style_prefix "nb"
                    ysize 680
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    frame:
                        style "nb_documento"
                        xsize 1400
                        vbox:
                            spacing 18
                            text dado["titulo"] style "nb_documento_titulo"
                            text dado["origem"] style "nb_documento_meta"
                            text dado["corpo"] style "nb_documento_texto" size tam
                hbox:
                    spacing 24
                    textbutton (_("Anotação já guardada · voltar") if evidencia in interior_inspecoes else _("Guardar observação no notebook")):
                        id "interior_anotar"
                        style "nb_botao"
                        action Return("anotar")
                    textbutton _("Voltar ao objeto · Esc"):
                        id "interior_fechar_folha"
                        style "nb_botao"
                        action SetScreenVariable("aberto", False)
