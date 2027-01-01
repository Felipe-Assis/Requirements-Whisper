# planos_g2.rpy
# -------------------------------
# CENAS EXTERNAS E DA CIDADE EM PLANOS (feira, varal, Pontes, Copa)
# -------------------------------
# Segue o mecanismo de data/escritorios_profundidade.rpy: o nome do bg diz o plano, e dele
# saem o móvel na frente das pessoas, a sombra dos pés e as posições. As artes são montadas
# por tools/cenarios/planos_g2.py. Um corte de plano dentro de um favor é
#     $ g2_corte("feira_mesa")
#     show favor_nair neutral at planos_pessoa(1590, 1180, 0.66)
#     with corte_de_plano
# O corte não usa "scene": a história do favor devolve ao chamador o que já estava na tela.

init python:
    # nome do plano: (móvel na frente?, piso, lugar cujo som ele herda)
    G2_PLANOS = {
        "feira_mesa": (True, (402, 1179), "favor_praca_feira_ocupada"),
        "varal_corda": (False, (545, 800), "favor_aterro_abrigo"),
        "animais_sala": (True, (292, 1300), "favor_pontes_sala_plantao"),
        "pontes_rua": (False, (365, 1480), "favor_pontes_entrada"),
        "copa_mesa": (True, (470, 1010), "copa_aterro_dia"),
    }
    # Planos abertos que já existiam: só ganham a perspectiva, para a sombra dos pés.
    G2_ABERTOS = {
        "favor_praca_feira_ocupada": (362, 1272), "favor_praca_feira_ocupada_noite": (362, 1272),
        "favor_praca_manha": (262, 1272), "favor_praca_tarde": (262, 1272), "favor_praca_noite": (262, 1272),
        "favor_orla_manha": (400, 960), "favor_orla_tarde": (400, 960), "favor_orla_poente": (400, 960), "favor_orla_noite": (400, 960),
        "copa_aterro_dia": (487, 937), "copa_aterro_poente": (487, 937), "copa_aterro_noite": (487, 937),
        "favor_aterro_abrigo": (487, 937), "favor_aterro_abrigo_exposicao": (487, 937), "favor_aterro_abrigo_noite": (487, 937),
    }

    def g2_luzes(nome):
        """As luzes em que o plano foi pintado. Só a mesa da Copa tem a do sol baixo."""
        return ("", "_poente", "_noite") if nome == "copa_mesa" else ("", "_noite")

    for _g2_nome in G2_PLANOS:
        for _g2_luz in g2_luzes(_g2_nome):
            renpy.image("bg " + _g2_nome + _g2_luz, "images/planos_g2/%s_fundo%s.webp" % (_g2_nome, _g2_luz))

    def g2_plano(nome):
        """O plano na luz da hora."""
        luz = "_noite" if time_period() == "noite" else "_poente" if sol_baixo() else ""
        return nome + (luz if luz in g2_luzes(nome) else "")

    def g2_plano_base(nome):
        return nome.replace("_noite", "").replace("_poente", "")

    def g2_cam25_animal(x, y, z, t=1.6):
        """cam25_foco com o animal no plano do fundo: ele está deitado ou parado no cenário,
        e não pode deslizar sobre a almofada quando a câmera anda."""
        cam25_foco(x, y, z, t=t)
        bicho = renpy.game.context().scene_lists.get_displayable_by_tag("master", "favor_animal")
        if bicho is None or not store.cam25_camera:
            return
        caixa = bicho
        while isinstance(caixa, renpy.display.motion.Transform):
            caixa = caixa.child
        if not isinstance(caixa, renpy.display.layout.MultiBox):
            caixa = Fixed(bicho)
        nome = ("favor_animal",) + renpy.get_attributes("favor_animal")
        # Sem esconder antes, a câmera herdaria o zoom e a posição de favor_chao.
        renpy.hide("favor_animal")
        renpy.show(nome, what=caixa, at_list=[cam25_fundo(1200.0, 0.0, cam_tempo(t))])

    def g2_animal(pose, x, y, z):
        """Põe o animal no chão do lugar, sem nada da câmera anterior."""
        renpy.hide("favor_animal")
        renpy.show("favor_animal " + pose, at_list=[favor_chao(x, y, z)])

    def g2_bento(expressao="neutral", x=1480, y=1072, z=0.60, zorder=0):
        """Bento num lugar do plano; sem lugar, atrás da mesa dos folhetos."""
        config.show("favor_pessoa", what=rosto_vivo("images/characters/bento/%s.png" % expressao, "favor_pessoa", "favor_bento"),
                   at_list=[planos_pessoa(x, y, z)], zorder=zorder)

    def g2_bento_pose(pose, transform, zorder=0, quem="favor_bento"):
        config.show("favor_pessoa", what=rosto_vivo("images/planos_g2/pessoas/%s.webp" % pose, "favor_pessoa", quem),
                   at_list=[transform], zorder=zorder)

    def g2_some():
        """Tira o elenco de cena, antes de um corte ou de uma ilustração."""
        for tag in FAVORES_TAGS_CENA + tuple(COPA_POSES) + ("servico_local", "varal_exposicao"):
            renpy.hide(tag)

    def g2_corte(nome=None, foco=None, some=True):
        """Troca o enquadramento. Quem continua é mostrado depois, e "with corte_de_plano" abre
        tudo junto. Sem nome, só troca de lugar no mesmo fundo. foco: onde a câmera já está
        quando o plano abre."""
        g2_some()
        if nome:
            cam25_corta()
            renpy.show("bg " + g2_plano(nome))
        if foco:
            cam25_foco(*foco, t=0)

    def g2_cg(cid):
        """Ilustração: as pessoas saem antes, e a cena volta sem elas."""
        g2_some()
        cam25_corta()
        cg_mostrar(cid)

