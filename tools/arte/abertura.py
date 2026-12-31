"""Gera a letra à mão e os papéis da geladeira usados na abertura e na cozinha.

Tudo é desenhado aqui, sem fonte nem imagem de terceiros:
    py -3 tools/arte/abertura.py
Saídas: game/fonts/mao/escrita.ttf e game/images/abertura/*.webp (o texto dos papéis é do jogo).
"""
import math
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image, ImageDraw, ImageFilter

GAME = Path(__file__).resolve().parents[2] / "game"

# Traços de caneta: altura da maiúscula 100, da minúscula 62, linha de base 0.
O_MAIOR = [(32, 100), (10, 82), (6, 44), (26, 0), (52, 14), (60, 56), (46, 92), (28, 100)]
TRACOS = {
    "A": [[(4, 0), (30, 102)], [(30, 102), (57, -2)], [(13, 38), (50, 41)]],
    "B": [[(9, 100), (9, 0)], [(5, 98), (40, 92), (38, 60), (10, 54)], [(10, 54), (50, 45), (46, 7), (5, 1)]],
    "C": [[(53, 86), (34, 100), (10, 74), (8, 30), (28, 0), (55, 14)]],
    "D": [[(9, 99), (10, 0)], [(4, 98), (42, 86), (55, 50), (42, 10), (5, 1)]],
    "E": [[(9, 99), (9, 0)], [(8, 98), (50, 100)], [(9, 52), (42, 54)], [(8, 1), (52, 3)]],
    "F": [[(9, 99), (10, -2)], [(8, 98), (51, 101)], [(9, 54), (42, 55)]],
    "G": [[(54, 84), (34, 100), (9, 74), (8, 28), (30, 0), (54, 14), (55, 44)], [(36, 44), (63, 45)]],
    "H": [[(8, 100), (9, 0)], [(52, 101), (53, -1)], [(8, 50), (53, 53)]],
    "I": [[(10, 100), (11, 0)]],
    "J": [[(38, 100), (39, 24), (24, 0), (6, 14)]],
    "K": [[(9, 100), (9, 0)], [(50, 98), (11, 46)], [(20, 56), (55, -1)]],
    "L": [[(9, 100), (9, 1)], [(9, 1), (50, 3)]],
    "M": [[(6, 0), (11, 100)], [(11, 100), (35, 38)], [(35, 38), (61, 100)], [(61, 100), (66, 0)]],
    "N": [[(8, 0), (9, 100)], [(9, 100), (50, 1)], [(50, 1), (52, 101)]],
    "O": [O_MAIOR],
    "P": [[(9, 100), (10, -2)], [(5, 98), (46, 92), (46, 58), (10, 48)]],
    "Q": [O_MAIOR, [(40, 22), (66, -10)]],
    "R": [[(9, 100), (10, -2)], [(5, 98), (46, 93), (45, 60), (10, 50)], [(24, 51), (55, -2)]],
    "S": [[(50, 86), (30, 101), (10, 82), (24, 56), (46, 40), (48, 12), (24, -1), (6, 12)]],
    "T": [[(2, 98), (60, 101)], [(31, 100), (30, -1)]],
    "U": [[(8, 100), (9, 28), (28, 0), (50, 22), (54, 100)]],
    "V": [[(4, 100), (30, 0)], [(30, 0), (58, 102)]],
    "W": [[(4, 100), (20, 0)], [(20, 0), (38, 70)], [(38, 70), (56, 0)], [(56, 0), (74, 101)]],
    "X": [[(6, 100), (54, 0)], [(52, 101), (4, -1)]],
    "Y": [[(4, 100), (30, 50)], [(56, 101), (30, 50), (22, -1)]],
    "Z": [[(6, 98), (50, 100)], [(50, 100), (6, 2)], [(6, 2), (54, 3)]],
    "a": [[(42, 54), (24, 63), (7, 40), (10, 8), (28, 2), (42, 28)], [(43, 61), (43, 14), (53, 1)]],
    "b": [[(8, 102), (9, 2)], [(9, 34), (28, 60), (45, 38), (36, 4), (9, 6)]],
    "c": [[(41, 52), (24, 62), (7, 38), (12, 6), (28, 0), (44, 10)]],
    "d": [[(42, 50), (24, 62), (7, 38), (12, 5), (30, 4), (43, 28)], [(44, 102), (44, 14), (53, 0)]],
    "e": [[(9, 32), (42, 38), (34, 60), (16, 58), (6, 32), (16, 3), (43, 9)]],
    "f": [[(38, 94), (24, 101), (17, 80), (16, -2)], [(4, 58), (36, 60)]],
    "g": [[(42, 52), (24, 62), (7, 40), (12, 10), (28, 6), (42, 28)], [(43, 61), (43, -20), (24, -36), (6, -24)]],
    "h": [[(8, 102), (9, 0)], [(9, 34), (26, 60), (40, 46), (42, 0)]],
    "i": [[(8, 61), (9, 0)], [(9, 81), (10, 83)]],
    "j": [[(24, 61), (24, -20), (12, -35), (0, -26)], [(25, 81), (26, 83)]],
    "k": [[(8, 102), (9, 0)], [(38, 60), (11, 28)], [(18, 34), (42, -1)]],
    "l": [[(8, 102), (9, 10), (18, 0)]],
    "m": [[(8, 61), (9, 0)], [(9, 38), (22, 60), (34, 46), (35, 0)], [(35, 38), (49, 60), (61, 46), (63, 0)]],
    "n": [[(8, 61), (9, 0)], [(9, 36), (26, 60), (40, 46), (42, 0)]],
    "o": [[(24, 62), (8, 44), (9, 14), (24, 0), (41, 14), (42, 46), (22, 62)]],
    "p": [[(8, 61), (8, -36)], [(8, 36), (26, 61), (43, 40), (36, 6), (9, 8)]],
    "q": [[(42, 52), (24, 62), (7, 40), (12, 8), (28, 4), (42, 28)], [(43, 61), (44, -36)]],
    "r": [[(8, 61), (9, 0)], [(9, 36), (20, 58), (37, 56)]],
    "s": [[(37, 52), (22, 62), (9, 48), (22, 34), (37, 18), (24, 1), (6, 8)]],
    "t": [[(18, 88), (18, 10), (35, 2)], [(3, 60), (37, 62)]],
    "u": [[(8, 61), (9, 16), (24, 1), (40, 20)], [(41, 61), (42, 12), (51, 0)]],
    "v": [[(5, 61), (22, 0)], [(22, 0), (42, 62)]],
    "w": [[(4, 61), (16, 0)], [(16, 0), (30, 46)], [(30, 46), (43, 0)], [(43, 0), (58, 62)]],
    "x": [[(6, 61), (42, 0)], [(41, 62), (4, -1)]],
    "y": [[(6, 61), (24, 6)], [(43, 62), (24, 6), (8, -36)]],
    "z": [[(6, 59), (40, 61)], [(40, 61), (6, 1)], [(6, 1), (43, 2)]],
    "0": [O_MAIOR],
    "1": [[(4, 80), (24, 100), (25, 0)]],
    "2": [[(8, 82), (28, 101), (48, 80), (36, 44), (6, 2)], [(6, 2), (52, 4)]],
    "3": [[(8, 90), (30, 101), (46, 80), (22, 54)], [(22, 54), (52, 38), (40, 4), (6, 8)]],
    "4": [[(36, 100), (6, 34)], [(6, 34), (56, 36)], [(42, 62), (42, -2)]],
    "5": [[(48, 100), (14, 98)], [(14, 98), (10, 56)], [(10, 56), (44, 56), (48, 14), (24, 0), (6, 8)]],
    "6": [[(44, 98), (14, 60), (8, 20), (28, 0), (48, 20), (36, 48), (10, 32)]],
    "7": [[(6, 98), (52, 100)], [(52, 100), (22, -2)]],
    "8": [[(28, 54), (10, 76), (28, 100), (46, 78), (28, 54), (6, 26), (28, 0), (52, 24), (28, 54)]],
    "9": [[(46, 78), (28, 100), (9, 76), (24, 50), (46, 72), (46, 40), (36, -2)]],
    "?": [[(8, 78), (22, 100), (46, 90), (42, 64), (25, 46), (25, 26)], [(25, 3), (26, 5)]],
    ".": [[(8, 2), (9, 3)]],
    ",": [[(12, 6), (6, -14)]],
    "-": [[(6, 36), (36, 38)]],
    "'": [[(10, 102), (8, 80)]],
}
SINAIS = {"´": [[(16, 0), (32, 18)]], "`": [[(16, 18), (32, 0)]], "^": [[(8, 0), (24, 17)], [(24, 17), (40, 1)]],
          "~": [[(6, 2), (18, 12), (30, 4), (42, 13)]], "¨": [[(12, 6), (13, 7)], [(36, 6), (37, 7)]]}
