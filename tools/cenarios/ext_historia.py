"""Monta os planos de mesa dos encontros da semana 7: café da torre (Kauã), cozinha (Joseph) e coworking (Vinícius).

  python tools/cenarios/ext_historia.py <staging>

Café: o fundo é um recorte do que o jogo já usa, fora de foco; a mesa vem de <staging>/cafe_torre_mesa.
Cozinha: a mesa do favor do jantar, com o risoto de <staging>/risoto_porcao nos pratos.
Coworking: a mesa do plano da startup com o notebook de costas para nós, porque Vinícius o usa do lado de lá.
Prompts em docs/evolucao25d/prompts/ext-historia.json.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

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


def coworking():
    mesa = Image.open(JOGO / "images/planos/startup_mesa_noite_meio.webp").convert("RGBA")
    # A tampa cobre a tela e o teclado do notebook original. Desenhada em 4x para a borda sair lisa.
    x0, y0, x1, y1 = 976, 508, 1302, 730
    e = 4
    larg, alt = (x1 - x0) * e, (y1 - y0) * e
    topo, base = np.array((132, 122, 148)), np.array((92, 82, 108))
    t = np.linspace(0, 1, alt)[:, None, None]
    cor = np.broadcast_to(topo * (1 - t) + base * t, (alt, larg, 3)).astype("uint8")
    tampa = Image.fromarray(cor).convert("RGBA")
    forma = Image.new("L", (larg, alt))
    ImageDraw.Draw(forma).rounded_rectangle((8, 8, larg - 9, alt - 9), 44, fill=255)
    tampa.putalpha(forma)
    d = ImageDraw.Draw(tampa)
    d.line((52, 30, larg - 53, 30), fill=(182, 172, 196, 255), width=10)
    d.rectangle((150, alt - 40, larg - 151, alt - 12), fill=(58, 50, 72, 255))
    d.ellipse((larg // 2 - 46, alt // 2 - 66, larg // 2 + 46, alt // 2 + 26), fill=(168, 158, 184, 255))
    d.rounded_rectangle((8, 8, larg - 9, alt - 9), 44, outline=(22, 16, 28, 255), width=14)
    # Leve inclinação, como a do original: a base um pouco mais à esquerda que o topo.
    tampa = tampa.transform((larg, alt), Image.AFFINE, (1, 0.05, -0.05 * alt / 2, 0, 1, 0), Image.BICUBIC)
    mesa.alpha_composite(tampa.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    mesa.save(JOGO / "images/planos/startup_mesa_visita_meio_noite.webp", quality=92, method=6)


def almoco():
    """O refeitório do projeto visto da mesa: olho de quem está sentado, sem a placa nem o relógio de perto."""
    fundo = Image.open(JOGO / "images/bg/profundidade/refeitorio_tarde_perto.webp").convert("RGB")
    fundo = fundo.crop((180, 130, 1300, 760)).resize(TELA, Image.LANCZOS)
    fundo.filter(ImageFilter.GaussianBlur(2.2)).save(JOGO / "images/planos/refeitorio_almoco_fundo.webp", quality=90, method=6)


if __name__ == "__main__":
    almoco()
    coworking()
    cafe(Path(sys.argv[1]))
    cozinha(Path(sys.argv[1]))
