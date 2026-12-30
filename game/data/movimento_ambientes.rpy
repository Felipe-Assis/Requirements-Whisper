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
}

# A arte que já está no jogo e o lugar a que ela pertence. O segundo campo é True à noite.
define RW_AMBIENTES_ARTE = {
    "images/bg/mercado_exterior_dia.png": ("mercado", False),
    "images/bg/mercado_exterior_noite.png": ("mercado", True),
}
