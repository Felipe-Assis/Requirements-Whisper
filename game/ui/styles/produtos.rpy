# O notebook mantém navegação e foco; cada produto tem sua própria superfície.
#
# Em qualquer botão: ✓ é o que está escolhido; contorno grosso e ▶ é onde está o foco. O texto fica
# centrado e o botão cresce para receber o ✓. Um padding novo apaga o do estado escolhido: quem
# troca o de um *_botao declara os dois, como em padding (18, 10) e selected_padding (46, 10, 16, 10).
# O mesmo vale para background e color: quem troca um deles declara também o insensitive_.
#
# Peças de cada produto (T01 e G09), com rota em "startup", "saude" ou "corporativo":
#   use produto_assinatura(rota, subtitulo)            faixa do alto na cor da empresa
#   use produto_destaque(rota, rotulo, valor)          etiqueta de preço, ficha ou cartão de cobre
#   use produto_linha(rota, icone, atual, ponta): ...  uma linha da lista; no Compasso, linha do tempo
#   style (produto_prefixo(rota) + "_principal")       a ação principal da tela do produto
# Peças das bancadas e dos menus, sobre o painel escuro:
#   use painel_passos([_("..."), ...], atual)          os passos, com o de agora marcado
#   style "painel_botao" e "painel_principal"          botão comum e próximo passo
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
    hover_background pal_caixa("#ffffff", "#5b3bc4", 5)
    selected_background Solid("#c9f27a")
    selected_hover_background pal_caixa("#c9f27a", "#5b3bc4", 5)
    insensitive_background Solid("#e6e1ef")
    hover_foreground rw_marcas("#5b3bc4", foco=True)
    selected_foreground rw_marcas("#241b3d", marcado=True)
    selected_hover_foreground rw_marcas("#5b3bc4", foco=True, marcado=True)
    padding (18, 14)
    selected_padding (46, 14, 16, 14)

style miudo_botao_text is nb_botao_text:
    color "#241b3d"
    hover_color "#241b3d"
    selected_color "#241b3d"
    selected_hover_color "#241b3d"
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
    hover_background pal_caixa("#ffffff", "#42283f", 5)
    selected_background Solid("#e7c5b4")
    selected_hover_background pal_caixa("#e7c5b4", "#42283f", 5)
    insensitive_background Solid("#ded7dd")
    hover_foreground rw_marcas("#42283f", foco=True)
    selected_foreground rw_marcas("#29232c", marcado=True, x=12)
    selected_hover_foreground rw_marcas("#42283f", foco=True, marcado=True, x=12)
    padding (16, 12)
    selected_padding (44, 12, 14, 12)

style compasso_botao_text is nb_botao_text:
    color "#29232c"
    hover_color "#29232c"
    selected_color "#29232c"
    selected_hover_color "#29232c"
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
    hover_background pal_caixa("#ffffff", "#2563eb", 5)
    selected_background Solid("#d6e4fb")
    selected_hover_background pal_caixa("#d6e4fb", "#2563eb", 5)
    insensitive_background Solid("#dbe0e7")
    hover_foreground rw_marcas("#2563eb", foco=True)
    selected_foreground rw_marcas("#203044", marcado=True)
    selected_hover_foreground rw_marcas("#2563eb", foco=True, marcado=True)
    padding (18, 14)
    selected_padding (46, 14, 16, 14)

style byebyefumo_botao_text is nb_botao_text:
    color "#203044"
    hover_color "#203044"
    selected_color "#203044"
    selected_hover_color "#203044"
    insensitive_color "#52647a"

style produto_subtitulo is text:
    font gui.interface_text_font
    color "#ffffff"

# Três botões de outras telas que trocam o padding: aqui só o espaço do ✓. Quem for mexer nessas
# telas pode levar estes ajustes para lá.
style co_farol_linha:
    selected_padding (44, 10, 14, 10)

style st_fluxo_botao:
    selected_padding (46, 10, 16, 10)

style sa_evo_nb_linha:
    padding (16, 6, 8, 6)
    selected_padding (44, 6, 4, 6)
    selected_hover_background pal_caixa("#d6e4fb", "#2563eb", 5)

