"""Monta as peças do teste de rostos vivos e cenário em camadas.

  python tools/camadas/recortar.py <staging do gerar_codex.py>

O staging tem rosto/out.png (olhos e boca fechados) e fundo/out.png (escritório
sem as duas cadeiras da frente) e
planta/out.png (planta sobre magenta). Do rosto só se aproveitam os olhos e a boca; as
cadeiras são recortadas do fundo original por contornos traçados à mão.
"""

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageStat

RAIZ = Path(__file__).resolve().parents[2]
ARTE = RAIZ / "game" / "images"
SAIDA = RAIZ / "game" / "tests" / "camadas_img"

ROSTO = {"olhos": (500, 190, 645, 252), "boca": (548, 262, 618, 306)}
# Contornos traçados sobre uma ampliação de 3x de cada cadeira: (origem, formas, furos).
CADEIRAS = [
    ((0, 520), [
        [(520, 520), (545, 370), (590, 220), (625, 135), (690, 95), (770, 70), (810, 80), (818, 110),
         (790, 230), (765, 340), (750, 480), (755, 640), (738, 720), (690, 750), (610, 768), (560, 740), (525, 660)],
        [(215, 645), (290, 590), (400, 567), (515, 572), (540, 660), (610, 765), (720, 735), (705, 790),
         (660, 835), (600, 855), (525, 850), (515, 868), (440, 875), (375, 865), (362, 830), (215, 795)],
        [(122, 735), (140, 715), (150, 780), (125, 772)],
        [(448, 870), (505, 870), (505, 945), (518, 952), (518, 1065), (545, 1050), (600, 1015), (690, 988),
         (705, 1000), (705, 1030), (660, 1040), (575, 1070), (640, 1085), (805, 1135), (818, 1155),
         (815, 1180), (770, 1180), (640, 1135), (520, 1115), (510, 1150), (506, 1310), (465, 1310),
         (452, 1160), (440, 1135), (330, 1160), (215, 1190), (150, 1225), (110, 1225), (105, 1190),
         (140, 1165), (215, 1130), (300, 1100), (400, 1075), (300, 1045), (250, 1040), (250, 1012),
         (300, 1010), (435, 1045), (437, 945), (448, 940)],
    ], [(270, 1078, 34, 32), (692, 1062, 36, 32), (112, 1262, 33, 36), (808, 1215, 40, 40),
        (485, 1350, 39, 39)], [[(140, 594), (213, 594), (217, 1430), (146, 1430)]]),
    ((1180, 540), [
        [(440, 150), (480, 105), (600, 78), (700, 76), (745, 92), (765, 125), (760, 170), (720, 350),
         (697, 480), (708, 690), (690, 725), (640, 765), (560, 782), (480, 778), (430, 750), (385, 700),
         (368, 600), (375, 450), (400, 300)],
        [(85, 590), (120, 565), (260, 530), (370, 525), (385, 700), (450, 770), (400, 785), (300, 750),
         (180, 690), (100, 645), (82, 620)],
        [(180, 685), (300, 748), (430, 782), (620, 772), (610, 805), (550, 835), (480, 840), (470, 895),
         (492, 902), (492, 1010), (560, 985), (640, 980), (695, 995), (698, 1028), (640, 1030),
         (545, 1030), (620, 1085), (785, 1165), (795, 1185), (785, 1210), (750, 1200), (620, 1125),
         (500, 1070), (478, 1110), (465, 1265), (425, 1265), (418, 1100), (405, 1070), (300, 1085),
         (130, 1120), (95, 1110), (95, 1085), (125, 1065), (250, 1025), (390, 1000), (330, 970),
         (270, 955), (268, 930), (300, 925), (415, 975), (412, 900), (423, 890), (423, 838),
         (360, 812), (265, 765), (250, 740)],
    ], [(100, 1155, 40, 38), (283, 996, 35, 27), (677, 1060, 37, 33), (778, 1240, 42, 40),
        (437, 1305, 42, 39)], []),
]