init 2 python:
    for _g2_nome, (_g2_movel, _g2_piso, _g2_som) in G2_PLANOS.items():
        for _g2_luz in g2_luzes(_g2_nome):
            CENARIO_PLANOS[_g2_nome + _g2_luz] = {"piso": _g2_piso, "pos": {}}
            if _g2_movel:
                CENARIO_PLANOS[_g2_nome + _g2_luz]["meio"] = "images/planos_g2/%s_meio%s.webp" % (_g2_nome, _g2_luz)
    for _g2_nome, _g2_piso in G2_ABERTOS.items():
        CENARIO_PLANOS[_g2_nome] = {"piso": _g2_piso, "pos": {}}
    # As fotos na corda são do fundo: recuam com ele.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("varal_exposicao",)

# O plano próximo soa como o lugar dele (o manifesto é lido em init 20).
init 21 python:
    for _g2_nome, (_g2_movel, _g2_piso, _g2_som) in G2_PLANOS.items():
        for _g2_luz in g2_luzes(_g2_nome):
            RW_AUDIO["bindings"].setdefault("bg " + _g2_nome + _g2_luz,
                RW_AUDIO["bindings"].get("bg " + _g2_som + _g2_luz) or RW_AUDIO["bindings"]["bg " + _g2_som])

# Com a câmera 2.5D ligada, quem está mais longe também recua (zpos): pessoas, móvel e
# fundo correm cada um no seu passo. A posição e o tamanho em repouso não mudam.
init python:
    # Poses em que o zoom do recorte não diz a distância da pessoa.
    G2_SEM_RECUO = {("favor_dora", "agachada"), ("copa_tomas", "b_sentado"), ("copa_renato", "a_sentado"), ("copa_banco",)}

    def g2_recuo(z):
        return min(300.0, max(-90.0, (0.72 - z) * 1100.0))

    def g2_projeta(v, centro, z):
        return absolute(v + (v - centro) * g2_recuo(z) / config.perspective[1])

    def g2_poe(tag, lugares, pose=None, zorder=None, do_zero=False):
        """Muda o lugar de quem já está em cena, com a mesma figura (ou outra pose). do_zero:
        não herda nada do lugar anterior, como se a pessoa entrasse agora."""
        nome, figura = (tag,) + tuple(renpy.get_attributes(tag) or ()), None
        if not renpy.has_image(nome, exact=True):
            # Mostrada pelo arquivo, sem imagem declarada.
            figura = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
            while isinstance(figura, renpy.display.motion.Transform):
                figura = figura.child
        elif pose:
            nome = (tag, pose)
        ordem = dict(renpy.get_zorder_list("master")).get(tag, 0) if zorder is None else zorder
        if figura or do_zero:
            # Sem isto o lugar novo herda o zoom do anterior, e a pessoa encolhe duas vezes.
            renpy.hide(tag)
        # config.show, como no script: põe os transforms de vida, e a próxima pose não repete o zoom.
        (config.show if do_zero else renpy.show)(nome, what=figura, at_list=lugares, zorder=ordem)

    def g2_profundidade_sincroniza():
        nome = plano_nome()
        if g2_plano_base(nome) not in G2_PLANOS and nome not in G2_ABERTOS:
            return
        ligada = store.cam25_camera and store.cam_ativo
        for tag in renpy.get_showing_tags("master"):
            atuais = renpy.get_at_list(tag, layer="master") or []
            novos = []
            for t in atuais:
                c = getattr(getattr(t, "context", None), "context", {})
                if set(c) == {"x", "y", "z"} and (tag,) + tuple(renpy.get_attributes(tag) or ()) not in G2_SEM_RECUO:
                    recuado = getattr(t, "g2_recuado", False)
                    # Gesto novo com a câmera já desligada herda o recuo do anterior.
                    posto = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
                    if ligada != recuado or (not ligada and getattr(getattr(posto, "state", None), "zpos", 0)):
                        t = (g2_pessoa_recuada if ligada else g2_pessoa_plana)(c["x"], c["y"], c["z"])
                        t.g2_recuado = ligada
                novos.append(t)
            if any(a is not b for a, b in zip(atuais, novos)):
                g2_poe(tag, novos)

    config.start_interact_callbacks.append(g2_profundidade_sincroniza)

