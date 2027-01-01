"""Máscaras das ilustrações ao ar livre com a Joice: r folhas, g céu que passa, b água da baía. Ela fica fora das três.

Cada uma serve a todas as roupas: os contornos passam longe do cabelo mais solto.
As duas da calçada do Pontes são planos de conversa (vivo_*.webp, medidas 1600x900) e só têm folhas e o varal.
A planta atrás da grade fica parada: o desenho é um só e a barra entortaria com ela.
"""
import os

import cv2
import numpy as np

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FOTOS = {
    "orla_tarde": {
        "folhas": [[(150, 20), (240, 0), (385, 0), (385, 60), (330, 82), (190, 60), (110, 130), (60, 145), (90, 95)],
                   [(125, 150), (225, 85), (318, 150), (312, 200), (225, 185), (130, 195)]],
        "ceu": [[(725, 12), (1660, 12), (1660, 165), (1560, 160), (1400, 118), (1270, 150), (1180, 215), (1000, 225), (725, 225)]],
        "agua": [],
    },
    "orla_noite": {
        "folhas": [[(0, 0), (105, 0), (100, 105), (70, 120), (0, 185)], [(160, 0), (282, 0), (270, 120), (215, 90), (160, 70)], [(150, 100), (225, 120), (215, 165), (150, 185)]],
        # Só em volta das nuvens: estrela não passa.
        "ceu": [[(905, 55), (1040, 8), (1310, 14), (1310, 52), (1230, 84), (1120, 148), (905, 160)]],
        "agua": [[(742, 253), (1672, 253), (1672, 301), (742, 301)]],
    },
    "orla_dia": {
        "folhas": [[(0, 0), (80, 0), (30, 60), (35, 150), (0, 165)], [(215, 0), (745, 0), (740, 40), (640, 35), (610, 88), (470, 62), (420, 88), (330, 78), (260, 90), (150, 190), (125, 130), (190, 70)],
                   [(1000, 110), (1100, 0), (1380, 0), (1300, 95), (1310, 150), (1305, 245), (1262, 165), (1222, 150), (1165, 240), (1050, 215), (1085, 110)]],
        "ceu": [[(640, 105), (770, 55), (960, 30), (985, 120), (985, 185), (900, 168), (800, 190), (640, 235)]],
        "agua": [[(716, 368), (1212, 368), (1212, 452), (716, 452)], [(1282, 372), (1398, 372), (1398, 450), (1282, 450)]],
    },
    # Na praça, flores e folhas de perto, as copas e as palmeiras do pátio.
    "praca": {
        "folhas": [[(0, 0), (385, 0), (345, 110), (270, 90), (170, 190), (95, 215), (0, 185)], [(370, 0), (642, 0), (610, 70), (500, 130), (425, 138), (375, 100)],
                   [(165, 185), (250, 90), (430, 130), (455, 215), (380, 228), (180, 200)], [(570, 190), (650, 60), (700, 0), (800, 0), (790, 90), (775, 190), (700, 205)],
                   [(1165, 0), (1335, 0), (1335, 50), (1215, 70), (1165, 45)], [(0, 640), (150, 655), (285, 770), (280, 850), (318, 941), (0, 941)],
                   [(1500, 262), (1672, 245), (1672, 455), (1490, 455), (1480, 410), (1550, 360)]],
        "ceu": [],
        "agua": [],
    },
}


PLANOS = {
    "pontes_rua": [[(600, 0), (935, 0), (880, 32), (845, 8), (835, 22), (770, 40), (745, 88), (610, 55)],
                   [(668, 400), (700, 348), (795, 350), (805, 440), (780, 478), (668, 484)], [(1265, 0), (1600, 0), (1600, 245), (1550, 235), (1500, 215), (1410, 255), (1350, 190), (1275, 190)],
                   [(1120, 130), (1180, 62), (1255, 110), (1215, 170), (1130, 165)], [(1322, 284), (1468, 272), (1466, 342), (1416, 360), (1322, 344)],
                   [(1300, 365), (1385, 365), (1385, 425), (1300, 425)], [(1055, 345), (1138, 345), (1138, 398), (1055, 398)]],
    "pontes_calcada": [[(540, 0), (742, 0), (742, 120), (710, 205), (560, 222), (510, 215), (510, 90)], [(1230, 0), (1375, 0), (1360, 40), (1300, 70), (1230, 40)]],
}


def area(contornos, folga, tamanho=(1672, 941)):
    m = np.zeros(tamanho[::-1], np.uint8)
    for pontos in contornos:
        cv2.fillPoly(m, [np.array(pontos, np.int32)], 255)
    # A borda some para dentro do contorno: fora dele nada se mexe.
    d = cv2.distanceTransform(np.pad(m, 1, mode="edge"), cv2.DIST_L2, 5)[1:-1, 1:-1]
    x = np.clip(d / folga, 0, 1)
    return (x * x * (3 - 2 * x) * 255).astype(np.uint8)


def main():
    for nome, f in FOTOS.items():
        m = cv2.merge([area(f["agua"], 8), area(f["ceu"], 46), area(f["folhas"], 20)])
        saida = os.path.join(RAIZ, "game/images/movimento/foto_%s.webp" % nome)
        cv2.imwrite(saida, cv2.resize(m, (836, 470), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 92])
    for nome, folhas in PLANOS.items():
        m = area(folhas, 16, (1600, 900))
        m = cv2.merge([m * 0, m * 0, m])
        cv2.imwrite(os.path.join(RAIZ, "game/images/movimento/vivo_%s.webp" % nome), cv2.resize(m, (800, 450), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 92])


if __name__ == "__main__":
    main()
