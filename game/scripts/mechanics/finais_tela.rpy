# finais_tela.rpy
# -------------------------------
# RETROSPECTIVA, RANKING E ÁLBUM DE FINAIS
# -------------------------------
# screen resumo_rota: seis quadros que avançam por clique, Enter ou pelos botões. No epílogo ela é
# chamada (Return no fim); consulta=True é a mesma retrospectiva aberta pelo notebook do quarto e
# fecha sem encerrar a cena. Só lê o estado (logic/finais.rpy): abrir de novo não muda nada.
# Com movimento ou transições desligados, tudo aparece pronto e parado.

init -1 python:
    class FinaisMarca(NoRollback):
        """A melhor partida da rota antes desta. Voltar a fala não a troca pela partida de agora."""
        def __init__(self):
            self.antes = None

default finais_marca = FinaisMarca()

init python:
    RETRO_QUADROS = ("semanas", "conquistas", "numeros", "pessoas", "final", "ranking")
    RETRO_TITULOS = {
        "semanas": _("Oito semanas, em imagens"),
        "conquistas": _("O que você conquistou"),
        "numeros": _("Seu estágio em números"),
        "pessoas": _("Quem ficou por perto"),
        "final": _("O que vem agora"),
        "ranking": _("O resultado"),
    }
    RETRO_SONS = {"semanas": ("sfx", "photo_frame"), "conquistas": ("ui", "achievement_unlocked"), "numeros": ("sfx", "pencil"),
        "pessoas": ("ui", "contact_unlocked"), "final": ("sfx", "paper_handle")}
    RETRO_PAPEL, RETRO_TINTA, RETRO_NOITE, RETRO_LUZ = "#efe6d2", "#1d2a30", "#12191d", "#e8b765"
    RETRO_COR_JOICE = "#e27a9f"

    def retro_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def retro_entra(i, passo=0.14):
        """Cada peça entra um pouco depois da anterior."""
        return retro_sobe(i * passo) if retro_movimento() else retro_parado

    def retro_carimba(atraso):
        return retro_carimbo(atraso) if retro_movimento() else retro_parado

    def retro_tocar(quadro):
        if quadro == "ranking":
            finais_registrar("faixas")
            if finais_ranking()["letra"] in ("S+", "S", "A", "B"):
                rw_audio_sfx("applause_small")
            else:
                rw_audio_ui("fb_confirmacao")
            return
        tipo, nome = RETRO_SONS[quadro]
        (rw_audio_sfx if tipo == "sfx" else rw_audio_ui)(nome)

    def retro_ir(i):
        return [SetScreenVariable("quadro", i), Function(retro_tocar, RETRO_QUADROS[i])]

    def retro_fundo():
        """A última ilustração vivida, desfocada, atrás de todos os quadros."""
        cid = finais_fotos()[-1]["cid"]
        if jc_foto_de(cid):
            base = foto_montada(*(jc_foto_de(cid) + (1920,)))
        else:
            base = EPI_QUARTO if cid == "quarto" else CGS[cid]["arquivo"]
        return Transform(base, fit="cover", xysize=(1920, 1080), blur=26, matrixcolor=BrightnessMatrix(-0.42) * SaturationMatrix(0.7))

    def retro_foto(cid, largura, altura):
        if jc_foto_de(cid):
            return foto_montada(*(jc_foto_de(cid) + (largura,)))
        base = EPI_QUARTO if cid == "quarto" else cg_composta(cid) if CGS[cid].get("monitor") else CGS[cid]["arquivo"]
        return Transform(base, fit="cover", xysize=(largura, altura))

    def retro_icone(a, cena=False):
        """Ícone próprio da conquista; sem ele, o da rota ou o do tempo livre."""
        proprio = "gui/finais/icones/%s.svg" % a["id"]
        if renpy.loadable(proprio):
            return proprio
        return a.get("icone") or ("images/mapa/icones/cafe.png" if cena else HUD_ROTA_MARCA[current_route()][0])

    def retro_conquistas(rota=None):
        """Obtidas primeiro. As demais aparecem em silhueta, sem nome nem descrição."""
        rota = rota or current_route()
        saida, vistos = [], set()
        for lista, cena in ((route_achievements(rota), False), (conquistas_extra(rota), True)):
            for a in lista:
                if a["id"] in vistos:
                    continue
                vistos.add(a["id"])
                saida.append({"id": a["id"], "titulo": __(a["title"]), "ok": achievement_unlocked(a),
                    "icone": retro_icone(a, cena), "cor": HUD_COR_TEMPO_LIVRE if cena else HUD_ROTA_MARCA[rota][1]})
        return sorted(saida, key=lambda a: not a["ok"])

    def _retro_conta(st, at, n, tam, cor):
        v = n if st >= 0.9 or not retro_movimento() else int(n * (1 - (1 - st / 0.9) ** 3))
        return Text(str(v), size=tam, color=cor, bold=True, substitute=False), (None if v == n else 0.03)

    def retro_numero(n, tam=84, cor=RETRO_TINTA):
        """Número que sobe até o valor. Sem movimento, já aparece pronto."""
        return DynamicDisplayable(_retro_conta, n=n, tam=tam, cor=cor)

    def retro_numeros(rota=None):
        rota = rota or current_route()
        sem, com = finais_decisoes(rota)
        n_reg, total_reg = registros_contagem(rota)
        confirmadas, _pendentes = resumo_escritas()
        obtidas = sum(1 for a in retro_conquistas(rota) if a["ok"])
        return [
            ("decisoes", len(sem), __("decisões de primeira, de {t} respondidas").format(t=len(sem) + len(com))),
            ("registros", n_reg, __("Notebook: {n} de {t} registros").format(n=n_reg, t=total_reg)),
            ("conquistas", obtidas, __("conquistas nesta partida")),
            ("favores", len(finais_favores()), __("favores levados até o fim")),
            ("passeios", finais_passeios(rota), __("passeios e encontros")),
            ("escritas", confirmadas, __("textos seus confirmados")),
        ]

    def finais_cg(tipo, rota=None):
        """Ilustração do final: a da equipe muda por rota. None se a arte ainda não existir."""
        rota = rota or current_route()
        dados = FINAIS_CARREIRA[finais_carreira(rota)] if tipo == "carreira" else FINAIS_VIDA[finais_vida(rota)]
        return finais_cg_de(dados["cg"], rota)

    def finais_cg_de(cg, rota):
        if cg is None:
            return None
        cid = "final_equipe_" + rota if cg == "equipe" else finais_cg_joice() if cg == "joice" else "final_" + cg
        return cid if cid in CGS and cg_disponivel(cid) else None

    def finais_cg_joice():
        """O banco da praça, com o caderno. A roupa é uma que ela não usou nos encontros desta partida."""
        usadas = [e.get("look") for e in getattr(store, "encontros_feitos", [])]
        return encontro_cg("encontro_praca", next((l for l in ("marrom", "azul", "amarelo") if l not in usadas), "marrom"))

    def finais_album_cg(fid):
        """Arte do cartão, na rota em que o final apareceu."""
        return finais_cg_de((FINAIS_CARREIRA.get(fid) or FINAIS_VIDA[fid])["cg"], finais_album()["rotas"].get(fid, "")) or "quarto"


