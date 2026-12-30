"""Tira do esboço aprovado as camadas que o movimento de um lugar usa no jogo.

Uso: python tools/movimento/camadas.py mercado
A arte do lugar não sai daqui: o jogo continua lendo a original em images/bg.
As máscaras vêm sem perda do esboço e são copiadas como estão, porque o peso do
vento precisa ser zero exato fora das plantas.
"""
import base64
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
ESBOCO = RAIZ / "docs/evolucao-2026-12-28/prototipos/vivo6"
DESTINO = RAIZ / "game/images/movimento"
NOMES = {"GA": "tras_dia", "GC": "tras_noite", "M": "camadas", "P": "vento", "L": "longe",
         "SA": "ceu_dia", "SC": "ceu_noite", "N": "nuvens", "X": "luzes"}


def camadas(lugar):
    texto = (ESBOCO / (lugar + ".js")).read_text(encoding="utf-8")
    achadas = dict(re.findall(r'"(\w+)":"data:image/webp;base64,([A-Za-z0-9+/=]+)"', texto))
    for chave, nome in NOMES.items():
        alvo = DESTINO / ("mov_%s_%s.webp" % (lugar, nome))
        alvo.write_bytes(base64.b64decode(achadas[chave]))
        print(alvo.name, alvo.stat().st_size)


def curva(*pontos, n=24):
    """Bézier quadrática ou cúbica em n trechos."""
    saida = []
    for i in range(n + 1):
        t, p = i / n, list(pontos)
        while len(p) > 1:
            p = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(p, p[1:])]
        saida.append(p[0])
    return saida


CELULA, ESCALA = 64, 8
CORES = [("petala", ("#f7b6c4", "#e27f9b")), ("petala", ("#f9c9d2", "#e990a6")), ("petala", ("#ef9db3", "#cf6586")),
         ("folha", ("#93a83a", "#4f6a1f")), ("folha", ("#b5b63c", "#737a1f")), ("folha", ("#6f9136", "#3c5a1e")),
         ("folha", ("#d9cf3a", "#8d8a17")), ("folha", ("#b9c234", "#6f7d1a")), ("folha", ("#e3c338", "#a07d18"))]


def rgb(cor):
    return tuple(int(cor[i:i + 2], 16) for i in range(1, len(cor), 2))


def quadro():
    imagem = Image.new("RGBA", (CELULA * ESCALA,) * 2)
    return imagem, ImageDraw.Draw(imagem), lambda ps: [((x + 32) * ESCALA, (y + 32) * ESCALA) for x, y in ps]


def folha(tipo, cores, noite):
    imagem, _, m = quadro()
    if tipo == "petala":
        forma = curva((-24, 0), (-14, -20), (14, -20), (25, -5)) + curva((25, -5), (20, 0), (25, 6)) + curva((25, 6), (14, 20), (-14, 18), (-24, 0))
        traco, ponta = (185, 88, 122, 136), 10
    else:
        forma = curva((-27, 3), (-12, -20), (12, -17), (28, -2)) + curva((28, -2), (12, 15), (-10, 17), (-27, 3))
        traco, ponta = (63, 79, 22, 170), 24
    a, b = map(rgb, cores)
    lado = CELULA * ESCALA
    # Degradê de (-20, -14) a (20, 16), como no esboço.
    pequeno = Image.new("RGB", (CELULA, CELULA))
    for y in range(CELULA):
        for x in range(CELULA):
            t = min(1, max(0, ((x - 12) * 40 + (y - 18) * 30) / 2500))
            pequeno.putpixel((x, y), tuple(round(p + (q - p) * t) for p, q in zip(a, b)))
    mascara = Image.new("L", imagem.size)
    ImageDraw.Draw(mascara).polygon(m(forma), fill=255)
    imagem.paste(pequeno.resize((lado, lado), Image.BICUBIC), (0, 0), mascara)
    linhas = Image.new("RGBA", imagem.size)
    d = ImageDraw.Draw(linhas)
    d.line(m(forma), fill=traco, width=2 * ESCALA, joint="curve")
    d.line(m(curva((-24, 2), (0, -3), (ponta, -1))), fill=traco, width=round(1.6 * ESCALA), joint="curve")
    imagem.alpha_composite(linhas)
    if noite:
        alfa = imagem.getchannel("A")
        imagem.alpha_composite(Image.new("RGBA", imagem.size, (16, 24, 58, 144)))
        imagem.putalpha(alfa)
    return imagem


def ave(fase):
    """Asas em três batidas: de erguidas (1) a baixas (-1). A unidade é meia envergadura."""
    imagem, d, m = quadro()
    r = 28
    for lado in (-1, 1):
        asa = curva((lado * r, -fase * r * .62), (lado * r * .42, -r * .30 - fase * r * .2), (0, 0))
        d.line(m(asa), fill=(51, 68, 92, 255), width=round(r * .2 * ESCALA), joint="curve")
        for x, y in m((asa[0], asa[-1])):
            k = r * .1 * ESCALA
            d.ellipse((x - k, y - k, x + k, y + k), fill=(51, 68, 92, 255))
    return imagem


def solta():
    """Folha única: linha 0 de dia, linha 1 à noite (sombra e luzinha no fim), linha 2 com as aves."""
    todas = Image.new("RGBA", (CELULA * 11, CELULA * 3))

    def poe(imagem, coluna, linha):
        todas.paste(imagem.resize((CELULA, CELULA), Image.LANCZOS), (coluna * CELULA, linha * CELULA))
    for i, (tipo, cores) in enumerate(CORES):
        poe(folha(tipo, cores, False), i, 0)
        poe(folha(tipo, cores, True), i, 1)
    for coluna, cor in ((9, (16, 19, 28, 255)), (10, (255, 233, 176, 255))):
        imagem, d, m = quadro()
        d.ellipse(m(((-24, -24), (24, 24))), fill=cor)
        poe(imagem, coluna, 0)
        poe(imagem, coluna, 1)
    for i in range(9):
        poe(ave(1 - i / 4), i, 2)
    alvo = DESTINO / "mov_soltas.webp"
    todas.save(alvo, "WEBP", lossless=True, method=6)
    print(alvo.name, alvo.stat().st_size)


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    for lugar in sys.argv[1:]:
        camadas(lugar)
    solta()
