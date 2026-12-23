"""Monta os planos de mesa dos encontros da semana 7: o café da torre (Kauã) e a cozinha (Joseph).

  python tools/cenarios/ext_historia.py <staging>

Café: o fundo é um recorte do que o jogo já usa, fora de foco; a mesa vem de <staging>/cafe_torre_mesa.
Cozinha: a mesa do favor do jantar, com o risoto de <staging>/risoto_porcao nos pratos.
Prompts em docs/evolucao25d/prompts/ext-historia.json.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from planos import JOGO, TELA, sem_magenta  # noqa: E402

RECORTE = (700, 20, 1660, 560)  # balcão e máquina de café, em 1920x1080


# Centro, base e largura do risoto em cada prato de cozinha_mesa_meio_noite.webp.
PRATOS = ((511, 662, 178), (1397, 625, 168), (905, 594, 112))


def cafe(staging):
    fundo = Image.open(JOGO / "images/bg/cafe_torre_terreo_noite.png").convert("RGB")
    e = max(TELA[0] / fundo.width, TELA[1] / fundo.height)
    fundo = fundo.resize((round(fundo.width * e), round(fundo.height * e)), Image.LANCZOS)
    x, y = (fundo.width - TELA[0]) // 2, (fundo.height - TELA[1]) // 2
    fundo = fundo.crop((x + RECORTE[0], y + RECORTE[1], x + RECORTE[2], y + RECORTE[3])).resize(TELA, Image.LANCZOS)
    fundo.filter(ImageFilter.GaussianBlur(2.2)).save(JOGO / "images/planos/cafe_torre_mesa_fundo.webp", quality=90, method=6)
    mesa = sem_magenta(Image.open(staging / "cafe_torre_mesa/out.png"))
    # Largura inteira; a borda de baixo fica presa embaixo da tela.
    mesa = mesa.resize((TELA[0], round(mesa.height * TELA[0] / mesa.width)), Image.LANCZOS)
    quadro = Image.new("RGBA", TELA)
    quadro.alpha_composite(mesa.crop((0, max(0, mesa.height - TELA[1]), TELA[0], mesa.height)))
    quadro.save(JOGO / "images/planos/cafe_torre_mesa_meio.webp", quality=92, method=6)


def cozinha(staging):
    mesa = Image.open(JOGO / "images/planos/g3/cozinha_mesa_meio_noite.webp").convert("RGBA")
    porcao = sem_magenta(Image.open(staging / "risoto_porcao/out.png"))
    cheio = np.asarray(porcao.getchannel("A")) > 200
    # Linhas e colunas com desenho de verdade: pontos soltos do recorte não contam.
    ys, xs = np.where(cheio.sum(1) > 30)[0], np.where(cheio.sum(0) > 10)[0]
    porcao = porcao.crop((int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1))
    cor = np.asarray(mesa.convert("RGB")).astype(int)
    # Só sobre a louça clara: a folha e a tigela da salada continuam na frente do prato de trás.
    louca = Image.fromarray(((cor.min(axis=2) > 125) & (cor[..., 0] >= cor[..., 1])).astype("uint8") * 255)
    for x, base, largura in PRATOS:
        p = porcao.resize((largura, round(porcao.height * largura / porcao.width)), Image.LANCZOS)
        camada = Image.new("RGBA", TELA)
        camada.alpha_composite(p, (x - largura // 2, base - p.height))
        if x == PRATOS[2][0]:
            camada.putalpha(Image.fromarray(np.minimum(np.asarray(camada.getchannel("A")), np.asarray(louca))))
        mesa.alpha_composite(camada)
    mesa.save(JOGO / "images/planos/cozinha_risoto_meio_noite.webp", quality=92, method=6)


if __name__ == "__main__":
    cafe(Path(sys.argv[1]))
    cozinha(Path(sys.argv[1]))
