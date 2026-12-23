"""Monta o plano próximo da sala de reuniões da torre a partir das imagens geradas.

  python tools/cenarios/torre_reuniao.py <staging> [previa.png]

<staging> tem as saídas de docs/evolucao25d/prompts/torre_reuniao.json. Grava:
  game/images/bg/profundidade/torre_reuniao_mesa.webp   sala sem mesa nem cadeiras
  game/images/frente/torre_reuniao_mesa.webp            mesa, cadeira vazia e sombras no tampo
  game/images/characters/<id>/mesa_<pose>.png           quem está sentado, já na cadeira
Mesa e cadeiras saem dos mesmos pixels da composição, por isso encaixam na sala.
"""

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, TELA  # noqa: E402

# Recorte da composição de 1672x941 que vira a tela.
CORTE = (130, 100, 130 + 1471, 100 + 828)
K = TELA[0] / (CORTE[2] - CORTE[0])
# Borda de lá do tampo, medida na composição.
BORDA = ((0, 543), (77, 544), (290, 553), (354, 556), (600, 569), (712, 577), (955, 596), (1155, 613),
         (1545, 648), (1672, 660))
NOTEBOOK = ((90, 487), (194, 487), (207, 549), (207, 560), (100, 560))
JARRA = ((362, 481), (412, 481), (409, 498), (423, 497), (430, 510), (428, 530), (421, 547), (414, 549), (417, 566), (358, 566), (365, 525), (369, 505), (368, 496))
ASA = ((414, 505), (422, 505), (424, 530), (416, 541))
COPOS = (((432, 536), (470, 536), (468, 572), (434, 572)), ((482, 538), (521, 538), (520, 576), (483, 576)))
# Contorno aproximado de cada encosto, da base esquerda à direita, na composição.
CADEIRAS = {
    "esquerda": ((440, 562), (446, 536), (450, 520), (457, 504), (470, 495), (490, 490), (530, 488), (560, 490),
                 (580, 495), (589, 504), (592, 520), (590, 540), (586, 568)),
    "centro": ((723, 577), (727, 550), (736, 522), (750, 502), (770, 494), (800, 490), (840, 490), (882, 491),
               (917, 495), (934, 502), (944, 515), (947, 535), (943, 595)),
    "direita": ((1175, 615), (1182, 575), (1194, 535), (1207, 505), (1222, 487), (1247, 479), (1292, 475), (1357, 473),
                (1422, 475), (1477, 481), (1507, 489), (1524, 502), (1532, 522), (1533, 555), (1530, 646)),
}
# Contato de cada pessoa com o tampo: centro x e meia largura, na tela.
SOMBRAS = ((505, 120), (930, 170), (1575, 260))
# Sentados: pixels da pose gerada por pixel de tela, centro x e topo da cabeça
# na tela. Ficam gravados na ESCALA da pose; o zoom do lugar (planos_reuniao.rpy)
# é escala_na_tela / ESCALA.
ESCALA = 0.6
SENTADOS = {"co_supervisora": ("sup", "centro", 0.298, 930, 289), "co_solicitante": ("sol", "direita", 0.4375, 1575, 181)}


def borda(x):
    return np.interp(x, *zip(*BORDA))


def tampo_pontos():
    # Um pixel e meio acima do centro do traço, para o contorno escuro vir inteiro.
    return [(x, y - 1.2) for x, y in BORDA] + [(1672, 941), (0, 941)]


def poligono(tamanho, pontos, cor=255, m=None):
    m = m or Image.new("L", (tamanho[0] * 4, tamanho[1] * 4), 0)
    ImageDraw.Draw(m).polygon([(x * 4, y * 4) for x, y in pontos], fill=cor)
    return m


def recorta(rgb, alfa):
    im = Image.fromarray(np.dstack([rgb, alfa]), "RGBA").crop(CORTE).resize(TELA, Image.LANCZOS)
    a = im.getchannel("A")
    limpo = Image.new("RGBA", TELA, (0, 0, 0, 0))
    limpo.paste(im, mask=a.point(lambda v: 255 if v > 2 else 0))
    return limpo


def mascara_mesa(tamanho):
    m = poligono(tamanho, tampo_pontos())
    poligono(tamanho, NOTEBOOK, m=m)
    tampo = np.array(m)
    vidro = Image.new("L", m.size, 0)
    poligono(tamanho, JARRA, 165, vidro)
    poligono(tamanho, ASA, 0, vidro)
    for copo in COPOS:
        poligono(tamanho, copo, 165, vidro)
    m = Image.fromarray(np.maximum(tampo, np.array(vidro)))
    return np.array(m.resize(tamanho, Image.LANCZOS))


