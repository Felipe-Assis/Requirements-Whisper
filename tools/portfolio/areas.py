"""Prepara os desenhos a lápis para o ateliê: traço sobre papel limpo e mapa das áreas de pintar.

  python tools/portfolio/areas.py <pasta com as obras recortadas> <saída> [folha de conferência]

Só processamento comum de imagem, sem gerador. O papel é clareado dividindo a foto pela luz de
fundo, e o traço continua o dela. As áreas saem de contornos marcados à mão (em % do desenho),
e o watershed encosta cada borda no traço mais próximo. Grava, por desenho:
  <id>_traco.webp   o traço em cinza (nas tulipas, a parte já pintada por ela fica em cor)
  <id>_areas.png    vermelho = número da área × 20; verde = distância da borda (0 a 255)
Com --jogo <pasta>, grava também o que a pintura do Ren'Py usa: uma máscara por área,
<id>_agua.png (mancha da aquarela, mais escura perto das bordas) e acrilica.png (cerdas).
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

LARGURA = 600
# Do fundo para a frente: o que vem depois cobre o que veio antes.
AREAS = {
    "bruxa_lua": [
        ("ceu", []),
        ("lua", [[(25, 15.5), (17, 20), (10, 26), (5, 32), (3, 39), (2.7, 44), (4, 49), (7, 54), (12, 58.5), (20, 62.5), (29, 65.2), (50, 66.5),
                  (70, 65), (86, 58), (90, 53), (92.5, 48), (93, 42), (92, 35), (88, 28), (83, 22.5), (77, 19), (71, 17), (48, 14)]]),
        ("vassoura", [[(10.5, 39.7), (14.5, 39), (25, 44.5), (36, 50), (33, 51), (28, 50.5), (20, 45.5), (11.5, 41.5)],
                      [(54, 60.5), (62, 61.5), (66, 62), (77, 66), (79, 69), (74, 68), (62, 64.5)],
                      [(77, 69), (81, 65), (88, 68), (92, 69.5), (99.5, 74), (99, 77.5), (95, 77.5), (88, 76), (85, 78), (83, 74), (79, 72)],
                      [(96, 78), (100, 78), (100, 84)]]),
        ("saia", [[(60, 56), (68, 53), (78, 55.5), (84, 57), (76, 62), (68, 60), (62, 61.5)], [(47, 64), (55, 61), (63, 64), (70, 65), (62, 68), (53, 69.5)]]),
        ("cabelo", [[(30, 17.5), (27, 21), (26, 24), (27, 29), (31, 32), (33.5, 33), (35, 28.5), (40, 27), (42, 24), (40.5, 17.3)],
                    [(54, 17.5), (62, 18.5), (68, 22), (71, 26), (70, 31), (73, 32), (71, 38), (72, 41), (68, 45), (65, 41), (64, 36), (62, 31), (57, 29),
                     (54, 32), (52, 28), (51, 25), (53, 21)]]),
        ("pele", [[(41, 17.8), (53, 18), (53, 22), (50, 24.5), (46, 25), (42, 22.5)],
                  [(43, 25), (50, 25), (52, 28), (58, 29), (63, 34), (62, 39.5), (57, 40), (56, 35), (52, 33.5), (44, 34.5), (34.5, 33), (34, 28.5), (40, 27)]]),
        ("meias", [[(21, 53.5), (25, 51), (45, 49.8), (52, 53), (59, 56), (60, 59.5), (48, 59), (41, 60), (50, 66), (58, 71), (61, 76), (60, 78), (52, 73),
                    (40, 68), (30, 62), (23, 57.5)],
                   [(30, 62.5), (38, 66), (47, 70.5), (52, 79), (55, 81), (56, 90), (54, 92), (50, 83), (42, 76), (33, 67)]]),
        ("sapatos", [[(58, 70.5), (60, 72), (65, 75.5), (62, 75.5), (65.5, 79), (64, 83), (61, 85), (62, 81), (59.5, 76)],
                     [(54, 81), (56, 81.5), (60.5, 87), (57.5, 86.5), (59.5, 90), (58, 94), (52.5, 98), (54, 92), (55.5, 88)]]),
        ("roupa", [[(32, 33.5), (36, 33.5), (42, 34.8), (52, 33.5), (53.5, 36.5), (56, 41), (56, 45), (50, 48), (45, 48), (41, 43), (37, 39), (33, 37)],
                   [(45, 49), (50, 48), (56, 45.5), (61, 49), (61, 57), (58, 55), (52, 52.5)]]),
        ("luvas", [[(17.5, 25.5), (20, 25), (26, 29), (28, 33), (31, 40), (36, 46.5), (31, 44.5), (27, 38), (25, 32), (20, 29.5)],
                   [(57, 40), (63, 39.5), (67, 47), (67.5, 60), (66, 64.5), (64, 62), (62, 50), (58, 43)]]),
        ("chapeu", [[(24, 13.5), (40, 12.5), (42, 7), (50, 2), (59, .8), (66, 3), (70, 7), (68, 10.5), (62, 10), (63, 7.5), (66, 7), (62, 5), (57, 5.5),
                     (59, 13), (71, 17), (64, 18), (50, 17.5), (30, 17), (26, 15)]]),
        ("fita", [[(40, 11), (58, 11.3), (59, 13.4), (48, 13.4), (40, 13)]]),
    ],
    "moda_colete": [
        ("fundo", []),
        ("botas", [[(54, 60), (57, 61.5), (60, 67), (60, 70), (58, 75), (55, 85), (55, 90), (64, 95.5), (49, 96), (50, 90), (48, 96), (47, 90), (46, 87),
                    (49, 80), (49, 72), (52, 65), (51.5, 61)],
                   [(57, 61), (66, 59), (70, 68), (74, 76), (78, 84), (79, 90), (82, 95), (80, 99.5), (72, 95), (72, 89.5), (68, 86), (64, 77), (60, 69)]]),
        ("pele", [[(40, 15), (46, 13.8), (52.5, 14.5), (52.5, 19), (50, 20), (41, 20)], [(44, 19.5), (53, 18.5), (54, 20.5), (51, 23), (49, 24), (45, 21.5)],
                  [(34, 49), (39.5, 49), (38.5, 55), (33, 53)], [(72, 46), (78, 45.5), (78.5, 48), (77, 51), (73, 48.5)],
                  [(49, 51), (60, 50.5), (68, 49.5), (65, 58.5), (55, 61), (53, 58)]]),
        ("cabelo", [[(32, 14), (36, 11), (43, 9.5), (50, 11), (52.5, 14), (51, 15), (47, 14.3), (41, 15), (39, 17), (39.5, 20), (34, 17.5)]]),
        ("oculos", [[(42, 17.6), (46, 16), (47, 17), (45, 18.5), (42, 18.2)], [(47.5, 14.6), (51, 14.6), (51.5, 15.8), (48, 16)]]),
        ("camisa", [[(41, 23), (45, 20.5), (50, 24), (55, 20.5), (62, 23), (66, 28), (71, 32.5), (71, 36), (75.5, 40), (75.5, 43), (77, 45), (72, 46.5),
                     (70, 43.5), (66, 39), (60, 34), (59, 27), (52, 29.5), (42, 29.5), (43, 34), (43, 41), (42, 44.5), (40, 46.5), (40, 49), (34, 49),
                     (34, 47), (31, 43), (30.5, 39), (33, 33), (33.5, 26.5)]]),
        ("saia", [[(47, 39.8), (54, 39), (66, 38), (71, 43), (76, 48), (68, 49.5), (55, 50.5), (40, 51.5), (44, 45)]]),
        ("colete", [[(40, 29.5), (54, 30), (59, 27), (60, 33), (66, 37.5), (58, 38.5), (54, 39), (47, 39.8), (47, 37), (43, 33)]]),
    ],
    "moda_jaqueta": [
        ("fundo", []),
        ("sapatos", [[(36, 91.5), (41, 91.5), (43, 99.5), (35, 99.5)], [(63, 90.5), (72, 90), (76, 100), (64, 100)]]),
        ("cabelo", [[(37, 12), (38, 6), (43, 3), (49, 2.5), (55, 5), (58, 9), (61, 16.5), (55, 16), (54, 10), (50, 8), (42, 8), (39, 9)]]),
        ("pele", [[(38.5, 10), (42, 8), (51, 8.5), (53, 13), (50, 17), (46, 19), (41, 17), (38, 13)],
                  [(41, 18), (46, 19.5), (51, 18), (60, 21.5), (55, 27), (48, 27.5), (43, 26), (40, 22)],
                  [(40, 38), (47, 34.5), (51, 34.5), (52, 38.5), (59, 42), (47, 41.5), (38, 40)], [(72, 50), (79, 49.5), (83, 54.5), (72, 54)]]),
        ("blusa", [[(42, 26), (48, 28), (57, 26), (52, 31), (51, 34.2), (46, 34), (45, 30)]]),
        ("saia", [[(38, 43), (48, 44), (60, 44), (65, 55), (74, 69), (80, 80), (87, 90), (72, 89.5), (55, 89), (38, 91), (22, 92), (23, 78), (27, 67),
                   (31, 60), (30, 48)]]),
        ("cinto", [[(37, 40.8), (47, 42.2), (60, 42.2), (60, 43.8), (48, 43.6), (38, 42.4)]]),
        ("jaqueta", [[(33, 22), (38, 18), (43, 19.5), (40, 22.5), (43, 28), (46, 33), (41, 38), (33, 37), (36, 41), (38, 42.5), (33, 45), (29, 44),
                      (25, 41.5), (20, 40), (18, 35), (25, 28)],
                     [(51, 17), (60, 16.5), (72, 22.5), (78, 34), (80, 47), (79, 49), (71, 50), (67, 48), (63, 45), (59, 40), (56, 38), (52, 38.5),
                      (51.5, 33), (56, 27), (61, 21.5), (52, 18.5)]]),
    ],
    "tulipas_processo": [
        ("fundo", []),
        ("hastes", [[(55, 54), (57, 54), (53, 64), (51, 77), (48, 77), (47, 68), (50, 60)],
                    [(17, 34), (21, 34), (27, 45), (37, 60), (44, 72), (41, 70), (33, 60), (22, 47), (18, 40)]]),
        ("tulipa", [[(11, 24), (14, 18), (23, 16.8), (33, 17.5), (35.5, 22), (33, 28), (26, 33.5), (19, 33), (13, 29.5)]]),
        ("pontas", [[(46, 82), (50, 81), (49, 88), (48, 92), (56, 96), (48, 97), (42, 94.5), (40.5, 90), (43, 84)],
                    [(51, 81), (60, 84), (72, 91), (82, 99.5), (62, 99.5), (56, 90)]]),
        ("laco", [[(20.5, 74), (25, 73.5), (38, 75.5), (48, 78), (47, 80), (38, 83), (31, 86.3), (25, 85), (22, 79)],
                  [(50, 77.5), (56, 73), (60, 66), (68, 59.5), (73, 60), (77, 64.5), (76, 69), (68, 74.5), (55, 79)],
                  [(47, 77.5), (51, 77), (52, 80), (47.5, 80.5)]]),
    ],
}


def papel_limpo(rgb, pintado):
    """Divide pela luz do papel; o que ela já pintou não entra na conta da luz."""
    f = rgb.astype(np.float32)
    livre = (1 - pintado).astype(np.float32)
    # O papel é o lado claro de cada vizinhança; o traço fica fora.
    claro = cv2.dilate(cv2.GaussianBlur(f, (0, 0), 1.2) * livre[..., None], np.ones((13, 13), np.uint8))
    peso = cv2.GaussianBlur(livre, (0, 0), 22)[..., None] + 1e-3
    luz = cv2.GaussianBlur(claro * livre[..., None], (0, 0), 22)
    if luz.ndim == 2:
        luz = luz[..., None]
    return np.clip(f / np.maximum(luz / peso, 40), 0, 1)


# Onde estão, por alto, as flores e folhas que ela já pintou nas tulipas.
JA_PINTADO = [
    [(38, 5), (52, 2), (70, 6), (71, 20), (60, 25), (53, 26), (49, 34), (54, 29), (54, 41), (55, 50), (50, 57), (47, 66), (47, 74), (43, 74), (43, 71),
     (38, 57), (30, 52), (31, 41), (42, 39), (45, 25), (38, 17)],
    [(54, 34), (60, 24), (76, 23), (84, 29), (83, 41), (70, 44), (64, 49), (57, 54), (55, 51), (60, 43)],
    [(53, 67), (55, 57), (68, 47), (84, 38), (82, 46), (70, 58), (57, 66)],
    [(6, 43), (12, 45), (30, 56), (43, 68), (43, 73), (34, 71), (18, 61)],
]


def pintura_dela(rgb, dentro):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    m = (((hsv[..., 1] > 95) | (hsv[..., 2] < 135)) & (dentro > 0)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    return cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), np.ones((3, 3), np.uint8))


def prepara(nome, origem):
    im = Image.open(origem / f"{nome}.webp").convert("RGB")
    h = round(LARGURA * im.height / im.width)
    rgb = np.array(im.resize((LARGURA, h), Image.LANCZOS))
    tulipas = nome == "tulipas_processo"
    def poligono(pontos):
        m = np.zeros((h, LARGURA), np.uint8)
        cv2.fillPoly(m, [np.array([(x * LARGURA / 100, y * h / 100) for x, y in pontos], np.int32)], 1)
        return m

    pintado = pintura_dela(rgb, sum(poligono(p) for p in JA_PINTADO)) if tulipas else np.zeros(rgb.shape[:2], np.uint8)
    limpo = papel_limpo(rgb, pintado)
    cinza = cv2.cvtColor((limpo * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    # O grão do papel some; o cinza do lápis fica.
    traco = np.clip((cinza - .22) / (.90 - .22), 0, 1) ** (2.8 if tulipas else 1.0)
    traco = np.dstack([traco] * 3)
    if tulipas:
        # Fora: a moldura riscada da folha e uma marca solta perto do laço.
        fora = np.ones((h, LARGURA), np.uint8)
        fora[round(h * .03):round(h * .985), round(LARGURA * .06):round(LARGURA * .965)] = 0
        fora[round(h * .80):round(h * .84), round(LARGURA * .75):round(LARGURA * .84)] = 1
        traco[(fora > 0) & (pintado == 0)] = 1
        suave = cv2.GaussianBlur(pintado.astype(np.float32), (0, 0), 1.2)[..., None]
        traco = traco * (1 - suave) + rgb / 255.0 * suave

    bruto = np.zeros((h, LARGURA), np.uint8)
    for i, (_, partes) in enumerate(AREAS[nome]):
        for p in partes:
            bruto[poligono(p) > 0] = i
    if tulipas:
        # O lápis aqui é leve demais para guiar o watershed: valem os contornos marcados.
        rotulos = bruto.astype(np.int32) + 1
    else:
        # Miolo de cada área como semente; a faixa em volta da borda fica para o watershed decidir.
        sementes = np.zeros((h, LARGURA), np.int32)
        for i in range(len(AREAS[nome])):
            m = (bruto == i).astype(np.uint8)
            d = cv2.distanceTransform(cv2.copyMakeBorder(m, 1, 1, 1, 1, cv2.BORDER_REPLICATE), cv2.DIST_L2, 5)[1:-1, 1:-1]
            n, r = cv2.connectedComponents(m)
            for k in range(1, n):
                # Fresta de fundo dentro da figura é folga entre dois contornos, não fundo.
                if i == 0 and (r == k).sum() < 900:
                    continue
                meio = d * (r == k)
                sementes[meio > min(7, meio.max() * .55)] = i + 1
        relevo = 255 - (cv2.GaussianBlur(traco.mean(axis=2).astype(np.float32), (0, 0), 1.3) * 255).astype(np.uint8)
        rotulos = cv2.watershed(np.dstack([relevo] * 3), sementes.copy())
        # As linhas do watershed (-1) vão para a área vizinha.
        while (rotulos <= 0).any():
            cheio = cv2.dilate(np.maximum(rotulos, 0).astype(np.float32), np.ones((3, 3), np.uint8)).astype(np.int32)
            rotulos = np.where(rotulos <= 0, cheio, rotulos)
    rotulos = cv2.medianBlur(rotulos.astype(np.uint8), 5).astype(np.int32)
    dist = np.zeros((h, LARGURA), np.float32)
    for i in range(1, len(AREAS[nome]) + 1):
        d = cv2.distanceTransform((rotulos == i).astype(np.uint8), cv2.DIST_L2, 5)
        dist = np.maximum(dist, d)
    numero = rotulos * 20
    numero[pintado > 0] = 0
    mapa = np.dstack([numero, np.clip(dist * 14, 0, 255), np.zeros_like(numero)]).astype(np.uint8)
    return Image.fromarray((traco * 255).astype(np.uint8)), Image.fromarray(mapa)


def suave(sorteio, h, passo):
    """Mancha lisa entre 0 e 1."""
    m = sorteio.rand(h // passo + 3, LARGURA // passo + 3).astype(np.float32)
    return cv2.resize(m, (LARGURA, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)


def para_o_jogo(nome, mapa, pasta):
    m = np.array(mapa)
    h = m.shape[0]
    areas = m[..., 0] // 20
    for i, (area, _) in enumerate(AREAS[nome], 1):
        a = cv2.GaussianBlur((areas == i).astype(np.float32), (0, 0), .6)
        Image.fromarray(np.dstack([np.full((h, LARGURA, 3), 255, np.uint8), (a * 255).astype(np.uint8)])).save(pasta / f"{nome}_{area}.png", optimize=True)
    sorteio = np.random.RandomState(7)
    grao = suave(sorteio, h, 3) * .45 + suave(sorteio, h, 26) * .55
    borda = 1 - m[..., 1] / 255.0
    cor = np.clip(1 - .24 * borda ** 2 - .16 * (grao - .3), 0, 1)
    alfa = .74 + .2 * suave(sorteio, h, 40)
    Image.fromarray((np.dstack([cor, cor, cor, alfa]) * 255).astype(np.uint8)).quantize(96, method=Image.Quantize.FASTOCTREE).convert("RGBA").save(pasta / f"{nome}_agua.png", optimize=True)


def cerdas(pasta, h=960):
    sorteio = np.random.RandomState(11)
    m = cv2.GaussianBlur(sorteio.rand(h, LARGURA).astype(np.float32), (0, 0), sigmaX=22, sigmaY=.8)
    m = (m - m.min()) / (m.max() - m.min())
    m = (222 + 33 * m).astype(np.uint8)
    Image.fromarray(m // 4 * 4).save(pasta / "acrilica.png", optimize=True)


def main():
    jogo = None
    if "--jogo" in sys.argv:
        i = sys.argv.index("--jogo")
        jogo = Path(sys.argv[i + 1])
        del sys.argv[i:i + 2]
        jogo.mkdir(parents=True, exist_ok=True)
        cerdas(jogo)
    origem, saida = map(Path, sys.argv[1:3])
    saida.mkdir(parents=True, exist_ok=True)
    folha = []
    for nome in AREAS:
        traco, mapa = prepara(nome, origem)
        traco.save(saida / f"{nome}_traco.webp", quality=88, method=6)
        mapa.save(saida / f"{nome}_areas.png", optimize=True)
        if jogo:
            traco.save(jogo / f"{nome}_traco.webp", quality=88, method=6)
            mapa.save(jogo / f"{nome}_areas.png", optimize=True)
            para_o_jogo(nome, mapa, jogo)
        if len(sys.argv) > 3:
            r = np.array(mapa)[..., 0] // 20
            cores = np.random.RandomState(4).randint(70, 255, (20, 3))
            cores[0] = 255
            ver = np.array(traco).astype(float) * cores[r] / 255
            folha += [traco, Image.fromarray(ver.astype(np.uint8))]
    if folha:
        tira = Image.new("RGB", (LARGURA * 4, 1860), "white")
        for i, f in enumerate(folha):
            tira.paste(f, (i % 4 * LARGURA, i // 4 * 930))
        tira.save(sys.argv[3])


if __name__ == "__main__":
    main()
