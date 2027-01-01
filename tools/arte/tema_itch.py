"""Monta as imagens do tema da página do itch.io: banner, fundo da página e fundo do quadro do jogo.

    python tools/arte/tema_itch.py <pasta de saída>

O banner tem 1920 x 600 (aparece com 960 x 300) e usa o letreiro da capa. O fundo repete sem emenda.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

RAIZ = Path(__file__).resolve().parents[2]
PETROLEO = (9, 42, 48)


def letreiro():
    """Título, traço e subtítulo da capa, recortados do véu escuro em que foram pintados."""
    capa = Image.open(RAIZ / "docs/itch/capa-2.0-mestre.png").convert("RGB").crop((74, 52, 926, 346))
    a = np.asarray(capa).astype(float)
    alfa = np.clip((a[..., 1] - 70) / 145, 0, 1)
    # Só as letras e o traço: creme ou dourado cheio, fora das folhas do alto e das nuvens à direita.
    cheio = (a[..., 0] > 225) & (a[..., 1] > 205)
    pecas, _ = ndimage.label(cheio)
    fica = np.zeros(cheio.shape, bool)
    for n, (dy, dx) in enumerate(ndimage.find_objects(pecas), 1):
        peca = pecas[dy, dx] == n
        if peca.sum() >= 6 and dy.start >= 12 and dx.stop < (846 if dy.start < 200 else 770):
            fica[dy, dx] |= peca
    alfa *= ndimage.binary_dilation(fica, iterations=3)
    cor = np.clip(PETROLEO + (a - PETROLEO) / np.maximum(alfa, .05)[..., None], 0, 255)
    return Image.fromarray(np.dstack([cor, alfa * 255]).astype("uint8"), "RGBA")


def banner():
    arte = Image.open(RAIZ / "docs/arte/capa-joice-2027.png").convert("RGB").crop((0, 78, 1920, 678))
    nome = letreiro()
    nome = nome.resize((840, round(840 * nome.height / nome.width)), Image.LANCZOS)
    x, y = 64, 150
    veu = Image.new("L", arte.size, 0)
    ImageDraw.Draw(veu).rounded_rectangle((-200, y - 34, x + 800, y + nome.height + 26), 90, fill=236)
    arte.paste(PETROLEO, (0, 0), veu.filter(ImageFilter.GaussianBlur(46)))
    sombra = Image.new("L", arte.size, 0)
    sombra.paste(nome.getchannel("A"), (x + 3, y + 5))
    arte.paste((3, 20, 24), (0, 0), sombra.filter(ImageFilter.GaussianBlur(5)))
    arte.paste(nome, (x, y), nome)
    return arte


def calcadao(n=960, passo=10):
    """Ondas do calçadão em pedrinhas, em dois tons próximos, para o texto da página mandar."""
    sorteio = np.random.default_rng(8)
    q = n // passo
    gy, gx = np.mgrid[0:q, 0:q]
    px = (gx + .5 + sorteio.uniform(-.3, .3, (q, q))) * n / q
    py = (gy + .5 + sorteio.uniform(-.3, .3, (q, q))) * n / q
    yy, xx = np.mgrid[0:n, 0:n].astype(float)
    cy, cx = (yy * q / n).astype(int), (xx * q / n).astype(int)
    perto, segundo, dono = np.full((n, n), 1e9), np.full((n, n), 1e9), np.zeros((n, n), int)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            j, i = (cy + dy) % q, (cx + dx) % q
            ex, ey = np.abs(xx - px[j, i]), np.abs(yy - py[j, i])
            d = np.hypot(np.minimum(ex, n - ex), np.minimum(ey, n - ey))
            menor = d < perto
            segundo = np.where(menor, perto, np.minimum(segundo, d))
            dono = np.where(menor, j * q + i, dono)
            perto = np.where(menor, d, perto)
    # Cada pedra é inteira clara ou escura, como na calçada de verdade.
    onda = py / n * 4 + .30 * np.sin(2 * np.pi * px / n * 2)
    clara = (onda % 1 < .5).ravel()[dono]
    brilho = sorteio.uniform(-1, 1, q * q)[dono][..., None] * 2.6
    cor = np.where(clara[..., None], np.array([29, 72, 78.]), np.array([18, 52, 58.])) + brilho
    fresta = np.clip((segundo - perto) / 1.4, 0, 1)[..., None]
    return Image.fromarray(np.clip(cor * (.80 + .20 * fresta), 0, 255).astype("uint8"))


def quadro():
    """A mesa da tela de título, um pouco mais escura no meio para o botão aparecer."""
    arte = Image.open(RAIZ / "game/gui/main_menu_conceitual_2026.png").convert("RGB").resize((1920, 1080), Image.LANCZOS)
    veu = Image.new("L", arte.size, 46)
    ImageDraw.Draw(veu).ellipse((560, 330, 1360, 750), fill=150)
    arte.paste(PETROLEO, (0, 0), veu.filter(ImageFilter.GaussianBlur(130)))
    return arte


if __name__ == "__main__":
    saida = Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    banner().save(saida / "tema-banner.png", optimize=True)
    calcadao().save(saida / "tema-fundo.png", optimize=True)
    quadro().save(saida / "tema-quadro-do-jogo.jpg", quality=90, optimize=True)
    for f in sorted(saida.glob("tema-*")):
        print(f.name, Image.open(f).size, f"{f.stat().st_size / 1e6:.2f} MB")