transform g2_pessoa_recuada(x, y, z):
    subpixel True
    xanchor 0.5 xpos g2_projeta(x, 960.0, z)
    yanchor 1.0 ypos g2_projeta(y, 540.0, z)
    zoom z zpos -g2_recuo(z) zzoom True

transform g2_pessoa_plana(x, y, z):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 1.0 ypos y
    zoom z zpos 0.0 zzoom False

# ---------------- poses feitas para estes planos ----------------
image favor_dora agachada = "images/planos_g2/pessoas/dora_agachada.webp"
image copa_renato a_sentado = "images/planos_g2/pessoas/renato_sentado.webp"
image copa_tomas b_sentado = "images/planos_g2/pessoas/tomas_banco.webp"
# O mesmo banco, no mesmo lugar do recorte, para quando ele se levanta.
image copa_banco = "images/planos_g2/pessoas/banco_vazio.webp"
image favor_aline banco = "images/planos_g2/pessoas/aline_banco.webp"
image favor_guto banco = "images/planos_g2/pessoas/guto_banco.webp"
image npc_roommate banco = "images/planos_g2/pessoas/rafa_banco.webp"
image favor_iara envelope = "images/planos_g2/pessoas/iara_envelope.webp"

# ---------------- varal: a corda vista de quem está ao lado dela ----------------
init 2 python:
    # Da ponta perto da câmera à ponta no painel (1920x1080). A distância da corda ao
    # horizonte dá o tamanho: a foto da ponta de cá é a maior.
    G2_CORDA = ((310.0, 270.0), (988.0, 474.0), 545.0)

    def g2_corda_em(e):
        """(x, y) da corda onde a escala é e (1.0 na ponta perto)."""
        (x0, y0), (x1, y1), horizonte = G2_CORDA
        longe = (horizonte - y1) / (horizonte - y0)
        return x0 + (x1 - x0) * (1.0 - e) / (1.0 - longe), horizonte - (horizonte - y0) * e

    def g2_varal_corda(st, at):
        periodos = varal_periodos()
        partes = [(0, 0), Solid("#00000000", xysize=(1920, 1080))]
        escalas = (0.86, 0.63, 0.45) if len(periodos) > 1 else (0.74,)
        venta = False
        # De longe para perto.
        for periodo, e in reversed(list(zip(periodos, escalas))):
            lados = [g2_corda_em(e * (1 + d)) for d in (0.13, -0.13)]
            # Só a ponta de baixo da foto levanta com o vento; os prendedores seguram a de cima.
            sobe, venta = rw_gesto_foto(periodos.index(periodo), len(periodos))
            alto = [200.0 * e * (1 + d) + sobe * k for d, k in ((0.13, 1.0), (-0.13, 0.4))]
            quad = ((lados[0][0], lados[0][1] + 5 * e), (lados[1][0], lados[1][1] + 5 * e),
                    (lados[1][0], lados[1][1] + alto[1]), (lados[0][0], lados[0][1] + alto[0]))
            foto = Transform(varal_foto_caminho(periodo), xysize=(720, 480))
            partes += [(0, 0), localidade_material_projetado(foto, quad, (1920, 1080))]
            x, y = g2_corda_em(e)
            w, h = int(24 * e), int(58 * e)
            partes += [(int(x - w / 2), int(y - h * 0.45)),
                       Transform(Crop((1200, 195, 175, 420), "images/favores/objetos/varal_linha.png"), xysize=(w, h))]
        return Composite((1920, 1080), *partes), 0 if venta else None

