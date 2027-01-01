"""Máscaras das cenas vivas da rodada 4 (M01), tiradas dos esboços aprovados.

Uso: py -3 tools/movimento/vivos.py
Lê docs/evolucao-2026-12-28/prototipos/vivo/<cena>.js e grava game/images/movimento/vivo_<cena>.webp.
r = vento, g = água, pano ou vidro, b = luz. O esboço do terraço e o dos servidores achatavam a arte 3:2 inteira
em 16:9; o jogo corta o alto e o pé, e a máscara faz o mesmo corte.
"""
import base64, os, re
import cv2
import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CENAS = {"casarao": False, "terraco": True, "servidores": True, "onibus": False, "quarto": False}

for cena, achatada in CENAS.items():
    texto = open(os.path.join(RAIZ, "docs/evolucao-2026-12-28/prototipos/vivo", cena + ".js"), encoding="utf8").read()
    dados = re.search(r"[\"']?\bM[\"']?\s*:\s*[\"']data:image/\w+;base64,([^\"']+)", texto).group(1)
    m = cv2.imdecode(np.frombuffer(base64.b64decode(dados), np.uint8), cv2.IMREAD_COLOR)
    if achatada:
        m = cv2.resize(m, (1536, 1024), interpolation=cv2.INTER_LINEAR)[80:944]
    # Os pontos de luz dos servidores são pequenos demais para a metade do tamanho.
    m = cv2.resize(m, (1600, 900) if cena == "servidores" else (800, 450), interpolation=cv2.INTER_AREA if achatada else cv2.INTER_LINEAR)
    if cena == "casarao":
        # A grade em leque e o batente ficam parados; a folha perde o balanço ao chegar perto deles.
        vidro = np.zeros(m.shape[:2], np.uint8)
        cv2.fillPoly(vidro, [np.array([(69, 36), (201, 68), (201, 260), (69, 264)]), np.array([(349, 120), (382, 124), (382, 240), (349, 243)])], 255)
        m = (m * np.clip(cv2.distanceTransform(vidro, cv2.DIST_L2, 5) / 6.0, 0, 1)[..., None]).astype(np.uint8)
    cv2.imwrite(os.path.join(RAIZ, "game/images/movimento/vivo_%s.webp" % cena), m, [cv2.IMWRITE_WEBP_QUALITY, 92])