transform retro_parado:
    alpha 1.0

transform retro_sobe(atraso):
    alpha 0.0 yoffset 34
    pause atraso
    easeout 0.42 alpha 1.0 yoffset 0

transform retro_carimbo(atraso):
    alpha 0.0 zoom 1.9
    pause atraso
    easein 0.22 alpha 1.0 zoom 0.94
    easeout 0.16 zoom 1.0

transform retro_abre:
    xzoom 0.05 alpha 0.0
    easeout 0.5 xzoom 1.0 alpha 1.0

transform retro_barra(v):
    crop (0.0, 0.0, 0.0, 1.0)
    pause 2.4
    easeout 0.8 crop (0.0, 0.0, v, 1.0)

style retro_papel is frame:
    background Solid("#efe6d2")
    padding (18, 16)

style retro_tinta is text:
    color "#1d2a30"
    size 26

style retro_area is button:
    xysize (648, 66)
    padding (38, 8, 34, 8)
    background Solid("#fffdf6")
    hover_background pal_caixa("#fff5c7", "#482d12", 5)
    selected_background Solid("#ffd98a")
    selected_hover_background pal_caixa("#fff5c7", "#482d12", 5)
    hover_foreground rw_marcas("#1d2a30", foco=True)
    selected_foreground rw_marcas("#1d2a30", marcado=True, x=6)
    selected_hover_foreground rw_marcas("#1d2a30", marcado=True, x=8)