image varal_exposicao corda = DynamicDisplayable(g2_varal_corda)

# ---------------- animais: Bento e Pingo ----------------
# Sentado ao lado da almofada, virado para o cão.
transform g2_bento_cadeira:
    subpixel True
    xanchor 0.5 xpos 245
    yanchor 1.0 ypos 905
    xzoom -1.0 zoom 0.37

# O banco de concreto vem no recorte; os pés ficam no piso do abrigo.
transform g2_tomas_banco:
    planos_pessoa(1620, 1030, 0.45)

# O passeio é um recorte só: Bento, guia e Pingo. Primeiro a calçada toda, depois perto.
transform g2_passeio_longe:
    subpixel True
    xanchor 0.5 xpos 1010
    yanchor 1.0 ypos 727
    zoom 0.355

transform g2_passeio_perto:
    subpixel True
    xanchor 0.5 xpos 1285
    yanchor 1.0 ypos 870
    zoom 0.66

# Corredor do auditório da Aceleradora, na escala das cadeiras ao lado.
transform g2_oficina_corredor:
    planos_pessoa(1090, 1200, 0.62)

# Deste lado da última fileira, com os pés fora do quadro.
transform g2_oficina_perto:
    planos_pessoa(1610, 1430, 0.83)

init 3 python:
    G2_CABECAS = (
        ("favor_dora", "agachada", [0.427, 0.014, 0.354]),
        ("favor_iara", "envelope", [0.482, 0.021, 0.302]),
        ("favor_guto", "banco", [0.554, 0.055, 0.206]),
        ("npc_roommate", "banco", [0.332, 0.014, 0.212]),
    )
    # Cabeça das poses novas (centro x, topo, meia largura x2; frações do recorte), para o emote.
    for _g2_tag, _g2_pose, _g2_cabeca in G2_CABECAS:
        VN_EMOTES_CABECAS.setdefault(_g2_tag, {}).setdefault("poses", {})[_g2_pose] = _g2_cabeca

