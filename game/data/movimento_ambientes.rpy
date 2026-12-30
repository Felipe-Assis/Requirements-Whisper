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
#   "aves": faixa do céu por onde um bando passa de dia e de onde sai o primeiro, atrás do painel com o nome;
#   "luzinhas": (x, y, alcance) dos insetos em volta das lâmpadas, à noite.
define RW_AMBIENTES = {
    "mercado": {
        "cam": (600, 650, 1130), "fim": (768, 421, 1449), "chega": 3.4,
        "perto": (.80, -78, 30, -120), "alto": (.52, 18, 15, 500), "sombra": -420, "luz": "luminaria",
        "solta": [("petala", (20, 215, 320, 400), (708, 818), 15, (8, 12)),
                  ("folha", (1150, 30, 1500, 110), (690, 815), 5, (9, 13))],
        "aves": (20, 95, 590),
        "luzinhas": [(621, 292, 34), (1138, 386, 24), (700, 446, 22)],
    },
    "torre": {
        "cam": (768, 592, 1530), "fim": (768, 474, 1500), "chega": 3.4,
        "perto": (1.0, -40, 34, 300), "alto": (.60, 150, 17, 900), "sombra": -300,
        "luz": "torre", "por_hora": ("longe", "luzes"),
        "solta": [("amarela", (60, 60, 480, 380), (858, 892), 19, (7, 11))],
        "aves": (60, 240, 560),
    },
    # O prédio da equipe, na Saúde.
    "saude": {
        "cam": (768, 588, 1536), "fim": (768, 432, 1420), "chega": 3.4,
        "perto": (.92, -60, 32, 120), "alto": (.62, 150, 16, 300), "sombra": -150, "luz": "janelas",
        "solta": [("amarela", (30, 20, 500, 170), (715, 822), 16, (7, 11))],
        "aves": (24, 100, 560),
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
        "aves": (10, 60, 900),
    },
}

# A arte que já está no jogo e o lugar a que ela pertence. O segundo campo é True à noite.
define RW_AMBIENTES_ARTE = {
    "images/bg/mercado_exterior_dia.png": ("mercado", False),
    "images/bg/mercado_exterior_noite.png": ("mercado", True),
    # A arte da tarde da Torre e do prédio tem folhas em outra posição: as máscaras da manhã não servem nela.
    "images/bg/torre_vertice_exterior_manha.png": ("torre", False),
    "images/bg/torre_vertice_exterior_noite.png": ("torre", True),
    "images/bg/empresa_exterior_manha.png": ("saude", False),
    "images/bg/empresa_exterior_noite.png": ("saude", True),
    "images/bg/cineclube_exterior_dia.png": ("cineclube", False),
    "images/bg/cineclube_exterior_noite.png": ("cineclube", True),
    "images/bg/cafe_esquina_exterior_dia.png": ("cafe", False),
    "images/bg/cafe_esquina_exterior_noite.png": ("cafe", True),
}