# ---------------- quadros ----------------

screen retro_semanas():
    $ fotos = finais_fotos()
    $ colunas = min(3, len(fotos))
    $ linhas = (len(fotos) + 2) // 3
    grid colunas linhas:
        align (0.5, 0.45)
        xspacing 54
        yspacing 34
        allow_underfull True
        for i, f in enumerate(fotos):
            frame at retro_entra(i, 0.22):
                style "retro_papel"
                padding (14, 14, 14, 10)
                xsize 448
                vbox:
                    spacing 6
                    add retro_foto(f["cid"], 420, 236) alt f["legenda"]
                    text __("Semana {n}").format(n=f["semana"]) style "retro_tinta" size epi_tam(20) color "#8a4b2a" bold True substitute False
                    text f["legenda"] style "retro_tinta" size epi_tam(23) xmaximum 420 substitute False

screen retro_quadro_conquistas():
    $ conquistas = retro_conquistas()
    $ n_obtidas = sum(1 for a in conquistas if a["ok"])
    $ linhas = (len(conquistas) + 8) // 9
    vbox:
        xalign 0.5
        spacing 14
        text (__("{n} descobertas. As outras silhuetas esperam por uma próxima partida.").format(n=n_obtidas) if n_obtidas > 1 else __("Uma descoberta. As outras silhuetas esperam por uma próxima partida.") if n_obtidas else __("As silhuetas esperam por uma próxima partida.")):
            size epi_tam(26)
            color "#d8d0bd"
            xalign 0.5
            id "retro_conquistas_total"
            substitute False
        viewport:
            id "resumo_lista"
            xysize (1690, 650)
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            style_prefix "nb"
            grid 9 linhas:
                yspacing 16
                allow_underfull True
                for i, a in enumerate(conquistas):
                    fixed at retro_entra(i, 0.07):
                        xysize (184, 196 + (24 if texto_maior_ativo() else 0))
                        fixed:
                            xysize (118, 118)
                            xalign 0.5
                            if a["ok"]:
                                add Transform("gui/finais/medalha.png", xysize=(118, 118), matrixcolor=TintMatrix(a["cor"]) * BrightnessMatrix(0.08))
                                add Transform(a["icone"], xysize=(72, 72), fit="contain") align (0.5, 0.5)
                            else:
                                add Transform("gui/finais/medalha.png", xysize=(118, 118), matrixcolor=TintMatrix("#2a343c"), alpha=0.9)
                                add Transform(a["icone"], xysize=(72, 72), fit="contain", matrixcolor=TintMatrix("#000000") * SaturationMatrix(0), alpha=0.42) align (0.5, 0.5)
                        text (a["titulo"] if a["ok"] else __("Ainda não descoberta")):
                            size epi_tam(18 if a["ok"] else 16)
                            color ("#f4eee3" if a["ok"] else "#8f9aa2")
                            textalign 0.5
                            xalign 0.5
                            ypos 126
                            xmaximum 176
                            substitute False

screen retro_quadro_numeros():
    $ numeros = retro_numeros()
    $ favores = finais_favores()
    $ _sem, com_apoio = finais_decisoes(current_route())
    vbox:
        align (0.5, 0.45)
        spacing 26
        grid 3 2:
            xalign 0.5
            spacing 28
            for i, (nid, n, rotulo) in enumerate(numeros):
                frame at retro_entra(i):
                    style "retro_papel"
                    xysize (500, 190 + (30 if texto_maior_ativo() else 0))
                    padding (28, 14)
                    vbox:
                        add retro_numero(n)
                        # O id "resumo_registros" é lido pelo piloto e pelos testes.
                        text rotulo style "retro_tinta" size epi_tam(25) xmaximum 440 id ("resumo_registros" if nid == "registros" else "retro_n_" + nid) substitute False
        if favores:
            hbox:
                xalign 0.5
                spacing 14
                box_wrap True
                xmaximum 1560
                for i, fid in enumerate(favores[:12]):
                    add Transform(FAVORES[fid]["icone"], xysize=(78, 78), fit="contain") at retro_entra(6 + i, 0.1) alt __(FAVORES[fid]["titulo"])
        if im_houve_tempo_livre():
            fixed:
                fit_first True
                xalign 0.5
                use im_resumo_tempo_livre
        if gente_visto("ficha_projeto"):
            text _("Por sua conta: a ficha que lembra o que a pessoa já contou entrou na lista do projeto."):
                size epi_tam(24)
                color "#d8d0bd"
                xalign 0.5
                id "resumo_ficha_projeto"
        if com_apoio:
            text _("Conquistas que pedem acerto de primeira não incluem as decisões ajustadas com orientação. Elas continuam registradas aqui: pedir ajuda não é falha."):
                size epi_tam(24)
                color "#d8d0bd"
                xalign 0.5
                textalign 0.5
                xmaximum 1500
                id "resumo_nota_apoio"