# ---------------- passeios da convivência ----------------
init 2 python:
    # Começo do nome do bg -> piso, quando ele não está em CENARIO_PLANOS.
    G2_PISOS_PASSEIO = {"cafe_esquina": (490, 870), "favor_galeria_corredor": (400, 910), "favor_cine_foyer": (380, 1414)}

    # encontro: (x dos pés, zoom, focos da câmera: chegada, quando a conversa pega assunto e
    # despedida). O y sai do piso do lugar. Quem o texto põe
    # sentado usa o banco da pose, por cima do banco do cenário; ninguém fica na faixa do menu.
    G2_PASSEIOS = {
        "aline_orla": (380, 0.44, ((0.26, 0.42, 1.12), (0.55, 0.36, 1.12), (0.26, 0.34, 1.22))),
        "antonio_orla": (1500, 0.52, ((0.74, 0.40, 1.06), (0.45, 0.38, 1.10), (0.76, 0.36, 1.12))),
        "tomas_orla": (1120, 0.70, ((0.56, 0.30, 1.05), (0.58, 0.26, 1.15), (0.36, 0.36, 1.06))),
        # À direita da faixa do lugar, que cobriria o rosto dela.
        "rayane_orla": (700, 0.68, ((0.38, 0.34, 1.05), (0.40, 0.30, 1.13), (0.55, 0.40, 1.05))),
        "guto_praca": (297, 0.46, ((0.22, 0.44, 1.12), (0.20, 0.34, 1.24), (0.45, 0.38, 1.05))),
        "rafa_praca": (297, 0.46, ((0.24, 0.42, 1.08), (0.42, 0.40, 1.03), (0.22, 0.34, 1.22))),
        "lia_praca": (400, 0.62, ((0.28, 0.34, 1.06), (0.55, 0.36, 1.12), (0.25, 0.28, 1.15))),
        "ivo_praca": (1560, 0.60, ((0.74, 0.36, 1.06), (0.84, 0.14, 1.12), (0.76, 0.30, 1.12))),
        "celina_praca": (265, 0.68, ((0.26, 0.36, 1.04), (0.15, 0.12, 1.14), (0.20, 0.28, 1.14))),
        "sergio_feira": (1620, 0.60, ((0.76, 0.40, 1.08), (0.82, 0.56, 1.16), (0.78, 0.32, 1.14))),
        "dora_feira": (1540, 0.70, ((0.72, 0.42, 1.05), (0.84, 0.56, 1.16), (0.50, 0.40, 1.05))),
        "rosangela_praca": (1600, 0.56, ((0.78, 0.40, 1.10), (0.82, 0.32, 1.16), (0.86, 0.50, 1.22))),
        "nara_aterro": (420, 0.62, ((0.32, 0.36, 1.07), (0.55, 0.36, 1.12), (0.26, 0.28, 1.16))),
        "bento_aterro": (1400, 0.72, ((0.68, 0.36, 1.05), (0.72, 0.28, 1.14), (0.42, 0.36, 1.08))),
        "nina_cafe": (820, 0.54, ((0.40, 0.34, 1.10), (0.30, 0.40, 1.20), (0.42, 0.28, 1.14))),
        "antonio_cafe": (1560, 0.58, ((0.70, 0.40, 1.05), (0.76, 0.34, 1.12), (0.40, 0.40, 1.05))),
        "helena_cafe": (1250, 0.74, ((0.62, 0.32, 1.04), (0.65, 0.24, 1.16), (0.50, 0.40, 1.02))),
        "danilo_cafe": (880, 0.72, ((0.46, 0.32, 1.06), (0.30, 0.40, 1.18), (0.46, 0.28, 1.12))),
        "sonia_cafe": (760, 0.70, ((0.40, 0.32, 1.08), (0.40, 0.24, 1.16), (0.66, 0.55, 1.10))),
        "joana_cafe": (960, 0.70, ((0.50, 0.32, 1.05), (0.50, 0.26, 1.15), (0.80, 0.35, 1.10))),
        "italo_cafe": (235, 0.52, ((0.34, 0.36, 1.10), (0.28, 0.40, 1.16), (0.62, 0.50, 1.08))),
        "aline_galeria": (340, 0.53, ((0.32, 0.34, 1.07), (0.85, 0.30, 1.14), (0.30, 0.26, 1.16))),
        "ademar_galeria": (1500, 0.60, ((0.72, 0.32, 1.05), (0.76, 0.24, 1.12), (0.20, 0.35, 1.10))),
        "nair_galeria": (1530, 0.60, ((0.74, 0.36, 1.06), (0.78, 0.28, 1.14), (0.50, 0.38, 1.05))),
        "renato_galeria": (780, 0.56, ((0.40, 0.30, 1.05), (0.60, 0.30, 1.14), (0.40, 0.22, 1.10))),
        "celia_galeria": (1540, 0.58, ((0.76, 0.34, 1.07), (0.90, 0.35, 1.16), (0.80, 0.28, 1.14))),
        "nina_cine": (1560, 0.64, ((0.76, 0.44, 1.07), (0.80, 0.34, 1.14), (0.22, 0.36, 1.12))),
        "guto_cine": (1520, 0.72, ((0.74, 0.46, 1.04), (0.86, 0.25, 1.16), (0.76, 0.36, 1.12))),
        "iara_cine": (360, 0.62, ((0.24, 0.44, 1.08), (0.50, 0.40, 1.10), (0.20, 0.34, 1.16))),
    }
    G2_PASSEIOS_BANCO = {"aline_orla": "aline_banco", "guto_praca": "favor_guto banco", "rafa_praca": "npc_roommate banco"}

    def g2_passeio_lugar(encontro_id):
        """Transform de quem está passeando; o centro de sempre se o lugar não tem piso medido."""
        nome = plano_nome()
        piso = CENARIO_PLANOS.get(nome, {}).get("piso")
        for inicio, medida in G2_PISOS_PASSEIO.items():
            if nome.startswith(inicio):
                piso = medida
        if encontro_id not in G2_PASSEIOS or not piso:
            return center_zoom
        x, z, _foco = G2_PASSEIOS[encontro_id]
        return planos_pessoa(x, int(piso[0] + piso[1] * z), z)

    def g2_passeio_camera(encontro_id, momento=0):
        """momento: 0 na chegada, 1 e 2 no meio do texto. Longe da pessoa, o cenário fica nítido."""
        if encontro_id in G2_PASSEIOS and plano_nome():
            onde, _zoom, focos = G2_PASSEIOS[encontro_id]
            x, y, z = focos[momento]
            cam25_foco(x, y, z, t=(3.5, 2.2, 2.8)[momento], desfoque=2.0 if abs(x * 1920 - onde) < 330 else 0.0)

