# Objetos têm escala e enquadramento próprios; os transforms dos NPCs continuam iguais.
init python:
    def moldura_dialogo(altura):
        return Composite((1840, altura),
            (0, 0), Solid("#192c32f5"),
            (0, 0), Frame(Crop((18, 77, 2138, 571),
                "images/evolucao/ui/dialogue_frame.png"), 38, 38))

    def memoria_registros():
        return [r for r in route_records() if r["id"] in store.registros][-2:]

# No quarto, o móvel em primeiro plano começa em y=537: o celular, o mais alto,
# termina logo acima dele.
transform objeto_detalhe:
    xalign 0.5
    yanchor 0.5
    ypos 330

# Notebook apoiado numa superfície do cenário. As cenas continuam usando
# `show item notebook_aberto as notebook at notebook_na_mesa`; o transform troca
# o objeto genérico (vista frontal, que flutuava sobre o fundo) pelo recorte com
# base em perspectiva e sombra de contato, de manhã ou à noite. A ancoragem é a
# base do laptop sobre o tampo (1920×1080) e depende do fundo em cena: o quarto
# é o padrão; escritório e cozinha têm a sua própria superfície.
init python:
    # fundo em cena (nome da imagem "bg ...") -> (xpos, ypos, zoom) da base do laptop
    NOTEBOOK_ANCORAS = {
        "bg escritorio_interior_tarde_ocupado": (1166, 620, 0.17),
        "bg cozinha_noite": (800, 580, 0.19),
        "bg quarto_manha": (1335, 481, 0.17),
    }
    NOTEBOOK_ANCORA_PADRAO = (1712, 602, 0.25)

    def notebook_ancora_atual():
        for fundo, ancora in NOTEBOOK_ANCORAS.items():
            if renpy.showing(fundo):
                return ancora
        return NOTEBOOK_ANCORA_PADRAO

    def notebook_ancorar(trans, st, at):
        trans.xpos, trans.ypos, trans.zoom = notebook_ancora_atual()
        return None

transform notebook_na_mesa:
    contains renpy.displayable("item notebook_mesa")
    xanchor 0.5
    yanchor 1.0
    function notebook_ancorar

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