screen retro_quadro_pessoas():
    $ pessoas = finais_pessoas()
    $ par = getattr(store, "namoro_estado", None) == "namoro"
    if pessoas:
        $ linhas = 2 if len(pessoas) > 3 else 1
        grid 3 linhas:
            align (0.5, 0.45)
            xspacing 44
            yspacing 28
            allow_underfull True
            for i, cid in enumerate(pessoas):
                $ valor = get_friendship_point(cid)
                $ rosa = par and cid == "joice"
                frame at retro_entra(i):
                    style "retro_papel"
                    if rosa:
                        background Solid("#f7d3df")
                    xysize (500, 310 + (24 if texto_maior_ativo() else 0))
                    fixed:
                        xysize (464, 196)
                        add Solid("#d9cfb8" if not rosa else "#eeb3c6")
                        add Transform(AMIGOS_DATA[cid]["portrait"], fit="contain", xysize=(237, 196)) align (0.5, 1.0)
                        if rosa:
                            add "gui/finais/coracao.png" pos (404, 8) zoom 0.6
                    vbox:
                        ypos 204
                        spacing 6
                        text (finais_txt(AMIGOS_DATA[cid]["name"]) + (" · " + namoro_desde_texto() if rosa else "")):
                            style "retro_tinta"
                            size epi_tam(26)
                            bold True
                            substitute False
                        fixed:
                            xysize (464, 14)
                            add Solid("#1d2a3033")
                            add Solid(RETRO_COR_JOICE if rosa else "#2f7f76", xysize=(int(464 * valor / 10.0), 14))
                        text __("Amizade {n} de 10").format(n=amizade_fmt(valor)) style "retro_tinta" size epi_tam(20) substitute False
    else:
        text _("Nesta partida, a lista de contatos ficou vazia. A próxima pode começar por ela."):
            align (0.5, 0.45)
            size epi_tam(34)
            color "#f4eee3"

screen retro_quadro_final():
    $ rota = current_route()
    $ partes = [("carreira", FINAIS_CARREIRA[finais_carreira(rota)]), ("vida", FINAIS_VIDA[finais_vida(rota)])]
    hbox:
        align (0.5, 0.45)
        spacing 44
        vbox:
            spacing 22
            for i, (tipo, dados) in enumerate(partes):
                $ cid = finais_cg(tipo, rota)
                frame at retro_entra(i, 0.35):
                    style "retro_papel"
                    xsize 680
                    hbox:
                        spacing 20
                        add retro_foto(cid or "quarto", 304, 171)
                        vbox:
                            yalign 0.5
                            spacing 4
                            text (_("No trabalho") if tipo == "carreira" else _("Na vida")) style "retro_tinta" size epi_tam(20) color "#8a4b2a" bold True
                            text finais_txt(dados["titulo"]) style "retro_tinta" size epi_tam(28) bold True xmaximum 316 id ("retro_final_" + tipo) substitute False
                            text finais_txt(dados["resumo"]) style "retro_tinta" size epi_tam(20) xmaximum 316 substitute False
        frame at retro_entra(2, 0.35):
            style "retro_papel"
            background Solid("#1b242bf2")
            padding (36, 30)
            xysize (900, 660)
            viewport:
                id "resumo_lista"
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                style_prefix "nb"
                vbox:
                    spacing 22
                    text _("O que esta partida guardou") size epi_tam(30) color RETRO_LUZ bold True
                    for frase in finais_citacoes(rota) + bastao_resumo():
                        text frase size epi_tam(26) color "#f4eee3" xmaximum 800 substitute False

