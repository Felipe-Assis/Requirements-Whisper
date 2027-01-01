# movimento_ambientes.rpy
# -------------------------------
# LUGARES QUE SE MEXEM: o que cada um tem (desenho em ui/styles/movimento_ambientes.rpy)
# -------------------------------
# As medidas são pixels da arte original, 1536x1024. Vieram do esboço aprovado
# (docs/evolucao-2026-12-28/prototipos/vivo6.js); as camadas saem de tools/movimento/camadas.py.
#
#   "cam" e "fim": de onde o olhar parte e onde para (centro x, centro y, largura vista);
#   "perto" e "alto": nuvens de baixo e de cima (tamanho, altura, pixels por segundo, início);
#   "sombra": em que ponto da faixa de sombra das nuvens a cena abre;
#   "por_hora": camadas que têm uma versão de dia e outra à noite, além do fundo e do céu;
#   "luz": entrada de RW_MOVIMENTO_LUZ, só para o lugar que tem luz própria;
#   "solta": (figura, de onde sai, onde pousa, quantas, tamanho);
#   "aves": faixa do céu por onde um bando passa de dia;
#   "nuvem": a cor das nuvens, quando a luz da arte não é a do meio-dia;
#   "de": o lugar de mesmo desenho que empresta as máscaras; só o que muda com a hora é próprio;
#   "coberto": há teto no quadro, e a chuva da rua não pode cair nele;
#   "luzinhas": (x, y, alcance) dos insetos em volta das lâmpadas, à noite.
define RW_AMBIENTES = {
    "mercado": {
        "cam": (600, 650, 1130), "fim": (768, 421, 1449), "chega": 3.4,
        "perto": (.80, -78, 30, -120), "alto": (.52, 18, 15, 500), "sombra": -420, "luz": "luminaria",
        "solta": [("petala", (20, 215, 320, 400), (708, 818), 15, (8, 12)),
                  ("folha", (1150, 30, 1500, 110), (690, 815), 5, (9, 13))],
        "aves": (20, 95),
        "luzinhas": [(621, 292, 34), (1138, 386, 24), (700, 446, 22)],
    },
    "torre": {
        "cam": (768, 592, 1530), "fim": (768, 474, 1500), "chega": 3.4,
        "perto": (1.0, -40, 34, 300), "alto": (.60, 150, 17, 900), "sombra": -300,
        "luz": "torre", "por_hora": ("longe", "luzes"),
        "solta": [("amarela", (60, 60, 480, 380), (858, 892), 19, (7, 11))],
        "aves": (60, 240),
    },
    # O prédio da equipe, na Saúde.
    "saude": {
        "cam": (768, 588, 1536), "fim": (768, 432, 1420), "chega": 3.4,
        "perto": (.92, -60, 32, 120), "alto": (.62, 150, 16, 300), "sombra": -150, "luz": "janelas",
        "solta": [("amarela", (30, 20, 500, 170), (715, 822), 16, (7, 11))],
        "aves": (24, 100),
        "luzinhas": [(1240, 548, 24)],
    },
    "cineclube": {
        "cam": (768, 366, 1300), "fim": (768, 540, 1449), "chega": 3.4,
        "perto": (.95, -60, 24, 0), "alto": (.62, 60, 12, 700), "sombra": 300, "luz": "sessao",
        "solta": [("petala", (70, 330, 390, 560), (895, 938), 9, (8, 12)),
                  ("petala", (1060, 350, 1440, 560), (905, 940), 8, (8, 12)),
                  ("folha", (40, 40, 320, 150), (892, 935), 5, (9, 13))],
        "luzinhas": [(460, 622, 26), (998, 622, 26), (617, 556, 24), (812, 556, 24)],
    },
    # Abre no balcão visto pelo vidro e recua até a esquina.
    "cafe": {
        "cam": (470, 545, 930), "fim": (768, 446, 1500), "chega": 3.4,
        "perto": (.45, -50, 20, 200), "alto": (.30, 10, 10, 700), "sombra": -200, "luz": "vitrine",
        "solta": [("folha", (1240, 40, 1500, 260), (800, 885), 8, (8, 12)),
                  ("folha", (180, 60, 900, 120), (850, 905), 5, (9, 13))],
        "aves": (10, 60),
    },
    # A casa aparece muitas vezes: uma entrada curta, de quem vem pela calçada.
    "republica": {
        "cam": (650, 545, 1240), "fim": (768, 440, 1500), "chega": 2.0,
        "perto": (.70, -60, 24, 300), "alto": (.45, 40, 12, 900), "sombra": -300,
        "nuvem_tarde": (0.98, 0.90, 0.845),
        "solta": [("petala", (110, 260, 560, 520), (850, 915), 12, (8, 12)),
                  ("folha", (20, 40, 380, 150), (880, 930), 4, (9, 13))],
        "aves": (30, 120),
    },
    # Desce da copa do ipê até a rua.
    "bandejao": {
        "cam": (460, 270, 900), "fim": (768, 510, 1520), "chega": 3.4,
        "perto": (.60, -40, 26, 700), "alto": (.40, 10, 13, 200), "sombra": -500,
        "solta": [("amarela", (40, 90, 440, 380), (650, 735), 18, (7, 11))],
        "aves": (20, 70),
    },
    # Abre no portão da entrada e sobe pela fachada.
    "casarao": {
        "cam": (783, 735, 1000), "fim": (768, 438, 1500), "chega": 3.4,
        "perto": (.70, -70, 26, 500), "alto": (.42, 20, 13, 100), "sombra": -250,
        # À tarde as nuvens pintadas são creme; sem isto, a que anda sai branca de meio-dia.
        "nuvem_tarde": (0.98, 0.90, 0.845),
        "solta": [("petala", (20, 240, 420, 500), (870, 930), 14, (8, 12)),
                  ("folha", (30, 40, 620, 130), (885, 940), 5, (9, 13))],
        "aves": (20, 90),
    },
    # Sai de trás da árvore da calçada.
    "instituto": {
        "cam": (560, 330, 1120), "fim": (768, 470, 1500), "chega": 3.4,
        "perto": (.80, -60, 30, 100), "alto": (.50, 40, 15, 800), "sombra": -100,
        "solta": [("folha", (60, 60, 760, 160), (800, 900), 12, (8, 12))],
        "aves": (20, 80),
    },
    # Vem do cais, da direita para a porta.
    "aceleradora": {
        "cam": (1030, 420, 1010), "fim": (768, 500, 1530), "chega": 3.6,
        "perto": (.95, -40, 36, 0), "alto": (.60, 30, 18, 600), "sombra": -600,
        "solta": [("folha", (30, 60, 480, 180), (760, 900), 9, (8, 12))],
        "aves": (40, 170),
    },
    # Começa no fundo do corredor, pelo arco aberto.
    "galeria": {
        "cam": (785, 690, 760), "fim": (768, 462, 1520), "chega": 3.6,
        "perto": (.75, -60, 24, 400), "alto": (.45, 20, 12, 0), "sombra": -350,
        "solta": [("petala", (40, 380, 340, 580), (900, 950), 11, (8, 12)),
                  ("folha", (40, 40, 560, 160), (905, 960), 5, (9, 13))],
        "aves": (20, 90),
    },
    # Desce do telhado, varanda por varanda, até a porta de vidro.
    "academia": {
        "cam": (770, 300, 1040), "fim": (768, 588, 1500), "chega": 3.4,
        "perto": (.80, -50, 28, 600), "alto": (.50, 60, 14, 300), "sombra": -450,
        "solta": [("petala", (90, 360, 520, 600), (905, 960), 13, (8, 12)),
                  ("folha", (1330, 60, 1520, 400), (900, 950), 5, (9, 13))],
        "aves": (60, 170),
    },
    # Sai de trás das flores, na sombra da árvore.
    "praca": {
        "cam": (470, 330, 900), "fim": (768, 470, 1500), "chega": 3.4,
        "perto": (.75, -50, 26, 300), "alto": (.45, 20, 13, 900), "sombra": -300,
        "solta": [("petala", (20, 60, 260, 220), (640, 900), 10, (8, 12)),
                  ("folha", (200, 40, 760, 180), (760, 980), 9, (9, 13))],
        "aves": (40, 160),
    },
    # Desce da copa até o calçadão.
    "orla": {
        "cam": (560, 290, 1020), "fim": (768, 500, 1500), "chega": 3.4,
        "perto": (.85, -40, 28, 500), "alto": (.50, 20, 14, 100), "sombra": -200, "luz": "mar", "agua": 476.0,
        "solta": [("folha", (40, 60, 700, 220), (700, 980), 12, (8, 12))],
        "aves": (60, 200),
    },
    # Abre no Pão de Açúcar e recua para a sombra da árvore.
    "aterro": {
        "cam": (1130, 400, 800), "fim": (768, 480, 1500), "chega": 3.6,
        "perto": (.85, -30, 28, 200), "alto": (.50, 40, 14, 800), "sombra": -350, "luz": "baia",
        "nuvem_tarde": (0.98, 0.90, 0.845),
        "solta": [("folha", (100, 60, 1200, 220), (720, 980), 14, (8, 12))],
        "aves": (80, 220),
        "luzinhas": ((919, 274, 30), (676, 396, 15)),
        # O horizonte da baía; por onde a barca passa (de onde, em que altura, a cada quantos pixels).
        "agua": 487.0, "barca": (1580.0, 505.0, 1400),
        # As duas vias do bondinho, do alto do Pão de Açúcar ao Morro da Urca, medidas no cabo da própria arte. Tamanho e flecha.
        "cabo": ((1186.0, 327.0, 1345.0, 395.0), (1190.0, 335.0, 1345.0, 400.0)), "bonde": (1.0, .8),
        # Em que segundos de cada subida alguma cabine aparece entre os morros.
        "vao": (6.2, 25.8),
        # A árvore fica 700 atrás do plano da tela (o resto, 1200); horizonte, pé da árvore e quanto o poste anda com ela.
        "recuo": (700.0, 487.0, 800.0, .38),
        # Com o movimento desligado: onde a barca e a primeira cabine ficam.
        "parada": (1290.0, .36),
        # Parado, o cabo que se vê é o da arte, e a da noite o pinta mais alto.
        "cabo_noite": ((1215.0, 333.5, 1335.0, 380.5), (1205.0, 335.0, 1330.0, 384.5)),
    },
    # Os lugares daqui até "abrigo" só aparecem no enquadramento da cena, sem chegada própria.
    "campo_chegada": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0,
        "perto": (.80, -20, 24, 300), "alto": (.48, 40, 12, 900), "sombra": -300, "luz": "baia",
        "solta": [("folha", (120, 60, 1100, 200), (760, 990), 9, (8, 12))],
        "aves": (60, 200), "agua": 432.0,
        "cabo": ((1226.0, 287.0, 1367.0, 333.3), (1234.0, 296.0, 1333.5, 345.4)), "bonde": (1.9, 2.7),
    },
    "campo_beira": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0,
        "perto": (.80, -20, 24, 300), "alto": (.48, 40, 12, 900), "sombra": -300, "luz": "baia",
        "solta": [("folha", (300, 60, 1200, 200), (740, 990), 9, (8, 12))],
        "aves": (60, 200), "agua": 457.0,
        "cabo": ((1190.0, 300.0, 1381.0, 348.1), (1203.0, 308.0, 1339.3, 368.5)), "bonde": (2.2, 3.2),
    },
    "campo_gol": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0,
        "perto": (.85, -60, 26, 300), "alto": (.50, 0, 13, 900), "sombra": -300, "luz": "baia",
        "solta": [("folha", (20, 90, 320, 240), (700, 990), 5, (8, 12))],
        "aves": (40, 160), "agua": 394.0,
        "cabo": ((1200.0, 174.0, 1402.0, 234.3), (1210.0, 184.0, 1356.3, 246.4)), "bonde": (2.2, 4.2),
    },
    "campo_mar": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0, "nuvem": (1.0, .87, .84),
        "perto": (.80, -10, 22, 300), "alto": (.48, 60, 11, 900), "sombra": -300, "luz": "baia",
        "solta": [("folha", (60, 40, 600, 200), (840, 990), 4, (8, 12))],
        "aves": (80, 260), "agua": 502.0,
        "cabo": ((1183.0, 303.0, 1381.0, 366.4), (1195.0, 318.0, 1334.2, 382.5)), "bonde": (2.5, 4.3),
    },
    "terraco": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0,
        "perto": (.80, -30, 24, 300), "alto": (.48, 40, 12, 900), "sombra": -300, "luz": "baia",
        "solta": [("petala", (20, 60, 220, 260), (740, 960), 6, (7, 10))],
        "aves": (60, 220), "agua": 500.0,
        "cabo": ((1130.0, 281.0, 1330.0, 350.4), (1135.0, 286.0, 1308.4, 360.7)), "bonde": (1.5, 7.9),
    },
    "jardim": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0,
        "perto": (.45, -20, 16, 300), "alto": (.30, 20, 9, 900), "sombra": -300,
        "solta": [("folha", (260, 60, 820, 170), (760, 990), 7, (8, 12))],
        "aves": (20, 110),
    },
    "feira": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0,
        "perto": (.75, -50, 26, 300), "alto": (.45, 20, 13, 900), "sombra": -300,
        "solta": [("petala", (20, 60, 240, 200), (690, 980), 9, (8, 12)),
                  ("folha", (260, 40, 740, 170), (700, 980), 6, (9, 13))],
        "aves": (40, 150),
    },
    "copa": {
        "cam": (768, 512, 1536), "fim": (768, 512, 1536), "chega": 0.0, "coberto": True,
        "perto": (.55, 230, 16, 300), "alto": (.34, 260, 9, 900), "sombra": -600, "solta": (),
    },
    # Dobra a curva da ladeira e encontra a porta aberta.
    "pontes": {
        "cam": (1085, 470, 880), "fim": (768, 470, 1500), "chega": 3.4,
        "perto": (.50, -40, 20, 800), "alto": (.34, 10, 10, 100), "sombra": -200,
        "solta": [("petala", (1340, 220, 1520, 420), (640, 760), 8, (7, 10)),
                  ("folha", (40, 60, 560, 320), (860, 950), 10, (9, 13))],
        "aves": (10, 60),
    },
}

