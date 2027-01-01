# mapa_screen.rpy
# -------------------------------
# TELAS DO TEMPO LIVRE: mapa da cidade, deslocamento, transição, abertura,
# fechamento, ponto de parada, HUD de energia e linha do epílogo
# -------------------------------
# Layout de docs/design/mapa-cidade.md §6 e §7. O mapa ocupa a tela inteira e
# é desenhado em camadas, todas vindas de dados (data/mapa_cidade.rpy):
#   1. base da cidade (images/mapa/cidade_base.png; sem a arte, um fundo
#      simples com o nome dos bairros);
#   2. um sprite por lugar (images/mapa/lugares/<id>.png; sem a arte, um
#      retângulo com o nome), que "salta" ao receber foco;
#   3. marcador "Você";
#   4. balões (compacto sem foco, expandido com foco);
#   5. painel do lugar escolhido, barra superior e rodapé.
# "Ver como lista" troca o mapa por uma lista navegável.
#
# Retornos: im_mapa -> ("acao", poi, acao, alvo) ou "encerrar";
# im_abertura_cartao -> "mapa" ou "pular"; as outras -> True.

init python:

    IM_PAINEL_W = 600
    IM_BALAO_COMPACTO_W = 330
    IM_BALAO_EXPANDIDO_W = 470
    IM_BALAO_MAX = 6
    IM_TOPO = 80        # altura da barra superior
    IM_RODAPE = 930     # topo do rodapé (acima do menu rápido)
    # Tamanho (px) de cada sprite de lugar, lido uma vez fora da predição.
    _im_tamanhos = {}

    def _im_escala():
        return float(config.screen_width) / MAPA_CIDADE["tamanho"][0]

    def im_animacoes_ligadas():
        return persistent.vida_movimento and im_transicoes_ligadas()

    def _im_img(caminho):
        return caminho if caminho and renpy.loadable(caminho) else None

    def im_bg_disp(bg):
        return cenario_inteiro(bg) if bg and renpy.has_image("bg " + bg) else Solid("#26313a")

    def im_icone(icone, lado=32):
        """Ícone de atividade (por id de MAPA_ATIVIDADES ou de arquivo)."""
        arquivo = MAPA_ATIVIDADES.get(icone, (None, icone))[1]
        img = _im_img(MAPA_CIDADE.get("pasta_icones", "") + "%s.png" % arquivo)
        return Transform(img, xysize=(lado, lado), fit="contain") if img else None

    def im_retrato(cid, lado):
        if cid in FAVORES_PESSOAS:
            return favor_retrato(cid, lado)
        caminho = AMIGOS_DATA.get(cid, {}).get("portrait")
        if caminho and renpy.loadable(caminho):
            return Transform(caminho, xysize=(lado, lado), fit="cover")
        return Solid("#46525e", xysize=(lado, lado))

    def im_mapa_base():
        """Camada 1: a base ilustrada ou o fundo provisório com os bairros."""
        variante = {"manha": MAPA_CIDADE.get("base"),
                    "tarde": "images/mapa/cidade_tarde.png",
                    "noite": "images/mapa/cidade_noite.png"}[time_period()]
        base = _im_img(variante) or _im_img(MAPA_CIDADE.get("base"))
        if base:
            matriz = None if _im_img(variante) else im_mapa_luz()
            return Transform(base, xysize=(config.screen_width, config.screen_height), matrixcolor=matriz)
        s = _im_escala()
        f = Fixed(xysize=(config.screen_width, config.screen_height))
        f.add(Solid("#2f3d35"))
        # Baía à direita e embaixo, para a cidade ter um contorno.
        f.add(Transform(Solid("#24465a"), xpos=config.screen_width - 90, xysize=(90, config.screen_height)))
        f.add(Transform(Solid("#24465a"), ypos=config.screen_height - 60, xysize=(config.screen_width, 60)))
        for b in MAPA_BAIRROS.values():
            f.add(Text(__(b["nome"]).upper(), size=20, color="#ffffff55", bold=True,
                       xpos=int(b["pos"][0] * s), ypos=int(b["pos"][1] * s), xanchor=0.5, yanchor=0.5))
        return Transform(f, matrixcolor=im_mapa_luz())

    def im_mapa_luz():
        if time_period() == "noite":
            return TintMatrix("#aab8ff") * BrightnessMatrix(-0.12)
        if time_period() == "tarde":
            return TintMatrix("#ffe2b8") * BrightnessMatrix(0.02)
        return None

    def im_predio_imagem(cx):
        return Transform(cx["img"], zoom=cx["zoom"], matrixcolor=im_mapa_luz())

    def im_voce_disp():
        img = _im_img(MAPA_CIDADE.get("voce"))
        if img:
            pino = Transform(img, xysize=(72, 72), fit="contain")
        else:
            pino = Fixed(Solid("#ff7a59", xysize=(40, 40), xalign=0.5), xysize=(72, 44))
        return VBox(pino, Text(__("Você"), size=18, bold=True, color="#ffffff",
                               outlines=[(2, "#101820", 0, 0)], xalign=0.5), xalign=0.5)

    def _im_caixa(lid):
        """Geometria do sprite do lugar na tela: x (centro), y (pé), w, h, img, zoom."""
        L = MAPA_LUGARES[lid]
        s = _im_escala()
        x, y = int(L["ancora"][0] * s), int(L["ancora"][1] * s)
        w = int(L["largura"] * s)
        img = _im_img(MAPA_CIDADE.get("pasta_lugares", "") + "%s.png" % lid)
        if img:
            # image_size abre o arquivo, e o Ren'Py recusa abrir arquivos na
            # predição da tela. Guarda o tamanho; na predição ainda sem ele,
            # usa a altura estimada (a tela real recalcula).
            tam = _im_tamanhos.get(img)
            if tam is None and not renpy.display.predict.predicting:
                tam = _im_tamanhos[img] = renpy.image_size(img)
            iw, ih = tam or (w, int(w * 0.45))
            z = float(w) / iw
            return {"x": x, "y": y, "w": w, "h": int(ih * z), "img": img, "zoom": z}
        return {"x": x, "y": y, "w": w, "h": int(w * 0.45), "img": None, "zoom": 1.0}

    def _im_rotulo_lugar(lid, cx, lugar_voce=None):
        L = MAPA_LUGARES[lid]
        dx, dy = L.get("rotulo_deslocamento", (0, 0))
        s = _im_escala()
        dy += {("casarao", "mercado"): -70, ("instituto", "bandejao"): -64}.get((lid, lugar_voce), 0)
        return __(L.get("rotulo", L["nome"])), (cx["x"] + int(dx * s), cx["y"] + 4 + int(dy * s))

    def _im_pos_balao(cx, lado, n_linhas, expandido, marcador=None, desviar_lateral=False, folga=0):
        """
        Posição, âncora do balão e posição relativa da ponta, a partir do lado
        preferido; vira para o lado oposto quando a estimativa passa da borda
        (mapa-cidade.md §2.1). folga: espaço extra abaixo do nome, ocupado
        pela etiqueta da pista.
        """
        bw = IM_BALAO_EXPANDIDO_W if expandido else IM_BALAO_COMPACTO_W
        bh = (24 + 70 * n_linhas) if expandido else 76
        x, y, w, h = cx["x"], cx["y"], cx["w"], cx["h"]
        y_abaixo = y + 34 + folga
        topo = y - h
        if lado == "acima" and topo - 12 - bh < IM_TOPO:
            lado = "abaixo"
        elif lado == "abaixo" and y_abaixo + bh > IM_RODAPE:
            lado = "acima"
        elif lado == "direita" and x + w // 2 + 14 + bw > config.screen_width - 8:
            lado = "esquerda"
        elif lado == "esquerda" and x - w // 2 - 14 - bw < 8:
            lado = "direita"
        if lado == "acima":
            pos, anc = (x, topo - 12), (0.5, 1.0)
        elif lado == "abaixo":
            pos, anc = (x, y_abaixo), (0.5, 0.0)
        elif lado == "direita":
            pos, anc = (x + w // 2 + 14, y - h // 2), (0.0, 0.5)
        else:
            pos, anc = (x - w // 2 - 14, y - h // 2), (1.0, 0.5)
        ponta = anc
        if marcador:
            mx, my = marcador
            esquerda, topo_b = pos[0] - bw * anc[0], pos[1] - bh * anc[1]
            if esquerda < mx + 36 and esquerda + bw > mx - 36 and topo_b < my and topo_b + bh > my - 100:
                lateral = mx - 44 - bw
                if desviar_lateral and lateral >= 8:
                    pos = (int(lateral + bw * anc[0]), pos[1])
                else:
                    acima = my - 108 - bh
                    abaixo = my + 8
                    if acima >= IM_TOPO:
                        topo_b = acima
                    elif abaixo + bh <= IM_RODAPE:
                        topo_b = abaixo
                    elif lateral >= 8:
                        pos = (int(lateral + bw * anc[0]), pos[1])
                    elif mx + 44 + bw <= config.screen_width - 8:
                        pos = (int(mx + 44 + bw * anc[0]), pos[1])
                    pos = (pos[0], int(topo_b + bh * anc[1]))
        return pos, anc, ponta

    def _im_pos_voce(lid):
        cx = _im_caixa(lid)
        dx, dy = {"orla": (0, -22), "mercado": (35, 35), "galeria": (40, 40)}.get(lid, (0, 0))
        return (cx["x"] + dx, max(IM_TOPO + 100, cx["y"] - 35 + dy)), (0.5, 1.0)

    def _im_balao_livre(pos, anc, n_linhas, rotulos, marcador):
        """Mantém os nomes legíveis quando o balão detalhado precisa de espaço."""
        w, h = IM_BALAO_EXPANDIDO_W, 24 + 70 * n_linhas
        x0, y0 = int(pos[0] - w * anc[0]), int(pos[1] - h * anc[1])
        obstaculos = list(rotulos)
        if marcador:
            mx, my = marcador
            obstaculos.append((mx - 36, my - 100, mx + 36, my))

        def livre(x, y):
            return (x >= 8 and x + w <= config.screen_width - 8 and y >= IM_TOPO and y + h <= IM_RODAPE
                and all(x + w <= l or x >= r or y + h <= t or y >= b for l, t, r, b in obstaculos))

        if livre(x0, y0):
            return pos, anc, False
        candidatos = ((x, y) for x in range(8, config.screen_width - w, 24)
                      for y in range(IM_TOPO, IM_RODAPE - h, 24) if livre(x, y))
        melhor = min(candidatos, key=lambda p: (p[0] - x0) ** 2 + (p[1] - y0) ** 2, default=None)
        return (melhor, (0.0, 0.0), True) if melhor else (pos, anc, False)

    def _im_trajeto_texto(t):
        if not t["de"] or not t["para"]:
            return ""
        if t["de"] == t["para"]:
            return __("Você está aqui")
        meio = __(MAPA_MEIOS.get(t["meio"], {}).get("nome", "")).lower()
        return __("Daqui: {n} min ({meio})").format(n=t["minutos"], meio=meio)

    def im_mapa_estado(semana, rota=None, *, geometria=True):
        """
        Tudo o que a tela do mapa mostra, calculado uma vez por interação:
        lugares (com geometria, estado, pessoas, salas e opções), a ordem de
        foco, os textos da barra e o alt de cada lugar.
        A lista de destinos dispensa a geometria dos sprites.
        """
        rota = im_rota(rota)
        d = im_dados(semana, rota) or {}
        mapa = im_mapa_dados(rota)
        ops = im_opcoes(semana, todas=True, rota=rota)
        pois = im_pois(semana, rota)
        atividade = d.get("atividade", {})
        fechados_lugar = mapa.get("lugares_fechados", {})
        presentes = set(c for q in d.get("agenda", {}).values() for c in q)
        lugar_voce = im_lugar_do_poi(store.im_local, rota)
        mentor = (mentoria_dados(rota) or {}).get("mentor")
        mentoria_ok = mentoria_disponivel(semana, rota) is not None

        # Ordem de foco: lugares na ordem dos POIs, depois os fechados da
        # rota e a casa por último.
        ordem = []
        for p in pois:
            if p.get("lugar") in MAPA_LUGARES and p["lugar"] not in ordem:
                ordem.append(p["lugar"])
        for lid in fechados_lugar:
            if lid not in ordem:
                ordem.append(lid)
        if MAPA_CASA not in ordem:
            ordem.append(MAPA_CASA)

        locais, encontros = favor_locais(semana), convivencia_agenda()
        lugares = {}
        for lid, L in MAPA_LUGARES.items():
            cx = _im_caixa(lid) if geometria else None
            salas = []
            pessoas = []
            for p in pois:
                if p.get("lugar") != lid:
                    continue
                quem = (d.get("agenda", {}).get(p["id"], []) + favor_presentes(p["id"], semana, locais, encontros)) if p["estado"] == "aberto" else []
                gente = []
                for cid in quem:
                    icone, frase = atividade.get(cid, (p.get("icone", "programando"), None))
                    if cid in FAVORES_PESSOAS:
                        icone, frase = favor_atividade(cid, p["id"], semana)
                    elif "convivencia_elegiveis" in globals():
                        for encontro in convivencia_elegiveis(p["id"]):
                            if encontro["cid"] == cid:
                                icone, frase = "conversando", encontro["atividade"]
                    marcas = []
                    if cid == mentor and mentoria_ok:
                        marcas.append(__("★ mentoria"))
                    if cid in d.get("ajudar", {}):
                        marcas.append(__("aceita ajuda"))
                    pessoa = {
                        "cid": cid, "nome": im_nome(cid), "sub": __(p.get("sub") or p["nome"]),
                        "icone": icone, "atividade": __(MAPA_ATIVIDADES.get(icone, ("", ""))[0]),
                        "frase": __(frase) if frase else None, "marcas": marcas,
                        "desc": __(AMIGOS_DATA.get(cid, {}).get("desc", "")), "longe": False,
                    }
                    gente.append(pessoa)
                    pessoas.append(pessoa)
                salas.append({"id": p["id"], "nome": __(p["nome"]), "sub": __(p.get("sub") or ""),
                              "bg": im_poi_bg(p["id"], semana, rota), "estado": p["estado"],
                              "motivo": p["motivo"], "gente": gente,
                              "ops": [o for o in ops if o["poi"] == p["id"]]})
            # "Longe": balão acinzentado de quem já é contato e não está na agenda.
            for cid, (lugar_longe, icone, frase) in mapa.get("longe", {}).items():
                if lugar_longe == lid and cid not in presentes and getattr(store, "contato_" + cid, False):
                    pessoas.append({"cid": cid, "nome": im_nome(cid), "sub": __(L["nome"]), "icone": icone,
                                    "atividade": __(MAPA_ATIVIDADES.get(icone, ("", ""))[0]),
                                    "frase": __(frase), "marcas": [], "desc": "", "longe": True})
            casa = lid == MAPA_CASA
            estado_alt = None
            if lid in fechados_lugar:
                estado_lugar = "fechado"
                estado = __(fechados_lugar[lid])
            elif casa:
                estado_lugar = "casa"
                estado = __("Ninguém agora") if im_volta_ao_trabalho(semana) else __("Ir para casa encerra o tempo livre")
            elif not salas:
                estado_lugar = "apagado"
                estado = ""
            elif not [s for s in salas if s["estado"] == "aberto"]:
                estado_lugar = "fechado"
                estado = salas[0]["motivo"]
            else:
                estado_lugar = "aberto"
                n = len([p for p in pessoas if not p["longe"]])
                if n == 1:
                    estado = __("1 pessoa")
                elif n:
                    estado = __("{n} pessoas").format(n=n)
                else:
                    acoes_lugar = sorted(set(__(IM_ACOES[o["acao"]]["nome"]) for s in salas for o in s["ops"]))
                    estado = __("Ninguém agora") + ((" · " + " · ".join(acoes_lugar)) if acoes_lugar else "")
                    estado_alt = __("Ninguém agora")
            minhas = [o for s in salas for o in s["ops"]]
            ok = [o for o in minhas if o["ok"]]
            pista = im_pista_lugar(ok)
            if any(o["acao"] == "mentoria" and o["ok"] for o in minhas):
                estado += " · " + __("★ Mentoria {k} de {n}").format(
                    k=mentoria_proximo(rota), n=len(mentoria_dados(rota)["passos"]))
            trajeto = ""
            if lid == lugar_voce:
                trajeto = __("Você está aqui")
            elif salas:
                trajeto = _im_trajeto_texto(im_trajeto(store.im_local, salas[0]["id"], rota))
            elif casa and lugar_voce and not im_volta_ao_trabalho(semana):
                # A volta não sai do tempo livre (mapa-cidade.md §4.1).
                m, meio = im_trajeto_lugares(lugar_voce, lid) or (40, "onibus")
                trajeto = __("Daqui: {n} min ({meio}), sem gastar tempo livre").format(
                    n=m, meio=__(MAPA_MEIOS[meio]["nome"]).lower())
            alt = __(L["nome"]) + ", " + __(MAPA_BAIRROS[L["bairro"]]["nome"]) + ". "
            if trajeto:
                alt += trajeto + ". "
            if pessoas:
                alt += __("Aqui: {quem}.").format(quem="; ".join(
                    "%s, %s%s" % (p["nome"], p["atividade"], (", " + p["frase"]) if p["frase"] else "") for p in pessoas)) + " "
            elif estado_alt or estado:
                alt += (estado_alt or estado) + ". "
            # O alt lê o que o desenho mostra: nome, estado e a pista. As ações
            # ficam no painel, onde cada botão tem o próprio texto.
            if pista:
                alt += im_pista_rotulo(pista) + "."
            lugares[lid] = {
                "id": lid, "nome": __(L["nome"]), "bairro": __(MAPA_BAIRROS[L["bairro"]]["nome"]),
                "cx": cx, "balao": L.get("balao", "acima"),
                "estado_lugar": estado_lugar, "focavel": estado_lugar != "apagado",
                "estado": estado, "trajeto": trajeto, "pessoas": pessoas, "salas": salas,
                "n_ok": len(ok), "alt": alt, "voce": lid == lugar_voce, "casa": casa,
                "pista": pista, "pista_rotulo": im_pista_rotulo(pista),
            }

        # Desenho: apagados primeiro (por y), depois os focáveis na ordem de foco.
        apagados = []
        if geometria:
            apagados = sorted([l for l in lugares.values() if not l["focavel"]], key=lambda l: l["cx"]["y"])
        focaveis = [lugares[lid] for lid in ordem if lid in lugares]
        periodo = time_period()
        barra = __("Mapa da cidade · Semana {s} · {dia} · {hora} · {periodo} · Faltam {m} min").format(
            s=semana, dia=__(d.get("dia", "")), hora=im_hora_texto((store.game_hour, store.game_minute)),
            m=store.im_minutos, periodo=__(dict(manha="Manhã", tarde="Tarde", noite="Noite")[periodo]))
        if lugar_voce:
            barra += " · " + __("Você está em: {lugar}").format(lugar=__(MAPA_LUGARES[lugar_voce]["nome"]))
        return {"lugares": lugares, "apagados": apagados, "focaveis": focaveis, "barra": barra,
                "noite": periodo == "noite", "periodo": periodo, "voce": lugar_voce}

    def im_foco_inicial(semana, rota=None):
        """Lugar do jogador; senão o primeiro lugar com ação."""
        lid = im_lugar_do_poi(store.im_local, rota)
        if lid:
            return lid
        for o in im_opcoes(semana, rota=rota):
            return im_lugar_do_poi(o["poi"], rota)
        return None

    def im_balao_linha(lg):
        """Texto do balão compacto."""
        gente = lg["pessoas"]
        if len(gente) == 1:
            p = gente[0]
            frase = p["frase"] or p["atividade"]
            # As frases da agenda costumam começar pelo nome ("Bia testando...").
            if frase.startswith(p["nome"] + " "):
                frase = frase[len(p["nome"]) + 1:]
            return "%s · %s" % (p["nome"], frase)
        if len(gente) == 2:
            return __("{a} e {b}").format(a=gente[0]["nome"], b=gente[1]["nome"])
        salas = len(set(p["sub"] for p in gente))
        if salas > 1:
            return __("{n} pessoas em {s} salas").format(n=len(gente), s=salas)
        return __("{n} pessoas").format(n=len(gente))

    def im_primeira_acao(lg):
        """Id da primeira ação disponível do lugar (foco inicial do painel)."""
        for s in lg["salas"]:
            for o in s["ops"]:
                if o["ok"]:
                    return o["valor"]
        return None

    def im_relogio_anim(st, at, ini, fim, dur):
        # A chegada prevista permanece visível durante toda a viagem.
        texto = __("Saída: {inicio}\nChegada: {fim}").format(inicio=im_hora_texto(_im_hm(ini)), fim=im_hora_texto(_im_hm(fim)))
        return Text(texto, size=28, bold=True, color="#ffffff"), None

    def im_transicao_fundo(desl):
        img = desl.get("imagem")
        if not img or not renpy.loadable(img):
            # O mapa situa o trecho sem sugerir uma rua ou hall errado.
            return im_mapa_base()
        return Transform(img, xysize=(config.screen_width, config.screen_height), fit="cover")

    def im_transicao_viva(desl):
        """O mesmo quadro com a vida do lugar (data/vida_viagens.rpy). A câmera é a da viagem, e não a do plano da cidade."""
        fixo, img = im_transicao_fundo(desl), desl.get("imagem") or ""
        if not renpy.loadable(img):
            return fixo
        pid = img[len("images/cidade/"):-len(".webp")] if img.startswith("images/cidade/") else None
        if pid not in CIDADE_PLANOS:
            chave = "viagem/" + img[len("images/"):]
            return RwVivo(chave, fixo) if chave in RW_VIVOS else fixo
        vivo = renpy.get_registered_image("bg cidade_" + pid)
        partes = [d.parado if isinstance(d, RwRua) else d for d in getattr(vivo, "children", [vivo])]
        return partes[0] if len(partes) == 1 else Fixed(*partes, xysize=(1920, 1080))

    def im_resumo_caminho(r):
        """Linha do fechamento: "No caminho: 40 min (2 trajetos)" (§5)."""
        if r["trajetos"] == 1:
            return __("No caminho: {m} min (1 trajeto)").format(m=r["trajeto_min"])
        return __("No caminho: {m} min ({n} trajetos)").format(m=r["trajeto_min"], n=r["trajetos"])

    def im_abertura_info(semana, rota=None):
        rota = im_rota(rota)
        d = im_dados(semana, rota)
        reg = im_registro_semana(semana, rota, criar=False) or _im_registro_novo()
        return {
            "titulo": __("Tempo livre · Semana {n}").format(n=semana),
            "quando": __("{dia}, {ini} às {fim} · {m} min").format(
                dia=__(d["dia"]), ini=im_hora_texto((store.game_hour, store.game_minute)),
                fim=im_hora_texto(store.im_fim), m=store.im_minutos),
            "descontos": [__("−{n} min: {motivo}").format(n=m, motivo=__(motivo)) for motivo, m in reg["descontos"]],
            "energia": energia_hud_texto(),
        }

    config.overlay_screens.append("energia_hud")


# ---------------- estilos ----------------

style im_barra is frame:
    background Solid("#101820cc")
    padding (24, 14)

style im_barra_text is text:
    color "#ffffff"
    size 24

style im_lugar is button:
    background Solid("#3c4b57")
    hover_background Solid(gui.accent_color)
    selected_background Solid("#285a85")
    selected_hover_background Solid(gui.accent_color)
    padding (6, 4)

style im_lugar_text is text:
    color "#ffffff"
    hover_color "#101820"
    selected_hover_color "#101820"
    size 17
    text_align 0.5
    xalign 0.5

style im_nome_lugar is text:
    color "#ffffff"
    size 17
    bold True
    outlines [(2, "#101820", 0, 0)]
    text_align 0.5

style im_pista_botao is button:
    background None
    hover_background None
    padding (0, 0)

style im_pista_text is text:
    color "#2B2620"
    bold True
    size 18

style im_balao_borda is frame:
    background Solid("#2B2620")
    padding (3, 3)

style im_balao is frame:
    background Solid("#FBF6EC")
    padding (10, 8)

style im_balao_text is text:
    color "#2B2620"
    size 16

style im_acao is nb_botao:
    padding (16, 10)
    xfill True

style im_acao_text is nb_botao_text:
    size 21

style im_acao_detalhe is text:
    size 17
    color "#d7dde3"
    hover_color "#101820"
    selected_hover_color "#101820"
    insensitive_color "#7d8894"

# Laranja no botão escuro; com foco o botão fica claro, e o aviso escurece com ele.
style im_acao_aviso is im_acao_detalhe:
    color "#ffcf8a"
    hover_color "#101820"
    selected_hover_color "#101820"


# ---------------- mapa ----------------

transform im_salta:
    on idle:
        ease 0.15 yoffset 0 zoom 1.0
    on hover, selected_hover:
        ease 0.15 yoffset -12 zoom 1.06
    on selected_idle:
        ease 0.15 yoffset -6 zoom 1.03

transform im_brilho:
    matrixcolor BrightnessMatrix(0.0)
    ease 1.2 matrixcolor BrightnessMatrix(0.08)
    ease 1.2 matrixcolor BrightnessMatrix(0.0)
    repeat

transform im_fechado:
    matrixcolor SaturationMatrix(0.15) * BrightnessMatrix(-0.15)

transform im_apagado:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(-0.2)
    alpha 0.6

transform im_voce_bob:
    yoffset 0
    ease 0.8 yoffset -4
    ease 0.8 yoffset 0
    repeat

transform im_anda(x0, y0, x1, y1, t=1.0):
    xpos x0 ypos y0
    ease t xpos x1 ypos y1

transform im_zoom_lento(t=2.0):
    zoom 1.0
    linear t zoom 1.03

screen im_mapa(semana):
    modal True
    zorder 50
    key "shift_K_TAB" action Function(renpy.display.focus.focus_ordered, -1)
    key "K_TAB" action Function(renpy.display.focus.focus_ordered, 1)
    default foco = im_foco_inicial(semana)
    default aberto = None
    # A lista só abre por escolha explícita da pessoa; texto maior não a força.
    default lista = bool(persistent.im_mapa_lista)
    $ est = im_mapa_estado(semana, geometria=not lista)

    if lista:
        add Solid("#0d1418")
        use im_mapa_lista(est)
    else:
        use im_mapa_camadas(est, foco, aberto)
        if aberto is not None and aberto in est["lugares"]:
            # Mapa escurecido atrás do painel; clique fora fecha.
            button:
                xysize (config.screen_width, config.screen_height)
                background Solid("#0000004d")
                hover_background Solid("#0000004d")
                action SetScreenVariable("aberto", None)
                alt _("Voltar ao mapa")
            use im_mapa_painel(est, est["lugares"][aberto])
            key ["game_menu", "K_BACKSPACE"] action SetScreenVariable("aberto", None)

    frame:
        style "im_barra"
        xfill True
        ypos 0
        padding (180, 14)
        text est["barra"] style "im_barra_text" size 21 xmaximum 1220 id "im_mapa_barra"

    # Relógio e energia sempre à vista no mapa, como no resto do jogo.
    if show_clock:
        use relogio_caixa
    use energia_caixa
    use inventory_button

    hbox:
        xpos 24 ypos IM_RODAPE + 10
        spacing 20
        textbutton _("Encerrar o tempo livre"):
            style "painel_botao"
            id "im_encerrar"
            action Return("encerrar")
        textbutton (_("Ver como mapa") if lista else _("Ver como lista")):
            style "painel_botao"
            id "im_lista"
            action [ToggleScreenVariable("lista"), SetField(persistent, "im_mapa_lista", not lista), SetScreenVariable("aberto", None)]
        frame:
            background Solid("#101820cc")
            padding (12, 8)
            yalign 0.5
            if renpy.variant("touch"):
                text (_("Role a lista e toque numa ação.") if lista else _("Toque num lugar para abrir; toque fora do painel para voltar ao mapa.")) style "nb_dica" xmaximum 728 id "im_mapa_dica"
            else:
                text _("Tab ou setas escolhem. Enter abre o lugar. Esc fecha a ficha.") style "nb_dica" xmaximum 728 id "im_mapa_dica"


screen im_mapa_camadas(est, foco, aberto=None, desl=None, interativo=True):
    # Camadas do mapa. interativo=False: só desenho (tela de deslocamento).
    fixed:
        xysize (config.screen_width, config.screen_height)
        add im_mapa_base()

        # Sprites: apagados (de outras rotas) e depois os da rota.
        for lg in est["apagados"]:
            $ cx = lg["cx"]
            fixed:
                pos (cx["x"], cx["y"]) anchor (0.5, 1.0)
                xysize (cx["w"], cx["h"])
                at im_apagado
                if cx["img"]:
                    add im_predio_imagem(cx)
                else:
                    add Solid("#3c4b57")

        for lg in est["focaveis"]:
            $ cx = lg["cx"]
            if interativo and aberto is None:
                button:
                    style "im_lugar"
                    id ("im_lugar_" + lg["id"])
                    pos (cx["x"], cx["y"]) anchor (0.5, 1.0)
                    xysize (cx["w"], cx["h"])
                    selected foco == lg["id"]
                    action [SetScreenVariable("foco", lg["id"]), SetScreenVariable("aberto", lg["id"])]
                    hovered SetScreenVariable("foco", lg["id"])
                    alt lg["alt"]
                    default_focus (foco == lg["id"])
                    if cx["img"]:
                        background None
                        hover_background None
                        selected_background None
                        selected_hover_background None
                    at (im_salta if im_animacoes_ligadas() else Transform())
                    use im_lugar_desenho(lg)
            else:
                fixed:
                    pos (cx["x"], cx["y"]) anchor (0.5, 1.0)
                    xysize (cx["w"], cx["h"])
                    if not cx["img"]:
                        add Solid("#3c4b57")
                    use im_lugar_desenho(lg)
        # Nomes depois dos prédios: a arte vizinha não pode cobrir o texto.
        for lg in est["focaveis"]:
            $ cx = lg["cx"]
            if cx["img"]:
                $ nome_lugar, pos_nome = _im_rotulo_lugar(lg["id"], cx, est["voce"])
                text nome_lugar style "im_nome_lugar" pos pos_nome xanchor 0.5
                # A pista fica presa ao nome, com ou sem gente no lugar.
                if lg.get("pista"):
                    $ px, py, pw, ph = im_pista_caixa(lg["pista_rotulo"], pos_nome)
                    if interativo and aberto is None:
                        # Toque ou clique abrem o lugar; o teclado continua só nos prédios.
                        button:
                            style "im_pista_botao"
                            id ("im_pista_" + lg["id"])
                            pos (px, py) xysize (pw, ph)
                            keyboard_focus False
                            action [SetScreenVariable("foco", lg["id"]), SetScreenVariable("aberto", lg["id"])]
                            hovered SetScreenVariable("foco", lg["id"])
                            alt lg["alt"]
                            use im_pista_etiqueta(lg["pista_rotulo"], pw, ph)
                    else:
                        fixed:
                            pos (px, py) xysize (pw, ph)
                            use im_pista_etiqueta(lg["pista_rotulo"], pw, ph)

        # Marcador "Você".
        if desl is not None and desl.get("marcador") and desl["de"] in est["lugares"] and desl["para"] in est["lugares"]:
            $ ini_voce, anc0 = _im_pos_voce(desl["de"])
            $ fim_voce, anc1 = _im_pos_voce(desl["para"])
            if im_animacoes_ligadas():
                add im_voce_disp() anchor anc1 at im_anda(ini_voce[0], ini_voce[1], fim_voce[0], fim_voce[1], MAPA_TEMPO_MARCADOR)
            else:
                add im_voce_disp() pos fim_voce anchor anc1
        elif est["voce"]:
            $ pos_voce, anc = _im_pos_voce(est["voce"])
            if im_animacoes_ligadas():
                add im_voce_disp() pos pos_voce anchor anc at im_voce_bob
            else:
                add im_voce_disp() pos pos_voce anchor anc

        # Balões por cima de tudo; o do lugar em foco (expandido) por último.
        if aberto is None:
            for lg in est["focaveis"]:
                if lg["pessoas"] and not (interativo and foco == lg["id"]):
                    use im_balao(lg, False, est["voce"], est)
            if interativo and foco in est["lugares"] and est["lugares"][foco]["pessoas"]:
                use im_balao(est["lugares"][foco], True, est["voce"], est)


screen im_lugar_desenho(lg):
    # Conteúdo do sprite: a arte (com brilho se há gente, cinza se fechado) ou
    # o retângulo com nome e estado escritos.
    $ cx = lg["cx"]
    if cx["img"]:
        if lg["estado_lugar"] == "fechado":
            add im_predio_imagem(cx) at im_fechado
        elif lg["pessoas"] and im_animacoes_ligadas():
            add im_predio_imagem(cx) at im_brilho
        else:
            add im_predio_imagem(cx)
    else:
        vbox:
            align (0.5, 0.5)
            spacing 2
            text lg["nome"] style "im_lugar_text" bold True xmaximum cx["w"] - 12
            if lg["estado"]:
                text lg["estado"] style "im_lugar_text" size 14 xmaximum cx["w"] - 12
            if lg["voce"]:
                text _("Você está aqui") style "im_lugar_text" size 14
            if lg.get("pista"):
                $ pw, ph = im_pista_caixa(lg["pista_rotulo"], (0, 0))[2:]
                fixed:
                    xysize (pw, ph) xalign 0.5
                    use im_pista_etiqueta(lg["pista_rotulo"], pw, ph)


screen im_pista_etiqueta(rotulo, w, h):
    # Etiqueta de papel com a ponta dobrada. A palavra é o sinal; a cor só
    # repete o papel dos balões, para ler igual em cinza e com tela pequena.
    fixed:
        xysize (w, h)
        add Solid("#2B2620")
        add Solid("#FBF6EC") pos (2, 2) xysize (w - 4, h - 4)
        # Dobra no canto: o triângulo escuro some dentro da borda.
        add Solid("#C9BC9F") pos (2, 2) xysize (14, 14)
        add Transform(Solid("#2B2620", xysize=(20, 3)), rotate=-45) pos (9, 9) anchor (0.5, 0.5)
        text rotulo style "im_pista_text" size im_pista_tamanho() xpos 22 yalign 0.5


screen im_balao(lg, expandido, lugar_voce=None, est=None):
    # Um balão por lugar, desenhado pela tela (moldura creme, contorno escuro,
    # ponta para o lugar). Compacto: retratos empilhados, ícone e uma linha.
    # Expandido (foco): uma linha por pessoa com sala, atividade e frase.
    $ n = min(len(lg["pessoas"]), IM_BALAO_MAX)
    $ marcador = _im_pos_voce(lugar_voce)[0] if lugar_voce else None
    $ pos_b, anc_b, anc_ponta = _im_pos_balao(lg["cx"], lg["balao"], n, expandido, marcador, lugar_voce == "galeria", im_pista_folga(lg))
    $ destacado = False
    if expandido and est:
        $ rotulos = []
        for lugar in est["focaveis"]:
            if lugar["cx"]["img"]:
                $ nome, (rx, ry) = _im_rotulo_lugar(lugar["id"], lugar["cx"], lugar_voce)
                $ metade = len(nome) * 5 + 8
                $ rotulos.append((rx - metade, ry - 4, rx + metade, ry + 28))
                if lugar.get("pista"):
                    $ px, py, pw, ph = im_pista_caixa(lugar["pista_rotulo"], (rx, ry))
                    $ rotulos.append((px - 4, py - 4, px + pw + 4, py + ph + 4))
            if lugar["id"] != lg["id"] and lugar["pessoas"]:
                $ bp, ba, ponta_outro = _im_pos_balao(lugar["cx"], lugar["balao"], min(len(lugar["pessoas"]), IM_BALAO_MAX), False, marcador, lugar_voce == "galeria", im_pista_folga(lugar))
                $ bx, by = bp[0] - IM_BALAO_COMPACTO_W * ba[0], bp[1] - 76 * ba[1]
                $ rotulos.append((bx - 4, by - 4, bx + IM_BALAO_COMPACTO_W + 4, by + 80))
        $ pos_b, anc_b, destacado = _im_balao_livre(pos_b, anc_b, n, rotulos, marcador)
    $ longe = all(p["longe"] for p in lg["pessoas"])
    fixed:
        pos pos_b anchor anc_b
        fit_first True
        frame:
            style "im_balao_borda"
            frame:
                style "im_balao"
                background Solid("#d9d6cf" if longe else "#FBF6EC")
                if expandido:
                    vbox:
                        xsize IM_BALAO_EXPANDIDO_W - 26
                        spacing 6
                        if destacado:
                            text lg["nome"] style "im_balao_text" bold True
                        for p in lg["pessoas"][:IM_BALAO_MAX]:
                            hbox:
                                spacing 8
                                add im_retrato(p["cid"], 56)
                                if im_icone(p["icone"]):
                                    add im_icone(p["icone"], 32) yalign 0.5
                                vbox:
                                    xsize IM_BALAO_EXPANDIDO_W - 140
                                    text (" · ".join([p["nome"], p["sub"], p["atividade"]] + p["marcas"])) style "im_balao_text" bold True
                                    if p["frase"]:
                                        text p["frase"] style "im_balao_text" size 14
                        if len(lg["pessoas"]) > IM_BALAO_MAX:
                            text __("+{n} pessoas").format(n=len(lg["pessoas"]) - IM_BALAO_MAX) style "im_balao_text" size 14
                else:
                    hbox:
                        spacing 8
                        fixed:
                            xysize (48 + 32 * (min(len(lg["pessoas"]), 4) - 1), 48)
                            for i, p in enumerate(lg["pessoas"][:4]):
                                add im_retrato(p["cid"], 48) xpos 32 * i
                        if len(lg["pessoas"]) > 4:
                            text "+%d" % (len(lg["pessoas"]) - 4) style "im_balao_text" yalign 0.5
                        if im_icone(lg["pessoas"][0]["icone"]):
                            add im_icone(lg["pessoas"][0]["icone"], 32) yalign 0.5
                        text im_balao_linha(lg) style "im_balao_text" yalign 0.5 xmaximum IM_BALAO_COMPACTO_W - 140
        if not destacado:
            add Transform(Solid("#2B2620", xysize=(16, 16)), rotate=45):
                xpos anc_ponta[0] ypos anc_ponta[1]
                xanchor 0.5 yanchor 0.5


screen im_painel_conteudo(lg, focar=True, entrar=True):
    # Salas, pessoas e ações de um lugar (painel e modo lista).
    $ alvo_foco = im_primeira_acao(lg) if focar else None
    vbox:
        spacing 10
        if lg["casa"]:
            textbutton (_("Voltar à equipe (encerrar o tempo livre)") if im_volta_ao_trabalho(im_semana_atual) else _("Ir para casa (encerrar o tempo livre)")):
                style "im_acao"
                default_focus focar
                action Return("encerrar")
            if im_minutos >= IM_CEDO_MINUTOS:
                text (__("Sobram {n} min: encerrando agora, você ganha +1 de energia.") if im_volta_ao_trabalho(im_semana_atual) else __("Sobram {n} min: indo agora, você ganha +1 de energia.")).format(n=im_minutos) style "nb_dica"
        elif lg["estado_lugar"] == "fechado" and not lg["salas"]:
            text lg["estado"] style "nb_dica"
        for p in lg["pessoas"]:
            if p["longe"]:
                text (p["nome"] + " · " + p["frase"]) style "nb_dica"
        for sala in lg["salas"]:
            hbox:
                spacing 12
                if sala["bg"]:
                    add Transform(im_bg_disp(sala["bg"]), xysize=(128, 72))
                vbox:
                    text sala["nome"] style "nb_secao" size 22
                    if sala["sub"]:
                        text sala["sub"] style "nb_dica" size 17
            if sala["estado"] != "aberto":
                text sala["motivo"] style "nb_dica"
            else:
                if entrar:
                    textbutton _("Entrar e explorar"):
                        style "im_acao"
                        id ("im_entrar_" + sala["id"])
                        action Return(("visitar", sala["id"]))
                        sensitive im_visita_disponivel(sala["id"], im_semana_atual)
                if not sala["gente"]:
                    text (_("Celina confere o programa no foyer.") if sala["id"] == "favor_cine_foyer" and celina_no_foyer() else _("Visitantes observam a exposição; sem conversa disponível agora.") if sala["id"] == "favor_aterro" and "exposicao" in (sala["bg"] or "") else _("Ninguém agora.")) style "nb_dica" size 18
                for p in sala["gente"]:
                    hbox:
                        spacing 12
                        add im_retrato(p["cid"], 72)
                        vbox:
                            xsize 440
                            text (" · ".join([p["nome"]] + p["marcas"])) style "nb_texto" size 21 bold True
                            text (p["frase"] or p["atividade"]) style "nb_texto" size 17
                            if p["desc"]:
                                text p["desc"] style "nb_dica" size 15
                for o in sala["ops"]:
                    button:
                        style "im_acao"
                        id ("im_acao_" + o["poi"] + "_" + o["acao"] + "_" + str(o["alvo"]))
                        sensitive o["ok"]
                        action Return(o["valor"])
                        default_focus (alvo_foco is not None and o["valor"] == alvo_foco)
                        alt "%s. %s.%s" % (o["rotulo"], o["detalhe"], (" " + o["motivo"]) if o["motivo"] else "")
                        hbox:
                            spacing 10
                            if im_icone(MAPA_ICONE_ACAO.get(o["acao"], "")):
                                add im_icone(MAPA_ICONE_ACAO[o["acao"]], 32) yalign 0.5
                            vbox:
                                text o["rotulo"] style "im_acao_text" size (30 if texto_maior_ativo() else 24)
                                text o["detalhe"] style "im_acao_detalhe" size (26 if texto_maior_ativo() else 20)
                                if o["motivo"]:
                                    text o["motivo"] style "im_acao_aviso" size (22 if texto_maior_ativo() else 17)
                                else:
                                    if o["aviso"]:
                                        text o["aviso"] style "im_acao_aviso" size (22 if texto_maior_ativo() else 17) id ("im_aviso_" + o["poi"] + "_" + str(o["alvo"]))
                                    text __("Depois disso sobram {n} min.").format(n=im_minutos - o["minutos"]) style "im_acao_detalhe" size (22 if texto_maior_ativo() else 17)


screen im_mapa_painel(est, lg):
    # Painel do lugar escolhido, do lado oposto ao lugar.
    $ esquerda = MAPA_LUGARES[lg["id"]]["ancora"][0] > MAPA_CIDADE["tamanho"][0] // 2
    frame:
        style "nb_painel"
        xpos (24 if esquerda else config.screen_width - IM_PAINEL_W - 24) ypos IM_TOPO + 10
        xysize (IM_PAINEL_W, IM_RODAPE - IM_TOPO - 20)
        padding (24, 20)
        vbox:
            spacing 8
            fixed:
                xfill True
                ysize 72
                text lg["nome"] style "nb_titulo" size 30 xsize 304 yalign .5
                textbutton _("Voltar (Esc)"):
                    style "painel_botao"
                    text_size (28 if texto_maior_ativo() else 24)
                    align (1.0, .5)
                    id "im_voltar_mapa"
                    action SetScreenVariable("aberto", None)
            text (lg["bairro"] + ((" · " + lg["trajeto"]) if lg["trajeto"] else "")) style "nb_dica"
            viewport:
                id "im_painel_vp"
                pagekeys True
                mousewheel True
                draggable True
                scrollbars "vertical"
                style_prefix "nb"
                ysize IM_RODAPE - IM_TOPO - 210
                vbox:
                    xsize IM_PAINEL_W - 70
                    use im_painel_conteudo(lg)
            text __("Sobram {n} min de tempo livre.").format(n=im_minutos) style "nb_dica"


screen im_mapa_lista(est):
    # Modo lista (acessível): um bloco por lugar aceso, na ordem do teclado,
    # com pessoas e ações.
    frame:
        xpos 24 ypos IM_TOPO + 10
        xysize (config.screen_width - 48, IM_RODAPE - IM_TOPO - 20)
        background Solid("#101820")
        padding (24, 20)
        viewport:
            id "im_lista_vp"
            pagekeys True
            mousewheel True
            draggable True
            scrollbars "vertical"
            style_prefix "nb"
            vbox:
                spacing 24
                xsize config.screen_width - 140
                for i, lg in enumerate(est["focaveis"]):
                    frame:
                        style "nb_cartao"
                        vbox:
                            spacing 6
                            hbox:
                                spacing 16
                                text lg["nome"] style "nb_titulo" size 28 yalign 0.5
                                if lg.get("pista"):
                                    $ pw, ph = im_pista_caixa(lg["pista_rotulo"], (0, 0))[2:]
                                    fixed:
                                        xysize (pw, ph) yalign 0.5
                                        use im_pista_etiqueta(lg["pista_rotulo"], pw, ph)
                            text (" · ".join([x for x in (lg["bairro"], lg["trajeto"], lg["estado"]) if x])) style "nb_dica"
                            use im_painel_conteudo(lg, i == 0)


# ---------------- o mapa no celular, em tela cheia e o "aonde ir" ----------------

init python:
    # Começo do nome do cenário -> lugar do mapa. "trabalho" é a empresa da rota. O nome do próprio
    # lugar (casarao_, bandejao_...) já vale sem entrar aqui. Rua, ponto e ônibus ficam sem lugar.
    MAPA_CENARIOS = (
        ("quarto_", "republica"), ("cozinha_", "republica"), ("favor_republica_", "republica"),
        ("joice_", "casa_joice"), ("favor_jardim_joice", "casa_joice"),
        ("startup_", "casarao"), ("copa_casarao_", "casarao"), ("cafe_casarao_", "casarao"),
        ("compasso_", "torre_vertice"), ("torre_", "torre_vertice"), ("central_atendimento_", "torre_vertice"),
        ("sala_arquivo_", "torre_vertice"), ("copa_torre_", "torre_vertice"), ("cafe_torre_", "torre_vertice"),
        ("refeitorio_torre_", "torre_vertice"), ("sala_servidores", "trabalho"),
        ("escritorio_medica", "instituto"), ("fachada_instituto_", "instituto"), ("saude_consultorio_", "instituto"),
        ("escritorio_", "predio_projeto"), ("sala_reunioes_", "predio_projeto"), ("empresa_", "predio_projeto"),
        ("refeitorio_", "predio_projeto"), ("campus_", "predio_projeto"), ("biblioteca_", "predio_projeto"),
        ("laboratorio_", "predio_projeto"), ("demo_day_", "aceleradora"), ("mostra_", "aceleradora"),
        ("favor_praca_", "praca_campus"), ("favor_orla_", "orla"), ("praia_", "orla"),
        ("favor_aterro_", "aterro"), ("copa_aterro_", "aterro"), ("favor_mercado_", "mercado"), ("atelie_", "mercado"),
        ("favor_cine_", "cineclube"), ("favor_galeria_", "galeria"), ("favor_academia_", "academia"), ("favor_pontes_", "pontes"),
        ("favor_ladeira_", "pontes"), ("ladeira_", "pontes"), ("gente_padaria_", "padaria"), ("gente_campo_", "aterro"))
    MAPA_COMO = {"onibus": _("{n} minutos de ônibus"), "metro": _("{n} minutos de metrô"),
                 "calcada": _("{n} minutos a pé"), "campus": _("{n} minutos a pé"),
                 "elevador": _("{n} minutos de elevador"), "escada": _("{n} minutos pela escada")}

    def mapa_lugar_do_cenario(cenario):
        """O lugar do mapa que o fundo mostra, ou None quando o fundo não diz."""
        if cenario.startswith("cidade_"):
            return CIDADE_PLANOS.get(cenario[7:], {}).get("lugar")
        lugar = next((l for comeco, l in MAPA_CENARIOS if cenario.startswith(comeco)), None)
        if lugar == "trabalho":
            return CIDADE_TRABALHO[current_route()]
        return lugar or next((l for l in MAPA_LUGARES if cenario.startswith(l + "_")), None)

    def mapa_lugar_atual():
        """Onde a pessoa está: a sala do tempo livre ou o fundo da cena. None quando não dá para saber."""
        lugar = im_lugar_do_poi(store.im_local) if store.im_semana_atual else None
        return lugar or mapa_lugar_do_cenario((renpy.get_attributes("bg") or ("",))[0])

    def mapa_nome_curto(lid):
        return __(MAPA_LUGARES[lid].get("rotulo", MAPA_LUGARES[lid]["nome"])).split(" (")[0]

    def mapa_situacao():
        if store.im_semana_atual:
            return __("Você está livre até as {hora}.").format(hora=im_hora_texto(store.im_fim))
        lugar = mapa_lugar_atual()
        if lugar is None:
            return __("O mapa abre só para consulta.")
        if lugar == MAPA_CASA:
            return __("Você está em casa. O mapa abre só para consulta.")
        if lugar == CIDADE_TRABALHO[current_route()]:
            return __("Você está no trabalho. O mapa abre só para consulta.")
        return __("Você está em: {lugar}. O mapa abre só para consulta.").format(lugar=mapa_nome_curto(lugar))

    def mapa_quando_livre():
        if cel_rota() is None:
            return __("Você ainda não tem tempo livre marcado.")
        semana = cel_semana()
        dados = im_dados(semana)
        if not dados or im_bloco_concluido(semana, "principal"):
            return __("O tempo livre desta semana já passou.")
        return __("Seu tempo livre: {dia}, a partir das {hora}.").format(dia=__(dados["dia"]).lower(), hora=im_hora_texto(dados["inicio"]))

    def mapa_estado_celular():
        """O mapa do tempo livre sem os balões: quem está em cada lugar fica no cartão."""
        est = im_mapa_estado(cel_semana())
        est["voce"] = mapa_lugar_atual()
        for lg in est["lugares"].values():
            lg["quem"] = [p["nome"] for p in lg["pessoas"] if not p["longe"]] if store.im_semana_atual else []
            lg["pessoas"], lg["pista"] = [], None
            # A leitura em voz diz o mesmo que o cartão do lugar.
            lg["alt"] = " ".join(t for t in (lg["nome"] + ".", mapa_quem_texto(lg), mapa_caminho(lg["id"])[0]) if t)
        return est

    def mapa_caminho(lid):
        """(texto, minutos) do lugar atual até lid. Sem saber de onde se sai, não há trajeto."""
        aqui = mapa_lugar_atual()
        if aqui is None:
            return "", 0
        if aqui == lid:
            return __("Você está aqui."), 0
        minutos, meio = im_trajeto_lugares(aqui, lid) or (40, "onibus")
        como = __(MAPA_COMO.get(meio, MAPA_COMO["calcada"])).format(n=minutos)
        if store.im_semana_atual:
            agora = store.game_hour * 60 + store.game_minute
            return __("{como}. Você chega às {hora}.").format(como=como, hora=im_hora_texto(_im_hm(agora + minutos))), minutos
        return __("Fica a {como}.").format(como=como), minutos

    def mapa_lista_nomes(nomes):
        return nomes[0] if len(nomes) == 1 else __("{a} e {b}").format(a=", ".join(nomes[:-1]), b=nomes[-1])

    def mapa_quem_texto(lg):
        if not lg["quem"]:
            return ""
        if len(lg["quem"]) == 1:
            return __("{nome} está lá.").format(nome=lg["quem"][0])
        return __("{nomes} estão lá.").format(nomes=mapa_lista_nomes(lg["quem"]))

    def im_ir_para(poi):
        """Fecha o celular, a mochila ou o notebook e faz a viagem no tempo livre."""
        store.im_destino = poi
        if len(renpy.game.contexts) > 1:
            renpy.jump_out_of_context("im_intermissao.destino")
        while renpy.call_stack_depth() > store.im_escolhendo:
            renpy.pop_call()
        renpy.jump("im_intermissao.destino")


style mapa_cartao is empty:
    background rw_placa("#fdf9ec")
    padding (30, 24)


screen app_mapa(aparelho="celular"):
    modal True
    zorder 110
    default cheio = False
    default foco = mapa_lugar_atual()
    default aberto = None
    $ est = mapa_estado_celular()
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    if cheio:
        use mapa_cheio(est, foco, aberto)
    else:
        $ voce = est["voce"]
        # Sem lugar conhecido, o recorte mostra o meio da cidade e não marca ninguém.
        $ px, py = (est["lugares"][voce]["cx"]["x"], est["lugares"][voce]["cx"]["y"]) if voce else (960, 606)
        $ altura = 540 if toque else 628
        $ corte_x, corte_y = max(0, min(1920 - 612, px - 306)), max(0, min(1080 - altura, py - 380))
        use celular_moldura(cel_app_nome("mapa"), cel_cor(), sub=(__("tempo livre") if im_semana_atual else cel_dia_texto()), fundo="#fdfcf7"):
            fixed:
                xysize (612, altura)
                fixed:
                    xysize (1920, 1080)
                    at Transform(crop=(corte_x, corte_y, 612, altura))
                    use im_mapa_camadas(dict(est, voce=None), None, voce, None, False)
                if voce:
                    frame:
                        style "empty"
                        background rw_placa(cel_cor())
                        padding (18, 8)
                        pos (max(150, min(462, px - corte_x)), max(8, py - corte_y - est["lugares"][voce]["cx"]["h"] - 60))
                        xanchor 0.5
                        text __("Você: {lugar}").format(lugar=mapa_nome_curto(voce)) style "cel_texto" size (27 if maior else 23) bold True id "mapa_voce"
            vbox:
                pos (28, altura + 18)
                xsize 556
                spacing 8
                if voce:
                    text mapa_nome_curto(voce) style "cel_escuro" size (32 if maior else 31 if toque else 27) bold True
                text mapa_situacao() style "cel_escuro" size (31 if toque else 27 if maior else 23) id "mapa_situacao"
                textbutton _("Abrir em tela cheia"):
                    style "cel_folha_principal"
                    id "mapa_tela_cheia"
                    if toque:
                        yminimum 112
                        text_yalign .5
                    xfill True
                    text_size (31 if toque else 28 if maior else 25)
                    default_focus True
                    action SetScreenVariable("cheio", True)


screen mapa_cheio(est, foco, aberto):
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    $ livre = bool(im_semana_atual)
    key "game_menu" action SetScreenVariable("cheio", False)
    add Solid("#101820")
    use im_mapa_camadas(est, foco)
    if not livre:
        # Só para consulta: a cidade fica mais apagada, como no trabalho.
        add Solid("#10182055")
    frame:
        style "im_barra"
        xfill True
        ysize (112 if toque else IM_TOPO)
        padding (40, 0)
        hbox:
            yalign 0.5
            spacing 26
            text im_hora_texto((game_hour, game_minute)) style "cel_texto" size 34 bold True yalign 0.5
            text ((cel_dia_texto().capitalize() + ". ") if livre else "") + mapa_situacao() style "cel_texto" size (31 if toque else 30 if maior else 26) yalign 0.5 id "mapa_barra"
        textbutton _("Voltar ao celular"):
            style "cel_folha_botao"
            id "mapa_voltar"
            xalign 1.0
            yalign 0.5
            text_size (31 if toque else 28 if maior else 24)
            if toque:
                yminimum 112
                text_yalign .5
            action SetScreenVariable("cheio", False)
    $ lg = est["lugares"].get(aberto or est["voce"])
    if lg:
        use mapa_cheio_cartao(est, lg)
    else:
        frame:
            style "mapa_cartao"
            align (0.99, 0.97)
            xsize 640
            vbox:
                spacing 12
                text _("Escolha um lugar no mapa.") style "cel_escuro" size (34 if maior else 28) bold True
                if not livre:
                    text mapa_quando_livre() style "cel_escuro" size (31 if toque else 30 if maior else 26)


screen mapa_cheio_cartao(est, lg):
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    $ livre = bool(im_semana_atual)
    $ caminho, minutos = mapa_caminho(lg["id"])
    frame:
        style "mapa_cartao"
        xalign 0.99
        yalign (0.97 if lg["cx"]["y"] < 700 or lg["cx"]["x"] < 1100 else 0.14)
        xsize 640
        vbox:
            spacing 12
            text mapa_nome_curto(lg["id"]) style "cel_escuro" size (40 if maior else 34) bold True id "mapa_cartao_nome"
            if mapa_quem_texto(lg):
                text mapa_quem_texto(lg) style "cel_escuro" size (31 if toque else 30 if maior else 26)
            if caminho:
                text caminho style "cel_escuro" size (31 if toque else 30 if maior else 26) bold livre id "mapa_cartao_caminho"
            if not livre:
                text mapa_quando_livre() style "cel_escuro" size (31 if toque else 30 if maior else 26) bold True id "mapa_cartao_quando"
            elif minutos or lg["id"] != est["voce"]:
                $ salas = [s for s in lg["salas"] if s["estado"] == "aberto"]
                if not salas:
                    text (_("Ir para casa encerra o tempo livre.") if lg["casa"] else (lg["estado"] or _("Fechado agora."))) style "cel_escuro" size (31 if toque else 28 if maior else 24)
                elif not im_escolhendo:
                    text _("Termine o que está fazendo antes de sair.") style "cel_escuro" size (31 if toque else 28 if maior else 24)
                elif not any(im_visita_disponivel(s["id"], im_semana_atual) for s in salas):
                    text _("Não dá tempo de ir agora.") style "cel_escuro" size (31 if toque else 28 if maior else 24)
                else:
                    viewport:
                        id "mapa_salas"
                        ysize min(len(salas) * (122 if toque else 72 if maior else 66), 430)
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_unscrollable "hide"
                        vscrollbar_xsize 14
                        vscrollbar_base_bar Solid("#dcdfe5")
                        vscrollbar_thumb Solid("#5d6472")
                        vscrollbar_hover_thumb Solid("#17141f")
                        vbox:
                            xsize 560
                            spacing 10
                            for s in salas:
                                textbutton (_("Ir para lá") if len(salas) == 1 else __("Ir: {sala}").format(sala=s["nome"])):
                                    style "cel_folha_principal"
                                    id ("mapa_ir_" + s["id"])
                                    if toque:
                                        yminimum 112
                                        text_yalign .5
                                    xfill True
                                    text_size (31 if toque else 28 if maior else 25)
                                    sensitive im_visita_disponivel(s["id"], im_semana_atual)
                                    action Function(im_ir_para, s["id"])


# Aberto pelo cartão do favor, por cima do notebook. Só mostra: ir é outro botão, e nada é gasto aqui.
screen mapa_aonde(favor_id):
    modal True
    zorder 190
    $ onde = favor_aonde(favor_id)
    $ maior = texto_maior_ativo()
    if onde:
        $ est = mapa_estado_celular()
        $ cx = est["lugares"][onde["lugar"]]["cx"]
        $ meio_y = cx["y"] - cx["h"] // 2
        key "game_menu" action Hide("mapa_aonde")
        use im_mapa_camadas(est, None, onde["lugar"], None, False)
        add "gui/celular/foco_mapa.webp" pos (cx["x"], meio_y) anchor (0.5, 0.5)
        frame:
            style "mapa_cartao"
            xsize 700
            pos ((cx["x"] + 170) if cx["x"] < 1000 else (cx["x"] - 870), max(100, min(1080 - 460, meio_y - 130)))
            vbox:
                spacing 12
                text mapa_nome_curto(onde["lugar"]) style "cel_escuro" size (38 if maior else 32) bold True id "aonde_lugar"
                text onde["encontro"] style "cel_escuro" size (30 if maior else 26)
                text onde["favor"] style "cel_escuro" size (27 if maior else 23) color "#4a5057"
                if onde["motivo"]:
                    text onde["motivo"] style "cel_escuro" size (28 if maior else 24) bold True id "aonde_motivo"
                hbox:
                    spacing 16
                    if onde["ir"]:
                        textbutton _("Ir para lá"):
                            style "cel_folha_principal"
                            id "aonde_ir"
                            text_size (28 if maior else 25)
                            action Function(im_ir_para, onde["poi"])
                    textbutton _("Voltar ao notebook"):
                        style "cel_folha_botao"
                        id "aonde_voltar"
                        text_size (28 if maior else 25)
                        default_focus True
                        action Hide("mapa_aonde")


# ---------------- deslocamento ----------------

screen im_deslocamento(semana, desl):
    # O marcador "Você" anda no mapa (~1 s). Clique, Enter ou Espaço pulam.
    modal True
    zorder 50
    $ est = im_mapa_estado(semana)
    use im_mapa_camadas(est, None, None, desl, False)
    frame:
        style "im_barra"
        xfill True
        text desl["texto"] style "im_barra_text"
    button:
        xysize (config.screen_width, config.screen_height)
        background None
        alt desl["texto"]
        action Return(True)
    key "dismiss" action Return(True)
    timer MAPA_TEMPO_MARCADOR action Return(True)


screen im_transicao(desl, cartao=False):
    # O cartão preserva o contexto do trajeto, sem movimento nem relógio animado.
    modal True
    default pode_pular = False
    timer 0.35 action SetScreenVariable("pode_pular", True)
    zorder 60
    if cartao:
        add im_transicao_fundo(desl) id "im_transicao_ilustracao"
        frame:
            style "nb_painel"
            align (0.5, 0.5)
            xmaximum 1400
            text desl["texto_curto"] style "nb_texto" size (34 if texto_maior_ativo() else 28) text_align 0.5 id "im_transicao_cartao"
        timer MAPA_TEMPO_CARTAO action Return(True)
    else:
        if im_animacoes_ligadas():
            add im_transicao_viva(desl) at im_zoom_lento(desl["duracao"]) id "im_transicao_ilustracao"
        else:
            add im_transicao_fundo(desl) id "im_transicao_ilustracao"
        frame:
            yalign 1.0
            xfill True
            background Solid("#101820d8")
            padding (40, 24)
            hbox:
                spacing 40
                vbox:
                    text desl["meio_nome"] style "nb_titulo" size 36
                    text desl["texto"] style "nb_texto"
                if desl.get("relogio", True):
                    if im_animacoes_ligadas():
                        add DynamicDisplayable(im_relogio_anim, desl["hora_ini"], desl["hora_fim"], desl["duracao"]) yalign 0.5
                    else:
                        text (im_hora_texto(_im_hm(desl["hora_ini"])) + " → " + im_hora_texto(_im_hm(desl["hora_fim"]))) size 40 bold True color "#ffffff" yalign 0.5
                text _("Clique ou pressione Enter para pular o deslocamento.") style "nb_dica" yalign 0.5
        timer desl["duracao"] action Return(True)
    if pode_pular:
        button:
            xysize (config.screen_width, config.screen_height)
            background None
            alt desl["texto"]
            action Return(True)
        key "dismiss" action Return(True)


# ---------------- abertura, fechamento e parada ----------------

screen im_abertura_cartao(semana):
    modal True
    zorder 50
    $ info = im_abertura_info(semana)
    add Solid("#000000c8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1100
        vbox:
            spacing 16
            text info["titulo"] style "nb_titulo"
            text info["quando"] style "nb_texto"
            for linha in info["descontos"]:
                text linha style "nb_texto" color "#ffcf8a"
            text info["energia"] style "nb_texto"
            use im_agenda_rotina(semana)
            text _("Escolha onde passar este tempo. Não cabe tudo. Nada aqui é obrigatório para aprender: o que o projeto pede acontece nas cenas.") style "nb_dica" xmaximum 1000
            hbox:
                spacing 20
                textbutton _("Abrir o mapa"):
                    style "nb_botao"
                    id "im_abrir_mapa"
                    default_focus True
                    action Return("mapa")
                textbutton _("Pular o tempo livre"):
                    style "nb_botao"
                    id "im_pular"
                    action Return("pular")


screen im_resumo(semana):
    modal True
    zorder 50
    $ r = im_resumo_dados(semana)
    add Solid("#000000c8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1300
        vbox:
            spacing 12
            text _("Fim do tempo livre · Semana [semana]") style "nb_titulo"
            viewport:
                id "im_resumo_vp"
                mousewheel True
                draggable True
                scrollbars "vertical"
                style_prefix "nb"
                ymaximum 640
                vbox:
                    spacing 8
                    xsize 1180
                    text _("O que você fez") style "nb_secao"
                    if r["acoes"]:
                        for a in r["acoes"]:
                            text "· " + a style "nb_texto" size 24
                    else:
                        text _("Nada desta vez.") style "nb_texto" size 24
                    if r["amizade"]:
                        text _("Amizade") style "nb_secao"
                        for nome, v in r["amizade"]:
                            text "· %s +%s" % (nome, ("%.1f" % v).replace(".", ",")) style "nb_texto" size 24
                    if r["pistas"]:
                        text _("Pistas novas") style "nb_secao"
                        for t in r["pistas"]:
                            text "· " + t style "nb_texto" size 24
                    if r["extra"]:
                        text _("Registro extra no notebook") style "nb_secao"
                        text "· " + r["extra"] style "nb_texto" size 24
                    text __("Energia: {a} → {b} ({estado})").format(a=r["energia_inicio"], b=r["energia"], estado=energia_estado()) style "nb_texto" size 24
                    if r["trajetos"]:
                        text im_resumo_caminho(r) style "nb_texto" size 24
                    if r["encerrou_cedo"]:
                        text (_("Você encerrou o tempo livre mais cedo.") if im_volta_ao_trabalho(semana) else _("Você foi para casa mais cedo.")) style "nb_texto" size 24
                    if r["fora"]:
                        text __("Ficou para outra vez: {lista}.").format(lista=", ".join(r["fora"])) style "nb_dica" xmaximum 1160
                    text _("Escolher é deixar algo de fora: é a mesma conta da capacidade no planejamento.") style "nb_dica" xmaximum 1160
            textbutton _("Continuar"):
                style "nb_botao"
                id "im_resumo_continuar"
                xalign 1.0
                default_focus True
                action Return(True)


# A última imagem da semana: uma coisa que a semana seguinte responde. Semana sem resposta não entra
# aqui e fica só com o fundo. "linhas" são pares (rótulo, valor); "de" é quem mandou a mensagem, que
# também chega ao Papo, em "conversa".
define IM_GANCHOS = {
    ("startup", 1): {"fundo": "quarto_noite_mesa", "titulo": _("GranaGo · lançamentos"),
        "linhas": ((_("19h40 · Lanche"), _("R$ 7,00")), (_("19h40 · Lanche"), _("R$ 7,00"))),
        "texto": _("Você comprou um biscoito só.")},
    ("startup", 3): {"fundo": "quarto_noite_mesa", "de": "st_techlead", "conversa": "grupo_startup",
        "texto": _("Achei o lanche das 19h40. Davi, traz os três celulares segunda?")},
    ("startup", 4): {"fundo": "startup_coworking_noite", "titulo": _("Painel da GranaGo"),
        "linhas": ((_("Cadastros"), _("mais de 1.000")), (_("Voltam depois de 30 dias"), _("22%"))),
        "texto": _("Onde foram parar os outros?")},
    ("startup", 7): {"fundo": "quarto_noite_mesa", "titulo": _("Loja de aplicativos"),
        "linhas": ((_("GranaGo 1.0"), _("Em análise")),),
        "texto": _("Ainda ninguém pode baixar.")},
    ("saude", 5): {"fundo": "quarto_noite_mesa", "de": "doutora_2", "conversa": "doutora_2",
        "texto": _("Descobri um jeito de fazer os resumos do grupo bem mais rápido! Segunda eu conto 🙂")},
    ("saude", 7): {"fundo": "escritorio_interior_noite", "titulo": _("Teste de resistência do cadastro"),
        "linhas": ((_("Parou às"), _("03h00")), (_("Erro registrado"), _("nenhum"))),
        "texto": _("Ontem também parou às três.")},
    ("corporativo", 1): {"fundo": "quarto_noite_mesa", "titulo": _("Chamado 48213"),
        "linhas": ((_("Estado"), _("Resolvido")), (_("Solução"), _("em branco"))),
        "texto": _("Resolvido como?")},
    ("corporativo", 4): {"fundo": "compasso_escritorio_noite", "titulo": _("Regras antigas do SGC"),
        "linhas": ((_("Quem sabe explicar"), "[NOME_CO_LEGADO]"), (_("Até quando"), _("março"))),
        "texto": _("E depois de março?")},
    ("corporativo", 7): {"fundo": "compasso_escritorio_noite", "titulo": _("Portaria · janela de mudança"),
        "linhas": ((_("Entrada"), _("sexta, 23h30")), (_("Nome na lista"), "[player_name]")),
        "texto": _("O prédio vai estar quase vazio.")},
}

init python:
    def im_gancho_entregar(semana):
        gancho = IM_GANCHOS.get((current_route(), semana), {})
        if "conversa" in gancho:
            conversa_entregar(gancho["conversa"], "fim_semana_%d" % semana, gancho["de"], __(gancho["texto"]))

screen im_parada(semana, novos):
    # Ponto de parada: uma imagem, o nome da semana e a saída. O resumo só abre a pedido.
    modal True
    zorder 50
    default resumo = False
    $ maior = texto_maior_ativo()
    $ gancho = IM_GANCHOS.get((current_route(), semana))
    if gancho:
        add im_bg_disp(gancho["fundo"])
        add Solid("#070d13b0")
        if not resumo:
            use im_parada_imagem(gancho)
    else:
        add Solid("#000000d8")
    if resumo:
        use im_parada_resumo(novos)
    vbox:
        xalign 0.5
        yalign (0.93 if gancho or resumo else 0.5)
        spacing 22
        text _("Fim da semana [semana]") style "cel_texto" size (30 if maior else 25) color "#d7dde4" xalign 0.5 id "im_parada_titulo"
        hbox:
            xalign 0.5
            spacing 20
            textbutton _("Continuar"):
                style "cel_principal"
                id "im_parada_continuar"
                padding (54, 18)
                text_size (36 if maior else 31)
                default_focus True
                action Return(True)
            textbutton _("Salvar"):
                style "cel_botao"
                id "im_parada_salvar"
                yalign 0.5
                text_size (28 if maior else 23)
                action ShowMenu("save")
            textbutton _("Voltar ao menu"):
                style "cel_botao"
                id "im_parada_menu"
                yalign 0.5
                text_size (28 if maior else 23)
                action MainMenu(confirm=True)
            textbutton (_("Fechar o resumo") if resumo else _("Ver o resumo")):
                style "cel_botao"
                id "im_parada_ver_resumo"
                yalign 0.5
                text_size (28 if maior else 23)
                action ToggleScreenVariable("resumo")


screen im_parada_imagem(gancho):
    $ maior = texto_maior_ativo()
    frame:
        style "empty"
        background rw_placa("#fdfcf7")
        padding (44, 36)
        xsize 860
        xalign 0.5
        yalign 0.38
        id "im_parada_imagem"
        vbox:
            spacing 20
            if "de" in gancho:
                hbox:
                    spacing 24
                    add contato_redondo(gancho["de"], 120)
                    vbox:
                        yalign 0.5
                        spacing 6
                        text im_nome(gancho["de"]) style "cel_escuro" size (32 if maior else 27) bold True
                        text _("mensagem nova") style "cel_escuro" size (26 if maior else 21) color "#4a5057"
            else:
                text gancho["titulo"] style "cel_escuro" size (29 if maior else 24) color "#4a5057"
                for rotulo, valor in gancho["linhas"]:
                    fixed:
                        xsize 772
                        yfit True
                        text rotulo style "cel_escuro" size (36 if maior else 31)
                        text valor style "cel_escuro" size (36 if maior else 31) bold True xalign 1.0
                    add Solid("#dcdfe5", xysize=(772, 2))
            text gancho["texto"] style "cel_escuro" size (38 if maior else 33) id "im_parada_texto"


screen im_parada_resumo(novos):
    $ n_reg, total_reg = registros_contagem()
    $ adequadas, com_apoio = resumo_decisoes()
    $ tl = tempo_livre_resumo()
    $ tamanho = 29 if texto_maior_ativo() else 24
    frame:
        style "nb_painel"
        xalign 0.5
        yalign 0.35
        xsize 1300
        vbox:
            spacing 12
            if novos:
                text _("Registros desta semana") style "nb_secao"
                for t in novos:
                    text "· " + t style "nb_texto" size tamanho
            text __("Notebook: [n_reg] de [total_reg] registros · Extras: {a} de {b}").format(a=tl["extras"][0], b=tl["extras"][1]) style "nb_texto" size tamanho
            text _("Decisões adequadas na primeira tentativa: [adequadas] · com revisão orientada: [com_apoio]") style "nb_texto" size tamanho
            text __("Pistas: {a} · {energia}").format(a=tl["pistas"], energia=energia_hud_texto()) style "nb_texto" size tamanho id "im_parada_numeros"


# ---------------- HUD e epílogo ----------------

screen energia_caixa():
    # Chip da faixa superior, à esquerda do relógio (hud_faixa.rpy).
    use hud_energia


screen energia_hud():
    # Overlay para diálogos e atividades; o mapa desenha a própria caixa (ver clock_screen.rpy).
    zorder 70
    if energia_mostrar and not main_menu and not _menu and not renpy.get_screen("im_transicao") and not renpy.get_screen("im_mapa"):
        use energia_caixa


screen im_resumo_tempo_livre():
    # Linha do tempo livre no quadro de números da retrospectiva (finais_tela.rpy).
    $ tl = tempo_livre_resumo()
    vbox:
        spacing 2
        text __("Tempo livre: mentoria {a} de {b} · pistas {p} (usadas {u}) · extras {e} de {t}").format(
            a=tl["mentoria"][0], b=tl["mentoria"][1], p=tl["pistas"], u=tl["pistas_usadas"],
            e=tl["extras"][0], t=tl["extras"][1]) style "nb_dica" size epi_tam(22)
