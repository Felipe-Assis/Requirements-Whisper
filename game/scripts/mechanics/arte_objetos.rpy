# Objetos têm escala e enquadramento próprios; os transforms dos NPCs continuam iguais.
init python:
    def moldura_dialogo(altura):
        return Composite((1840, altura),
            (0, 0), Solid("#192c32f5"),
            (0, 0), Frame(Crop((18, 77, 2138, 571),
                "images/evolucao/ui/dialogue_frame.png"), 38, 38))

    def memoria_registros():
        return [r for r in route_records() if r["id"] in store.registros][-2:]

transform objeto_detalhe:
    xalign 0.5
    yanchor 0.5
    ypos 360

transform notebook_na_mesa:
    # A base do laptop apoia no tampo, à direita da cadeira (quarto 1920×1080).
    xanchor 0.5
    yanchor 1.0
    xpos 1695
    ypos 595
    zoom 0.48

screen memoria_do_dia():
    zorder 8
    $ lembrancas = memoria_registros()
    if lembrancas:
        frame:
            pos (190, 210)
            xsize 660
            background Solid("#f5efdfed")
            padding (32, 26)
            vbox:
                spacing 16
                text _("CADERNO DE CAMPO") size 20 color "#486663"
                text _("O que levo de hoje") size 32 color "#193b42"
                for lembranca in lembrancas:
                    text ("• " + __(lembranca["title"])) size 26 color "#29434a"
                text _("Seus registros continuam no notebook da mochila.") size 20 color "#667473"