# Camadas que o lugar não tem: árvore de longe que balança e luz do prédio. Todos usam o mesmo mov_sem_<nome>.webp.
# À tarde nenhum lugar tem "longe".
define RW_AMBIENTES_SEM = {
    "copa": ("longe", "luzes"),
    "abrigo": ("longe", "luzes"),
    "abrigo_exposicao": ("longe", "luzes"),
    "feira": ("luzes",),
    "jardim": ("luzes",),
    "jardim_chuva": ("longe", "luzes"),
    "terraco": ("longe",),
    "terraco_poente": ("longe",),
    "campo_gol": ("longe",),
    "academia": ("luzes",),
    "aceleradora": ("longe", "luzes"),
    "bandejao": ("longe", "luzes"),
    "casarao": ("longe", "luzes"),
    "galeria": ("longe", "luzes"),
    "instituto": ("longe", "luzes"),
    "orla": ("longe",),
    "pontes": ("luzes",),
    "praca": ("longe", "luzes"),
    "republica": ("luzes",),
}

# A arte que já está no jogo e o lugar a que ela pertence. O segundo campo é True à noite.
define RW_AMBIENTES_ARTE = {
    "images/bg/mercado_exterior_dia.png": ("mercado", False),
    "images/bg/mercado_exterior_noite.png": ("mercado", True),
    "images/bg/torre_vertice_exterior_manha.png": ("torre", False),
    "images/bg/torre_vertice_exterior_tarde.png": ("torre", False),
    "images/bg/torre_vertice_exterior_noite.png": ("torre", True),
    "images/bg/empresa_exterior_manha.png": ("saude", False),
    "images/bg/empresa_exterior_tarde.png": ("saude", False),
    "images/bg/empresa_exterior_noite.png": ("saude", True),
    "images/bg/cineclube_exterior_dia.png": ("cineclube", False),
    "images/bg/cineclube_exterior_noite.png": ("cineclube", True),
    "images/bg/cafe_esquina_exterior_dia.png": ("cafe", False),
    "images/bg/cafe_esquina_exterior_noite.png": ("cafe", True),
    "images/bg/republica_exterior_manha.png": ("republica", False),
    "images/bg/republica_exterior_tarde.png": ("republica", False),
    "images/bg/republica_exterior_noite.png": ("republica", True),
    "images/bg/bandejao_exterior_dia.png": ("bandejao", False),
    "images/bg/bandejao_exterior_noite.png": ("bandejao", True),
    "images/bg/casarao_exterior_manha.png": ("casarao", False),
    "images/bg/casarao_exterior_tarde.png": ("casarao", False),
    "images/bg/casarao_exterior_noite.png": ("casarao", True),
    "images/bg/fachada_instituto_manha.png": ("instituto", False),
    "images/bg/fachada_instituto_tarde.png": ("instituto", False),
    "images/bg/fachada_instituto_noite.png": ("instituto", True),
    "images/bg/aceleradora_exterior_dia.png": ("aceleradora", False),
    "images/bg/aceleradora_exterior_noite.png": ("aceleradora", True),
    "images/bg/galeria_exterior_dia.png": ("galeria", False),
    "images/bg/galeria_exterior_noite.png": ("galeria", True),
    "images/bg/academia_exterior_dia.png": ("academia", False),
    "images/bg/academia_exterior_noite.png": ("academia", True),
    "images/favores/bg/praca_manha.png": ("praca", False),
    "images/favores/bg/praca_tarde.png": ("praca", False),
    "images/favores/bg/praca_noite.png": ("praca", True),
    "images/favores/bg/orla_manha.png": ("orla", False),
    "images/favores/bg/orla_tarde.png": ("orla", False),
    "images/favores/bg/orla_noite.png": ("orla", True),
    "images/bg/aterro_parque_dia.png": ("aterro", False),
    "images/bg/aterro_parque_tarde.png": ("aterro", False),
    "images/bg/aterro_parque_noite.png": ("aterro", True),
    "images/favores/bg/pontes_exterior.png": ("pontes", False),
    "images/favores/bg/pontes_exterior_noite.png": ("pontes", True),
    "images/evolucao/gente/campo_chegada.webp": ("campo_chegada", False),
    "images/evolucao/gente/campo_beira.webp": ("campo_beira", False),
    "images/evolucao/gente/campo_gol.webp": ("campo_gol", False),
    "images/evolucao/gente/campo_mar.webp": ("campo_mar", False),
    "images/evolucao/interiores/startup_terraco_dia.png": ("terraco", False),
    "images/evolucao/interiores/startup_terraco_poente.webp": ("terraco_poente", False),
    "images/favores/bg/jardim_joice.png": ("jardim", False),
    "images/favores/bg/jardim_joice_noite.png": ("jardim", True),
    "images/favores/bg/jardim_joice_chuva.webp": ("jardim_chuva", False),
    "images/favores/bg/praca_feira.png": ("feira", False),
    "images/favores/bg/praca_feira_noite.png": ("feira", True),
    "images/favores/bg/praca_feira_ocupada.png": ("feira", False),
    "images/favores/bg/praca_feira_ocupada_noite.png": ("feira", True),
    "images/favores/bg/copa_aterro_dia.png": ("copa", False),
    "images/favores/bg/copa_aterro_noite.png": ("copa", True),
    "images/favores/bg/aterro_abrigo.png": ("abrigo", False),
    "images/favores/bg/aterro_abrigo_exposicao.png": ("abrigo_exposicao", False),
    "images/favores/bg/aterro_abrigo_noite.png": ("abrigo", True),
}

