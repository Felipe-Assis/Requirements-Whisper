# O bilhete da mesa, igual nas três rotas: dois avisos num papel, para quem ficar com ela.
init python:
    def bilhete_alt(aviso, texto, escolhidos):
        lugar = "" if aviso not in escolhidos else __("Primeiro aviso. ") if escolhidos[0] == aviso else __("Segundo aviso. ")
        return lugar + renpy.substitute(__(texto))

screen bilhete_da_mesa(prefixo, avisos, escolhidos, marcar, sem_papel=False):
    $ tam = 32 if texto_maior_ativo() else 27
    $ textos = dict(avisos)
    if sem_papel:
        key "game_menu" action Return(False)
    add Solid("#05080bb8")
    frame:
        style "nb_painel"
        pos (90, 110)
        xsize 1080
        padding (44, 34)
        vbox:
            spacing 16
            text _("Para quem chegar na segunda") style "nb_titulo"
            text _("Escolha dois avisos. O primeiro fica em cima.") style "nb_dica" size tam
            for i, (aviso, texto) in enumerate(avisos):
                textbutton texto:
                    id (prefixo + aviso)
                    style "painel_botao"
                    xfill True
                    text_size tam
                    text_xmaximum 900
                    selected (aviso in escolhidos)
                    sensitive (aviso in escolhidos or len(escolhidos) < 2)
                    default_focus (i == 0)
                    action Function(ui_manter_tela, marcar, aviso)
                    alt bilhete_alt(aviso, texto, escolhidos)
    fixed:
        pos (1250, 110)
        xysize (580, 660)
        at Transform(rotate=2.0, rotate_pad=False)
        frame:
            background pal_caixa("#fffcf4", "#5e5444", 3)
            padding (34, 34)
            xysize (580, 660)
            vbox:
                spacing 24
                text _("Oi! Esta mesa era minha.") style "nb_documento_titulo" size (tam + 5)
                for aviso in escolhidos:
                    text textos[aviso] style "nb_documento_texto" size tam xmaximum 510
    hbox:
        pos (1250, 850)
        spacing 20
        textbutton _("Colar no monitor"):
            id (prefixo + "colar")
            style "painel_principal"
            text_size (tam + 3)
            sensitive (len(escolhidos) == 2)
            action Return(True if sem_papel else list(escolhidos))
        if sem_papel:
            textbutton _("Sem papel"):
                id (prefixo + "sem")
                style "painel_botao"
                text_size tam
                yalign 0.5
                action Return(False)