screen retro_quadro_ranking(area):
    $ antes = finais_antes()
    $ r = finais_ranking()
    $ maior = texto_maior_ativo()
    $ cid = finais_cg("carreira")
    if cid:
        add Transform(CGS[cid]["arquivo"], fit="cover", xysize=(1920, 1080), matrixcolor=BrightnessMatrix(-0.12))
    if retro_movimento() and r["letra"] in ("S+", "S", "A"):
        for i, cor in enumerate(("#e8b765", "#e27a9f", "#6fc3b2", "#f4eee3")):
            add SnowBlossom(Solid(cor, xysize=(10 + 2 * i, 16)), count=14, xspeed=(-40, 60), yspeed=(120, 230), start=0.8, fast=True)

    fixed:
        xysize (1300, 250)
        xalign 0.5
        ypos 96
        add Transform("gui/finais/faixa.png", matrixcolor=TintMatrix(r["cor"])) at (retro_abre if retro_movimento() else retro_parado) align (0.5, 0.5)
        hbox:
            align (0.5, 0.40)
            spacing 40
            text r["letra"] at retro_carimba(0.55):
                size 150
                bold True
                color "#ffffff"
                outlines [(5, "#12191d", 0, 0)]
                yalign 0.5
                id "retro_letra"
                substitute False
            vbox at retro_entra(5, 0.15):
                yalign 0.5
                text __("{n} de 100 pontos").format(n=r["total"]) size 40 bold True color "#ffffff" outlines [(2, "#12191d", 0, 0)] id "retro_total" substitute False
                text finais_txt(r["frase"]) size epi_tam(24) color "#ffffff" outlines [(2, "#12191d", 0, 0)] xmaximum 620 substitute False
                if antes:
                    text __("A sua melhor antes desta: {letra}, {n} pontos.").format(letra=antes["letra"], n=antes["total"]) size epi_tam(22) color "#ffffff" outlines [(2, "#12191d", 0, 0)] id "retro_antes" substitute False

    # Entre um botão e outro, o clique não fecha a retrospectiva.
    button:
        style "empty"
        pos (116, 352)
        xysize (1688, 612)
        keyboard_focus False
        alt ""
        action NullAction()
    # A ilustração e a faixa aparecem sozinhas antes dos quadros.
    frame at retro_entra(1, 2.0):
        style "retro_papel"
        background Solid("#efe6d2f5")
        padding (16, 14)
        pos (116, 352)
        xysize (680, 612)
        vbox:
            spacing 6
            for pid, maximo, nome in FINAIS_PARTES:
                $ v = r["pontos"][pid]
                button:
                    style "retro_area"
                    id ("retro_area_" + pid)
                    selected area == pid
                    alt (__(nome) + ", " + __("{n} de {t} pontos").format(n=round(v), t=maximo) + (", " + __("aberta") if area == pid else ""))
                    action SetScreenVariable("area", pid)
                    text __(nome) style "retro_tinta" size epi_tam(22) yalign 0.35 substitute False
                    text __("{n} de {t}").format(n=round(v), t=maximo) style "retro_tinta" size epi_tam(22) bold True align (1.0, 0.35) substitute False
                    fixed:
                        xysize (572, 8)
                        yalign 1.0
                        add Solid("#1d2a3033")
                        if v:
                            add Solid("#293b43", xysize=(572, 8)) at (retro_barra(v / maximo) if retro_movimento() else Transform(crop=(0.0, 0.0, v / maximo, 1.0)))
            button:
                style "retro_area"
                id "retro_area_passos"
                selected area == "passos"
                alt (_("Três passos") if area != "passos" else __("Três passos") + ", " + __("aberta"))
                action SetScreenVariable("area", "passos")
                text _("Três passos") style "retro_tinta" size epi_tam(22) yalign 0.5
    frame at retro_entra(1, 2.2):
        style "retro_papel"
        background Solid("#efe6d2f5")
        padding (30, 22, 16, 18)
        pos (824, 352)
        xysize (980, 612)
        viewport:
            id "resumo_lista"
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            style_prefix "nb"
            vbox:
                spacing 14
                if area == "passos":
                    use retro_passos(r)
                else:
                    use retro_area_momentos(area, r, antes)
                text _("O jogo descreve o que aconteceu aqui. Ele não certifica domínio de engenharia de software: isso pede prática com pessoas reais, revisão e retorno de quem usa."):
                    style "retro_tinta"
                    size epi_tam(18)
                    color "#4a5a60"
                    xmaximum 890
                    id "retro_aviso"