# O mesmo desenho noutra luz. No jardim nublado a água cai sempre: é a semana de chuva.
init 1 python:
    RW_AMBIENTES["terraco_poente"] = dict(RW_AMBIENTES["terraco"], de="terraco", nuvem=(.98, .90, .845))
    # A cor do céu e do fundo muda. As máscaras seguem o desenho de origem.
    for _pw_lugar, _pw_arte in (
        ("academia", "academia_exterior"), ("aceleradora", "aceleradora_exterior"),
        ("bandejao", "bandejao_exterior"), ("cafe", "cafe_esquina_exterior"),
        ("cineclube", "cineclube_exterior"), ("galeria", "galeria_exterior"),
        ("mercado", "mercado_exterior"), ("saude", "empresa_exterior"),
        ("instituto", "fachada_instituto"), ("torre", "torre_vertice_exterior"), ("orla", "orla"),
        ("copa", "copa_aterro"),
    ):
        _pw_plano = _pw_lugar + "_poente"
        _pw_tarde = _pw_lugar in ("saude", "instituto", "torre", "orla")
        _pw_de = _pw_lugar + "_tarde" if _pw_tarde else _pw_lugar
        RW_AMBIENTES[_pw_plano] = dict(RW_AMBIENTES[_pw_lugar], de=_pw_de, por_hora=(), nuvem=(.98, .90, .845))
        RW_AMBIENTES_SEM[_pw_plano] = ("longe", "luzes") if _pw_tarde else RW_AMBIENTES_SEM.get(_pw_lugar, ())
        _pw_arquivo = ("images/favores/bg/" if _pw_lugar in ("orla", "copa") else "images/bg/") + _pw_arte + "_poente.webp"
        RW_AMBIENTES_ARTE[_pw_arquivo] = (_pw_plano, False)
        _pw_bg = "favor_orla_poente" if _pw_lugar == "orla" else _pw_arte + "_poente"
        RW_AMBIENTES_FUNDOS[_pw_bg] = (_pw_arquivo, "inteiro" if _pw_lugar in ("orla", "copa") else (768, 512, 1536))
    # Na orla, o canal vermelho da máscara de luzes delimita a água mesmo de dia.
    RW_AMBIENTES_SEM["orla_poente"] = ("longe",)
    RW_AMBIENTES["abrigo"] = RW_AMBIENTES["copa"]
    RW_AMBIENTES["abrigo_exposicao"] = dict(RW_AMBIENTES["copa"], de="abrigo")
    RW_AMBIENTES["jardim_chuva"] = dict(RW_AMBIENTES["jardim"], de="jardim", nuvem=(.80, .83, .87), chove=True, aves=None,
        solta=[("folha", (260, 60, 820, 170), (760, 990), 4, (8, 12))])

