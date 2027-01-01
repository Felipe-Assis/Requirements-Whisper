# planos_startup.rpy
# -------------------------------
# PLANOS DA ROTA STARTUP (st_02 a st_18 e tempo livre)
# -------------------------------
# Continua escritorios_profundidade.rpy: o plano em uso é o nome do bg, e móvel, sombra e
# posições saem dele. A cena diz só o lugar da pessoa:
#     scene bg casarao_reuniao_quadro
#     show st_mentora quadro at st_lugar("quadro")
#     show st_techlead sentado at st_lugar("sentado")
# Escolhas de cada cena: docs/evolucao25d/startup.md. Prompts: prompts/startup_rota.json.

# "lugares": x e escala de cada ponto da sala. Nos lugares de quem está sentado, o terceiro
# valor é quanto a pessoa fica mais baixa, em pixels por unidade de escala.
# Literal puro: tools/cenarios/planos_startup.py lê daqui para montar as prévias.
define PLANOS_STARTUP = {
    # Os planos abertos que já existiam, agora com a perspectiva do chão.
    "casarao_reuniao_dia": {
        "fundo": "images/bg/casarao_reuniao_dia.png", "piso": (413, 1350),
        "lugares": {"porta": (330, 0.36), "entrada": (520, 0.50), "janela": (1560, 0.42), "perto": (1330, 0.66)},
        "pos": {"esquerda": (520, 0.50), "centro": (960, 0.55), "direita": (1480, 0.50)},
    },
    "startup_coworking_manha": {
        "fundo": "images/bg/startup_coworking_manha.png", "piso": (470, 1146),
        "lugares": {"corredor": (600, 0.78), "meio": (600, 0.55), "passagem": (990, 0.56), "frente": (750, 0.78), "canto": (510, 0.50), "longe": (660, 0.42), "sofa": (560, 0.36)},
        "pos": {"esquerda": (520, 0.55), "centro": (700, 0.48), "direita": (900, 0.55)},
    },
    "startup_coworking_tarde": {
        "fundo": "images/bg/startup_coworking_tarde.png", "piso": (470, 1146),
        "lugares": {"corredor": (600, 0.78), "meio": (600, 0.55), "passagem": (990, 0.56), "frente": (750, 0.78), "canto": (510, 0.50), "longe": (660, 0.42), "sofa": (560, 0.36)},
        "pos": {"esquerda": (520, 0.55), "centro": (700, 0.48), "direita": (900, 0.55)},
    },
    "startup_coworking_noite": {
        "fundo": "images/bg/startup_coworking_noite.png", "piso": (470, 1146),
        "lugares": {"corredor": (600, 0.78), "meio": (600, 0.55), "passagem": (990, 0.56), "frente": (750, 0.78), "canto": (510, 0.50), "longe": (660, 0.42), "sofa": (560, 0.36)},
        "pos": {"esquerda": (520, 0.55), "centro": (700, 0.48), "direita": (900, 0.55)},
    },
    "startup_terraco_noite": {
        "fundo": "images/bg/startup_terraco_noite.png", "piso": (510, 1080),
        "lugares": {"perto": (640, 0.80), "meio": (945, 0.37), "roda": (845, 0.37), "caixa": (1560, 0.62), "mureta": (1330, 0.34), "porta": (430, 0.38)},
        "pos": {"esquerda": (700, 0.55), "centro": (870, 0.50), "direita": (1500, 0.55)},
    },
    # Tempo livre: o terraço de dia, a sala de vidro e o auditório do Demo Day.
    "startup_terraco_dia": {
        "fundo": "images/evolucao/interiores/startup_terraco_dia.png", "piso": (510, 1080),
        "lugares": {"perto": (640, 0.80), "meio": (1000, 0.54), "roda": (845, 0.37), "caixa": (1560, 0.62), "mureta": (1330, 0.34), "porta": (430, 0.38)},
        "pos": {"esquerda": (650, 0.62), "centro": (870, 0.50), "direita": (1500, 0.58)},
    },
    "startup_terraco_poente": {
        "fundo": "images/evolucao/interiores/startup_terraco_poente.webp", "piso": (510, 1080),
        "lugares": {"perto": (640, 0.80), "meio": (1000, 0.54), "roda": (845, 0.37), "caixa": (1560, 0.62), "mureta": (1330, 0.34), "porta": (430, 0.38)},
        "pos": {"esquerda": (650, 0.62), "centro": (870, 0.50), "direita": (1500, 0.58)},
    },
    "startup_sala_vidro_dia": {
        "fundo": "images/evolucao/interiores/trocado_entrevista_dia.png", "meio": "images/planos/sala_vidro_dia_meio.webp",
        "piso": (480, 1080),
        "lugares": {"mesa": (700, 0.56), "ponta": (1030, 0.56), "janela": (1560, 0.66)},
        "pos": {"esquerda": (700, 0.56), "centro": (1030, 0.56), "direita": (1560, 0.66)},
    },
    "startup_sala_vidro_noite": {
        "fundo": "images/evolucao/interiores/trocado_entrevista_noite.png", "meio": "images/planos/sala_vidro_noite_meio.webp",
        "piso": (480, 1080),
        "lugares": {"mesa": (700, 0.56), "ponta": (1030, 0.56), "janela": (1560, 0.66)},
        "pos": {"esquerda": (700, 0.56), "centro": (1030, 0.56), "direita": (1560, 0.66)},
    },
    "demo_day_auditorio": {
        "fundo": "images/bg/demo_day_auditorio.png", "meio": "images/planos/demoday_auditorio_meio.webp",
        "piso": (520, 1170),
        "lugares": {"fila": (540, 0.58), "corredor": (1080, 0.50), "fila_direita": (1660, 0.58)},
        "pos": {"esquerda": (540, 0.58), "centro": (1080, 0.50), "direita": (1660, 0.58)},
    },
    # Sala de vidro, da mesa para o quadro branco.
    "casarao_reuniao_quadro": {
        "fundo": "images/planos/casarao_quadro_fundo.webp", "meio": "images/planos/casarao_quadro_meio.webp",
        "piso": (500, 1010),
        "lugares": {"quadro": (590, 0.56), "porta": (300, 0.62), "meio": (940, 0.64), "mesa": (1270, 0.74), "ponta": (1560, 0.9), "sentado": (1590, 0.88)},
        "pos": {"esquerda": (590, 0.56), "centro": (1120, 0.74), "direita": (1560, 0.9)},
    },
    # A mesma sala, sentado à mesa, com a janela ao fundo.
    "casarao_reuniao_mesa": {
        "fundo": "images/planos/casarao_mesa_fundo.webp", "meio": "images/planos/casarao_mesa_meio.webp",
        "piso": (520, 1050),
        "lugares": {"frente": (1000, 0.84, 60), "lado": (500, 1.0, 40), "janela": (1500, 0.66), "apoio": (1440, 0.92, 90)},
        "pos": {"esquerda": (500, 0.84), "centro": (1000, 0.74), "direita": (1500, 0.66)},
    },
    # Coworking, ao lado da parede de vidro.
    "startup_coworking_parede": {
        "fundo": "images/planos/startup_parede_fundo.webp",
        "piso": (466, 1146),
        "lugares": {"vidro": (760, 0.62), "meio": (1080, 0.62), "perto": (1420, 0.86), "longe": (1240, 0.46), "sofa": (960, 0.38)},
        "pos": {"esquerda": (760, 0.62), "centro": (1080, 0.62), "direita": (1420, 0.86)},
    },
    "startup_coworking_parede_tarde": {
        "fundo": "images/planos/startup_parede_tarde_fundo.webp",
        "piso": (466, 1146),
        "lugares": {"vidro": (760, 0.62), "meio": (1080, 0.62), "perto": (1420, 0.86), "longe": (1240, 0.46), "sofa": (960, 0.38)},
        "pos": {"esquerda": (760, 0.62), "centro": (1080, 0.62), "direita": (1420, 0.86)},
    },
    # A mesa da chegada (startup_coworking_chegada), de tarde e de noite.
    "startup_coworking_mesa_tarde": {
        "fundo": "images/planos/startup_mesa_tarde_fundo.webp", "meio": "images/planos/startup_mesa_tarde_meio.webp",
        "piso": (460, 1105), "tela": (((1077, 534), (1280, 534), (1265, 656), (1061, 656)), (1920, 1080), 1410),
        "aberto": "images/planos/startup_mesa_tarde_notebook_aberto.webp",
        "lugares": {"sentada": (980, 0.84, 70), "lado": (600, 0.92, 70), "atras": (1300, 0.7), "entre": (1060, 0.68), "longe": (480, 0.56), "ponta": (1500, 0.84), "apoio": (1500, 0.88, 70), "ponta_sentada": (1450, 0.72, 70)},
        "pos": {"esquerda": (610, 0.84), "centro": (980, 0.8), "direita": (1440, 0.74)},
    },
    "startup_coworking_mesa_noite": {
        "fundo": "images/planos/startup_mesa_noite_fundo.webp", "meio": "images/planos/startup_mesa_noite_meio.webp",
        "piso": (460, 1105), "tela": (((1077, 534), (1280, 534), (1265, 656), (1061, 656)), (1920, 1080), 1410),
        "aberto": "images/planos/startup_mesa_noite_notebook_aberto.webp",
        "lugares": {"sentada": (980, 0.84, 70), "lado": (600, 0.92, 70), "atras": (1300, 0.7), "entre": (1060, 0.68), "longe": (480, 0.56), "ponta": (1500, 0.84), "apoio": (1500, 0.88, 70), "ponta_sentada": (1450, 0.72, 70)},
        "pos": {"esquerda": (610, 0.84), "centro": (980, 0.8), "direita": (1440, 0.74)},
    },
    # A bancada do Davi, junto da janela.
    "startup_coworking_janela": {
        "fundo": "images/planos/startup_janela_fundo.webp", "meio": "images/planos/startup_janela_meio.webp",
        "piso": (462, 1130),
        "lugares": {"digitando": (760, 0.86, 70), "atras": (1180, 0.72), "longe": (1440, 0.5), "sentada": (1330, 0.84, 70), "perto": (1560, 0.94), "bancada": (1400, 0.82)},
        "pos": {"esquerda": (760, 0.84), "centro": (1180, 0.74), "direita": (1440, 0.62)},
    },
    "startup_coworking_janela_tarde": {
        "fundo": "images/planos/startup_janela_tarde_fundo.webp", "meio": "images/planos/startup_janela_tarde_meio.webp",
        "piso": (462, 1130),
        "lugares": {"digitando": (760, 0.86, 70), "atras": (1180, 0.72), "longe": (1440, 0.5), "sentada": (1330, 0.84, 70), "perto": (1560, 0.94)},
        "pos": {"esquerda": (760, 0.84), "centro": (1180, 0.74), "direita": (1440, 0.62)},
    },
    "startup_coworking_janela_noite": {
        "fundo": "images/planos/startup_janela_noite_fundo.webp", "meio": "images/planos/startup_janela_noite_meio.webp",
        "piso": (462, 1130),
        "lugares": {"digitando": (760, 0.86, 70), "atras": (1180, 0.72), "longe": (1440, 0.5), "sentada": (1330, 0.84, 70), "perto": (1560, 0.94)},
        "pos": {"esquerda": (760, 0.84), "centro": (1180, 0.74), "direita": (1440, 0.62)},
    },
    # Mesinha do café do casarão, com a cesta de pão de queijo no meio.
    "cafe_casarao_mesinha": {
        "fundo": "images/planos/cafe_mesinha_fundo.webp", "meio": "images/planos/cafe_mesinha_meio.webp",
        "piso": (500, 1080),
        "lugares": {"esquerda": (520, 0.86, 70), "direita": (1420, 0.86, 70), "balcao": (1500, 0.52)},
        "pos": {"esquerda": (520, 0.84), "centro": (960, 0.7), "direita": (1420, 0.84)},
    },
    "cafe_casarao_mesinha_noite": {
        "fundo": "images/planos/cafe_mesinha_noite_fundo.webp", "meio": "images/planos/cafe_mesinha_noite_meio.webp",
        "piso": (500, 1080),
        "lugares": {"esquerda": (520, 0.86, 70), "direita": (1420, 0.86, 70), "balcao": (1500, 0.52)},
        "pos": {"esquerda": (520, 0.84), "centro": (960, 0.7), "direita": (1420, 0.84)},
    },
    # Copa na hora do almoço: a mesa pintada fica na frente de quem está do outro lado.
    "copa_casarao_almoco": {
        "fundo": "images/bg/copa_casarao_almoco.png", "meio": "images/planos/copa_almoco_meio.webp",
        "piso": (500, 1120),
        "lugares": {"atras": (800, 0.345), "perto": (1640, 0.72)},
        "pos": {"esquerda": (800, 0.50), "centro": (1080, 0.50), "direita": (1640, 0.72)},
    },
    # Mesa comprida da copa, vista da ponta.
    "copa_casarao_mesa": {
        "fundo": "images/planos/copa_mesa_fundo.webp", "meio": "images/planos/copa_mesa_meio.webp",
        "piso": (500, 1080),
        "lugares": {"esquerda": (560, 0.92, 60), "direita": (1640, 0.96, 60), "fundo_esquerda": (880, 0.62, 60), "fundo_direita": (1300, 0.62, 60), "porta": (900, 0.54), "entre": (1090, 0.54)},
        "pos": {"esquerda": (300, 0.9), "centro": (960, 0.62), "direita": (1620, 0.9)},
    },
    # Mureta do terraço.
    "startup_terraco_mureta": {
        "fundo": "images/planos/terraco_mureta_fundo.webp",
        "piso": (450, 1130),
        "lugares": {"mureta": (760, 0.8), "lado": (1330, 0.88), "longe": (1590, 0.40), "fundo": (1790, 0.37)},
        "pos": {"esquerda": (760, 0.8), "centro": (1080, 0.7), "direita": (1330, 0.88)},
    },
    # Coxia do Demo Day, com a plateia e o púlpito.
    "demo_day_coxia": {
        "fundo": "images/planos/demoday_coxia_fundo_dia.png",
        "piso": (520, 1100),
        "lugares": {"perto": (1500, 0.9), "lado": (960, 0.8), "longe": (700, 0.52), "pulpito": (1180, 0.56)},
        "pos": {"esquerda": (960, 0.8), "centro": (1180, 0.6), "direita": (1500, 0.9)},
    },
}

