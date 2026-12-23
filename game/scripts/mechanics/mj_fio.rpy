# mj_fio.rpy
# Áreas de jogo de "Fita e fio" (1260x624). Regras em logic/mj_fio.rpy.

image mj_grupo = "images/minijogos/grupo.webp"

define FIO_CANTOS = {"nome": (14, 58), "idade": (318, 58), "prof": (14, 176), "bairro": (318, 176), "dia": (14, 294), "alergia": (318, 294)}
define FIO_LUGARES = (
    ("net", _("Chat de IA da internet"), _("Ninguém combinou com a empresa o que ela faz com o texto."), 640),
    ("ok", _("Ambiente do Instituto"), _("Só a equipe do cuidado abre. A doutora lê antes de valer."), 955))

init python:
    class MjFios(renpy.Displayable):
        """Fios entre frase e anotação: lista de (y de saída, y de chegada, cor)."""
        def __init__(self, fios, larg, alto, **kwargs):
            super(MjFios, self).__init__(**kwargs)
            self.fios, self.larg, self.alto = tuple(fios), larg, alto

        def __eq__(self, outro):
            return type(self) is type(outro) and (self.fios, self.larg, self.alto) == (outro.fios, outro.larg, outro.alto)

        def render(self, width, height, st, at):
            r = renpy.Render(self.larg, self.alto)
            tela = r.canvas()
            for a, b, cor in self.fios:
                tela.line(cor, (4, a), (self.larg - 4, b), 5)
                tela.circle(cor, (7, a), 7)
                tela.circle(cor, (self.larg - 7, b), 7)
            return r

screen mj_ferramenta(p, titulo, dito, s, focada, tam, larg, alto):
    fixed:
        xysize (larg, alto)
        add mj_borda(s, p, focada)
        frame:
            background Solid("#1a403c")
            pos (4, 4)
            xysize (larg - 8, alto - 8)
            padding (12, 6)
            vbox:
                yalign 0.5
                text titulo style "co_porta_texto" size tam bold True color "#ffe2a0"
                text (__("na mão") if s["mao"] == p else dito) style "co_porta_texto" size (tam - 4)

