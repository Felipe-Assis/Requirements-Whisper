# O notebook mantém navegação e foco; cada produto tem sua própria superfície.
style miudo_documento is nb_documento:
    background Solid("#f7f5ff")
    padding (24, 22)

style miudo_cartao is miudo_documento:
    background Solid("#ffffff")
    padding (22, 16)

style miudo_texto is nb_documento_texto:
    color "#241b3d"

style miudo_titulo is nb_documento_titulo:
    color "#5b3bc4"

style miudo_meta is nb_documento_meta:
    color "#66577d"

style miudo_cabecalho is frame:
    background Solid("#5b3bc4")

style miudo_marca is text:
    font gui.interface_text_font
    color "#ffffff"
    bold True

style miudo_botao is nb_botao:
    background Solid("#f7f5ff")
    hover_background Solid("#5b3bc4")
    selected_background Solid("#c9f27a")
    selected_hover_background Solid("#5b3bc4")
    insensitive_background Solid("#e6e1ef")
    padding (18, 14)

style miudo_botao_text is nb_botao_text:
    color "#241b3d"
    hover_color "#ffffff"
    selected_color "#241b3d"
    selected_hover_color "#ffffff"
    insensitive_color "#66577d"

style compasso_documento is nb_documento:
    background Solid("#f4f1f4")
    padding (24, 22)

style compasso_texto is nb_documento_texto:
    color "#29232c"

style compasso_titulo is nb_documento_titulo:
    color "#42283f"

style compasso_meta is nb_documento_meta:
    color "#655164"

style compasso_cabecalho is frame:
    background Solid("#42283f")

style compasso_marca is text:
    font gui.interface_text_font
    color "#ffffff"
    bold True

style compasso_botao is nb_botao:
    background Solid("#f4f1f4")
    hover_background Solid("#42283f")
    selected_background Solid("#e7c5b4")
    selected_hover_background Solid("#42283f")
    insensitive_background Solid("#ded7dd")
    padding (16, 12)

style compasso_botao_text is nb_botao_text:
    color "#29232c"
    hover_color "#ffffff"
    selected_color "#29232c"
    selected_hover_color "#ffffff"
    insensitive_color "#655164"

style byebyefumo_documento is nb_documento:
    background Solid("#f3f6fa")
    padding (24, 22)

style byebyefumo_texto is nb_documento_texto:
    color "#203044"

style byebyefumo_titulo is nb_documento_titulo:
    color "#173b74"

style byebyefumo_meta is nb_documento_meta:
    color "#52647a"

style byebyefumo_cabecalho is frame:
    background Solid("#2563eb")

style byebyefumo_marca is text:
    font gui.interface_text_font
    color "#ffffff"
    bold True

style byebyefumo_botao is nb_botao:
    background Solid("#f3f6fa")
    hover_background Solid("#173b74")
    selected_background Solid("#d6e0ec")
    selected_hover_background Solid("#173b74")
    insensitive_background Solid("#dbe0e7")
    padding (18, 14)

style byebyefumo_botao_text is nb_botao_text:
    color "#203044"
    hover_color "#ffffff"
    selected_color "#203044"
    selected_hover_color "#ffffff"
    insensitive_color "#52647a"

style produto_subtitulo is text:
    font gui.interface_text_font
    color "#ffffff"

# Texto nativo preserva acentos e legibilidade; só o símbolo é uma imagem.
screen produto_assinatura(rota, subtitulo=None, tam=28):
    $ prefixo = {"startup": "miudo", "corporativo": "compasso", "saude": "byebyefumo"}[rota]
    $ nome = {"startup": "GranaGo", "corporativo": "COMPASSO", "saude": "ByeByeFumo"}[rota]
    $ simbolo = "granago" if rota == "startup" else prefixo
    frame:
        style (prefixo + "_cabecalho")
        padding (16, 10)
        xfill True
        hbox:
            spacing 14
            frame:
                background Solid("#ffffff")
                padding (4, 4)
                yalign 0.5
                add Transform("images/brands/" + simbolo + "_icon.png", xysize=(48, 48), fit="contain")
            vbox:
                spacing 2
                yalign 0.5
                text nome style (prefixo + "_marca") size (tam + 6 if rota == "startup" else tam + 2)
                if subtitulo:
                    text subtitulo style "produto_subtitulo" size (tam - 6)