# Os fundos com nome que usam essas artes: continuam vivos depois da chegada, na conversa, na visita seguinte e ao carregar.
# "inteiro" é a arte toda, para os fundos com fit="cover"; o outro é o corte de bg_cobrir.
define RW_AMBIENTES_FUNDOS = dict(
    [("favor_%s_%s" % (l, h), ("images/favores/bg/%s_%s.png" % (l, h), "inteiro")) for l in ("praca", "orla") for h in ("manha", "tarde", "noite")]
    + [("favor_pontes_entrada" + h, ("images/favores/bg/pontes_exterior%s.png" % h, "inteiro")) for h in ("", "_noite")]
    + [(nome, ("images/bg/%s.png" % nome, (768, 512, 1536))) for nome in ("aterro_parque_dia", "aterro_parque_tarde", "aterro_parque_noite",
        "fachada_instituto_manha", "fachada_instituto_tarde", "fachada_instituto_noite",
        "empresa_exterior_manha", "empresa_exterior_tarde", "empresa_exterior_noite",
        "cafe_esquina_exterior_dia")]
    + [("gente_" + nome, ("images/evolucao/gente/%s.webp" % nome, (768, 512, 1536))) for nome in ("campo_chegada", "campo_beira", "campo_gol", "campo_mar")]
    + [("startup_terraco_" + nome, ("images/evolucao/interiores/startup_terraco_%s" % arte, (768, 512, 1536))) for nome, arte in (("dia", "dia.png"), ("poente", "poente.webp"))]
    + [("favor_jardim_joice" + h, ("images/favores/bg/jardim_joice" + h + e, "inteiro")) for h, e in (("", ".png"), ("_noite", ".png"), ("_chuva", ".webp"))]
    + [("favor_praca_feira" + h, ("images/favores/bg/praca_feira%s.png" % h, "inteiro")) for h in ("", "_noite")]
    + [("favor_praca_feira_ocupada" + h, ("images/favores/bg/praca_feira_ocupada%s.png" % h, (768, 512, 1536))) for h in ("", "_noite")]
    + [("copa_aterro_" + h, ("images/favores/bg/copa_aterro_%s.png" % h, "inteiro")) for h in ("dia", "noite")]
    + [("favor_aterro_abrigo" + h, ("images/favores/bg/aterro_abrigo%s.png" % h, "inteiro")) for h in ("", "_exposicao", "_noite")])