image bg casarao_reuniao_quadro = "images/planos/casarao_quadro_fundo.webp"
# A borda de trás cobre a base das cadeiras e o fim das poses.
image cenario_meio st_reuniao = Transform(PLANOS_STARTUP["casarao_reuniao_quadro"]["meio"], crop=(0, 172, 1488, 837), xysize=(1920, 1080))
image bg casarao_reuniao_mesa = "images/planos/casarao_mesa_fundo.webp"
image bg startup_coworking_parede = "images/planos/startup_parede_fundo.webp"
image bg startup_coworking_parede_tarde = "images/planos/startup_parede_tarde_fundo.webp"
image bg startup_coworking_mesa_tarde = "images/planos/startup_mesa_tarde_fundo.webp"
image bg startup_coworking_mesa_noite = "images/planos/startup_mesa_noite_fundo.webp"
image bg startup_coworking_janela = "images/planos/startup_janela_fundo.webp"
image bg startup_coworking_janela_tarde = "images/planos/startup_janela_tarde_fundo.webp"
image bg startup_coworking_janela_noite = "images/planos/startup_janela_noite_fundo.webp"
image bg cafe_casarao_mesinha = "images/planos/cafe_mesinha_fundo.webp"
image bg cafe_casarao_mesinha_noite = "images/planos/cafe_mesinha_noite_fundo.webp"
image bg copa_casarao_mesa = "images/planos/copa_mesa_fundo.webp"
image bg startup_terraco_mureta = "images/planos/terraco_mureta_fundo.webp"
image bg demo_day_coxia = ConditionSwitch("sol_baixo() or time_period() == 'noite'", "images/planos/demoday_coxia_fundo.webp", "True", "images/planos/demoday_coxia_fundo_dia.png")

