"""Recortes e máscaras da tela de título, tirados da pintura e do letreiro da capa.

    python tools/arte/titulo.py [pasta para ver as máscaras sobre a pintura]

A pintura (game/gui/main_menu_conceitual_2026.png) não muda. Tudo o que sai daqui vai para game/gui/titulo/, nas
medidas dela: 1672 x 941. Quem lê é game/ui/styles/titulo_vivo.rpy.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tema_itch import letreiro

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "game/gui/titulo"
ARTE = np.asarray(Image.open(RAIZ / "game/gui/main_menu_conceitual_2026.png").convert("RGB"))
H, W = ARTE.shape[:2]
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
HSV = cv2.cvtColor(ARTE, cv2.COLOR_RGB2HSV).astype(int)

# Contorno de cada objeto que acende; a luz nasce em "origem".
OBJETOS = {
    "mapa": dict(origem=(504, 868), contorno=[(573, 572), (639, 582), (750, 596), (832, 608), (851, 674), (889, 782),
                 (904, 796), (869, 901), (750, 898), (644, 888), (504, 874), (402, 858), (516, 655)]),
    "caderno": dict(origem=(911, 665), contorno=[(847, 580), (880, 572), (925, 568), (968, 567), (1010, 573), (1034, 582),
                 (1060, 571), (1110, 563), (1160, 561), (1221, 562), (1238, 594), (1268, 642), (1290, 690), (1304, 741),
                 (1311, 752), (1225, 758), (1115, 768), (1104, 774), (1000, 777), (906, 789), (882, 752), (866, 690)]),
    "notebook": dict(origem=(1290, 480), contorno=[(1304, 331), (1559, 349), (1536, 516), (1505, 513), (1447, 505), (1280, 485)]),
    "livros": dict(origem=(870, 540), contorno=[(811, 507), (913, 477), (1020, 483), (1027, 488), (1028, 500), (1064, 505),
                 (1071, 512), (1070, 526), (1084, 530), (1085, 544), (1010, 569), (945, 568), (890, 569), (797, 559),
                 (797, 554), (805, 551), (804, 534), (798, 531), (818, 523), (818, 511)]),
    "celular": dict(origem=(1420, 590), contorno=[(1449, 507), (1502, 515), (1503, 521), (1463, 596), (1457, 598), (1394, 588),
                 (1393, 583), (1441, 510)]),
    "mochila": dict(origem=(385, 660), contorno=[(302, 584), (285, 592), (283, 580), (296, 566), (315, 565), (326, 568),
                 (345, 551), (362, 549), (380, 555), (390, 575), (402, 582), (424, 612), (440, 645), (437, 654), (449, 690),
                 (462, 696), (469, 708), (470, 727), (444, 778), (434, 804), (354, 863), (330, 860), (304, 842), (295, 815),
                 (298, 778), (294, 760), (283, 712), (273, 733), (270, 718), (287, 640), (300, 613)]),
    "esbocos": dict(origem=(1310, 620), contorno=[[(1300, 617), (1392, 606), (1399, 610), (1475, 718), (1372, 733)],
                 [(1432, 627), (1505, 620), (1511, 624), (1571, 710), (1486, 719)],
                 [(1523, 623), (1592, 615), (1600, 619), (1657, 692), (1577, 703)]]),
}

def mesa(*pontos):
    """Pontos lidos num recorte da mesa ampliado 2,885 vezes."""
    return [(400 + x / 2.885, 560 + y / 2.885) for x, y in pontos]

# Por onde a luz corre: pontos e de quanto a quanto do tempo leva cada trecho.
CAMINHOS = {
    "mapa": [
        (mesa((300, 878), (325, 825), (365, 765), (430, 715), (495, 692), (540, 680)), .08, .36),
        (mesa((556, 650), (560, 630), (590, 590), (608, 540), (600, 495), (565, 450), (540, 415), (548, 375), (580, 345), (618, 322)), .42, .95),
        (mesa((575, 655), (600, 630), (640, 605), (700, 592), (770, 585), (815, 555), (845, 522)), .42, .95),
        (mesa((588, 679), (670, 675), (730, 695), (790, 715), (850, 715), (920, 705), (980, 715), (1028, 712)), .42, .95)],
    "caderno": [
        ([(921, 659), (931, 645), (940, 630), (955, 618), (976, 611)], .10, .45),
        ([(922, 665), (940, 666), (955, 660), (970, 656), (992, 654)], .10, .45),
        ([(920, 672), (938, 680), (952, 692), (965, 703), (982, 712), (1000, 713), (1012, 711)], .10, .45),
        ([(1056, 643), (1066, 630), (1075, 612), (1085, 598), (1098, 589), (1114, 585)], .52, .95),
        ([(1058, 647), (1075, 640), (1090, 630), (1105, 623), (1120, 619), (1138, 618)], .52, .95),
        ([(1056, 651), (1075, 655), (1090, 663), (1102, 675), (1115, 681), (1125, 677), (1135, 669), (1148, 664), (1161, 663)], .52, .95),
        ([(1115, 681), (1125, 687), (1135, 697), (1145, 708), (1155, 714), (1168, 715), (1181, 712)], .78, .95)],
}
# Os pontos do mapa: partida, saída das três rotas e chegadas. (x, y, raio, quando acende)
MARCOS = {"mapa": [(592, 794.7, 11, .40), (621.8, 668.5, 11, .97), (700, 733, 11, .97), (766.5, 805, 11.5, .97)],
          "caderno": [(911, 665, 12, .08)]}

BARCOS = {  # recorte com a vela e o reflexo; no resto do recorte fica a água
    "vela1": (1382, 164, 1403, 200), "vela2": (1540, 164, 1561, 188), "vela3": (1274, 212, 1294, 246),
    "vela4": (1120, 260, 1140, 294), "vela5": (1244, 307, 1268, 334), "barca": (1138, 278, 1206, 316)}


def poligono(pontos, suave=.9):
    """Máscara de 0 a 1 com a borda de um pixel."""
    formas = pontos if isinstance(pontos[0][0], (tuple, list)) else [pontos]
    m = np.zeros((H * 4, W * 4), np.uint8)
    for f in formas:
        cv2.fillPoly(m, [np.round(np.array(f, float) * 4 + 2).astype(np.int32)], 255)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA), (0, 0), suave).astype(np.float32) / 255


def caixa(x0, y0, x1, y1):
    return (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)


def faixa(v, a, b):
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def grava(nome, *canais):
    SAIDA.mkdir(parents=True, exist_ok=True)
    a = np.dstack([np.clip(c, 0, 1) * 255 for c in canais]).round().astype(np.uint8)
    Image.fromarray(a).save(SAIDA / (nome + ".webp"), lossless=True, exact=True, method=6)
    return a


def predio(*pontos):
    """Pontos lidos num recorte do prédio ampliado 3,876 vezes."""
    return [(430 + x / 3.876, 140 + y / 3.876) for x, y in pontos]


def vento():
    """Quanto cada folha e flor anda, de 0 a 1 (6 px). O cipó é preso em cima e solto na ponta."""
    h, s, v = HSV[..., 0], HSV[..., 1], HSV[..., 2]
    folha = (h >= 19) & (h <= 84) & (s > 75) & (v > 38)
    flor = ((h >= 160) | (h <= 5)) & (s > 75) & (v > 120)
    lilas = (h >= 135) & (h <= 178) & (s > 35) & (v > 120)
    total = np.zeros((H, W), np.float32)
    regioes = [  # caixa, o que se mexe, quanto, folga em volta
        ((0, 0, 150, 244), folha, .10 + .62 * faixa(Y, 10, 235), 7),
        ((150, 0, 330, 160), folha, .10 + .55 * faixa(Y, 5, 150), 7),
        ((330, 0, 402, 184), folha, .08 + .42 * faixa(Y, 5, 180), 3),
        ((402, 0, 860, 115), folha | flor, np.full((H, W), .30), 2),
        (predio((-110, -100), (612, -100), (600, 320), (500, 440), (450, 410), (380, 422), (290, 412), (250, 372), (205, 420),
                (190, 490), (150, 512), (70, 460), (0, 600), (-110, 560)), folha | flor, np.full((H, W), .30), 2),
        ((860, 0, 1130, 70), folha | flor, .10 + .34 * faixa(Y, 5, 60), 3),
        ((392, 352, 625, 578), folha, np.full((H, W), .26), 2),
        ((0, 480, 135, 705), folha, .10 + .32 * (1 - faixa(Y, 520, 700)), 4),
        ((0, 675, 232, 878), folha | flor, np.full((H, W), .26), 3),
        # Diante do prédio só as copas: folha amarela e janela acesa têm a mesma cor, e esquadria não entorta.
        (predio((655, 560), (700, 475), (800, 435), (880, 398), (1030, 410), (1165, 480), (1175, 570), (1135, 650), (1195, 725), (1130, 745),
                (1080, 660), (900, 630), (770, 695), (695, 685)), folha | lilas, np.full((H, W), .17), 1),
        (predio((1025, 420), (1115, 318), (1335, 335), (1405, 455), (1420, 655), (1365, 640), (1290, 560), (1305, 665), (1225, 600),
                (1150, 675), (1125, 600), (1035, 595)), folha, np.full((H, W), .17), 1),
        (predio((300, 820), (295, 735), (340, 665), (410, 612), (475, 635), (575, 648), (635, 740), (628, 835), (555, 845), (535, 765),
                (500, 765), (425, 855), (405, 765)), folha, np.full((H, W), .17), 1),
        ((826, 222, 965, 425), folha | lilas, np.full((H, W), .17), 2),
        ((780, 330, 1290, 480), folha, np.full((H, W), .11), 1),
        ((1560, 128, 1672, 400), folha | lilas, np.full((H, W), .12), 1)]
    for cx, cor, quanto, folga in regioes:
        onde = poligono(cx) > .5 if isinstance(cx[0], tuple) else caixa(*cx)
        m = (cor & onde).astype(np.uint8)
        # Manchas de sol da parede com cor de folha.
        m[125:170, 185:225] = m[80:240, 298:334] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        n, rot, est, _ = cv2.connectedComponentsWithStats(m)
        m = np.isin(rot, 1 + np.flatnonzero(est[1:, 4] > 14)).astype(np.uint8)
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * folga + 1,) * 2)).astype(np.float32)
        m = cv2.GaussianBlur(m, (0, 0), .7 + folga * .32)
        total = np.maximum(total, m * quanto)
    # O que está na frente não se mexe: gato, encosto, objetos da mesa, viga e guarda-corpo.
    for o in OBJETOS.values():
        total *= 1 - poligono(o["contorno"], 1.5)
    total[caixa(560, 445, 745, 530)] = 0
    # Nem as duas luminárias, a janela atrás do vaso, o vaso, o guarda-corpo, a cadeira e a garrafa.
    for cx in ((834, 284, 870, 416), (594, 336, 614, 424), (446, 300, 512, 359), (488, 452, 566, 536), (608, 404, 1290, 434),
               (785, 458, 1290, 480), (1112, 326, 1198, 545)):
        total[caixa(*cx)] = 0
    return cv2.GaussianBlur(total, (0, 0), .8)


def sol():
    """Quanto de sol há em cada ponto da parede e da mesa, e o quanto a mancha pode andar ali, de 0 a 1."""
    a = ARTE.astype(np.float32) / 255
    v = a @ np.array([.3, .59, .11], np.float32)
    parede = poligono([(0, 0), (363, 0), (363, 545), (300, 548), (255, 590), (215, 640), (210, 760), (0, 760)], 1)
    folhagem = cv2.dilate((vento() > .02).astype(np.uint8), np.ones((5, 5), np.uint8))
    livre = (parede > .5) & (folhagem == 0)
    sombra = np.where(livre & (v < .30), v, np.nan)
    linha = np.nanmedian(np.where(livre, v, np.nan)[200:470, 60:200])
    s_parede = np.clip((v - linha - .035) / .40, 0, 1) * livre
    tampo = poligono([(462, 606), (600, 556), (800, 532), (1118, 508), (1186, 505), (1580, 535), (1672, 575), (1672, 941),
                      (345, 941), (340, 868), (480, 740)], 1)
    for o in OBJETOS.values():
        tampo *= 1 - cv2.dilate(poligono(o["contorno"], 1), np.ones((9, 9), np.uint8))
    tampo *= 1 - poligono([(1170, 560), (1262, 490), (1300, 320), (1575, 335), (1545, 540), (1505, 608), (1180, 568)], 2)
    tampo *= 1 - poligono([(1112, 380), (1196, 380), (1196, 545), (1112, 545)], 2)
    tampo *= 1 - poligono([(1222, 585), (1262, 585), (1328, 745), (1290, 770), (880, 800), (825, 580), (850, 570)], 2)
    tampo *= 1 - poligono([(945, 805), (1160, 768), (1168, 790), (960, 826)], 2)
    s_mesa = np.clip((v - .36) / .34, 0, 1) * (tampo > .6) * (HSV[..., 1] > 90)
    s = cv2.GaussianBlur(np.maximum(s_parede, s_mesa), (0, 0), .8)
    # Perto de folha, objeto ou borda a mancha não anda; ela se solta aos poucos, em 24 pontos.
    solto = cv2.copyMakeBorder((livre | (tampo > .6)).astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    solto = cv2.distanceTransform(solto, cv2.DIST_L2, 5)[1:-1, 1:-1]
    return s * (solto > 0), cv2.GaussianBlur(np.clip((solto - 2) / 24, 0, 1), (0, 0), 1) * (solto > 0)


def agua(limpa):
    b = HSV
    m = ((b[..., 0] >= 88) & (b[..., 0] <= 118) & (b[..., 1] > 90) & (b[..., 2] > 90)).astype(np.uint8)
    brilho = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 5)))
    dentro = poligono([(985, 262), (1110, 240), (1300, 285), (1400, 306), (1520, 312), (1512, 322), (1300, 315), (1286, 350),
                       (1240, 352), (1180, 330), (1130, 318), (1090, 290), (1040, 268)], 1)
    dentro = np.maximum(dentro, poligono([(1180, 205), (1262, 174), (1392, 160), (1672, 148), (1672, 205), (1600, 212),
        (1560, 196), (1480, 178), (1400, 205), (1340, 222), (1300, 246), (1284, 262), (1250, 252), (1205, 240), (1255, 222), (1200, 208)], 1))
    dentro = np.maximum(dentro, poligono([(1555, 190), (1672, 190), (1672, 222), (1600, 228), (1570, 205)], 1))
    fora = poligono([(1228, 181), (1258, 181), (1258, 222), (1225, 222)], 1)
    m = brilho * (dentro > .5) * (fora < .5)
    for x0, y0, x1, y1 in BARCOS.values():
        m[y0:y1, x0:x1] = 1
    m = cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8))
    sol_baixo = np.exp(-((X - 1620) / 30) ** 2) * (Y < 230) + .35 * np.exp(-((X - 1299) / 14) ** 2) * (Y < 225)
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1), sol_baixo


def ceu():
    """Quanto a nuvem pode andar sem trazer morro nem flor: a distância até a borda do céu."""
    b = ARTE.astype(int)
    claro = (HSV[..., 2] > 168) & (Y < 118) & (X > 700) & ~((HSV[..., 0] > 20) & (HSV[..., 0] < 88) & (HSV[..., 1] > 90))
    claro &= ~((HSV[..., 0] > 165) & (HSV[..., 1] > 125))
    topo = np.interp(np.arange(W), [700, 760, 820, 905, 940, 960, 1000, 1080, 1160, 1260, 1330, 1420, 1500, 1580, 1640, 1672],
                     [92, 92, 92, 78, 74, 50, 78, 92, 88, 82, 90, 92, 96, 98, 100, 102])
    m = claro & (Y < topo[None, :]) & (b[..., 2] > 110)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, rot, est, _ = cv2.connectedComponentsWithStats(m)
    m = (rot == 1 + np.argmax(est[1:, 4])).astype(np.uint8)
    d = cv2.distanceTransform(cv2.copyMakeBorder(m, 0, 0, 0, 60, cv2.BORDER_REPLICATE), cv2.DIST_L2, 5)[:, :W]
    sol_perto = np.hypot(X - 1620, Y - 92)
    return cv2.GaussianBlur(np.clip(d / 26, 0, 1) * faixa(sol_perto, 26, 80), (0, 0), 2)


# Dentro dos recortes, mas de outra coisa: a copa da árvore em terra e o pé da ponte.
SOBRAS = [(1138, 303, 1153, 316), (1132, 260, 1140, 270)]


def barcos():
    x0, y0, x1, y1 = CAIXA_AGUA
    tira = np.zeros((H, W), np.uint8)
    for a, b, c, d in BARCOS.values():
        # Só o barco e o reflexo dele: a água em volta ajuda a fechar o buraco.
        corte = ARTE[b:d, a:c].astype(int)
        agua_perto = np.median(corte.reshape(-1, 3), axis=0) if d - b > 30 and c - a < 40 else np.array([62, 142, 190])
        fora = (np.abs(corte - agua_perto).max(axis=2) > 38).astype(np.uint8)
        for cx in SOBRAS:
            fora[caixa(*cx)[b:d, a:c]] = 0
        tira[b:d, a:c] = np.maximum(tira[b:d, a:c], cv2.dilate(fora, np.ones((7, 7), np.uint8)))
    for cx in SOBRAS:
        tira[caixa(*cx)] = 0
    # No lugar do barco: a cor da água em volta, com as ondinhas copiadas do trecho limpo mais perto.
    arte = ARTE.astype(np.float32)
    livre = ((np.abs(arte - np.array([62, 142, 190])).max(axis=2) < 48) & (tira == 0)).astype(np.float32)
    peso = cv2.GaussianBlur(livre, (0, 0), 5) + 1e-5
    fundo = cv2.GaussianBlur(arte * livre[..., None], (0, 0), 5) / peso[..., None]
    onda = (arte - fundo) * livre[..., None]
    limpa = arte.copy()
    for a, b, c, d in BARCOS.values():
        onde = tira[b:d, a:c] > 0
        saltos = [(dx, dy) for dx in range(-90, 91, 6) for dy in range(-24, 25, 4) if abs(dx) + 2 * abs(dy) > 20 and c + dx <= W]
        dx, dy = max(saltos, key=lambda v: livre[b + v[1]:d + v[1], a + v[0]:c + v[0]][onde].mean() - (abs(v[0]) + 2 * abs(v[1])) / 900)
        limpa[b:d, a:c][onde] = (fundo[b:d, a:c] + onda[b + dy:d + dy, a + dx:c + dx])[onde]
    limpa = np.clip(limpa, 0, 255)
    for nome, (a, b, c, d) in BARCOS.items():
        arte, fundo = ARTE[b:d, a:c].astype(np.float32), limpa[b:d, a:c].astype(np.float32)
        alfa = np.clip((np.abs(arte - fundo).max(axis=2) - 20) / 62, 0, 1)
        casco = cv2.morphologyEx((alfa > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        alfa = np.maximum(alfa, cv2.GaussianBlur(casco.astype(np.float32), (0, 0), .5) * (casco > 0))
        by, bx = np.mgrid[0:d - b, 0:c - a]
        beira = np.minimum.reduce([bx, c - a - 1 - bx, by, d - b - 1 - by]) / 2.
        alfa *= np.clip(beira, 0, 1)
        for cx in SOBRAS:
            alfa[caixa(*cx)[b:d, a:c]] = 0
        # Do casco para cima só fica o que está preso ao barco; o reflexo embaixo é solto mesmo.
        n, rot, est, meio = cv2.connectedComponentsWithStats((alfa > .08).astype(np.uint8))
        barco = 1 + np.argmax(est[1:, 4])
        for i in range(1, n):
            if i != barco and meio[i][1] < meio[barco][1]:
                alfa[rot == i] = 0
        Image.fromarray(np.dstack([arte, alfa * 255]).round().astype(np.uint8), "RGBA").resize(
            ((c - a) * 2, (d - b) * 2), Image.LANCZOS).save(SAIDA / (nome + ".webp"), lossless=True, method=6)
    macia = cv2.GaussianBlur(cv2.dilate(tira, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1)
    return limpa, macia


CAIXA_AGUA = (1108, 156, 1564, 342)


def manchas(n=384):
    """Sol filtrado que se repete sem emenda: folhas de luz deitadas como as da parede."""
    r = np.random.default_rng(14)
    m = np.zeros((n * 3, n * 3), np.float32)
    for _ in range(95):
        x, y = r.uniform(0, n, 2)
        eixo = (r.uniform(5, 17), r.uniform(3, 7))
        giro, forca = r.normal(-58, 16), r.uniform(.55, 1)
        for dx in (0, n, 2 * n):
            for dy in (0, n, 2 * n):
                f = np.zeros_like(m)
                cv2.ellipse(f, ((x + dx, y + dy), (eixo[0] * 2, eixo[1] * 2), giro), forca, -1)
                m = np.maximum(m, f)
    m = cv2.GaussianBlur(m, (0, 0), 2.2)[n:2 * n, n:2 * n]
    return m


def nome_do_jogo():
    """Letras e traço em arquivos separados, com 2 pixels por unidade da tela."""
    a = np.asarray(letreiro()).astype(np.float32)[:240]
    cor, alfa = a[..., :3], a[..., 3] / 255
    # O traço é o que tem menos azul; a perna do "p" passa por cima dele.
    traco = ((cor[..., 2] < 150) & (alfa > .35) & (Y[:240, :852] > 196) & (X[:240, :852] > 205)).astype(np.uint8)
    n, rot, est, _ = cv2.connectedComponentsWithStats(traco)
    traco = np.isin(rot, 1 + np.flatnonzero(est[1:, 4] > 150)).astype(np.uint8)
    perto = cv2.dilate(traco, np.ones((5, 5), np.uint8)).astype(bool)
    creme = (alfa > .5) & (cor[..., 2] >= 150)
    perto &= ~cv2.dilate(creme.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(bool) | traco.astype(bool)
    for nome, peca in (("nome", alfa * ~perto), ("traco", alfa * perto)):
        cheio = (peca > .9).astype(np.float32)
        peso = cv2.GaussianBlur(cheio, (0, 0), 6)[..., None] + 1e-4
        tinta = cv2.GaussianBlur(cor * cheio[..., None], (0, 0), 6).reshape(cor.shape) / peso
        longe = peso[..., 0] < .002
        tinta[longe] = np.median(cor[cheio > 0], axis=0)
        k = 4
        g = cv2.resize(peca, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
        g = faixa(cv2.GaussianBlur(g, (0, 0), 1.9), .36, .64)
        tam = (1200, round(1200 * 240 / 852))
        g = cv2.resize(g, tam, interpolation=cv2.INTER_AREA)
        t = cv2.resize(tinta, tam, interpolation=cv2.INTER_CUBIC)
        fora = np.dstack([np.clip(t, 0, 255), np.clip(g, 0, 1) * 255]).round().astype(np.uint8)
        Image.fromarray(fora, "RGBA").save(SAIDA / (nome + ".webp"), lossless=True, method=6)
        if nome == "traco":
            # A mesma pincelada, curta, embaixo da opção em foco.
            Image.fromarray(fora, "RGBA").crop((642, 300, 1038, 344)).resize((330, 27), Image.LANCZOS).save(
                SAIDA / "pincelada.webp", lossless=True, method=6)
    return alfa


def veu(alfa, arquivo="veu", ate=(280, 600), forca=.74, x=48, y=50, largura=600):
    """Escuro macio só onde há letra: a coluna das opções e um halo em volta do nome."""
    w, h = 480, 270
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) * 4 + 2
    a = forca * (1 - faixa(xx, *ate)) * (.55 + .45 * faixa(yy, 250, 420))
    nome = np.zeros((1080, 1920), np.float32)
    alt = round(largura * 240 / 852)
    nome[y:y + alt, x:x + largura] = cv2.resize(alfa, (largura, alt), interpolation=cv2.INTER_AREA)
    nome[y + alt:y + alt + 44, x + 8:x + 430] = 1
    halo = cv2.GaussianBlur(cv2.dilate(nome, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (45, 45))), (0, 0), 26)
    # Embaixo da frase, que passa por cima das flores, o escuro é mais firme.
    frase = .70 * (1 - faixa(np.abs(yy - 249), 14, 84)) * (1 - faixa(xx, 610, 760)) * faixa(xx, 120, 400)
    a = 1 - (1 - a) * (1 - frase)
    a = np.maximum(a, .86 * cv2.resize(halo, (w, h), interpolation=cv2.INTER_AREA))
    ruido = np.random.default_rng(3).uniform(-.5, .5, a.shape)
    img = np.dstack([np.full((h, w), c, np.float32) for c in (4, 25, 31)] + [np.clip(a * 255 + ruido, 0, 255)])
    Image.fromarray(img.round().astype(np.uint8), "RGBA").save(SAIDA / (arquivo + ".webp"), lossless=True, method=6)


def luzes():
    medidas = {}
    for nome, o in OBJETOS.items():
        m = poligono(o["contorno"])
        halo = cv2.GaussianBlur(m, (0, 0), 26) * .62 + cv2.GaussianBlur(m, (0, 0), 9) * .38
        ys, xs = np.nonzero(halo > .012)
        x0, y0 = max(0, xs.min() - 1), max(0, ys.min() - 1)
        x1, y1 = min(W, xs.max() + 2), min(H, ys.max() + 2)
        corte = np.s_[y0:y1, x0:x1]
        grava("luz_" + nome, m[corte], halo[corte], 0 * m[corte])
        if nome in CAMINHOS:
            quando, risco = np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)
            longe = np.full((H, W), 1e9, np.float32)
            meia = 4.3 if nome == "mapa" else 2.6
            for pontos, t0, t1 in CAMINHOS[nome]:
                p = np.array(pontos, np.float32)
                # Curva suave pelos pontos lidos.
                u = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
                from scipy.interpolate import PchipInterpolator
                fino = np.linspace(0, u[-1], int(u[-1] * 2))
                cx, cy = PchipInterpolator(u, p[:, 0])(fino), PchipInterpolator(u, p[:, 1])(fino)
                for x, y, q in zip(cx, cy, fino / u[-1]):
                    a, b = int(x) - 12, int(y) - 12
                    jan = np.s_[b:b + 25, a:a + 25]
                    d = np.hypot(X[jan] - x, Y[jan] - y)
                    menor = d < longe[jan]
                    longe[jan] = np.where(menor, d, longe[jan])
                    quando[jan] = np.where(menor, t0 + (t1 - t0) * q, quando[jan])
            risco = np.clip(meia + .5 - longe, 0, 1)
            brilho = np.exp(-(longe / (meia * 1.9)) ** 2)
            for x, y, r, q in MARCOS[nome]:
                d = np.hypot(X - x, Y - y)
                risco = np.where(d < r + 1, np.clip(r + .5 - d, 0, 1), risco)
                brilho = np.maximum(brilho, np.exp(-(np.maximum(d - r * .6, 0) / 9) ** 2))
                quando = np.where(d < r + 9, q, quando)
            grava("risco_" + nome, quando[corte], risco[corte], brilho[corte])
        medidas[nome] = dict(onde=[int(x0), int(y0), int(x1 - x0), int(y1 - y0)], origem=list(o["origem"]),
                             alcance=round(float(np.hypot(xs - o["origem"][0], ys - o["origem"][1]).max()), 1))
    return medidas


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    alfa = nome_do_jogo()
    veu(alfa)
    # No toque as letras são maiores e chegam na frente da mochila.
    veu(alfa, "veu_toque", (430, 720), .74)
    limpa, macia = barcos()
    x0, y0, x1, y1 = CAIXA_AGUA
    Image.fromarray(np.dstack([limpa, macia * 255]).round().astype(np.uint8)[y0:y1, x0:x1], "RGBA").save(
        SAIDA / "agua_limpa.webp", lossless=True, exact=True, method=6)
    v, (s, solto), (mar, esteira), nuvem = vento(), sol(), agua(limpa), ceu()
    # mexe: vento, sol e quanto a mancha de sol anda. longe: água, esteira do sol e nuvem.
    mexe = grava("mexe", v, s, solto)
    longe = grava("longe", mar, mar * esteira, nuvem)
    m = manchas()
    grava("manchas", m, m, m)
    medidas = luzes()
    print(json.dumps(medidas))
    for f in sorted(SAIDA.iterdir()):
        print(f.name, Image.open(f).size, f"{f.stat().st_size / 1000:.0f} kB")
    print("total", sum(f.stat().st_size for f in SAIDA.iterdir()) / 1e6, "MB")
    if len(sys.argv) > 1:
        ver = Path(sys.argv[1])
        for nome, mapa in (("mexe", mexe), ("longe", longe)):
            Image.fromarray((ARTE * .45 + mapa * .55).astype(np.uint8)).save(ver / f"v_{nome}.png")
        soma = ARTE.astype(float) * .5
        for nome, d in medidas.items():
            a, b, w, h = d["onde"]
            for pre, cor in (("luz_", (90, 60, 0)), ("risco_", (0, 200, 255))):
                arq = SAIDA / (pre + nome + ".webp")
                if arq.exists():
                    z = np.asarray(Image.open(arq).convert("RGB")).astype(float) / 255
                    soma[b:b + h, a:a + w] += (z[..., 0] if pre == "luz_" else z[..., 1])[..., None] * np.array(cor)
        Image.fromarray(np.clip(soma, 0, 255).astype(np.uint8)).save(ver / "v_luz.png")
        p = ARTE.copy()
        p[y0:y1, x0:x1] = limpa[y0:y1, x0:x1]
        folha = Image.fromarray(p[140:350, 1100:1580]).resize((1440, 630), 3)
        folha.save(ver / "v_agua.png")
        fundo = Image.new("RGB", (1200, 420), (16, 60, 68))
        for n in ("traco", "nome"):
            i = Image.open(SAIDA / (n + ".webp"))
            fundo.paste(i, (0, 20), i)
        fundo.save(ver / "v_nome.png")