init -1 python:
    def rw_vapor_casarao(cor):
        """Só a leiteira e a xícara servida têm líquido quente."""
        return [("vapor", onde, (), {"boca": boca, "vapor": vapor, "cor": cor}) for onde, boca, vapor in (
            ((1160, 347, 120, 103), (1219.8, 445.8, 11.0, 78.0), (0.23, 4.0, 0.09)),
            ((1206, 356, 105, 114), (1259.4, 465.6, 9.5, 87.0), (0.31, 7.9, 0.00)),
        )]

# INTERIORES. Medidas em pixels de 1600x900, as dos esboços das rodadas 5 e 6.
# Cada efeito: (nome em RW_VIVO_EFEITOS, quadro x y largura altura, texturas, valores). No vapor, "boca" é o
# centro, a meia largura e a altura; "vapor" é a força, a semente e quanto ela cresce com o jato da máquina.
define RW_VIVOS = {
    # Copa da Torre: o primeiro café da fila, já servido.
    "images/planos/copa_maquina_meio.webp": [
        ("figura", (884, 532, 76, 28), ("images/movimento/mov_copa_cafe.webp",), {}),
        ("fio", (862, 356, 120, 194), (), {"boca": (922.0, 546.0, 9.0, 190.0), "cor": (1.0, 0.985, 0.96)}),
    ],
    "images/planos/cafe_mesinha_meio.webp": [
        ("sol", (0, 400, 1600, 500), ("images/planos/cafe_mesinha_meio.webp", "images/movimento/mov_mesinha_sol.webp"), {"corte": (0.0, 1.0)}),
        ("vapor", (229, 192, 459, 370), (), {"boca": (459.0, 549.0, 50.0, 285.0), "vapor": (0.61, 1.0, 0.00), "cor": (1.0, 0.965, 0.89)}),
        ("vapor", (891, 180, 459, 390), (), {"boca": (1121.0, 555.0, 50.0, 300.0), "vapor": (0.53, 2.6, 0.00), "cor": (1.0, 0.965, 0.89)}),
    ],
    "images/planos/cafe_mesinha_noite_meio.webp": [
        ("vapor", (229, 192, 459, 370), (), {"boca": (459.0, 549.0, 50.0, 285.0), "vapor": (0.62, 1.0, 0.00), "cor": (1.0, 0.87, 0.68)}),
        ("vapor", (891, 180, 459, 390), (), {"boca": (1121.0, 555.0, 50.0, 300.0), "vapor": (0.66, 2.6, 0.00), "cor": (1.0, 0.87, 0.68)}),
    ],
    "images/planos/cafe_mesinha_fundo.webp": [
        ("janela", (144, 0, 512, 384), ("images/movimento/mov_mesinha_rua_dia.webp", "images/movimento/mov_mesinha_vidro.webp"), {"noite": 0.0}),
    ],
    "images/planos/cafe_mesinha_noite_fundo.webp": [
        ("janela", (144, 0, 512, 384), ("images/movimento/mov_mesinha_rua_noite.webp", "images/movimento/mov_mesinha_vidro.webp"), {"noite": 1.0}),
    ],
    # Balcão do casarão: a máquina solta um jato de vapor a cada oito segundos e meio.
    "images/bg/cafe_casarao_dia.png": rw_vapor_casarao((1.0, 0.96, 0.88)),
    "images/bg/cafe_casarao_tarde.png": rw_vapor_casarao((1.0, 0.96, 0.88)),
    "images/bg/cafe_casarao_noite.png": rw_vapor_casarao((1.0, 0.90, 0.74)),
    # As oito cenas da rodada 4. corte: a faixa da arte 3:2 que o jogo mostra.
    "images/planos/startup_janela_fundo.webp": [
        ("copa", (100, 0, 720, 560), ("images/planos/startup_janela_fundo.webp", "images/movimento/vivo_casarao.webp"), {"corte": (0.0, 1.0), "pano": (0.0023, 0.0)}),
        ("poeira", (0, 120, 1600, 620), (), {"pano": (0.62, 0.0)}),
    ],
    "images/planos/startup_janela_tarde_fundo.webp": [
        ("copa", (100, 0, 720, 560), ("images/planos/startup_janela_tarde_fundo.webp", "images/movimento/vivo_casarao.webp"), {"corte": (0.0, 1.0), "pano": (0.0023, 0.0)}),
        ("poeira", (0, 120, 1600, 620), (), {"pano": (0.45, 0.0)}),
    ],
    "images/planos/startup_janela_noite_fundo.webp": [
        ("copa", (100, 0, 720, 560), ("images/planos/startup_janela_noite_fundo.webp", "images/movimento/vivo_casarao.webp"), {"corte": (0.0, 1.0), "pano": (0.0023, 0.0)}),
    ],
    "images/bg/startup_terraco_noite.png": [
        ("terraco", (0, 0, 1600, 900), ("images/bg/startup_terraco_noite.png", "images/movimento/vivo_terraco.webp"), {"corte": (0.078125, 0.84375)}),
        ("bondinho", (1160, 195, 230, 120), (), {"boca": (1177.0, 209.4, 1373.0, 279.2), "feixe": (1182.3, 214.6, 1352.1, 289.6), "bonde": (1.6, 7.3), "pano": (1.0, 0.0)}),
    ],
    "images/bg/sala_servidores.png": [
        ("servidores", (80, 160, 1460, 640), ("images/bg/sala_servidores.png", "images/movimento/vivo_servidores.webp"), {"corte": (0.078125, 0.84375)}),
    ],
    # A mesma arte durante o incidente (co_16b). pulso: segundos de um ciclo.
    "sala_servidores_alerta": [
        ("servidores", (80, 160, 1460, 640), ("images/bg/sala_servidores.png", "images/movimento/vivo_servidores.webp"), {"corte": (0.078125, 0.84375)}),
        ("alerta", (0, 0, 1600, 900), ("images/bg/sala_servidores.png", "images/movimento/vivo_servidores.webp"), {"corte": (0.078125, 0.84375), "pano": (1.0, 0.2), "pulso": 2.8}),
    ],
    "images/cidade/onibus_janela_chuva.webp": [
        ("chuva", (60, 0, 1440, 740), ("images/cidade/onibus_janela_chuva.webp", "images/movimento/vivo_onibus.webp"), {"corte": (0.0, 1.0)}),
    ],
    "images/bg/planos/quarto_manha.webp": [
        ("copa", (700, 60, 480, 400), ("images/bg/planos/quarto_manha.webp", "images/movimento/vivo_quarto.webp"), {"corte": (0.0, 0.99894), "pano": (0.0023, 0.0065)}),
    ],
    "images/evolucao/quarto/quarto_noite_base.png": [
        ("copa", (700, 60, 480, 400), ("images/evolucao/quarto/quarto_noite_base.png", "images/movimento/vivo_quarto.webp"), {"corte": (0.0, 0.99894), "pano": (0.0023, 0.0065)}),
    ],
    "images/cgs/final_equipe_saude.png": [("confete", (0, 0, 1600, 900), ("images/movimento/vivo_final_saude.webp",), {"ate": 9.0})],
    "images/cgs/final_equipe_startup.png": [("confete", (0, 0, 1600, 900), ("images/movimento/vivo_final_startup.webp",), {"ate": 9.0})],
    "images/cgs/final_equipe_corporativo.png": [("confete", (0, 0, 1600, 900), ("images/movimento/vivo_final_corporativo.webp",), {"ate": 9.0})],
    # Momentos de história (M03).
    "images/cidade/onibus_janela_tarde.webp": [
        ("palmeira", (0, 0, 533.34, 633.34), ("images/movimento/gesto_onibus_fundo.webp", "images/movimento/gesto_onibus_palmeira.webp", "images/movimento/gesto_onibus_vidro.webp"), {"ate": 4.0}),
        ("bondinho", (680, 215, 210, 95), (), {"boca": (693.3, 230.0, 875.0, 285.0), "feixe": (698.3, 235.8, 860.0, 291.7), "bonde": (1.4, 3.6), "pano": (0.0, 0.0)}),
    ],
    **{"images/planos_g2/%s_fundo%s.webp" % (plano, luz): [
        ("terraco", (0, 0, 1600, 900), ("images/planos_g2/%s_fundo%s.webp" % (plano, luz), "images/movimento/vivo_%s.webp" % plano), {"corte": (0.0, 1.0)}),
    ] for plano in ("pontes_rua", "pontes_calcada") for luz in ("", "_noite")},
    **{"images/planos_g2/feira_mesa_fundo%s.webp" % luz: [
        ("terraco", (0, 0, 1600, 900), ("images/planos_g2/feira_mesa_fundo%s.webp" % luz, "images/movimento/vivo_feira_mesa.webp"), {"corte": (0.0, 1.0)}),
    ] for luz in ("", "_noite")},
    **{"images/bg/planos/ponto_noite%s.webp" % onibus: [
        ("terraco", (0, 0, 1600, 900), ("images/bg/planos/ponto_noite%s.webp" % onibus, "images/movimento/vivo_ponto%s.webp" % onibus), {"corte": (0.0, 0.99894)}),
    ] for onibus in ("", "_onibus")},
    "images/evolucao/jogos/bg/terraco_apagado.webp": [
        ("terraco", (0, 0, 1600, 900), ("images/evolucao/jogos/bg/terraco_apagado.webp", "images/movimento/vivo_terraco_apagado.webp"), {"corte": (0.078125, 0.84375)}),
        ("bondinho", (1160, 195, 230, 120), (), {"boca": (1177.0, 209.4, 1373.0, 279.2), "feixe": (1182.3, 214.6, 1352.1, 289.6), "bonde": (1.6, 7.3), "pano": (1.0, 0.0)}),
    ],
    "images/cgs/j1_chuva.png": [("gota", (700, 450, 170, 90), (), {"boca": (785.0, 497.0, 0.0, 0.0), "ate": 4.0})],
    "images/planos/terraco_mureta_fundo.webp": [
        ("terraco", (0, 0, 1600, 900), ("images/planos/terraco_mureta_fundo.webp", "images/movimento/vivo_mureta.webp"), {"corte": (0.0, 1.0)}),
        ("bondinho", (515, 125, 260, 130), (), {"boca": (535.0, 143.3, 746.7, 225.8), "feixe": (540.0, 148.3, 727.5, 230.0), "bonde": (1.7, 7.0), "pano": (1.0, 0.0)}),
        ("penumbra", (0, 0, 1600, 900), ("images/movimento/gesto_festa.webp",), {"gestos": ("festa_baixa", "festa_volta")})],
    "images/bg/escritorio_interior_tarde_ocupado.png": [
        ("sol_recua", (0, 0, 1600, 900), ("images/movimento/gesto_sol_tarde.webp",), {"gestos": ("sol", "sol")}),
        ("poeira", (0, 120, 1600, 620), (), {"pano": (0.45, 0.0)}),
    ],
    "images/bg/escritorio_interior_poente_ocupado.webp": [
        ("sol_recua", (0, 0, 1600, 900), ("images/movimento/gesto_sol_tarde.webp",), {"gestos": ("sol", "sol")}),
        ("poeira", (0, 120, 1600, 620), (), {"pano": (0.45, 0.0)}),
    ],
    "images/bg/escritorio_interior_manha_ocupado.png": [("poeira", (0, 120, 1600, 620), (), {"pano": (0.62, 0.0)})],
    # Recorte da ilustração do palco, visto em evolucao_vinicius_palco.
    "images/cgs/st_vinicius_palco.png": [("reflexo", (689, 271, 178, 317), (), {"boca": (778.0, 430.0, 0.0, 0.0), "ate": 3.0})],
    # Outros lugares (M04).
    "images/planos/servidores_neide_meio.webp": [("rack", (980, 320, 220, 460), (), {"boca": (1029.0, 515.0, 1029.0, 535.0), "gestos": ("bateu", "bateu")})],
    "images/bg/empresa_cafe_tarde.png": [("vapor", (490, 300, 160, 142), (), {"boca": (571.0, 436.0, 17.0, 112.0), "vapor": (0.72, 3.3, 0.00), "cor": (1.0, 0.98, 0.94)})],
    "images/planos/compasso_janela_poente_fundo.webp": [("vidraca", (0, 0, 1600, 900), ("images/movimento/gesto_vidro_compasso.webp",), {})],
    "images/bg/demo_day_auditorio.png": [("sol", (0, 0, 1600, 900), ("images/bg/demo_day_auditorio.png", "images/movimento/gesto_auditorio_sol.webp"), {"corte": (0.078125, 0.84375)})],
}
# Fundos que passam a ser desenhados por rw_vivo. O móvel da frente entra por ui/styles/cenario_frente.rpy.
define RW_VIVOS_FUNDOS = {
    **{plano + luz: "images/planos_g2/%s_fundo%s.webp" % (plano, luz) for plano in ("pontes_rua", "pontes_calcada") for luz in ("", "_noite")},
    "feira_mesa": "images/planos_g2/feira_mesa_fundo.webp",
    "feira_mesa_noite": "images/planos_g2/feira_mesa_fundo_noite.webp",
    "ponto_noite": "images/bg/planos/ponto_noite.webp",
    "ponto_noite_onibus": "images/bg/planos/ponto_noite_onibus.webp",
    "startup_terraco_apagado": "images/evolucao/jogos/bg/terraco_apagado.webp",
    "cafe_casarao_mesinha": "images/planos/cafe_mesinha_fundo.webp",
    "cafe_casarao_mesinha_noite": "images/planos/cafe_mesinha_noite_fundo.webp",
    "cafe_casarao_dia": "images/bg/cafe_casarao_dia.png",
    "cafe_casarao_tarde": "images/bg/cafe_casarao_tarde.png",
    "cafe_casarao_noite": "images/bg/cafe_casarao_noite.png",
    "startup_coworking_janela": "images/planos/startup_janela_fundo.webp",
    "startup_coworking_janela_tarde": "images/planos/startup_janela_tarde_fundo.webp",
    "startup_coworking_janela_noite": "images/planos/startup_janela_noite_fundo.webp",
    "startup_terraco_noite": "images/bg/startup_terraco_noite.png",
    "sala_servidores": "images/bg/sala_servidores.png",
    "sala_servidores_alerta": "sala_servidores_alerta",
    "cidade_onibus_janela_chuva": "images/cidade/onibus_janela_chuva.webp",
    "cidade_onibus_janela_tarde": "images/cidade/onibus_janela_tarde.webp",
    "startup_terraco_mureta": "images/planos/terraco_mureta_fundo.webp",
    "empresa_cafe_tarde": "images/bg/empresa_cafe_tarde.png",
    "compasso_escritorio_janela_poente": "images/planos/compasso_janela_poente_fundo.webp",
    "demo_day_auditorio": "images/bg/demo_day_auditorio.png",
    "quarto_manha": "images/bg/planos/quarto_manha.webp",
    "quarto_noite": "images/evolucao/quarto/quarto_noite_base.png",
}