# Poses para estes planos. As sentadas acabam na coxa: só servem atrás de uma mesa.
image st_mentora sentada = "images/characters/st_mentora/sentada.png"
image st_mentora quadro = "images/characters/st_mentora/quadro.png"
image st_mobile sentado = "images/characters/st_mobile/sentado.png"
image st_mobile digitando = "images/characters/st_mobile/digitando.png"
image st_qualidade sentada = "images/characters/st_qualidade/sentada.png"
image st_qualidade postit = "images/characters/st_qualidade/postit.png"
image st_techlead sentado = "images/characters/st_techlead/sentado.png"
image st_techlead mureta = "images/characters/st_techlead/mureta.png"
image st_ceo mesa = "images/characters/st_ceo/mesa.png"
image st_estudante sentada = "images/characters/st_estudante/sentada.png"

init 2 python:
    CENARIO_PLANOS.update(PLANOS_STARTUP)
    # A luminária e a folhagem da chegada, na luz de cada hora.
    for _hora in ("tarde", "noite"):
        CENARIO_FRENTE["startup_coworking_mesa_" + _hora] = {
            "arquivo": "images/planos/startup_mesa_%s_frente.webp" % _hora, "perto": 420.0, "desfoque": 2.0, "some_ao_olhar": True}

    # O fundo destes planos já traz o móvel: com a câmera, entra o mesmo lugar sem ele (tools/cenarios/atras_moveis.py).
    for _plano, _arquivo in (("copa_casarao_almoco", "copa_almoco"), ("startup_sala_vidro_dia", "sala_vidro_dia"), ("startup_sala_vidro_noite", "sala_vidro_noite")):
        CENARIO_PLANOS[_plano]["limpo"] = bg_cobrir("images/planos/%s_limpo.webp" % _arquivo, largura=1672, altura=941)
    CENARIO_PLANOS["casarao_reuniao_quadro"]["atras"] = Image("images/planos/casarao_quadro_atras.webp")

    def st_lugar(nome):
        """Posição de um lugar do plano em cena."""
        dados = cenario_plano()
        lugar = dados.get("lugares", {}).get(nome)
        if not lugar:
            # Save de antes destes planos ou salto para o meio da cena: há outro cenário na tela.
            x = next(p["lugares"][nome][0] for p in PLANOS_STARTUP.values() if nome in p["lugares"])
            lado = "esquerda" if x < 700 else "direita" if x > 1220 else "centro"
            if not dados:
                return planos_pessoa({"esquerda": 480, "centro": 960, "direita": 1440}[lado], 1240, 0.735)
            lugar = dados["pos"][lado]
        x, z, desce = (tuple(lugar) + (0,))[:3]
        horizonte, por_zoom = dados["piso"]
        return planos_pessoa(x, int(horizonte + (por_zoom + desce) * z), z)

    # A mesa da chegada (escritorios_profundidade.rpy) ganha os mesmos lugares da tarde e da noite.
    CENARIO_PLANOS["startup_coworking_chegada"]["lugares"] = PLANOS_STARTUP["startup_coworking_mesa_tarde"]["lugares"]

    def st_anda(de, para):
        """Entrada andando entre dois lugares do mesmo plano."""
        ponto = lambda n: st_lugar(n).context.context  # noqa: E731
        a, b = ponto(de), ponto(para)
        return pessoa_chega((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"]))

    # Telão visto da coxia (demoday_telao, informacoes_cenarios.rpy): na câmera 2.5D, recua com a parede.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("demoday_slide",)
    ST_COXIA_TELAO = ((1412, 258), (1823, -156), (1823, 666), (1412, 532))

    def st_demoday_luz(luz):
        """Escurece o auditório inteiro: o fundo e as cadeiras da frente. O telão continua aceso."""
        renpy.show(("bg",) + tuple(renpy.get_attributes("bg", layer="master") or ()), at_list=[demoday_luz(luz)])
        meio = cenario_meio()
        if meio:
            renpy.show("cenario_meio", what=rw_vivo(meio), at_list=[demoday_luz(luz)], zorder=MEIO_ZORDER)

    # ---- Parede de vidro, vista de lado (startup_coworking_parede) ----
    # As duas folhas de vidro mais próximas: distância de cada ponta ao ponto de fuga.
    ST_VIDRO_FUGA, ST_VIDRO_FOLHAS = (1026, 466), ((930, 570), (516, 376))
    ST_VIDRO_PLANOS = ("startup_coworking_parede", "startup_coworking_parede_tarde")

    def st_vidro_quad(folha, inicio, fim, topo=-0.17, base=0.64):
        """Quatro cantos de um trecho da folha (0 a 1 da largura), já em perspectiva."""
        fx, fy = ST_VIDRO_FUGA
        perto, longe = ST_VIDRO_FOLHAS[folha]
        lados = [1.0 / (1.0 / perto + (1.0 / longe - 1.0 / perto) * t) for t in (inicio, fim)]
        a, b = [(fx - u, fy + topo * u, fy + base * u) for u in lados]
        return ((a[0], a[1]), (b[0], b[1]), (b[0], b[2]), (a[0], a[2]))

    # As quatro colunas da triagem (st_06), da mais próxima para a mais distante. Ficam na altura
    # do peito: abaixo dos avisos do canto e acima da fala.
    ST_VIDRO_TRECHOS = ((0, 0.30, 0.63), (0, 0.66, 0.99), (1, 0.03, 0.45), (1, 0.52, 0.94))
    ST_VIDRO_COLUNAS = tuple(st_vidro_quad(*t) for t in ST_VIDRO_TRECHOS)
    ST_VIDRO_MONTINHOS = tuple(st_vidro_quad(*(t + (-0.45, 0.36))) for t in ST_VIDRO_TRECHOS)

    def st_vidro_coluna(indice, coluna):
        """De perto dá para ler o título de cada coluna."""
        return Composite((240, 1000), (0, 0), coluna, (4, 0), Solid("#f4f7f6", xysize=(232, 92)),
            (14, 6), Text(QUADRO_ST06_COLUNAS[indice][0], size=34, line_leading=-4, bold=True, color="#17324a", xmaximum=216))

    def _st_montinho(total, cor):
        partes = [(0, 0), Solid("#0000", xysize=(480, 1000)), (150, 40), Text(str(total), size=150, bold=True, color="#17324a")]
        for i in range(total):
            x, y = 20 + (i % 4) * 108 + (i * 7) % 11, 230 + (i // 4) * 118 + (i * 5) % 13
            partes += [(x, y), _qc_postit(100, 100, cor)]
        return Composite((480, 1000), *partes)

    def st_montinhos(errados=14):
        """st_04: as avaliações do beta, agrupadas no vidro. O total errado ganha um post-it."""
        store.quadro_cena_id = ""
        grupos = ((errados, "#f08a7a"), (9, "#f2d65c"), (6, "#9fd3e6"), (3, "#b9e08c"))
        partes = []
        for quad, (total, cor) in zip(ST_VIDRO_MONTINHOS, grupos):
            partes += [(0, 0), localidade_material_projetado(_st_montinho(total, cor), quad, (1920, 1080))]
        renpy.show("quadro_cena", what=Composite((1920, 1080), *partes),
                   behind=[t for t in renpy.get_showing_tags("master") if t not in ("bg", "quadro_cena")])

    def st_vidro_triagem():
        """As colunas da st_06 como cenário das semanas seguintes, sem a leitura opcional."""
        quadro_cena_mostrar("st06", QUADRO_ST06_FOTO)
        store.quadro_cena_id = ""

    def st_quadro_ciclo():
        """st_02: as seis palavras em círculo no quadro branco (casarao_reuniao_quadro)."""
        azul = "#1d4f8f"
        partes = [(0, 0), Solid("#0000", xysize=(1200, 700))]
        voltas = ((_("descobrir"), 40, 130), (_("especificar"), 400, 50), (_("construir"), 800, 130),
                  (_("testar"), 840, 430), (_("lançar"), 470, 520), (_("medir"), 100, 430))
        for palavra, x, y in voltas:
            partes += [(x, y), _qc_texto(palavra, 72, azul)]
        for seta, x, y in (("↑", 200, 265), ("→", 330, 25), ("→", 790, 25), ("↓", 960, 265), ("←", 770, 510), ("←", 360, 510)):
            partes += [(x, y), _qc_texto(seta, 90, "#d2694c")]
        renpy.show("quadro_cena", what=localidade_material_projetado(Composite((1200, 700), *partes),
                   ((760, 285), (1206, 168), (1206, 512), (760, 506)), (1920, 1080)),
                   behind=[t for t in renpy.get_showing_tags("master") if t not in ("bg", "quadro_cena")])

    def st_vidro_desenho(etapa):
        """st_13: o desenho do Otávio no vidro. 1 é o caminho do dado; 2, as entidades."""
        azul = "#1d4f8f"
        caixas = (_("Celular"), _("Fila"), _("Funções"), _("Banco")) if etapa == 1 else (
            _("Estudante"), _("Gasto"), _("Categoria"), _("Consentimento"))
        partes = [(0, 0), Solid("#0000", xysize=(1000, 1500))]
        for i, texto in enumerate(caixas):
            y = 20 + i * 370
            tamanho = 96 if etapa == 2 and i == 3 else 118
            partes += [(40, y), _qc_contorno(920, 230, azul, 14), (90, y + 99 - tamanho // 2), _qc_texto(texto, tamanho, azul)]
            if i < 3:
                partes += [(430, y + 205), _qc_texto("↓", 130, azul)]
        store.quadro_cena_id = ""
        # A última caixa precisa ficar acima da fala mesmo com Texto maior.
        renpy.show("quadro_cena", what=localidade_material_projetado(Composite((1000, 1500), *partes), st_vidro_quad(0, 0.12, 0.94, -0.34, 0.17), (1920, 1080)),
                   behind=[t for t in renpy.get_showing_tags("master") if t not in ("bg", "quadro_cena")])

# Depois de audio_local.rpy, que lê RW_AUDIO do JSON.
init 25 python:
    # Som: os planos próximos continuam no mesmo lugar (rw_audio_resolve, audio_local.rpy).
    RW_AUDIO.setdefault("planos", {}).update({"bg " + novo: "bg " + lugar for novo, lugar in {
        "casarao_reuniao_quadro": "casarao_reuniao_dia", "casarao_reuniao_mesa": "casarao_reuniao_dia",
        "startup_coworking_parede": "startup_coworking_manha", "startup_coworking_parede_tarde": "startup_coworking_tarde",
        "startup_coworking_janela": "startup_coworking_manha", "startup_coworking_janela_tarde": "startup_coworking_tarde",
        "startup_coworking_janela_noite": "startup_coworking_noite", "startup_coworking_mesa_tarde": "startup_coworking_tarde",
        "startup_coworking_mesa_noite": "startup_coworking_noite", "cafe_casarao_mesinha": "cafe_casarao_tarde",
        "cafe_casarao_mesinha_noite": "cafe_casarao_noite",
        "copa_casarao_mesa": "copa_casarao_almoco", "startup_terraco_mureta": "startup_terraco_noite",
        "demo_day_coxia": "demo_day_auditorio"}.items()})