ACENTOS = {"Á": "A´", "À": "A`", "Â": "A^", "Ã": "A~", "Ä": "A¨", "É": "E´", "È": "E`", "Ê": "E^", "Ë": "E¨", "Í": "I´", "Î": "I^",
           "Ï": "I¨", "Ó": "O´", "Ò": "O`", "Ô": "O^", "Õ": "O~", "Ö": "O¨", "Ú": "U´", "Ù": "U`", "Û": "U^", "Ü": "U¨", "Ñ": "N~"}
CEDILHA = [(26, 0), (34, -12), (18, -22)]


def letras():
    todas = dict(TRACOS)
    for letra, (base, sinal) in ACENTOS.items():
        for alvo, b, alto in ((letra, base, 112), (letra.lower(), base.lower(), 74)):
            tracos = TRACOS[b][:1] if b == "i" else TRACOS[b]
            meio = max(x for t in tracos for x, _y in t) / 2 - 24
            todas[alvo] = tracos + [[(x + meio, y + alto) for x, y in t] for t in SINAIS[sinal]]
    todas["Ç"], todas["ç"] = TRACOS["C"] + [CEDILHA], TRACOS["c"] + [CEDILHA]
    return todas


def curva(pontos, passos=9):
    """Catmull-Rom: o traço passa por todos os pontos, sem quina."""
    if len(pontos) < 3:
        return pontos
    p = [pontos[0]] + pontos + [pontos[-1]]
    saida = []
    for i in range(1, len(p) - 2):
        for k in range(passos):
            t = k / passos
            saida.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                               for a, b, c, d in zip(*p[i - 1:i + 3])))
    return saida + [pontos[-1]]