def mascara_cadeira(rgb, contorno):
    """Encosta o contorno aproximado na linha escura do desenho."""
    cinza = cv2.GaussianBlur(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY), (3, 3), 0).astype(np.float32)
    p = np.array(contorno, np.float32)
    # Catmull-Rom: curva suave que passa pelos pontos.
    e = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, 12, endpoint=False)[:, None]
    curva = np.vstack([0.5 * (2 * e[i + 1] + (e[i + 2] - e[i]) * t + (2 * e[i] - 5 * e[i + 1] + 4 * e[i + 2] - e[i + 3]) * t ** 2
                              + (3 * e[i + 1] - e[i] - 3 * e[i + 2] + e[i + 3]) * t ** 3) for i in range(len(p) - 1)] + [p[-1:]])
    tang = np.gradient(curva, axis=0)
    fora = np.stack([tang[:, 1], -tang[:, 0]], 1) / np.linalg.norm(tang, axis=1)[:, None]
    passos = np.arange(-5, 5.01, 0.5)
    pts = curva[:, None] + fora[:, None] * passos[None, :, None]
    amostra = cv2.remap(cinza, pts[..., 0].astype(np.float32), pts[..., 1].astype(np.float32), cv2.INTER_LINEAR)
    desvio = passos[(amostra + np.abs(passos) * 9).argmin(axis=1)]
    k = 9
    desvio = np.array([np.median(desvio[max(0, i - k):i + k + 1]) for i in range(len(desvio))])
    fecha = curva + fora * (desvio + 1.0)[:, None]
    m = Image.new("L", (rgb.shape[1] * 4, rgb.shape[0] * 4), 0)
    ImageDraw.Draw(m).polygon([tuple(q) for q in (fecha + 0.5) * 4], fill=255)
    return np.array(m.resize((rgb.shape[1], rgb.shape[0]), Image.LANCZOS))


def sombra(cx, meia, mesa):
    """Escurece o tampo junto da borda, embaixo da pessoa, e some para cá."""
    x = np.arange(TELA[0])
    ys = np.arange(TELA[1])[:, None]
    y0 = (borda(x / K + CORTE[0]) - CORTE[1]) * K
    lado = np.clip(1 - (np.abs(x - cx) / (meia * 1.15)) ** 4, 0, 1)
    queda = np.exp(-np.clip(ys - y0, 0, None) / (meia * 0.42))
    a = lado * queda * 120 * (ys >= y0 - 2)
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 5) * (np.array(mesa) > 250) * (ys >= y0)
    cor = np.zeros(a.shape + (3,), np.uint8) + np.array([52, 40, 44], np.uint8)
    return Image.fromarray(np.dstack([cor, a.astype(np.uint8)]), "RGBA")


def sentado(pose, cadeira, na_tela, cx, topo):
    """Pose na cadeira do lugar, com a mesma tela para todas as poses da pessoa."""
    z = ESCALA / na_tela
    pose = pose.crop((0, pose.getbbox()[1], pose.width, pose.height))
    p = pose.resize((round(pose.width * ESCALA), round(pose.height * ESCALA)), Image.LANCZOS)
    c = np.array(cadeira)
    # Prolonga o encosto para baixo do tampo: na paralaxe não pode abrir vão.
    for x in np.flatnonzero(c[..., 3].max(axis=0) > 200):
        # Oito pixels acima do tampo: o contorno da mesa não entra.
        fim = min(np.flatnonzero(c[:, x, 3] > 200)[-1], round((borda(x / K + CORTE[0]) - CORTE[1]) * K) - 8)
        c[fim:fim + 60, x] = c[fim, x]
    c = Image.fromarray(c, "RGBA")
    x0, y0, x1, y1 = c.getbbox()
    c = c.crop((x0, y0, x1, y1)).resize((round((x1 - x0) * z), round((y1 - y0) * z)), Image.LANCZOS)
    meia = max(p.width / 2, (cx - x0) * z, (x1 - cx) * z) + 4
    tela = Image.new("RGBA", (2 * round(meia), p.height + 8), (0, 0, 0, 0))
    tela.alpha_composite(c, (round(meia - (cx - x0) * z), round((y0 - topo) * z) + 8))
    tela.alpha_composite(p, (round(meia - p.width / 2), 8))
    return tela


def main(staging, previa=None):
    staging = Path(staging)
    abre = lambda nome: Image.open(staging / nome / "out.png").convert("RGB")
    cena, chapa = abre("cena"), abre("chapa")
    a = np.array(cena)
    fundo = chapa.crop(CORTE).resize(TELA, Image.LANCZOS)
    fundo.save(JOGO / "images/bg/profundidade/torre_reuniao_mesa.webp", quality=92, method=6)
    cadeiras = {lugar: recorta(a, mascara_cadeira(a, contorno)) for lugar, contorno in CADEIRAS.items()}
    frente = cadeiras["esquerda"].copy()
    frente.alpha_composite(recorta(a, mascara_mesa(cena.size)))
    tampo = recorta(a, np.array(poligono(cena.size, tampo_pontos()).resize(cena.size, Image.LANCZOS))).getchannel("A")
    for cx, meia in SOMBRAS:
        frente.alpha_composite(sombra(cx, meia, tampo))
    frente.save(JOGO / "images/frente/torre_reuniao_mesa.webp", quality=90, method=6)
    for quem, (curto, lugar, *medidas) in SENTADOS.items():
        for pose in ("neutral", "thinking"):
            im = sentado(Image.open(staging / f"{curto}_{pose}/out.png").convert("RGBA"), cadeiras[lugar], *medidas)
            im.save(JOGO / f"images/characters/{quem}/mesa_{pose}.png", optimize=True)
            print(quem, pose, im.size, "zoom", round(medidas[0] / ESCALA, 4), "topo", medidas[2])
    if previa:
        tela = fundo.convert("RGBA")
        for quem, (_curto, _lugar, na_tela, cx, topo) in SENTADOS.items():
            im = Image.open(JOGO / f"images/characters/{quem}/mesa_neutral.png")
            im = im.resize((round(im.width * na_tela / ESCALA), round(im.height * na_tela / ESCALA)), Image.LANCZOS)
            tela.alpha_composite(im, (round(cx - im.width / 2), topo - 5))
        tela.alpha_composite(frente)
        tela.convert("RGB").save(previa)


if __name__ == "__main__":
    main(*sys.argv[1:])
