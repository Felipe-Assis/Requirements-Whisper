"""Leva os planos da cidade viva do staging para game/images/cidade/.

  python tools/cenarios/cidade_viva.py <staging> [id ...]

Planos viram webp 1920x1080. As folhas "passantes" (magenta) viram uma peça por
pessoa, com 900 px de altura. A textura de chuva é desenhada aqui.
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
from planos import sem_magenta  # noqa: E402

SAIDA = Path(__file__).resolve().parents[2] / "game/images/cidade"
# Da esquerda para a direita; None: figura de rosto visível, que o jogo não usa.
FOLHAS = {"passantes": (None, "esquerda", None, "direita"), "passantes_chuva": (None, None, None, "chuva")}


def plano(origem, destino):
    im = Image.open(origem).convert("RGB")
    escala = max(1920 / im.width, 1080 / im.height)
    im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
    x, y = (im.width - 1920) // 2, (im.height - 1080) // 2
    im.crop((x, y, x + 1920, y + 1080)).save(destino, quality=90, method=6)


def folha(origem, nomes):
    im = sem_magenta(Image.open(origem))
    pontos = np.asarray(im)
    rotulos, _ = ndimage.label(pontos[..., 3] > 40)
    tamanhos = np.bincount(rotulos.ravel())
    maiores = [n for n in np.argsort(tamanhos)[::-1] if n][:len(nomes)]
    # Da esquerda para a direita, pelo centro de cada figura.
    maiores.sort(key=lambda n: np.flatnonzero((rotulos == n).any(axis=0)).mean())
    for nome, n in zip(nomes, maiores):
        if nome is None:
            continue
        if tamanhos[n] < 40000:
            raise SystemExit(f"{origem}: figura {nome} incompleta")
        so_ela = pontos.copy()
        so_ela[~ndimage.binary_dilation(rotulos == n, iterations=3)] = 0
        peca = Image.fromarray(so_ela, "RGBA")
        peca = peca.crop(peca.getbbox())
        peca = peca.resize((round(peca.width * 900 / peca.height), 900), Image.LANCZOS)
        peca.save(SAIDA / f"passante_{nome}.webp", quality=88, method=6)
        print(f"passante_{nome}", peca.size)


def chuva(nome, gotas, comprimento, largura, alfa, semente):
    """Textura que se repete na vertical: a gota que sai embaixo volta em cima."""
    sorte = np.random.default_rng(semente)
    im = Image.new("L", (1920, 1080))
    d = ImageDraw.Draw(im)
    for _ in range(gotas):
        x, y = sorte.integers(-60, 1980), sorte.integers(0, 1080)
        c = comprimento * sorte.uniform(0.6, 1.2)
        for dy in (0, -1080):
            d.line((x, y + dy, x - c * 0.10, y + dy + c), fill=int(alfa * sorte.uniform(0.5, 1)), width=largura)
    im = im.filter(ImageFilter.GaussianBlur(0.7))
    cor = Image.new("RGBA", im.size, (222, 232, 242, 0))
    cor.putalpha(im)
    cor.save(SAIDA / f"chuva_{nome}.webp", quality=80, method=6)


def main(staging, *ids):
    SAIDA.mkdir(parents=True, exist_ok=True)
    chuva("longe", 520, 46, 1, 120, 1)
    chuva("perto", 130, 120, 2, 150, 2)
    for origem in sorted(Path(staging).glob("*/out.png")):
        nome = origem.parent.name
        if ids and nome not in ids:
            continue
        if nome in FOLHAS:
            folha(origem, FOLHAS[nome])
        else:
            plano(origem, SAIDA / f"{nome}.webp")
    print(len(list(SAIDA.glob("*.webp"))), "arquivos em", SAIDA)


if __name__ == "__main__":
    main(*sys.argv[1:])