def fonte(destino, escala=7.0, pena=4.4):
    glifos, larguras, mapa = {".notdef": TTGlyphPen(None).glyph(), "space": TTGlyphPen(None).glyph()}, {".notdef": (400, 0), "space": (270, 0)}, {32: "space"}

    def contorno(lapis, pontos):
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pontos, pontos[1:] + pontos[:1]))
        pontos = [(round(x * escala), round(y * escala)) for x, y in (pontos if area < 0 else pontos[::-1])]
        lapis.moveTo(pontos[0])
        for q in pontos[1:]:
            lapis.lineTo(q)
        lapis.closePath()

    for letra, tracos in letras().items():
        lapis, nome = TTGlyphPen(None), "u%04X" % ord(letra)
        for traco in tracos:
            c = curva(traco)
            for (x, y) in c:
                contorno(lapis, [(x + pena * math.cos(a * math.pi / 6), y + pena * math.sin(a * math.pi / 6)) for a in range(12)])
            for (x0, y0), (x1, y1) in zip(c, c[1:]):
                d = math.hypot(x1 - x0, y1 - y0)
                if d > 0.5:
                    nx, ny = -(y1 - y0) / d * pena, (x1 - x0) / d * pena
                    contorno(lapis, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])
        glifos[nome] = lapis.glyph()
        larguras[nome] = (round((max(x for t in tracos for x, _y in t) + 13) * escala), 0)
        mapa[ord(letra)] = nome
    f = FontBuilder(1000, isTTF=True)
    f.setupGlyphOrder(list(glifos))
    f.setupCharacterMap(mapa)
    f.setupGlyf(glifos)
    f.setupHorizontalMetrics({n: (larg, f.font["glyf"][n].xMin if glifos[n].numberOfContours else 0) for n, (larg, _e) in larguras.items()})
    f.setupHorizontalHeader(ascent=960, descent=-290)
    f.setupNameTable({"familyName": "Escrita da Republica", "styleName": "Regular"})
    f.setupOS2(sTypoAscender=960, sTypoDescender=-290, usWinAscent=960, usWinDescent=290)
    f.setupPost()
    destino.parent.mkdir(parents=True, exist_ok=True)
    f.save(destino)


