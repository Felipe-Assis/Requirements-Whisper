# mj_cartaz.rpy
# Área de jogo de "Recortes" (1260x624) e o cartaz pronto. Regras em logic/mj_cartaz.rpy.

# Lugar de cada recorte na mesa, enquanto espera.
define CART_MESA = {"flor": (670, 6), "panela": (846, 6), "colher": (1070, 0), "caracol": (670, 196), "joice": (890, 196), "guto": (890, 268)}

image mj_faixa_joice = Fixed(Solid("#fff8e6"), Text(_("Recortes: Joice"), font=gui.interface_text_font, size=28, color="#a5405e", bold=True, align=(0.5, 0.5)), xysize=(250, 62))
image mj_faixa_guto = Fixed(Solid("#fff8e6"), Text(_("Letras: Guto"), font=gui.interface_text_font, size=28, color="#1d5c8a", bold=True, align=(0.5, 0.5)), xysize=(250, 62))

init python:
    def cart_papel(cor):
        """O cartaz sem recortes, na tinta escolhida."""
        x, y, l, _a = CART_TEXTO["titulo"]
        dx, dy, dl, _da = CART_TEXTO["dia"]
        return Fixed(Solid(next(c[2] for c in CART_TINTAS if c[0] == cor)),
                     Text(__("Sopa da República"), font=gui.interface_text_font, size=54, bold=True, color="#7a2f1d", xanchor=0.5, pos=(x + l // 2, y)),
                     Text(__("Quinta, 19h, na cozinha"), font=gui.interface_text_font, size=34, color="#3c2a17", xanchor=0.5, pos=(dx + dl // 2, dy + 8)),
                     xysize=(CART_L, CART_A))

    def cart_recorte(k, giro=0, tam=1.0, **lugar):
        l, a = [int(v * tam) for v in CART_PECAS[k]]
        if k in ("joice", "guto"):
            peca = Transform("mj_faixa_" + k, zoom=tam, rotate=giro, subpixel=True, align=(0.5, 0.5))
        else:
            peca = Transform("images/minijogos/recorte_%s.webp" % k, fit="contain", xysize=(l, a), rotate=giro, subpixel=True, align=(0.5, 0.5))
        return Fixed(peca, xysize=(l, a), **lugar)

    def cartaz_sopa_imagem(c):
        """O cartaz como ficou: resumo do minijogo e geladeira da cozinha."""
        return Fixed(cart_papel(c["cor"]), *[cart_recorte(k, c["pos"][k][2], c["pos"][k][3], pos=tuple(c["pos"][k][:2])) for k in c["ordem"]],
                     xysize=(CART_L, CART_A))

screen mj_cartaz_area(s, tam, focada, pronta):
    $ u = s["ultima"]
    draggroup:
        id "mj_grupo_drag"
        pos (30, 92)
        xysize (1260, 624)
        drag:
            drag_name "cartaz"
            id "mj_lugar_cartaz"
            draggable False
            droppable True
            drag_raise False
            pos (0, 7)
            add cart_papel(s["cor"])
        for k in [i for i in CART_ORDEM if i not in s["pos"]] + s["ordem"]:
            $ x, y, giro, zoomp = s["pos"].get(k) or [CART_MESA[k][0], CART_MESA[k][1] - 7, 0, 1.0]
            drag:
                drag_name k
                id ("mj_peca_" + k)
                draggable (not s["pendurado"])
                droppable False
                mouse_drop True
                pos mj_onde(s, x, y + 7)
                dragged mj_solta_peca
                clicked mj_clica_peca
                hovered SetScreenVariable("focada", k)
                unhovered SetScreenVariable("focada", None)
                fixed:
                    xysize (int(CART_PECAS[k][0] * zoomp), int(CART_PECAS[k][1] * zoomp))
                    if focada == k or (u == k and not s["pendurado"]):
                        add Transform(mj_borda(s, k, focada), alpha=0.45)
                    add cart_recorte(k, giro, zoomp)
                    null alt (__(CART_NOMES[k]) + ". " + (__("no cartaz") if k in s["pos"] else __("na mesa")))
    vbox:
        pos (690, 446)
        xsize 600
        spacing 10
        style_prefix "co_porta"
        text ((__("Mexer com {peca}").format(peca=__(CART_NOMES[u]))) if u else __("Cole um recorte para poder ajustar.")) style "co_porta_texto" size tam bold True color "#ffe2a0"
        hbox:
            spacing 8
            for bid, sinal, dito, dx, dy in (("esq", "←", __("Para a esquerda"), -24, 0), ("cima", "↑", __("Para cima"), 0, -24), ("baixo", "↓", __("Para baixo"), 0, 24), ("dir", "→", __("Para a direita"), 24, 0)):
                textbutton sinal:
                    id ("mj_seta_" + bid)
                    style "jl_botao"
                    text_font "DejaVuSans.ttf"
                    text_size tam
                    alt dito
                    sensitive bool(u and not s["pendurado"])
                    action Function(ui_manter_tela, mj_fazer, "cartaz", "mover", dx, dy)
            textbutton __("Girar"):
                id "mj_girar"
                style "jl_botao"
                text_size tam
                sensitive bool(u and not s["pendurado"])
                action Function(ui_manter_tela, mj_fazer, "cartaz", "girar")
        hbox:
            spacing 8
            textbutton (__("Diminuir") if u and s["pos"][u][3] > 1 else __("Aumentar")):
                id "mj_crescer"
                style "jl_botao"
                text_size tam
                sensitive bool(u and not s["pendurado"])
                action Function(ui_manter_tela, mj_fazer, "cartaz", "crescer")
            textbutton __("Tirar do cartaz"):
                id "mj_tirar"
                style "jl_botao"
                text_size tam
                sensitive bool(u and not s["pendurado"])
                action Function(ui_manter_tela, mj_fazer, "cartaz", "tirar", u)
        hbox:
            spacing 8
            for cor, nome, tinta in CART_TINTAS:
                textbutton __(nome):
                    id ("mj_tinta_" + cor)
                    style "jl_botao"
                    text_size (tam - 4)
                    sensitive (not s["pendurado"])
                    selected (s["cor"] == cor)
                    action Function(ui_manter_tela, mj_fazer, "cartaz", "pintar", cor)