screen mj_fio_ficha(s, tam, focada, pronta):
    $ aberta = not s["lugar"] and not s["espera"]
    $ de_pe = fio_de_pe(s)
    draggroup:
        id "mj_grupo_drag"
        pos (30, 92)
        xysize (1260, 624)
        # A ficha: rótulo e valor de cada informação.
        drag:
            drag_name "papel"
            draggable False
            droppable False
            drag_raise False
            pos (0, 0)
            frame:
                background Solid("#fff8e6")
                xysize (624, 422)
                padding (16, 10)
                text __("Ficha inventada, para treinar") style "co_porta_texto" size tam bold True color "#2e2412"
        for k in FIO_ORDEM:
            $ rotulo, valor, leve = FIO_CAMPOS[k]
            $ como = s["tapa"].get(k)
            drag:
                drag_name k
                id ("mj_lugar_" + k)
                draggable False
                droppable True
                drag_raise False
                pos FIO_CANTOS[k]
                xysize (292, 112)
                button:
                    id ("mj_bt_" + k)
                    style "co_porta_lugar"
                    xysize (292, 112)
                    sensitive aberta
                    alt (__(rotulo) + ": " + (__("escondido com fita") if como == "fita" else __(leve) if como else __(valor)))
                    action Function(ui_manter_tela, mj_tocar, "fio", k)
                    fixed:
                        add Solid("#efe2c0")
                        text __(rotulo) style "co_porta_texto" size (tam - 4) color "#6a5730" pos (10, 4)
                        if como == "fita":
                            add Solid("#d9b56a") pos (4, 36) xysize (284, 68)
                            text __("(fita)") style "co_porta_texto" size (tam - 4) color "#2e2412" align (0.5, 0.78)
                        else:
                            text (__(leve) if como else __(valor)) style "co_porta_texto" size (tam - 1) bold (not como) italic bool(como) color ("#46546a" if como else "#2e2412") pos (10, 36) xmaximum 276
        # As peças: fita, lápis e, quando os lugares aparecem, a ficha inteira.
        for p, titulo, dito, x in (("fita", __("Fita"), __("esconde"), 0), ("lapis", __("Lápis"), __("deixa menos exato"), 206), ("ficha", __("Ficha inteira"), __("leve a um lugar"), 412)):
            if p != "ficha" or (s["novo"] and not s["lugar"]):
                drag:
                    drag_name p
                    id ("mj_peca_" + p)
                    draggable aberta
                    droppable False
                    mouse_drop True
                    pos mj_onde(s, x, 444)
                    dragged mj_solta_peca
                    clicked mj_clica_peca
                    hovered SetScreenVariable("focada", p)
                    unhovered SetScreenVariable("focada", None)
                    fixed:
                        xysize (198, 168)
                        use mj_ferramenta(p, titulo, dito, s, focada, tam, 198, 168)
                        null alt (titulo + ". " + dito)
        # Lugares para onde a ficha pode ir.
        if s["novo"]:
            for k, nome, explica, x in FIO_LUGARES:
                drag:
                    drag_name k
                    id ("mj_lugar_" + k)
                    draggable False
                    droppable True
                    drag_raise False
                    pos (x, 366)
                    xysize (305, 258)
                    button:
                        id ("mj_bt_" + k)
                        style "co_porta_lugar"
                        xysize (305, 258)
                        sensitive aberta
                        alt (__(nome) + ". " + __(explica))
                        action Function(ui_manter_tela, mj_tocar, "fio", k)
                        fixed:
                            add Solid("#24564e" if k == "ok" else "#4a3a2c")
                            vbox:
                                pos (14, 12)
                                xsize 278
                                spacing 8
                                text __(nome) style "co_porta_texto" size tam bold True color "#ffe2a0"
                                text __(explica) style "co_porta_texto" size (tam - 2)
                                if s["lugar"] == k:
                                    text __("A ficha está aqui.") style "co_porta_texto" size (tam - 2) bold True color "#a6e3c0"
    # O grupo de treino: quem combina com o que dá para ler fica de pé.
    fixed:
        pos (670, 92)
        xysize (620, 356)
        text __("Combinam com a ficha: {n} de 8").format(n=de_pe) style "co_porta_texto" size tam bold True color "#ffe2a0"
        for i, pessoa in enumerate(FIO_GENTE):
            $ sim = fio_combina(s, pessoa)
            $ gx, gy = (i % 4) * 155, 36 + (i // 4) * 160
            fixed:
                pos (gx, gy)
                xysize (148, 152)
                add Solid("#24564e" if sim else "#0f2d29")
                add Transform("mj_grupo", crop=((i % 4) * 256, (i // 4) * 512 + (0 if sim else 256), 256, 256), xysize=(104, 104)) xalign 0.5
                text pessoa[0] style "co_porta_texto" size (tam - 6) bold True align (0.5, 0.78)
                text (__("combina") if sim else __("sentou")) style "co_porta_texto" size (tam - 7) color ("#a6e3c0" if sim else "#c3d3cc") align (0.5, 0.99)
    if not s["novo"]:
        text __("Todos são inventados. Seu Valdir é o dono desta ficha.") style "co_porta_texto" size (tam - 2) color "#c3d3cc" pos (670, 460) xmaximum 600

screen mj_linha(texto, s, tam, larg, fundo, cor, borda=None, sinal=None):
    fixed:
        xysize (larg, 94)
        add (borda or Solid(fundo))
        frame:
            background Solid(fundo)
            pos (4, 4)
            xysize (larg - 8, 86)
            padding (12, 4)
            vbox:
                yalign 0.5
                text texto style "co_porta_texto" size (tam - 1) color cor
                if sinal:
                    text sinal style "co_porta_texto" size (tam - 5) color cor italic True

screen mj_fio_fontes(s, tam, focada, pronta):
    $ todas = fio_todas(s)
    $ corrigido = s["certa"] and s["extra"]
    draggroup:
        id "mj_grupo_drag"
        pos (30, 92)
        xysize (1260, 624)
        # Esquerda: o rascunho da IA. Cada frase é uma peça até ser ligada.
        for i, f in enumerate(FIO_FRASES_ORDEM):
            $ ligada = f in s["fios"]
            $ certo = f == "adesivo" and s["certa"]
            $ frase = __("Adesivo suspenso: deu alergia.") if certo else __(FIO_FRASES[f][0])
            $ sinal = (__("corrigida pela anotação") if certo else __("diz o contrário da anotação") if ligada and f == "adesivo" else __("sem anotação: saiu do rascunho") if ligada and f == "sono" else __("confere com a anotação") if ligada else __("de onde veio?"))
            drag:
                drag_name f
                id ("mj_peca_" + f)
                draggable (not ligada)
                droppable (ligada and todas and f == "adesivo" and not s["certa"])
                mouse_drop True
                drag_raise True
                pos mj_onde(s, 0, i * 104)
                dragged mj_solta_peca
                clicked (None if ligada else mj_clica_peca)
                hovered (None if ligada else SetScreenVariable("focada", f))
                unhovered SetScreenVariable("focada", None)
                xysize (500, 94)
                if ligada and todas and f == "adesivo" and not s["certa"]:
                    button:
                        id "mj_bt_adesivo"
                        style "co_porta_lugar"
                        xysize (500, 94)
                        action Function(ui_manter_tela, mj_tocar, "fio", "adesivo")
                        use mj_linha(frase, s, tam, 500, "#5a2f26", "#ffffff", None, sinal)
                else:
                    fixed:
                        xysize (500, 94)
                        use mj_linha(frase, s, tam, 500, "#24564e" if ligada else "#1a403c", "#ffffff", None if ligada else mj_borda(s, f, focada), sinal)
                        null alt (frase + " " + sinal)
        # O que a IA deixou de fora.
        drag:
            drag_name "faltava"
            id "mj_lugar_faltava"
            draggable False
            droppable (todas and not s["extra"])
            drag_raise False
            pos (0, 416)
            xysize (500, 94)
            button:
                id "mj_bt_faltava"
                style "co_porta_lugar"
                xysize (500, 94)
                sensitive (todas and not s["extra"])
                action Function(ui_manter_tela, mj_tocar, "fio", "faltava")
                use mj_linha(__("Ligar só depois das 18h.") if s["extra"] else "...", s, tam, 500, "#24564e" if s["extra"] else "#0f2d29", "#ffffff", None, __("o que a IA deixou de fora"))
        if corrigido and not s["assinou"]:
            drag:
                drag_name "rascunho"
                id "mj_peca_rascunho"
                draggable True
                droppable False
                mouse_drop True
                pos mj_onde(s, 0, 524)
                dragged mj_solta_peca
                clicked mj_clica_peca
                hovered SetScreenVariable("focada", "rascunho")
                unhovered SetScreenVariable("focada", None)
                fixed:
                    xysize (500, 94)
                    use mj_linha(__("Rascunho corrigido"), s, tam, 500, "#1a403c", "#ffe2a0", mj_borda(s, "rascunho", focada), __("leve até a doutora"))
                    null alt __("Rascunho corrigido")
        # Direita: as anotações da doutora, e o "não está".
        for i, n in enumerate(FIO_NOTAS_ORDEM + ("nada",)):
            $ solta = todas and ((n == "n2" and not s["certa"]) or (n == "n4" and not s["extra"]))
            $ texto = __("Não está na anotação") if n == "nada" else "{}. {}".format(i + 1, __(FIO_NOTAS[n]))
            drag:
                drag_name n
                id ("mj_nota_" + n)
                draggable solta
                droppable (not todas)
                mouse_drop True
                drag_raise solta
                pos mj_onde(s, 740, i * 104)
                dragged mj_solta_peca
                clicked (mj_clica_peca if solta else None)
                hovered (SetScreenVariable("focada", n) if solta else None)
                unhovered SetScreenVariable("focada", None)
                xysize (520, 94)
                if solta:
                    fixed:
                        xysize (520, 94)
                        use mj_linha(texto, s, tam, 520, "#fff8e6", "#2e2412", mj_borda(s, n, focada), __("leve ao rascunho"))
                        null alt texto
                else:
                    button:
                        id ("mj_bt_" + n)
                        style "co_porta_lugar"
                        xysize (520, 94)
                        sensitive (not todas)
                        alt texto
                        action Function(ui_manter_tela, mj_tocar, "fio", n)
                        use mj_linha(texto, s, tam, 520, "#4a3a2c" if n == "nada" else "#fff8e6", "#ffffff" if n == "nada" else "#2e2412")
        drag:
            drag_name "doutora"
            id "mj_lugar_doutora"
            draggable False
            droppable (corrigido and not s["assinou"])
            drag_raise False
            pos (740, 524)
            xysize (520, 94)
            button:
                id "mj_bt_doutora"
                style "co_porta_lugar"
                xysize (520, 94)
                sensitive (corrigido and not s["assinou"])
                action Function(ui_manter_tela, mj_tocar, "fio", "doutora")
                use mj_linha(__(NOME_DOUTORA_2), s, tam, 520, "#24564e" if corrigido else "#0f2d29", "#ffffff", None, __("leu e assinou") if s["assinou"] else __("lê e assina") if corrigido else __("espera o rascunho corrigido"))
    add MjFios([(47 + FIO_FRASES_ORDEM.index(f) * 104, 47 + (FIO_NOTAS_ORDEM + ("nada",)).index(n) * 104, "#f0785a" if f in ("adesivo", "sono") else "#7fc8a2") for f, n in sorted(s["fios"].items())], 240, 624) pos (530, 92)
