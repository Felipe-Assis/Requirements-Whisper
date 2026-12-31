"""Pinta o que um tronco escondia copiando pedaços da própria arte, na mesma altura dos dois lados.

Uso: python tools/movimento/atras.py            (Saúde de manhã, à tarde e à noite)
O ônibus usa a mesma função em gestos.py. Borrar os vizinhos deixava uma faixa lisa quando o tronco andava.
"""
import os

import cv2
import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = os.path.join(RAIZ, "game/images/movimento")
R = 6


def copia_vizinho(arte, falta, proibido=None, lado=170, altura=5):
    """Preenche "falta" por fora, um remendo de cada vez, com o pedaço mais parecido da mesma faixa de altura.
    "proibido": de onde não se copia (gente, outra planta)."""
    saida, cheio = arte.astype(np.float32).copy(), ~(falta > 0)
    fonte = (cheio & ~(proibido > 0) if proibido is not None else cheio.copy()).astype(np.uint8)
    # Só serve de fonte o pedaço inteiro.
    inteiro = cv2.erode(fonte, np.ones((2 * R + 1,) * 2, np.uint8), borderValue=0) > 0
    alto, largo = falta.shape
    while not cheio.all():
        beira = ~cheio & (cv2.dilate(cheio.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
        ys, xs = np.nonzero(beira)
        if not len(ys):
            break
        # Primeiro onde há mais vizinhos prontos e onde o desenho tem mais contraste.
        certeza = cv2.boxFilter(cheio.astype(np.float32), -1, (2 * R + 1,) * 2)[ys, xs]
        i = int(np.argmax(certeza))
        y, x = int(np.clip(ys[i], R, alto - R - 1)), int(np.clip(xs[i], R, largo - R - 1))
        alvo, vale = saida[y - R:y + R + 1, x - R:x + R + 1], cheio[y - R:y + R + 1, x - R:x + R + 1]
        y0, y1, x0, x1 = max(R, y - altura), min(alto - R, y + altura + 1), max(R, x - lado), min(largo - R, x + lado)
        janela = saida[y0 - R:y1 + R, x0 - R:x1 + R]
        dif = cv2.matchTemplate(janela, alvo, cv2.TM_SQDIFF, mask=np.repeat(vale[..., None], 3, 2).astype(np.float32))
        dif = np.where(inteiro[y0:y1, x0:x1], np.maximum(dif, 0), np.inf)
        # Entre iguais, o mais perto.
        dif += np.abs(np.arange(x0, x1) - x)[None] * 6 + np.abs(np.arange(y0, y1) - y)[:, None] * 60
        k, j = np.unravel_index(np.argmin(dif), dif.shape)
        peca = saida[y0 + k - R:y0 + k + R + 1, x0 + j - R:x0 + j + R + 1]
        alvo[~vale] = peca[~vale]
        cheio[y - R:y + R + 1, x - R:x + R + 1] = True
    return saida


def area(forma, pontos):
    return cv2.fillPoly(np.zeros(forma[:2], np.uint8), [np.array(pontos, np.int32)], 255)


def le(caminho):
    return cv2.imread(os.path.join(RAIZ, "game/images", caminho))


# Os dois troncos que descem até a calçada, com folga para a borda da máscara do vento.
TRONCOS = ([(100, 286), (146, 286), (152, 700), (160, 1024), (96, 1024), (102, 700)],
           [(1386, 200), (1438, 200), (1440, 700), (1446, 1024), (1384, 1024), (1388, 700)])


# O tronco com a borda dele, três pontos além do que a camada pegava.
CASCA = ([(118, 340), (148, 340), (146, 460), (145, 640), (147, 700), (148, 760), (108, 760), (110, 700), (113, 640), (116, 520), (117, 460)],
         [(1391, 340), (1427, 340), (1429, 460), (1430, 580), (1435, 700), (1437, 760), (1393, 760), (1393, 700), (1394, 580), (1394, 460)])


# Daqui não se copia: a quina do prédio e as palmeiras pequenas apareceriam duas vezes.
SEM_COPIA = ([(262, 0), (400, 0), (400, 1024), (262, 1024)], [(1462, 270), (1536, 270), (1536, 690), (1462, 690)],
             [(1330, 400), (1384, 400), (1384, 640), (1346, 640)], [(1180, 0), (1326, 0), (1326, 640), (1180, 640)])


def grava(nome, imagem):
    cv2.imwrite(os.path.join(SAIDA, nome), np.clip(imagem, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 88])


def saude():
    camadas = cv2.imread(os.path.join(SAIDA, "mov_saude_camadas.webp"))
    # A borda clara do tronco anda com ele. Fora da camada, ficava parada: um risco em pé ao lado da palmeira.
    casca = np.maximum(*[area(camadas.shape, t) for t in CASCA])
    camadas[..., 0] = np.maximum(camadas[..., 0], casca)
    camadas[..., 2][casca > 0] = 0
    cv2.imwrite(os.path.join(SAIDA, "mov_saude_camadas.webp"), camadas, [cv2.IMWRITE_WEBP_QUALITY, 101])
    junto = cv2.dilate((camadas[..., 0] > 20).astype(np.uint8), np.ones((7, 7), np.uint8))
    proibido = np.maximum.reduce([junto] + [area(junto.shape, t) for t in SEM_COPIA])
    for hora, nome in (("manha", "dia"), ("noite", "noite")):
        arte, alvo = le("bg/empresa_exterior_%s.png" % hora), "mov_saude_tras_%s.webp" % nome
        tras = cv2.imread(os.path.join(SAIDA, alvo)).astype(np.float32)
        novo = tras.copy()
        for t in TRONCOS:
            x0, x1 = max(0, min(p[0] for p in t) - 200), min(1536, max(p[0] for p in t) + 200)
            corte = np.s_[190:, x0:x1]
            falta = np.maximum(area(junto.shape, t), junto * 255 * (cv2.dilate(area(junto.shape, t), np.ones((1, 31), np.uint8)) > 0))[corte]
            novo[corte] = np.where((cv2.dilate(area(junto.shape, t), np.ones((1, 41), np.uint8)) > 0)[corte][..., None],
                copia_vizinho(arte[corte], falta, proibido[corte]), novo[corte])
        grava(alvo, novo)
        print(alvo)


def saude_tarde():
    """À tarde o tronco não anda; as folhas da árvore atrás dele andam, e o que aparecia era a cor do tronco."""
    arte = le("bg/empresa_exterior_tarde.png")
    k = cv2.resize(cv2.imread(os.path.join(SAIDA, "mov_saude_tarde_vento.webp")), arte.shape[1::-1])[..., 0]
    tronco = np.maximum(*[area(arte.shape, t) for t in ([(110, 262), (136, 262), (139, 520), (150, 1024), (100, 1024), (107, 520)],
        [(1398, 150), (1430, 150), (1432, 520), (1440, 1024), (1390, 1024), (1396, 520)])])
    tras = cv2.imread(os.path.join(SAIDA, "mov_saude_tarde_tras.webp"))
    for x0, x1, y0, y1 in ((0, 296, 300, 500), (1340, 1536, 260, 470)):
        corte = np.s_[y0:y1, x0:x1]
        falta = np.where(tronco[corte] > 0, 0, (k[corte] > 20) * 255).astype(np.uint8)
        novo = copia_vizinho(arte[corte], falta, tronco[corte], lado=300, altura=14)
        tras[corte] = np.where((cv2.dilate((k[corte] > 4).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)[..., None], novo, tras[corte])
    grava("mov_saude_tarde_tras.webp", tras)
    print("mov_saude_tarde_tras.webp")


if __name__ == "__main__":
    saude()
    saude_tarde()