def qr(lado, tinta="#26302e", papel="#fdf8ea"):
    """Desenho parecido com um QR code. Nenhum celular lê."""
    im = Image.new("RGB", (21, 21), papel)
    px, r = im.load(), 7
    escuro = tuple(int(tinta[i:i + 2], 16) for i in (1, 3, 5))
    claro = tuple(int(papel[i:i + 2], 16) for i in (1, 3, 5))
    for y in range(21):
        for x in range(21):
            r = (r * 73 + 41) % 997
            if r % 2:
                px[x, y] = escuro
    for ox, oy in ((0, 0), (14, 0), (0, 14)):
        for y in range(-1, 8):
            for x in range(-1, 8):
                if 0 <= ox + x < 21 and 0 <= oy + y < 21:
                    anel = max(abs(x - 3), abs(y - 3))
                    px[ox + x, oy + y] = escuro if anel in (0, 1, 3) else claro
    return im.resize((lado, lado), Image.NEAREST)


def papel(tamanho, cor, dobra=None, ima=None, pauta=None, codigo=None):
    """Folha com sombra na própria imagem: 30 pixels de margem para a sombra e o ímã."""
    m, s = 30, 3
    w, h = tamanho
    im = Image.new("RGBA", ((w + 2 * m) * s, (h + 2 * m) * s))
    sombra = Image.new("RGBA", im.size)
    ImageDraw.Draw(sombra).rectangle([(m + 3) * s, (m + 8) * s, (m + w + 3) * s, (m + h + 9) * s], fill=(12, 18, 24, 120))
    im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(8 * s)))
    d = ImageDraw.Draw(im)
    base = tuple(int(cor[i:i + 2], 16) for i in (1, 3, 5))
    canto = 34
    d.polygon([(x * s, y * s) for x, y in ((m, m), (m + w, m), (m + w, m + h - canto), (m + w - canto, m + h), (m, m + h))], fill=base + (255,))
    # Ponta de baixo levantada: tom mais escuro, como nos papéis pintados do jogo.
    d.polygon([(x * s, y * s) for x, y in ((m + w, m + h - canto), (m + w - canto, m + h), (m + w - canto + 4, m + h - canto + 4))],
              fill=tuple(int(c * .84) for c in base) + (255,))
    if dobra:
        for y in dobra:
            d.line([(m * s, (m + y) * s), ((m + w) * s, (m + y) * s)], fill=tuple(int(c * .93) for c in base) + (255,), width=2 * s)
    if pauta:
        for y in range(pauta, h - 20, pauta):
            d.line([((m + 14) * s, (m + y) * s), ((m + w - 14) * s, (m + y) * s)], fill=tuple(int(c * .88) for c in base) + (255,), width=s)
    if codigo:
        lado, y = codigo
        im.paste(qr(lado * s, papel=cor), ((m + (w - lado) // 2) * s, (m + y) * s))
    if ima:
        cx, cy, r = m + w // 2, m + 6, 22
        im2 = Image.new("RGBA", im.size)
        ImageDraw.Draw(im2).ellipse([(cx - r + 2) * s, (cy - r + 6) * s, (cx + r + 2) * s, (cy + r + 6) * s], fill=(12, 18, 24, 130))
        im.alpha_composite(im2.filter(ImageFilter.GaussianBlur(4 * s)))
        d = ImageDraw.Draw(im)
        d.ellipse([(cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s], fill=ima, outline="#7c2519", width=2 * s)
        d.ellipse([(cx - 11) * s, (cy - 13) * s, (cx + 1) * s, (cy - 4) * s], fill="#e88a78")
    return im.resize((w + 2 * m, h + 2 * m), Image.LANCZOS)


if __name__ == "__main__":
    fonte(GAME / "fonts/mao/escrita.ttf")
    pasta = GAME / "images/abertura"
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, im in {
        "escala": papel((440, 520), "#fdf8ea", ima="#c8432f", codigo=(300, 96)),
        "escala_nova": papel((440, 520), "#fdf8ea", ima="#c8432f", codigo=(110, 376)),
        "lista": papel((330, 370), "#ffe889", pauta=62),
        "contas": papel((720, 470), "#fffdf5", dobra=(235,), ima="#3d7f8f"),
        "ficha": papel((760, 600), "#fffdf8", dobra=(300,)),
    }.items():
        im.save(pasta / (nome + ".webp"), quality=90, method=6)