screen retro_area_momentos(area, r, antes):
    $ maximo, nome = next((m, n) for p, m, n in FINAIS_PARTES if p == area)
    $ momentos = finais_momentos(area)
    $ passo = finais_passos().get(area)
    text __(nome) style "retro_tinta" size epi_tam(30) bold True substitute False id "retro_area_nome"
    if antes:
        text __("Nesta partida: {n} de {t}. Na sua melhor antes desta: {m} de {t}.").format(n=round(r["pontos"][area]), m=antes["pontos"][area], t=maximo):
            style "retro_tinta"
            size epi_tam(22)
            xmaximum 890
            id "retro_area_antes"
            substitute False
    for m in momentos or [__("O jogo não guardou nenhum momento desta área.")]:
        frame:
            style "empty"
            background Solid("#8a6d1f", xsize=6)
            padding (22, 2, 0, 2)
            text m style "retro_tinta" size epi_tam(23) xmaximum 860 substitute False
    if passo:
        frame:
            style "empty"
            background Solid("#dfd3b4")
            padding (24, 16)
            xsize 890
            vbox:
                spacing 6
                text _("Para a próxima partida") style "retro_tinta" size epi_tam(23) bold True
                text passo style "retro_tinta" size epi_tam(23) xmaximum 842 substitute False id "retro_passo"

screen retro_passos(r):
    if r["proxima"]:
        text (__("Três passos para chegar a {letra}, que começa em {n} pontos").format(letra=r["proxima"][0], n=r["proxima"][1]) if r["total"] < r["proxima"][1] else _("Três passos para subir de faixa")):
            style "retro_tinta"
            size epi_tam(26)
            bold True
            xmaximum 890
            substitute False
    else:
        text _("Três ideias para outra partida") style "retro_tinta" size epi_tam(26) bold True
    if r["limitada"]:
        text _("A falha crítica do último ensaio segura o resultado em B, mesmo com pontos de sobra.") style "retro_tinta" size epi_tam(23) color "#8a2f2a" xmaximum 890 id "retro_limitada"
    for n, s in enumerate(finais_sugestoes(), 1):
        hbox:
            spacing 14
            text str(n) style "retro_tinta" size epi_tam(26) bold True color "#8a4b2a"
            text s style "retro_tinta" size epi_tam(23) xmaximum 840 id ("retro_sugestao_%d" % n) substitute False


# ---------------- a retrospectiva ----------------