init -1 python:
    PRODUTO_PREFIXOS = {"startup": "miudo", "corporativo": "compasso", "saude": "byebyefumo"}

    def produto_prefixo(rota):
        return PRODUTO_PREFIXOS[rota]

    def compasso_trilho(ponta):
        """Fio de cobre atrás dos ícones. Na primeira e na última linha ele para no ícone."""
        inicio, altura = {"primeira": (0.5, 0.5), "ultima": (0.0, 0.5)}.get(ponta, (0.0, 1.0))
        return Fixed(Solid("#a85532", xpos=28, xsize=5, ypos=inicio, ysize=altura))

# Ação principal: cheia, na cor da empresa.
style produto_principal is button:
    padding (32, 16, 32, 16)
    hover_foreground rw_marcas("#ffffff", foco=True)

style produto_principal_text is text:
    font gui.interface_text_font
    color "#ffffff"
    bold True
    size 28
    xalign 0.5

style miudo_principal is produto_principal:
    background rw_placa("#5b3bc4")
    hover_background rw_placa("#36217f", "#c9f27a", foco=True)
    insensitive_background rw_placa("#e6e1ef")

style miudo_principal_text is produto_principal_text:
    insensitive_color "#66577d"

style byebyefumo_principal is produto_principal:
    background rw_placa("#2563eb")
    hover_background rw_placa("#173b74", "#d6e4fb", foco=True)
    insensitive_background rw_placa("#dbe0e7")

style byebyefumo_principal_text is produto_principal_text:
    insensitive_color "#52647a"

style compasso_principal is produto_principal:
    background Solid("#42283f")
    hover_background pal_caixa("#29232c", "#e7c5b4", 5)
    insensitive_background Solid("#ded7dd")

style compasso_principal_text is produto_principal_text:
    insensitive_color "#655164"

# Botão só de ícone, no fim da linha (a lixeira do GranaGo). Precisa de alt.
style miudo_icone_botao is button:
    padding (9, 9)
    background None
    hover_background rw_placa("#c9f27a", "#5b3bc4", foco=True)

style miudo_linha is frame:
    background rw_placa("#ffffff", "#c9f27a")
    padding (14, 11)
    xfill True

style miudo_linha_atual is miudo_linha:
    background rw_placa("#ffffff", "#5b3bc4")

style byebyefumo_linha is frame:
    background Fixed(Solid("#ffffff"), Solid("#c5d2e4", ysize=2, yalign=1.0))
    padding (14, 13)
    xfill True

style byebyefumo_linha_atual is byebyefumo_linha:
    background Fixed(Solid("#eaf1fd"), Solid("#2563eb", xsize=6), Solid("#c5d2e4", ysize=2, yalign=1.0))

style compasso_linha is frame:
    background None
    padding (0, 13, 8, 13)
    xfill True

style painel_botao is nb_botao:
    selected_background Solid("#285a85")
    hover_background pal_caixa("#101820", "#99ccff", 5)
    selected_hover_background pal_caixa("#285a85", "#ffffff", 5)
    hover_foreground rw_marcas("#99ccff", foco=True)
    selected_foreground rw_marcas("#ffffff", marcado=True, x=22)
    selected_hover_foreground rw_marcas("#ffffff", foco=True, marcado=True, x=22)
    padding (26, 15)
    selected_padding (56, 15, 24, 15)

style painel_botao_text is nb_botao_text:
    hover_color "#ffffff"
    selected_color "#ffffff"
    selected_hover_color "#ffffff"
    insensitive_color "#a4adb7"

style painel_principal is painel_botao:
    background Solid("#99ccff")
    hover_background pal_caixa("#ffffff", "#285a85", 6)
    insensitive_background Solid("#2a333d")
    hover_foreground rw_marcas("#285a85", foco=True)

style painel_principal_text is painel_botao_text:
    color "#101820"
    hover_color "#101820"
    insensitive_color "#a4adb7"
    bold True

style painel_passo is frame:
    background Solid("#1f2730")
    padding (20, 12)

