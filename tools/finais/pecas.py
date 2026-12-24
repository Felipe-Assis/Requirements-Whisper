"""Desenha as peças neutras da retrospectiva (faixa e medalha), coloridas pelo jogo com TintMatrix.

Uso: python tools/finais/pecas.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

SAIDA = Path(__file__).resolve().parents[2] / "game/gui/finais"
F = 4


def grava(im, nome, tamanho):
    im.resize(tamanho, Image.LANCZOS).save(SAIDA / nome, optimize=True)


def medalha():
    lado = 128 * F
    im = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((2 * F, 2 * F, lado - 2 * F, lado - 2 * F), fill=(150, 150, 150, 255))
    d.ellipse((5 * F, 5 * F, lado - 5 * F, lado - 5 * F), fill=(255, 255, 255, 255))
    d.ellipse((11 * F, 11 * F, lado - 11 * F, lado - 11 * F), outline=(205, 205, 205, 255), width=2 * F)
    grava(im, "medalha.png", (128, 128))


def faixa():
    """Fita com as pontas dobradas para trás, como a de um cartaz de festa."""
    l, a = 1300 * F, 250 * F
    im = Image.new("RGBA", (l, a), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for lado in (1, -1):
        x = lambda v: v * F if lado == 1 else l - v * F
        d.polygon([(x(0), 70 * F), (x(230), 70 * F), (x(230), 240 * F), (x(0), 240 * F), (x(60), 155 * F)], fill=(188, 188, 188, 255))
        d.polygon([(x(150), 200 * F), (x(230), 200 * F), (x(230), 240 * F)], fill=(110, 110, 110, 255))
    d.rectangle((150 * F, 20 * F, l - 150 * F, 200 * F), fill=(255, 255, 255, 255))
    for y in (34, 184):
        for px in range(168 * F, l - 168 * F, 26 * F):
            d.line((px, y * F, px + 15 * F, y * F), fill=(206, 206, 206, 255), width=2 * F)
    sombra = Image.new("RGBA", (l, a), (0, 0, 0, 0))
    sombra.paste((10, 14, 18, 120), (0, 6 * F), im.getchannel("A").crop((0, 0, l, a - 6 * F)))
    sombra = sombra.filter(ImageFilter.GaussianBlur(5 * F))
    grava(Image.alpha_composite(sombra, im), "faixa.png", (1300, 250))


def coracao():
    lado = 96 * F
    im = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    import math
    pts = []
    for i in range(400):
        t = math.tau * i / 400
        pts.append((lado / 2 + 16 * math.sin(t) ** 3 * lado * 0.028,
                    lado * 0.47 - (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * lado * 0.028))
    d.polygon(pts, fill=(238, 122, 160, 255))
    d.line(pts + pts[:2], fill=(140, 48, 84, 255), width=4 * F, joint="curve")
    d.arc((24 * F, 22 * F, 46 * F, 46 * F), 170, 280, fill=(255, 214, 226, 255), width=4 * F)
    grava(im, "coracao.png", (96, 96))


def moldura():
    """Fundo do contato de quem namora: borda rosa grossa (a cor é reforço; o texto diz o resto)."""
    for nome, fundo in (("moldura_par.png", (52, 30, 42, 255)), ("moldura_par_foco.png", (247, 180, 203, 255))):
        im = Image.new("RGBA", (64 * F, 64 * F), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle((0, 0, 64 * F - 1, 64 * F - 1), 12 * F, fill=fundo, outline=(226, 122, 159, 255), width=5 * F)
        grava(im, nome, (64, 64))


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    medalha()
    faixa()
    coracao()
    moldura()
