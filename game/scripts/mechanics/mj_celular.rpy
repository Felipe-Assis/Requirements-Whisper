# mj_celular.rpy
# Área de jogo de "Passa o celular" (1260x624). Regras em logic/mj_celular.rpy.

screen mj_celular_area(s, tam, focada, pronta):
    $ dono = s["dono"]
    draggroup:
        id "mj_grupo_drag"
        pos (30, 92)
        xysize (1260, 624)
        # Quem pode segurar o celular.
        for i, p in enumerate(CEL_ORDEM):
            $ tag, nome, papel = CEL_GENTE[p]
            $ testou = p + "_lista" in s["ok"]
            drag:
                drag_name p
                id ("mj_lugar_" + p)
                draggable False
                droppable True
                drag_raise False
                pos (0, i * 210)
                xysize (330, 202)
                button:
                    id ("mj_bt_" + p)
                    style "co_porta_lugar"
                    xysize (330, 202)
                    sensitive (not pronta)
                    alt (__(nome) + ". " + __(papel) + ". " + (__("está com o celular") if dono == p else __("já abriu a lista") if testou else __("ainda não abriu a lista")))
                    action Function(ui_manter_tela, mj_tocar, "celular", p)
                    fixed:
                        add Solid("#24564e" if dono == p else "#12332f")
                        add Transform(tag + " neutral", crop=(292, 10, 440, 440), xysize=(140, 140)) pos (4, 4)
                        text __(nome) style "co_porta_texto" size tam bold True color "#ffe2a0" pos (152, 10)
                        text __(papel) style "co_porta_texto" size (tam - 4) pos (152, 44) xmaximum 172
                        text (__("já abriu a lista") if testou else __("não abriu a lista")) style "co_porta_texto" size (tam - 4) color ("#a6e3c0" if testou else "#c3d3cc") pos (10, 164)
        # O celular é a peça que passa de mão.
        drag:
            drag_name "celular"
            id "mj_peca_celular"
            draggable (not pronta)
            droppable False
            mouse_drop True
            pos mj_onde(s, 256, CEL_ORDEM.index(dono) * 210 + 92)
            dragged mj_solta_peca
            clicked mj_clica_peca
            hovered SetScreenVariable("focada", "celular")
            unhovered SetScreenVariable("focada", None)
            fixed:
                xysize (62, 104)
                add mj_borda(s, "celular", focada)
                add Solid("#10201e") pos (4, 4) xysize (54, 96)
                add Solid("#7fc8a2") pos (9, 14) xysize (44, 70)
                null alt (__("Celular") + ". " + __("Está com {nome}").format(nome=__(CEL_GENTE[dono][1])))
        # A trava e onde ela pode ficar.
        if s["achou"]:
            drag:
                drag_name "trava"
                id "mj_peca_trava"
                draggable (not pronta)
                droppable False
                mouse_drop True
                pos mj_onde(s, 800, 0)
                dragged mj_solta_peca
                clicked mj_clica_peca
                hovered SetScreenVariable("focada", "trava")
                unhovered SetScreenVariable("focada", None)
                fixed:
                    xysize (460, 118)
                    use mj_ferramenta("trava", __("Trava"), __("escolha onde ela fica"), s, focada, tam, 460, 118)
                    null alt __("Trava")
            for i, (k, nome, explica) in enumerate(CEL_TRAVAS):
                drag:
                    drag_name k
                    id ("mj_lugar_" + k)
                    draggable False
                    droppable True
                    drag_raise False
                    pos (800, 136 + i * 164)
                    xysize (460, 156)
                    button:
                        id ("mj_bt_" + k)
                        style "co_porta_lugar"
                        xysize (460, 156)
                        sensitive (not pronta)
                        alt (__(nome) + ". " + __(explica) + (". " + __("a trava está aqui") if s["trava"] == k else ""))
                        action Function(ui_manter_tela, mj_tocar, "celular", k)
                        fixed:
                            add Solid("#24564e" if s["trava"] == k else "#4a3a2c")
                            vbox:
                                pos (16, 14)
                                xsize 430
                                spacing 4
                                text __(nome) style "co_porta_texto" size tam bold True color "#ffe2a0"
                                text __(explica) style "co_porta_texto" size (tam - 2)
                                if s["trava"] == k:
                                    text __("A trava está aqui.") style "co_porta_texto" size (tam - 2) bold True color "#a6e3c0"
    if not s["achou"]:
        frame:
            background Solid("#12332f")
            pos (830, 92)
            xysize (460, 624)
            padding (20, 18)
            vbox:
                spacing 14
                text __("O que o app promete") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text __("Você deixa o telefone. Quando a bolsa cai na conta, o app avisa.") style "co_porta_texto" size tam
                text __("Quem testou até agora") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text __("Só Vinícius, nos dois celulares dele.") style "co_porta_texto" size tam
    # A tela do celular, na mão de quem está com ele.
    frame:
        background Solid("#10201e")
        pos (374, 92)
        xysize (440, 624)
        padding (14, 14)
        frame:
            background Solid("#fff8e6")
            xysize (412, 596)
            padding (14, 10)
            vbox:
                spacing 7
                text __("Caiu?") style "co_porta_texto" size (tam + 6) bold True color "#14695f"
                text (__("cópia de teste {n}, com {nome}").format(n=s["versao"], nome=__(CEL_GENTE[dono][1]))) style "co_porta_texto" size (tam - 5) color "#6a5730"
                for b, rotulo in CEL_BOTOES:
                    button:
                        id ("mj_app_" + b)
                        style "co_porta_lugar"
                        xysize (384, 60 if tam < 30 else 74)
                        sensitive (not pronta)
                        action Function(ui_manter_tela, mj_fazer, "celular", "apertar", b)
                        fixed:
                            add Solid("#14695f" if s["vis"] == b else "#1f8577")
                            text __(rotulo) style "co_porta_texto" size (tam - 2 if tam < 30 else 26) color "#ffffff" align (0.5, 0.5) text_align 0.5
                null height 2
                if s["vis"]:
                    $ texto = CEL_T[s["trava"]][dono][s["vis"]][1]
                    if texto == "*":
                        for nome, fone in CEL_LISTA:
                            text (__(nome) + "  " + ("00000-0000" if s["mudou"] and nome == "Marta Dez" else fone)) style "co_porta_texto" size (tam - 3 if tam < 30 else 24) color "#2e2412"
                    elif texto == "=":
                        text (__(CEL_GENTE[dono][1]) + "  " + ("99999-0012" if dono == "davi" else "99999-0014")) style "co_porta_texto" size (tam - 3) color "#2e2412"
                    else:
                        text __(texto) style "co_porta_texto" size (tam - 1) color "#2e2412"
                else:
                    text __("Aperte um botão.") style "co_porta_texto" size (tam - 2) color "#6a5730"