style painel_passo_atual is painel_passo:
    background Solid("#285a85")

# Texto nativo preserva acentos e legibilidade; só o símbolo é uma imagem.
screen produto_assinatura(rota, subtitulo=None, tam=28, fonte=gui.interface_text_font):
    $ prefixo = produto_prefixo(rota)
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
                text nome style (prefixo + "_marca") font fonte size (tam + 6 if rota == "startup" else tam + 2)
                if subtitulo:
                    text subtitulo style "produto_subtitulo" font fonte size (tam - 6)

screen produto_destaque(rota, rotulo, valor, tam=28, fonte=gui.interface_text_font):
    if rota == "startup":
        frame:
            background Fixed(
                Frame(Transform("gui/icones/etiqueta.svg", matrixcolor=TintMatrix("#c9f27a")), 38, 20, 20, 20),
                Transform("gui/icones/placa.svg", matrixcolor=TintMatrix("#f7f5ff"), xysize=(18, 18), xpos=27, yalign=0.5))
            padding (62, 18, 24, 18)
            xfill True
            vbox:
                text rotulo style "miudo_texto" font fonte size (tam - 4)
                text valor style "miudo_texto" font fonte size (tam + 18) bold True
    elif rota == "saude":
        vbox:
            frame:
                background Fixed(rw_placa("#d6e4fb"), Solid("#d6e4fb", ysize=20, yalign=1.0))
                padding (22, 6, 30, 2)
                text _("Ficha") style "byebyefumo_titulo" font fonte size (tam - 4) bold False
            frame:
                background Solid("#d6e4fb")
                padding (22, 14)
                xfill True
                vbox:
                    text rotulo style "byebyefumo_titulo" font fonte size (tam - 4) bold False
                    text valor style "byebyefumo_titulo" font fonte size (tam + 18)
    else:
        frame:
            background pal_caixa("#e7c5b4", barra="#a85532", barra_larg=12)
            padding (30, 16, 22, 16)
            xfill True
            vbox:
                text rotulo style "compasso_titulo" font fonte size (tam - 4) bold False
                text valor style "compasso_titulo" font fonte size (tam + 18)

# O conteúdo da linha vem no bloco do use. ponta: "primeira", "ultima" ou None.
screen produto_linha(rota, icone, atual=False, ponta=None):
    $ fundo, traco = {"startup": ("#c9f27a", "#241b3d"), "saude": ("#d6e4fb", "#173b74"),
                      "corporativo": ("#a85532", "#ffffff") if atual else ("#e7c5b4", "#42283f")}[rota]
    frame:
        if rota == "corporativo":
            style "compasso_linha"
            background compasso_trilho(ponta)
        else:
            style (produto_prefixo(rota) + ("_linha_atual" if atual else "_linha"))
        hbox:
            spacing 16
            fixed:
                xysize (60, 60)
                yalign 0.5
                if rota == "corporativo":
                    add Transform("gui/icones/circulo.svg", matrixcolor=TintMatrix("#a85532"), xysize=(60, 60))
                    add Transform("gui/icones/circulo.svg", matrixcolor=TintMatrix(fundo), xysize=(52, 52), align=(0.5, 0.5))
                else:
                    add rw_placa(fundo)
                add rw_icone(icone, traco, 38, align=(0.5, 0.5))
            transclude

# Passos da bancada. O de agora é azul, em negrito, com ▶; o que já passou tem ✓.
screen painel_passos(passos, atual=0, tam=26):
    hbox:
        spacing 10
        box_wrap True
        box_wrap_spacing 8
        for i, passo in enumerate(passos):
            frame:
                style ("painel_passo_atual" if i == atual else "painel_passo")
                hbox:
                    spacing 12
                    if i == atual:
                        add rw_icone("foco", "#ffffff", 16, yalign=0.5)
                    elif i < atual:
                        add rw_icone("visto", "#99ccff", 20, yalign=0.5)
                    text "[i + 1]. [passo!t]":
                        style "nb_texto"
                        size tam
                        bold (i == atual)
                        color ("#ffffff" if i == atual else "#c0c8d0")
