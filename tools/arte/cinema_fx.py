"""Gera as duas texturas da projeção do cineclube e a tabela de luz dos quadros.

Uso: python tools/arte/cinema_fx.py

- game/images/favores/cinema/fx/cinema_fx_halo.png: luz da tela na sala, branca com
  alfa. A cor vem da tabela CINEMA_LUZ, aplicada no motor.
- game/images/favores/cinema/fx/cinema_fx_borda.png: máscara da capa preta do telão,
  opaca no centro e com borda suave, para a quina não parecer de monitor.
- Imprime CINEMA_LUZ, a cor da luz de cada quadro, para colar em cinema_projecao.rpy.

Determinístico, sem rede. Só lê os quadros; nenhum é regravado.
"""
import colorsys
import math
import os

from PIL import Image

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "game")
FX = os.path.join(RAIZ, "images", "favores", "cinema", "fx")

# Capa da caixa: a caixa do quadro (1010 x 435) mais 10 px de cada lado. Os 6 px
# externos fazem a rampa; daí para dentro é opaco, o que cobre o filete claro da
# tela pintada que aparecia 1 a 2 px fora da caixa.
CAPA = (1030, 455)
RAMPA = 6

# Halo em baixa resolução: é desfocado por natureza e o motor o amplia.
HALO = (512, 260)
HALO_CENTRO_Y = 0.46

QUADROS = [
    "images/favores/cinema/mare_estrelas_01_nave.png",
    "images/favores/cinema/mare_estrelas_02_observatorio.png",
    "images/favores/cinema/mare_estrelas_03_aurora.png",
    "images/favores/cinema/ponte_nuvens_01.png",
    "images/favores/cinema/ponte_nuvens_02.png",
    "images/favores/cinema/ponte_nuvens_03.png",
    "images/favores/cinema/cidade_orbital_01.png",
    "images/favores/cinema/cidade_orbital_02.png",
    "images/favores/cinema/cidade_orbital_03.png",
    "images/favores/artefatos/cine_quadro_portao.png",
    "images/favores/artefatos/cine_quadro_toalha.png",
    "images/favores/artefatos/cine_quadro_frutas.png",
    "images/favores/artefatos/cine_quadro_onibus.png",
]


def borda():
    w, h = CAPA
    img = Image.new("RGBA", CAPA)
    px = img.load()
    for y in range(h):
        for x in range(w):
            d = min(x, y, w - 1 - x, h - 1 - y)
            a = 255 if d >= RAMPA else round(255 * (d + 0.5) / RAMPA)
            px[x, y] = (255, 255, 255, a)
    return img


def halo():
    w, h = HALO
    cx, cy = (w - 1) / 2, h * HALO_CENTRO_Y
    img = Image.new("RGBA", HALO)
    px = img.load()
    for y in range(h):
        for x in range(w):
            d = math.hypot((x - cx) / (w / 2), (y - cy) / (h / 2))
            a = (1 - min(d, 1.0)) ** 1.6
            px[x, y] = (255, 255, 255, round(255 * a))
    return img


def luz(caminho):
    img = Image.open(os.path.join(RAIZ, caminho)).convert("RGB").resize((96, 54), Image.BOX)
    n = 96 * 54
    r, g, b = (sum(c) / n / 255 for c in zip(*img.getdata()))
    hue, _, sat = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(hue, 0.55, min(1.0, sat * 1.6 + 0.1))
    return "#%02x%02x%02x" % tuple(round(v * 255) for v in (r, g, b))


def main():
    os.makedirs(FX, exist_ok=True)
    borda().save(os.path.join(FX, "cinema_fx_borda.png"), optimize=True)
    halo().save(os.path.join(FX, "cinema_fx_halo.png"), optimize=True)
    print("CINEMA_LUZ = {")
    for caminho in QUADROS:
        nome = os.path.splitext(os.path.basename(caminho))[0]
        print('    "%s": "%s",' % (nome, luz(caminho)))
    print("}")


if __name__ == "__main__":
    main()