# ---------------- feira: o que está em cima da mesa ----------------
init 2 python:
    # objeto: (x, y) do canto de cima do recorte, de trás para a frente. Foram pintados na perspectiva
    # desta mesa, cada um no seu arquivo e já com a sombra (images/planos_g2/feira).
    G2_FEIRA_COISAS = (
        ("feira_porta_retrato", 1357, 413),
        ("feira_luminaria", 1153, 361),
        ("feira_radio", 853, 421),
        ("feira_caixa_costura", 1623, 415),
        ("feira_caderno_receitas", 903, 656),
        ("feira_camera", 1419, 627),
    )
    # Onde a base do que ficou em troca assenta, e o tamanho: papel e tecido ficam deitados no tampo.
    G2_FEIRA_VAGAS = {"feira_porta_retrato": (1356, 652), "feira_caixa_costura": (1745, 640)}
    G2_FEIRA_TROCAS = {
        "passe_colaborador": (144, 42), "amostra_tecido": (146, 40), "nara_zine": (112, 42),
        "campus_suporte_fotos": (150, 98),
    }

    def g2_feira_na_mesa():
        """O que a visita levou não está mais ali; o que ficou em troca ocupa o lugar."""
        escolha = favor_historia_valor("feira", "escolha")
        fora = {escolha} if escolha in ("feira_caixa_costura", "feira_porta_retrato") else set()
        if escolha == "luminaria" and not favor_historia_valor("feira", "luminaria_devolvida"):
            fora.add("feira_luminaria")
        deixado = favor_historia_valor("feira", "oferecido") if escolha in fora else None
        return tuple((deixado if c[0] == escolha and deixado in FAVORES_HISTORIAS_ITENS else c[0],) + c[1:]
                     for c in G2_FEIRA_COISAS if c[0] not in fora or (c[0] == escolha and deixado in FAVORES_HISTORIAS_ITENS))

    def g2_feira_desenho(coisas, escuro):
        pecas = []
        vagas = dict((c[1:], c[0]) for c in G2_FEIRA_COISAS)
        for nome, x, y in coisas:
            if vagas[x, y] == nome:
                pecas.append(Transform("images/planos_g2/feira/%s%s.webp" % (nome, "_noite" if escuro else ""), pos=(x, y)))
                continue
            arte = favor_historia_asset(nome)
            if nome in G2_FEIRA_TROCAS and isinstance(arte, str):
                cx, base = G2_FEIRA_VAGAS[vagas[x, y]]
                largura, altura = G2_FEIRA_TROCAS[nome]
                pecas.append(Transform(objeto_apoiado(arte, largura, altura), pos=(int(cx - largura / 2), base - altura)))
        return Fixed(*pecas, xysize=(config.screen_width, config.screen_height))

    def g2_feira_sincroniza():
        # Como o móvel em planos_sincroniza: entra e sai na mesma transição do fundo.
        nome = plano_nome()
        coisas = g2_feira_na_mesa() if nome in ("feira_mesa", "feira_mesa_noite") and renpy.showing("cenario_meio") else ()
        atributos = tuple(c[0] for c in coisas) + ((nome,) if coisas else ())
        if atributos == tuple(renpy.get_attributes("feira_coisas", layer="master") or ()):
            return
        renpy.hide("feira_coisas")
        if coisas:
            renpy.show(("feira_coisas",) + atributos, what=g2_feira_desenho(coisas, nome.endswith("_noite")), zorder=NO_MEIO_ZORDER)

    config.start_interact_callbacks.append(g2_feira_sincroniza)