screen resumo_rota(consulta=False, inicio="semanas"):
    modal True
    zorder 110
    default quadro = RETRO_QUADROS.index(inicio)
    default area = "entrega"
    $ ultimo = len(RETRO_QUADROS) - 1
    $ nome = RETRO_QUADROS[quadro]
    $ fechar = Hide("resumo_rota") if consulta else Return()
    # Clique ou espaço em qualquer lugar avança; os botões recebem o evento antes.
    key "dismiss" action (fechar if quadro == ultimo else retro_ir(quadro + 1))
    key "K_BACKSPACE" action (retro_ir(quadro - 1) if quadro else NullAction())
    if consulta:
        key "game_menu" action fechar

    add Solid(RETRO_NOITE)
    if nome != "ranking" or not finais_cg("carreira"):
        add retro_fundo()
        add Solid("#0c1216a0")

    # Quadros diferentes são telas diferentes: a entrada recomeça a cada avanço.
    fixed:
        ypos (150 if nome != "ranking" else 0)
        ysize (780 if nome != "ranking" else 1080)
        if nome == "semanas":
            use retro_semanas
        elif nome == "conquistas":
            use retro_quadro_conquistas
        elif nome == "numeros":
            use retro_quadro_numeros
        elif nome == "pessoas":
            use retro_quadro_pessoas
        elif nome == "final":
            use retro_quadro_final
        else:
            use retro_quadro_ranking(area)

    frame:
        background Solid("#12191dcc")
        xfill True
        ysize (112 if nome != "ranking" else 78)
        padding (60, 0)
        text __(RETRO_TITULOS[nome]) size epi_tam(44 if nome != "ranking" else 32) color "#f4eee3" bold True yalign 0.5 id "retro_titulo" substitute False
        text __("{n} de {t}").format(n=quadro + 1, t=ultimo + 1) size epi_tam(24) color RETRO_LUZ align (1.0, 0.5) substitute False

    # Lugares fixos: quem clica várias vezes em "Avançar" não cai em "Quadro anterior".
    if quadro:
        textbutton _("Quadro anterior"):
            style "nb_botao"
            pos (660, 1046)
            anchor (1.0, 1.0)
            id "retro_voltar"
            action retro_ir(quadro - 1)
    if quadro < ultimo:
        textbutton _("Avançar"):
            style "nb_botao"
            pos (960, 1046)
            anchor (0.5, 1.0)
            id "retro_avancar"
            default_focus True
            action retro_ir(quadro + 1)
        if not consulta:
            textbutton _("Pular para o resultado"):
                style "nb_botao"
                pos (1260, 1046)
                anchor (0.0, 1.0)
                id "retro_pular"
                action retro_ir(ultimo)
    else:
        textbutton _("Álbum de finais"):
            style "nb_botao"
            pos (1260, 1046)
            anchor (0.0, 1.0)
            id "retro_album"
            action Show("finais_album")
    if consulta or quadro == ultimo:
        textbutton (_("Voltar ao quarto") if consulta else _("Continuar")):
            style "nb_botao"
            pos ((960, 1046) if quadro == ultimo else (1260, 1046))
            anchor ((0.5, 1.0) if quadro == ultimo else (0.0, 1.0))
            id "resumo_continuar"
            default_focus (quadro == ultimo)
            action fechar


# ---------------- álbum ----------------

screen finais_album():
    modal True
    zorder 130
    $ album = finais_album()
    $ vistos, total = finais_album_total()
    key "game_menu" action Hide("finais_album")
    add Solid("#12191d")
    vbox:
        xalign 0.5
        ypos 44
        spacing 18
        text _("Álbum de finais") size epi_tam(46) color "#f4eee3" bold True xalign 0.5
        text __("{n} de {t} finais vistos neste aparelho").format(n=vistos, t=total) size epi_tam(24) color RETRO_LUZ xalign 0.5 id "album_total" substitute False
        viewport:
            id "album_lista"
            xysize (1760, 740)
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            style_prefix "nb"
            vbox:
                spacing 20
                for chave, titulo, tabela in (("carreira", _("No trabalho"), FINAIS_CARREIRA), ("vida", _("Na vida"), FINAIS_VIDA)):
                    text __(titulo) size epi_tam(28) color "#f4eee3" bold True substitute False
                    hbox:
                        spacing 20
                        for fid, dados in tabela.items():
                            $ visto = fid in album[chave]
                            frame:
                                style "retro_papel"
                                background Solid("#efe6d2" if visto else "#1f2a32")
                                xysize (415, 300 + (70 if texto_maior_ativo() else 0))
                                vbox:
                                    spacing 6
                                    if visto:
                                        add retro_foto(finais_album_cg(fid), 302, 170)
                                        text finais_txt(dados["titulo"]) style "retro_tinta" size epi_tam(24) bold True xmaximum 379 substitute False
                                        text finais_txt(dados["resumo"]) style "retro_tinta" size epi_tam(18) xmaximum 379 substitute False
                                    else:
                                        fixed:
                                            xysize (379, 170)
                                            add Solid("#141c22")
                                            text "?" size 90 color "#5f6f79" align (0.5, 0.5)
                                        text _("Ainda não visto") size epi_tam(24) color "#c9d1d6" bold True
                                        text finais_txt(dados["pista"]) size epi_tam(18) color "#a9b4bb" xmaximum 379 substitute False
                hbox:
                    spacing 40
                    text _("Melhor resultado") size epi_tam(26) color "#f4eee3" bold True yalign 0.5
                    for rota in ROUTES:
                        text (__(ROUTES[rota]["empresa"]) + ": " + album["faixas"].get(rota, __("sem registro"))) size epi_tam(24) color "#d8d0bd" yalign 0.5 substitute False
        textbutton _("Fechar o álbum"):
            style "nb_botao"
            id "album_fechar"
            xalign 0.5
            default_focus True
            action Hide("finais_album")