def mascara_cadeiras(tamanho, escala=4):
    """Desenha em tamanho maior e reduz, para a borda sair suave."""
    mascara = Image.new("L", (tamanho[0] * escala, tamanho[1] * escala), 0)
    d = ImageDraw.Draw(mascara)
    for (ox, oy), formas, rodas, furos in CADEIRAS:
        def ponto(x, y):
            return ((ox + x / 3) * escala, (oy + y / 3) * escala)
        for forma in formas:
            d.polygon([ponto(x, y) for x, y in forma], fill=255)
        for x, y, rx, ry in rodas:
            d.ellipse([ponto(x - rx, y - ry), ponto(x + rx, y + ry)], fill=255)
        # O pé da mesa passa na frente da cadeira e fica no fundo.
        for furo in furos:
            d.polygon([ponto(x, y) for x, y in furo], fill=0)
    return mascara.resize(tamanho, Image.LANCZOS)


def recorte(base, nova, caixa):
    """Peça com borda suave, com a cor acertada pela moldura do retângulo."""
    a, b = base.crop(caixa), nova.crop(caixa)
    largura, altura = a.size
    moldura = Image.new("L", a.size, 255)
    ImageDraw.Draw(moldura).rectangle((5, 5, largura - 6, altura - 6), fill=0)
    desvio = [x - y for x, y in zip(ImageStat.Stat(a.convert("RGB"), moldura).median,
                                    ImageStat.Stat(b.convert("RGB"), moldura).median)]
    canais = [c.point(lambda v, d=d: v + d) for c, d in zip(b.convert("RGB").split(), desvio)]
    mascara = Image.new("L", a.size, 0)
    ImageDraw.Draw(mascara).rectangle((6, 6, largura - 7, altura - 7), fill=255)
    mascara = mascara.filter(ImageFilter.GaussianBlur(2.5))
    alfa = ImageChops.multiply(mascara, a.getchannel("A"))
    return Image.merge("RGBA", canais + [alfa]), desvio


def planta(arquivo):
    """Tira o magenta e põe a planta na borda esquerda de um quadro 1920x1080."""
    r, g, b = Image.open(arquivo).convert("RGB").split()
    excesso = ImageChops.subtract(ImageChops.darker(r, b), g)
    alfa = excesso.point(lambda v: max(0, min(255, (150 - v) * 255 // 90)))
    # Tira o reflexo magenta que sobra nas bordas e nas folhas.
    peca = Image.merge("RGBA", (ImageChops.subtract(r, excesso), g, ImageChops.subtract(b, excesso), alfa))
    peca = peca.resize((int(peca.width * 0.8), int(peca.height * 0.8)), Image.LANCZOS)
    quadro = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    quadro.paste(peca, (-500, 110))
    return quadro


def main(staging):
    SAIDA.mkdir(parents=True, exist_ok=True)
    planta(staging / "planta" / "out.png").save(SAIDA / "planta.png", optimize=True)
    base = Image.open(ARTE / "characters" / "developer_requirements" / "neutral.png").convert("RGBA")
    nova = Image.open(staging / "rosto" / "out.png").convert("RGBA")
    for nome, caixa in ROSTO.items():
        peca, desvio = recorte(base, nova, caixa)
        peca.save(SAIDA / f"{nome}.png")
        print(nome, caixa, "ajuste de cor", desvio)

    original = Image.open(ARTE / "bg" / "escritorio_interior_tarde.png").convert("RGB")
    limpo = Image.open(staging / "fundo" / "out.png").convert("RGB")
    mascara = mascara_cadeiras(original.size)
    # Zerar a cor do que é transparente faz o PNG encolher muito.
    visivel = mascara.point(lambda v: 255 if v else 0)
    frente = Image.composite(original, Image.new("RGB", original.size), visivel).convert("RGBA")
    frente.putalpha(mascara)
    frente.save(SAIDA / "frente.png", optimize=True)
    limpo.save(SAIDA / "fundo.webp", quality=92, method=6)
    fora = ImageStat.Stat(ImageChops.difference(original, limpo).convert("L"),
                          ImageChops.invert(mascara)).mean[0]
    print(f"diferença média do fundo fora das cadeiras: {fora:.1f}/255")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