# O confete cai atrás de quem está na foto: rosto, mão e mesa ficam livres. Branco = onde ele pode passar.
def confete(rota, gente, mesa):
    a = cv2.imread(os.path.join(RAIZ, "game/images/cgs/final_equipe_%s.png" % rota))
    h, w = a.shape[:2]
    a = cv2.resize(a[(h - w * 9 // 16) // 2:][:w * 9 // 16] if w * 9 // 16 < h else a, (1000, 563), interpolation=cv2.INTER_AREA)
    m = np.full(a.shape[:2], cv2.GC_BGD, np.uint8)
    for x0, y0, x1, y1, corpo in gente:
        m[y0:y1, x0:x1] = np.where(m[y0:y1, x0:x1] == cv2.GC_BGD, cv2.GC_PR_BGD, m[y0:y1, x0:x1])
        cv2.fillPoly(m, [np.array(corpo)], cv2.GC_FGD)
    cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    corpo = np.isin(m, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    corpo = cv2.morphologyEx(corpo, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    # Confete pintado na foto fica dentro do contorno como buraco: fecha.
    contornos, _ = cv2.findContours(cv2.morphologyEx(corpo, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    livre = np.full(a.shape[:2], 255, np.uint8)
    cv2.drawContours(livre, [c for c in contornos if cv2.contourArea(c) > 1500], -1, 0, -1)
    livre[mesa:] = 0
    if rota == "saude":
        cv2.fillPoly(livre, [np.array([(180, 340), (330, 395), (520, 415), (700, 395), (835, 345), (870, 330), (870, 450), (130, 450)])], 0)  # a faixa de pano
    livre = cv2.GaussianBlur(cv2.erode(livre, np.ones((3, 3), np.uint8)), (3, 3), 0)
    cv2.imwrite(os.path.join(RAIZ, "game/images/movimento/vivo_final_%s.webp" % rota), cv2.merge([livre] * 3), [cv2.IMWRITE_WEBP_QUALITY, 90])
    return a, livre


# A mureta do terraço não veio de esboço: água aberta entre os pilares, a que aparece por trás da grade, e as plantas.
def mureta():
    a = cv2.imread(os.path.join(RAIZ, "game/images/planos/terraco_mureta_fundo.webp"))
    h, s, v = cv2.split(cv2.cvtColor(a, cv2.COLOR_BGR2HSV))
    b, g, r = (c.astype(int) for c in cv2.split(a))

    def areas(*contornos):
        m = np.zeros(a.shape[:2], np.uint8)
        for pontos in contornos:
            cv2.fillPoly(m, [np.round(np.array(pontos) * 4 / 3).astype(np.int32)], 255)  # medidas de 1440x810
        return m

    larga = areas([(254, 339), (733, 339), (733, 378), (500, 398), (254, 416)], [(822, 339), (876, 339), (876, 374), (822, 377)],
        [(921, 341), (945, 341), (945, 366), (921, 370)], [(1030, 341), (1175, 341), (1175, 356), (1030, 357)])
    grade = areas([(232, 452), (774, 388), (774, 560), (560, 690), (400, 810), (232, 810)], [(822, 384), (876, 378), (876, 478), (822, 520)])
    plantas = areas([(1111, 160), (1228, 160), (1256, 215), (1247, 262), (1236, 398), (1172, 384), (1111, 328)],
        [(1298, 160), (1440, 94), (1440, 262), (1298, 253)], [(1364, 262), (1440, 262), (1440, 398), (1364, 398)],
        [(281, 810), (412, 665), (769, 525), (769, 572), (525, 810)], [(1144, 398), (1186, 398), (1186, 427), (1144, 427)])
    azul = (h > 98) & (h < 116) & (s > 120) & (b > g + 18) & (b > r + 38)
    reflexo = (r > b + 20) & (g > 60) & (v > 85)
    so = lambda m: np.where(m, 255, 0).astype(np.uint8)
    agua = so(azul | reflexo) & larga | so(azul) & grade
    folha = (h > 24) & (h < 88) & (s > 70) & (g > b + 10) | ((h > 150) | (h < 4)) & (s > 70) & (r > g + 35) & (v > 90)
    folha = cv2.morphologyEx(so(folha) & plantas, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    m = cv2.merge([np.zeros_like(agua), cv2.GaussianBlur(agua, (0, 0), 1.2), cv2.GaussianBlur(folha, (0, 0), 2.5)])
    cv2.imwrite(os.path.join(RAIZ, "game/images/movimento/vivo_mureta.webp"), cv2.resize(m, (800, 450), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 92])


if __name__ == "__main__":
    mureta()
    confete("saude", [
        (0, 30, 385, 500, [(110, 60), (190, 60), (215, 150), (180, 200), (290, 270), (200, 330), (150, 480), (60, 480), (20, 420), (20, 240), (110, 200)]),
        (270, 40, 480, 440, [(345, 65), (405, 65), (405, 150), (455, 230), (455, 400), (310, 400), (300, 180), (320, 120), (345, 140)]),
        (490, 20, 745, 420, [(560, 90), (620, 40), (690, 90), (720, 270), (690, 380), (530, 380), (520, 290), (580, 230), (540, 160)]),
        (770, 85, 985, 480, [(800, 130), (850, 100), (910, 140), (930, 240), (965, 320), (930, 460), (870, 440), (820, 300), (800, 220)]),
    ], 390)
    confete("corporativo", [
        (55, 60, 290, 563, [(130, 100), (180, 75), (235, 110), (220, 190), (270, 270), (270, 460), (80, 500), (75, 300), (120, 210)]),
        (280, 55, 485, 470, [(310, 90), (370, 75), (385, 150), (440, 200), (470, 290), (450, 430), (330, 430), (300, 260), (330, 170)]),
        (450, 20, 755, 490, [(480, 40), (500, 90), (520, 190), (570, 180), (580, 100), (660, 100), (680, 180), (730, 270), (730, 440), (550, 440), (510, 220), (470, 80)]),
        (740, 75, 990, 563, [(790, 110), (850, 95), (890, 130), (870, 200), (940, 260), (960, 460), (790, 480), (770, 280), (810, 210)]),
    ], 355)
    confete("startup", [
        (40, 60, 490, 500, [(125, 130), (200, 75), (265, 130), (270, 230), (340, 330), (450, 360), (390, 390), (290, 370), (280, 460), (150, 460), (140, 390), (80, 370), (150, 290), (130, 200)]),
        (325, 85, 550, 450, [(405, 100), (470, 100), (480, 170), (540, 260), (540, 420), (400, 420), (340, 280), (360, 200), (410, 200)]),
        (550, 5, 785, 470, [(565, 80), (620, 70), (660, 110), (690, 30), (715, 25), (765, 100), (735, 220), (735, 440), (600, 440), (580, 240), (600, 180)]),
        (755, 130, 960, 480, [(790, 180), (850, 145), (920, 190), (910, 270), (940, 350), (930, 460), (800, 460), (785, 330), (830, 280)]),
    ], 430)