# ---------------- saves feitos antes destes planos ----------------
# O save guarda o fundo e o lugar de cada um como eram. O resto da cena foi escrito para os planos
# daqui; por isso, ao carregar, o elenco vai para o lugar novo antes de a tela ser desenhada.
# Quem já está num lugar destes planos (planos_pessoa) nunca passa por aqui.
init 4 python:
    G2_COPA_LUGARES = {
        "combinar": ("copa_mesa", {"copa_renato": ("a_sentado", planos_pessoa(320, 850, 0.36), 0),
                     "copa_danilo": (None, planos_pessoa(1525, 1085, 0.61), 0), "copa_tomas": (None, planos_pessoa(1765, 1285, 0.80), 42)}),
        "conferir": ("copa_mesa", {"copa_renato": (None, planos_pessoa(290, 1080, 0.60), 0),
                     "copa_tomas": (None, planos_pessoa(1525, 1050, 0.58), 0), "copa_danilo": (None, planos_pessoa(1765, 1290, 0.80), 42)}),
        "remarcar": (None, {"copa_renato": (None, planos_pessoa(1090, 1012, 0.56), 0),
                     "copa_danilo": (None, planos_pessoa(1530, 1105, 0.66), 0), "copa_tomas": (None, planos_pessoa(610, 1190, 0.75), 0)}),
        "retorno": (None, {"copa_danilo": (None, planos_pessoa(830, 1068, 0.62), 0),
                    "copa_tomas": ("b_sentado", g2_tomas_banco, 0), "copa_renato": (None, planos_pessoa(420, 1162, 0.72), 0)}),
    }

    def g2_lugar_antigo(tag):
        return renpy.showing(tag, layer="master") and not any(
            set(getattr(getattr(t, "context", None), "context", {})) == {"x", "y", "z"}
            for t in renpy.get_at_list(tag, layer="master") or [])

    def g2_save_antigo():
        if g2_plano_base(plano_nome()) in G2_PLANOS:
            return
        etapa, pilha, passeio = getattr(store, "etapa", None), renpy.get_return_stack(), getattr(store, "cv_id", None)
        if g2_lugar_antigo("copa_danilo") and etapa in G2_COPA_LUGARES:
            plano, lugares = G2_COPA_LUGARES[etapa]
            if not getattr(store, "_copa_cena_antes", None):
                store._copa_cena_antes = {"bg": tuple(renpy.get_attributes("bg") or ()), "tags": {}}
            if plano:
                renpy.hide("varal_exposicao")
                renpy.show("bg " + g2_plano(plano))
            for tag, (pose, lugar, ordem) in lugares.items():
                if renpy.showing(tag + " b_cartao"):
                    pose, lugar = None, planos_pessoa(1570, 1087, 0.64)
                g2_poe(tag, [lugar], pose=pose, zorder=ordem, do_zero=True)
        elif g2_lugar_antigo("favor_nair") and "_favor_historia_feira_cena" in pilha:
            renpy.hide("servico_local")
            renpy.show("bg " + g2_plano("feira_mesa"))
            if etapa == "retorno":
                g2_poe("favor_nair", [planos_pessoa(1650, 1392, 0.84)], zorder=42, do_zero=True)
            else:
                g2_poe("favor_nair", [favor_corpo_feira], do_zero=True)
        elif g2_lugar_antigo("favor_iara") and "_favor_historia_varal_chuva_cena" in pilha:
            if etapa == "retorno":
                renpy.show("bg " + g2_plano("varal_corda"))
                renpy.show("varal_exposicao corda")
            iara, dora = {"retorno": ((1520, 1165, 0.72), (1145, 1048, 0.62)), "continuidade": ((1540, 1330, 0.84), None)}.get(
                etapa, ((1330, 1012, 0.56), (560, 1068, 0.62)))
            for tag, lugar in (("favor_dora", dora), ("favor_iara", iara)):
                if lugar and renpy.showing(tag):
                    g2_poe(tag, [planos_pessoa(*lugar)], do_zero=True)
        elif g2_lugar_antigo("favor_pessoa") and "_favor_historia_animais_cena" in pilha and etapa in ("preparar", "retorno"):
            renpy.show("bg " + g2_plano("animais_sala"))
            g2_animal("pingo_deitado", 520, 736, 0.22)
            perto = etapa == "retorno"
            g2_poe("favor_pessoa", [planos_pessoa(1330, 1110, 0.63) if perto else planos_pessoa(1480, 1072, 0.60)],
                   zorder=42 if perto else 0, do_zero=True)
        elif passeio in G2_PASSEIOS and passeio != "antonio_orla" and plano_nome() and not _planos_pes():
            if g2_passeio_lugar(passeio) is not center_zoom:
                convivencia_mostrar(CONVIVENCIA_ENCONTROS[passeio]["cid"], passeio)

    # Ao carregar, antes de a cena repor alguém no lugar novo sobre o fundo antigo; e a cada
    # interação, para quem carrega e volta com o rollback.
    config.after_load_callbacks.append(g2_save_antigo)
    config.start_interact_callbacks.insert(0, g2_save_antigo)
