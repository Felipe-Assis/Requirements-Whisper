# Peças comuns dos jogos "Shiu!", "A lâmpada que apagou" e "Sombra na tela".
# A regra de uso é a mesma nos três: arraste; ou clique na peça e depois no lugar; ou setas e Enter.

init 5 python:
    # Rosto de quem fala, recortado da pose com olhos e boca vivos (áreas em data/jogos_ludicos.json).
    JL_RETRATOS = {k: Transform(rosto_vivo(r["arquivo"], quem=r["quem"]), crop=(r["area"][0], r["area"][1], r["area"][2], r["area"][2]), xysize=(150, 150))
        for k, r in JL["retratos"].items()}

    def jl_img(nome):
        return JL_PASTA + "objetos/" + nome + ".webp"

    def jl_nome_de(quem):
        return __(getattr(store, JL["retratos"][quem]["quem"]).name)

    def jl_centro(drag):
        return drag.x + drag.w / 2.0, drag.y + drag.h / 2.0

    def jl_muda_tela(tela, **valores):
        """Troca variáveis da tela no meio de um arraste, só quando algo mudou."""
        escopo = renpy.get_screen(tela).scope
        if any(escopo.get(k) != v for k, v in valores.items()):
            escopo.update(valores)
            renpy.restart_interaction()

    def jl_volta(drag, pos):
        rw_audio_ui("ui_back")
        drag.snap(pos[0], pos[1], 0.15 if jl_movimento() else 0)

style jl_painel is frame:
    background Solid("#0b2522f2")
    padding (20, 16)
style jl_texto is text:
    color "#f4f0e2"
    size 26
style jl_botao is nb_botao:
    background Solid("#24504a")
    hover_background pal_caixa("#ffe2a0", "#0b2522", 4)
    selected_background pal_caixa("#1f6b4a", barra="#ffe2a0")
    selected_hover_background pal_caixa("#ffe2a0", "#0b2522", 4, barra="#0b2522")
    insensitive_background Solid("#132f2b")
    padding (16, 12)
style jl_botao_text is nb_botao_text:
    hover_color "#0b2522"
    selected_hover_color "#0b2522"
    insensitive_color "#aac0b9"
    xalign 0.5
    text_align 0.5
style jl_principal is jl_botao:
    background Solid("#f3c14b")
    insensitive_background Solid("#132f2b")
style jl_principal_text is jl_botao_text:
    color "#0b2522"
    insensitive_color "#aac0b9"
    bold True
style jl_etiqueta is frame:
    background Solid("#0b2522e6")
    padding (8, 2)

transform jl_parado:
    alpha 1.0
transform jl_encaixa:
    on show:
        yoffset -26 alpha 0.6
        easeout_quad 0.18 yoffset 0 alpha 1.0
        easein_quad 0.08 yoffset -6
        easeout_quad 0.08 yoffset 0
transform jl_surge(t=0.4):
    on show:
        alpha 0.0
        ease t alpha 1.0
transform jl_pulsa:
    zoom 0.6 alpha 0.45
    ease 0.14 zoom 1.12 alpha 1.0
    ease 0.12 zoom 1.0

screen jl_missao(titulo, missao):
    $ t = 32 if texto_maior_ativo() else 27
    frame:
        style "jl_painel"
        xysize (1920, 92)
        padding (40, 0)
        hbox:
            yalign 0.5
            spacing 30
            text titulo style "jl_texto" size 36 bold True color "#ffffff" yalign 0.5
            text missao style "jl_texto" size t color "#ffe2a0" yalign 0.5 id "jl_missao" xmaximum 1320

screen jl_criterios(linhas, tam):
    vbox:
        spacing 8
        for i, (texto, ok, detalhe) in enumerate(linhas):
            hbox:
                spacing 12
                frame:
                    background Solid("#8fe0a8" if ok else "#ffe2a0")
                    padding (3, 3)
                    xysize (32, 32)
                    yoffset 2
                    if ok:
                        text "✓" size 26 color "#0b2522" bold True align (0.5, 0.5) at (jl_pulsa if jl_movimento() else jl_parado)
                    else:
                        add Solid("#0b2522")
                text (texto + ("{size=-4}{color=#ffe2a0}  " + detalhe + "{/color}{/size}" if detalhe else "")):
                    style "jl_texto"
                    size tam
                    id "jl_criterio_%d" % i
                    color ("#b9f0c9" if ok else "#fff4d6")
                    alt texto + ". " + (_("Feito.") if ok else _("Falta.")) + " " + detalhe

screen jl_voz(fala, tam, largura, altura):
    $ quem, dito = fala
    frame:
        style "jl_painel"
        xysize (largura, altura)
        padding (16, 14)
        hbox:
            spacing 20
            if quem:
                frame:
                    background Solid("#5a7876")
                    padding (0, 0)
                    xysize (150, 150)
                    yalign 0.0
                    at Transform(zoom=0.8 if altura < 178 else 1.0)
                    add JL_RETRATOS[quem]
            vbox:
                spacing 4
                xsize largura - (230 if quem else 40)
                if quem:
                    text jl_nome_de(quem) style "jl_texto" size (tam - 2) bold True color "#ffe2a0"
                text dito style "jl_texto" size tam id "jl_fala" substitute False

screen jl_fim_painel(titulo, linhas, imagem=None, alto=False, borda=None, prefixo="jl"):
    key "game_menu" action Return("continuar")
    # Fim inconfundível: o jogo escurece e só resta um botão.
    $ t = 34 if texto_maior_ativo() else 29
    # alto: painel no topo e véu leve, quando o que mudou está na parte de baixo da cena.
    $ entrada = jl_surge(0.20) if jl_movimento() else jl_parado
    add Solid("#06100e40" if alto else "#06100ec8") at entrada
    frame:
        at entrada
        style "jl_painel"
        align (0.5, 0.07 if alto else 0.5)
        xsize 1240
        padding (56, 34)
        vbox:
            spacing 16
            text titulo style "jl_texto" size 50 bold True color "#ffe2a0" id (prefixo + "_fim_titulo")
            if imagem:
                frame:
                    id "jc_fim_borda"
                    background borda
                    padding (10, 10)
                    xalign 0.5
                    frame:
                        background Solid("#fbf7ee")
                        padding (12, 12)
                        add imagem
            for linha in linhas:
                text linha style "jl_texto" size t substitute False
            textbutton _("Voltar à história"):
                style "jl_principal"
                text_size t
                id (prefixo + "_continuar")
                default_focus True
                action Return("continuar")
