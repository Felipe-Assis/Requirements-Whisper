"""Monta as camadas de movimento das fachadas que não têm esboço em camadas.

Uso: python tools/movimento/mascaras.py cafe
A arte não é tocada. Daqui saem só as máscaras (o que é céu, planta e galho perto da câmera),
o peso do vento e uma versão da arte sem as plantas, que aparece quando uma folha sai do lugar.
As medidas são pixels da arte, 1536x1024. Os canais são os de game/ui/styles/movimento_ambientes.rpy.
"""
import base64
from io import BytesIO
from pathlib import Path
import re
import sys

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "game/images/movimento"
L, A = 1536, 1024

# "ceu": contorno folgado do céu, sem parede clara dentro. Cada planta: contorno folgado, "pe" (de onde ela
# balança), "peso" na ponta, "fase", e "junto" quando está perto da câmera e anda mais que o lugar.
# "flor" aceita também rosa e "sombra", folha azulada; "matiz" e "matiz_fim" separam a folha de parede amarela ou verde; "so_azul" deixa de fora o que é branco
# sem ser nuvem; "mar" é a água que anda ("dourado": toda ela, com o reflexo do sol); "irmaos" são outras luzes do mesmo desenho, que usam as mesmas máscaras; "ceu_parado" deixa as nuvens da arte; "tapa" é o que some da arte para se mexer: o bondinho pintado e o cabo dele; "morro" é o morro que a neblina deixa da cor do céu; "perto" são os contornos da árvore e do poste mais perto da câmera, que andam mais que o resto; "panos" são retângulos de roupa no varal, que balança por baixo.
LUGARES = {
    "cafe": {
        "dia": "cafe_esquina_exterior_dia", "noite": "cafe_esquina_exterior_noite",
        "ceu": [(160, 0), (1536, 0), (1536, 330), (1250, 330), (1215, 165), (1000, 82), (560, 112), (215, 150), (160, 70)],
        "plantas": [
            {"contorno": [(110, 0), (1000, 0), (1000, 70), (940, 95), (800, 128), (640, 125), (560, 80), (420, 80), (330, 60), (140, 92)], "pe": (60, 60), "peso": .55, "fase": .10, "junto": True},
            {"contorno": [(1250, 0), (1536, 0), (1536, 80), (1420, 95), (1330, 75), (1250, 40)], "pe": (1480, 90), "peso": .5, "fase": .55},
            {"contorno": [(1225, 205), (1345, 180), (1430, 200), (1440, 560), (1390, 560), (1330, 420), (1260, 340)], "pe": (1400, 560), "peso": .30, "fase": .35},
            {"contorno": [(1490, 130), (1536, 130), (1536, 560), (1500, 560)], "pe": (1530, 560), "peso": .25, "fase": .75},
            {"contorno": [(165, 60), (430, 60), (470, 110), (400, 125), (215, 140), (165, 135)], "pe": (320, 260), "peso": .22, "fase": .62},
            {"contorno": [(0, 255), (170, 255), (200, 380), (150, 450), (0, 450)], "pe": (70, 640), "peso": .22, "fase": .30, "flor": True},
        ],
    },
    "republica": {
        "dia": "republica_exterior_manha", "noite": "republica_exterior_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 284), (1306, 376), (1152, 307), (1163, 98), (983, 8), (829, 54), (753, 12), (676, 54), (591, 92), (556, 154), (571, 307), (353, 330), (184, 315), (0, 361)],
        "panos": [[(639, 424), (848, 495)]],
        "plantas": [
            {"contorno": [(0, 0), (553, 0), (545, 46), (461, 115), (253, 200), (138, 230), (69, 330), (0, 323)], "pe": (0, 92), "peso": 0.55, "fase": 0.1, "junto": True},
            {"contorno": [(92, 361), (169, 253), (338, 215), (507, 261), (591, 369), (599, 461), (568, 538), (384, 599), (169, 538), (92, 492)], "pe": (392, 660), "peso": 0.45, "fase": 0.4, "flor": True},
            {"contorno": [(1075, 507), (1167, 415), (1321, 415), (1321, 645), (1075, 637)], "pe": (1213, 660), "peso": 0.25, "fase": 0.7},
            {"contorno": [(1129, 633), (1267, 633), (1252, 783), (1137, 768)], "pe": (1198, 622), "peso": 0.15, "fase": 0.2},
            {"contorno": [(845, 407), (991, 399), (991, 515), (845, 492)], "pe": (914, 499), "peso": 0.3, "fase": 0.55},
            {"contorno": [(1421, 169), (1536, 161), (1536, 284), (1428, 292)], "pe": (1521, 353), "peso": 0.2, "fase": 0.3},
        ],
    },
    "bandejao": {
        "dia": "bandejao_exterior_dia", "noite": "bandejao_exterior_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 154), (1452, 200), (1260, 161), (1252, 108), (983, 115), (975, 177), (829, 177), (369, 246), (0, 169)],
        "plantas": [
            {"contorno": [(0, 138), (46, 92), (184, 15), (353, 23), (461, 123), (484, 184), (438, 361), (261, 399), (154, 415), (0, 376)], "pe": (184, 660), "peso": 0.45, "fase": 0.35},
            {"contorno": [(1060, 0), (1536, 0), (1536, 151), (1444, 146), (1275, 123), (1075, 61)], "pe": (1536, 31), "peso": 0.5, "fase": 0.1, "junto": True},
            {"contorno": [(1306, 438), (1498, 438), (1498, 553), (1306, 538)], "pe": (1405, 561), "peso": 0.25, "fase": 0.6},
            {"contorno": [(1344, 707), (1536, 591), (1536, 891), (1359, 860)], "pe": (1459, 899), "peso": 0.22, "fase": 0.2, "flor": True},
            {"contorno": [(929, 660), (1129, 660), (1129, 753), (929, 753)], "pe": (1029, 760), "peso": 0.16, "fase": 0.75},
            {"contorno": [(0, 0), (146, 0), (92, 84), (0, 131)], "pe": (46, 461), "peso": 0.2, "fase": 0.7},
        ],
    },
    "casarao": {
        "dia": "casarao_exterior_manha", "noite": "casarao_exterior_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 384), (1336, 384), (1352, 246), (1298, 169), (1198, 131), (1137, 92), (998, 61), (829, 108), (722, 84), (614, 100), (415, 177), (369, 108), (361, 261), (0, 253)],
        "so_azul": [[(806, 0), (1290, 0), (1290, 138), (806, 138)]],
        "plantas": [
            {"contorno": [(0, 0), (768, 0), (722, 69), (507, 115), (200, 200), (61, 223), (0, 215)], "pe": (31, 46), "peso": 0.5, "fase": 0.1, "junto": True},
            {"contorno": [(0, 292), (92, 215), (261, 200), (384, 307), (461, 445), (461, 507), (353, 530), (169, 614), (0, 522)], "pe": (215, 722), "peso": 0.45, "fase": 0.4, "flor": True, "matiz": 27},
            {"contorno": [(845, 46), (968, 46), (968, 111), (845, 111)], "pe": (906, 123), "peso": 0.25, "fase": 0.7},
            {"contorno": [(1152, 61), (1267, 61), (1267, 143), (1152, 143)], "pe": (1206, 146), "peso": 0.25, "fase": 0.2},
            {"contorno": [(1198, 768), (1405, 753), (1405, 860), (1198, 860)], "pe": (1298, 868), "peso": 0.14, "fase": 0.55},
            {"contorno": [(1344, 392), (1536, 384), (1536, 507), (1444, 476), (1344, 445)], "pe": (1475, 530), "peso": 0.14, "fase": 0.3},
        ],
    },
    "instituto": {
        "dia": "fachada_instituto_manha", "noite": "fachada_instituto_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 92), (1367, 169), (1336, 246), (1183, 154), (1167, 69), (998, 69), (983, 123), (899, 123), (899, 161), (207, 200), (154, 200), (0, 169)],
        "plantas": [
            {"contorno": [(0, 0), (860, 0), (852, 77), (614, 95), (445, 181), (353, 177), (184, 115), (92, 253), (0, 192)], "pe": (92, 92), "peso": 0.5, "fase": 0.1},
            {"contorno": [(69, 384), (92, 307), (154, 253), (230, 253), (307, 276), (372, 353), (364, 445), (292, 402), (230, 461), (177, 461), (138, 415)], "pe": (204, 453), "peso": 0.5, "fase": 0.4},
            {"contorno": [(776, 415), (1021, 407), (1021, 530), (906, 538), (776, 522)], "pe": (903, 535), "peso": 0.45, "fase": 0.65},
            {"contorno": [(1352, 77), (1536, 38), (1536, 507), (1398, 507), (1352, 384)], "pe": (1513, 676), "peso": 0.35, "fase": 0.2},
            {"contorno": [(69, 622), (330, 614), (330, 699), (69, 722)], "pe": (200, 730), "peso": 0.12, "fase": 0.5, "flor": True},
        ],
    },
    "aceleradora": {
        "dia": "aceleradora_exterior_dia", "noite": "aceleradora_exterior_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 507), (1336, 507), (1321, 445), (1229, 330), (1075, 253), (1060, 215), (937, 200), (906, 161), (768, 161), (730, 115), (553, 115), (538, 169), (276, 215), (92, 353), (77, 307), (0, 230)],
        "plantas": [
            {"contorno": [(0, 0), (568, 0), (561, 54), (253, 197), (92, 246), (0, 230)], "pe": (0, 46), "peso": 0.5, "fase": 0.1, "junto": True},
            {"contorno": [(0, 230), (77, 246), (84, 461), (46, 614), (0, 645)], "pe": (15, 691), "peso": 0.3, "fase": 0.5},
            {"contorno": [(15, 476), (169, 476), (200, 614), (169, 722), (38, 676)], "pe": (115, 637), "peso": 0.35, "fase": 0.3},
            {"contorno": [(691, 545), (860, 538), (860, 660), (768, 722), (691, 660)], "pe": (783, 653), "peso": 0.35, "fase": 0.7},
            {"contorno": [(1144, 568), (1233, 568), (1233, 637), (1144, 637)], "pe": (1190, 642), "peso": 0.25, "fase": 0.2},
            {"contorno": [(1236, 571), (1295, 571), (1295, 627), (1236, 627)], "pe": (1264, 630), "peso": 0.25, "fase": 0.45},
            {"contorno": [(0, 753), (138, 799), (253, 937), (253, 983), (92, 1025), (0, 1025)], "pe": (31, 1060), "peso": 0.3, "fase": 0.6},
            {"contorno": [(1275, 937), (1382, 829), (1536, 806), (1536, 1025), (1306, 1025)], "pe": (1459, 1060), "peso": 0.3, "fase": 0.25},
        ],
    },
    "galeria": {
        "dia": "galeria_exterior_dia", "noite": "galeria_exterior_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 92), (1475, 92), (1436, 146), (1428, 307), (1382, 276), (1375, 154), (1352, 169), (1244, 108), (1167, 115), (1129, 31), (1014, 15), (722, 92), (722, 138), (599, 138), (384, 138), (369, 169), (353, 246), (276, 246), (154, 215), (0, 92)],
        "plantas": [
            {"contorno": [(0, 0), (599, 0), (591, 58), (438, 123), (292, 200), (154, 276), (61, 292), (0, 276)], "pe": (15, 61), "peso": 0.5, "fase": 0.1},
            {"contorno": [(15, 438), (108, 361), (246, 361), (361, 445), (361, 553), (307, 630), (92, 645), (15, 568)], "pe": (161, 737), "peso": 0.4, "fase": 0.4, "flor": True, "matiz": 26},
            {"contorno": [(427, 445), (541, 445), (530, 561), (461, 568)], "pe": (484, 453), "peso": 0.14, "fase": 0.7, "flor": True, "matiz": 26},
            {"contorno": [(971, 445), (1094, 445), (1083, 561), (1006, 568)], "pe": (1032, 453), "peso": 0.14, "fase": 0.2, "flor": True, "matiz": 26},
            {"contorno": [(1213, 799), (1421, 730), (1421, 799), (1221, 899)], "pe": (1321, 906), "peso": 0.12, "fase": 0.55, "flor": True, "matiz": 26},
        ],
    },
    "academia": {
        "dia": "academia_exterior_dia", "noite": "academia_exterior_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 384), (1321, 361), (1167, 353), (1163, 100), (945, 8), (860, 38), (783, 12), (614, 108), (576, 61), (568, 138), (530, 154), (530, 507), (154, 507), (0, 384)],
        "panos": [[(694, 409), (839, 461)]],
        "plantas": [
            {"contorno": [(0, 0), (584, 0), (576, 69), (445, 200), (92, 264), (0, 261)], "pe": (0, 46), "peso": 0.5, "fase": 0.1, "junto": True},
            {"contorno": [(54, 507), (92, 369), (276, 292), (445, 338), (538, 461), (553, 568), (461, 614), (307, 660), (92, 614)], "pe": (300, 799), "peso": 0.45, "fase": 0.4, "flor": True},
            {"contorno": [(0, 276), (215, 276), (200, 353), (92, 384), (61, 492), (0, 507)], "pe": (92, 660), "peso": 0.22, "fase": 0.7},
            {"contorno": [(1321, 123), (1475, 8), (1536, 15), (1536, 461), (1444, 507), (1382, 261)], "pe": (1551, 507), "peso": 0.35, "fase": 0.25},
            {"contorno": [(1306, 115), (1475, 8), (1536, 15), (1536, 461), (1444, 507), (1382, 369), (1306, 261)], "pe": (1106, 929), "peso": 0.2, "fase": 0.55},
            {"contorno": [(1198, 645), (1359, 645), (1505, 691), (1505, 768), (1198, 753)], "pe": (1321, 806), "peso": 0.15, "fase": 0.35, "flor": True},
        ],
    },
    "pontes": {
        "dia": "../favores/bg/pontes_exterior", "noite": "../favores/bg/pontes_exterior_noite",
        "ceu": [(722, 0), (1536, 0), (1536, 154), (1475, 123), (1352, 169), (1275, 200), (1244, 154), (1137, 200), (1091, 169), (1029, 146), (922, 92), (722, 46), (614, 46)],
        "panos": [[(1372, 450), (1464, 507)]],
        "plantas": [
            {"contorno": [(0, 0), (722, 0), (714, 38), (591, 61), (522, 92), (507, 154), (445, 169), (445, 230), (292, 246), (284, 369), (138, 468), (0, 476)], "pe": (31, 384), "peso": 0.5, "fase": 0.1, "matiz_fim": 58},
            {"contorno": [(1329, 276), (1382, 200), (1536, 146), (1536, 476), (1475, 445), (1336, 384)], "pe": (1498, 584), "peso": 0.35, "fase": 0.4, "flor": True, "matiz": 28},
            {"contorno": [(438, 561), (525, 561), (515, 657), (445, 657)], "pe": (476, 664), "peso": 0.2, "fase": 0.7, "matiz_fim": 58},
        ],
    },
    "praca": {
        "dia": "../favores/bg/praca_manha", "noite": "../favores/bg/praca_noite",
        "ceu": [(0, 0), (1536, 0), (1536, 169), (1321, 307), (1075, 292), (691, 330), (445, 307), (200, 184), (92, 200)],
        "tronco": [[(0, 480), (60, 300), (85, 250), (40, 235), (38, 205), (85, 240), (140, 190), (165, 160), (235, 130), (310, 92), (360, 50), (415, 0), (450, 0), (400, 52), (515, 32), (518, 46), (380, 92), (290, 138), (215, 190), (170, 215), (100, 340), (60, 480)],
            [(1025, 150), (1055, 150), (1052, 460), (1020, 460)], [(1108, 100), (1148, 100), (1150, 460), (1108, 460)], [(1268, 0), (1326, 0), (1332, 460), (1266, 460)],
            [(930, 225), (955, 225), (958, 400), (930, 400)], [(886, 270), (904, 270), (906, 400), (886, 400)]],
        "plantas": [
            {"contorno": [(0, 0), (837, 0), (829, 77), (691, 200), (507, 154), (384, 115), (276, 177), (169, 207), (92, 215), (0, 330)], "pe": (92, 276), "peso": 0.4, "fase": 0.1, "flor": True},
            {"contorno": [(215, 177), (445, 151), (633, 261), (627, 341), (522, 364), (415, 307), (307, 238)], "pe": (476, 461), "peso": 0.22, "fase": 0.7},
            {"contorno": [(737, 131), (837, 123), (983, 200), (983, 307), (768, 300)], "pe": (872, 253), "peso": 0.35, "fase": 0.3},
            {"contorno": [(837, 69), (845, 0), (1060, 0), (1014, 92), (1075, 230), (983, 253), (860, 169)], "pe": (1032, 131), "peso": 0.4, "fase": 0.55},
            {"contorno": [(1060, 0), (1229, 0), (1229, 215), (1075, 200), (1021, 92)], "pe": (1129, 69), "peso": 0.4, "fase": 0.8},
            {"contorno": [(1160, 0), (1498, 0), (1498, 135), (1236, 77)], "pe": (1298, -23), "peso": 0.45, "fase": 0.2},
            {"contorno": [(1329, 200), (1382, 146), (1536, 151), (1536, 384), (1382, 396), (1329, 330)], "pe": (1518, 522), "peso": 0.35, "fase": 0.45, "flor": True},
        ],
    },
    "orla": {
        "dia": "../favores/bg/orla_manha", "noite": "../favores/bg/orla_noite",
        "ceu": [(0, 0), (1221, 0), (1221, 384), (1121, 384), (860, 300), (645, 369), (369, 438), (154, 415), (0, 422)],
        "mar": [(0, 476), (1221, 476), (1221, 553), (0, 561)],
        "tronco": [[(0, 45), (52, 108), (60, 0), (110, 0), (92, 100), (88, 180), (94, 194), (120, 140), (150, 60), (162, 0), (215, 0), (180, 85), (158, 140), (200, 118), (250, 68), (290, 0), (322, 0), (282, 42), (365, 28), (430, 10), (440, 20), (360, 44), (280, 60), (240, 104), (165, 160), (130, 215), (108, 300), (104, 640), (30, 640), (40, 300), (38, 180), (0, 102)]],
        "plantas": [
            {"contorno": [(0, 0), (783, 0), (776, 49), (607, 177), (399, 261), (261, 207), (169, 177), (92, 315), (0, 338)], "pe": (77, 200), "peso": 0.4, "fase": 0.1, "sombra": True},
            {"contorno": [(802, 92), (852, 0), (1221, 0), (1221, 284), (1091, 200), (1060, 230), (983, 330), (852, 300)], "pe": (1063, 192), "peso": 0.5, "fase": 0.5, "sombra": True},
        ],
    },
    "aterro": {
        "dia": "aterro_parque_dia", "noite": "aterro_parque_noite",
        "ceu": [(92, 0), (1536, 0), (1536, 384), (1382, 369), (1198, 315), (1075, 415), (983, 461), (614, 461), (384, 384), (384, 138), (92, 138)],
        "mar": [(507, 473), (1536, 484), (1536, 645), (922, 530), (507, 488)],
        "morro": [(556, 462), (580, 457), (609, 462), (630, 459), (646, 463), (672, 456), (700, 450), (714, 446), (735, 450), (752, 451), (770, 455), (790, 453), (805, 450), (819, 444), (836, 442), (854, 446), (875, 451), (889, 454), (915, 459), (938, 456), (959, 458), (987, 465), (1008, 470), (1008, 640), (556, 640)],
        "perto": [[[(0, 340), (95, 340), (78, 420), (70, 500), (78, 600), (110, 690), (170, 740), (290, 778), (180, 808), (120, 790), (0, 800)]],
            [[(882, 246), (956, 246), (956, 272), (927, 276), (927, 518), (930, 520), (936, 608), (904, 608), (911, 520), (913, 518), (913, 276), (882, 272)]]],
        "tronco": [[(0, 0), (22, 0), (55, 60), (110, 20), (135, 0), (225, 0), (160, 45), (110, 110), (92, 165), (160, 145), (225, 105), (242, 90), (240, 30), (255, 45), (262, 55), (290, 25), (262, 85), (310, 72), (330, 20), (345, 0), (378, 0), (352, 45), (420, 30), (450, 12), (545, 28), (560, 38), (600, 25), (640, 0), (665, 0), (600, 45), (595, 58), (700, 52), (700, 66), (590, 62), (520, 95), (440, 130), (330, 142), (270, 150), (200, 205), (130, 270), (95, 340), (78, 420), (90, 560), (0, 560), (0, 250), (20, 220), (0, 180)],
            [(452, 272), (480, 272), (474, 330), (470, 430), (453, 430)]],
        "plantas": [
            {"contorno": [(0, 0), (1421, 0), (1413, 84), (1137, 123), (952, 215), (768, 264), (676, 207), (399, 146), (184, 192), (108, 246), (0, 276)], "pe": (92, 230), "peso": 0.4, "fase": 0.1},
            {"contorno": [(138, 200), (369, 184), (461, 300), (445, 384), (307, 438), (154, 399), (92, 307)], "pe": (192, 522), "peso": 0.28, "fase": 0.4},
            {"contorno": [(369, 166), (591, 154), (602, 269), (507, 361), (384, 307)], "pe": (465, 238), "peso": 0.45, "fase": 0.7},
            {"contorno": [(530, 341), (642, 341), (642, 433), (530, 433)], "pe": (581, 392), "peso": 0.3, "fase": 0.2},
        ],
    },
    "torre_tarde": {
        "dia": "torre_vertice_exterior_tarde",
        "ceu": [(0, 0), (1536, 0), (1536, 330), (1459, 369), (1336, 276), (1275, 369), (1075, 445), (860, 507), (860, 169), (845, 92), (768, 12), (645, 61), (507, 138), (507, 507), (307, 399), (246, 307), (154, 230), (0, 230)],
        "plantas": [
            {"contorno": [(0, 0), (584, 0), (576, 38), (445, 138), (353, 261), (154, 292), (92, 445), (31, 461), (0, 461)], "pe": (46, 92), "peso": 0.5, "fase": 0.1, "junto": True},
            {"contorno": [(146, 599), (246, 522), (369, 530), (476, 630), (468, 707), (353, 737), (161, 722)], "pe": (315, 837), "peso": 0.4, "fase": 0.4},
            {"contorno": [(845, 599), (922, 499), (1075, 492), (1160, 584), (1152, 684), (983, 714), (852, 645)], "pe": (1025, 837), "peso": 0.4, "fase": 0.65},
            {"contorno": [(1283, 499), (1467, 492), (1467, 591), (1290, 599)], "pe": (1378, 730), "peso": 0.45, "fase": 0.2},
            {"contorno": [(1201, 627), (1336, 627), (1336, 710), (1201, 710)], "pe": (1278, 776), "peso": 0.35, "fase": 0.8},
            {"contorno": [(1452, 515), (1536, 476), (1536, 653), (1452, 633)], "pe": (1559, 722), "peso": 0.3, "fase": 0.5},
        ],
    },
    "saude_tarde": {
        "dia": "empresa_exterior_tarde",
        "ceu": [(0, 0), (1536, 0), (1536, 445), (1306, 384), (1283, 276), (1137, 138), (1044, 138), (660, 115), (614, 177), (461, 108), (307, 115), (300, 415), (154, 399), (0, 307)],
        "plantas": [
            {"contorno": [(0, 0), (553, 0), (545, 43), (330, 69), (200, 61), (92, 115), (77, 177), (0, 177)], "pe": (0, 31), "peso": 0.5, "fase": 0.1, "junto": True},
            {"contorno": [(0, 177), (77, 177), (92, 115), (200, 61), (261, 84), (300, 169), (300, 261), (230, 315), (92, 300), (0, 284)], "pe": (131, 253), "peso": 0.5, "fase": 0.4},
            {"contorno": [(1152, 23), (1275, 0), (1536, 0), (1536, 207), (1444, 238), (1229, 238), (1152, 108)], "pe": (1409, 161), "peso": 0.5, "fase": 0.65},
            {"contorno": [(412, 361), (591, 356), (596, 484), (412, 484)], "pe": (504, 473), "peso": 0.42, "fase": 0.2, "matiz": 28},
            {"contorno": [(802, 338), (1011, 332), (1011, 473), (802, 479)], "pe": (912, 461), "peso": 0.42, "fase": 0.8, "matiz": 28},
            {"contorno": [(1421, 280), (1536, 273), (1536, 445), (1425, 438)], "pe": (1498, 461), "peso": 0.35, "fase": 0.5},
            {"contorno": [(0, 315), (92, 307), (207, 369), (197, 461), (92, 479), (0, 468)], "pe": (15, 660), "peso": 0.3, "fase": 0.3},
        ],
    },
}
# O campo do campeonato, no Aterro, em quatro enquadramentos. O bondinho pintado sai da arte para andar no cabo.
_copa = {"pe": (60, 200), "peso": .40, "fase": .1}
LUGARES.update({
    "campo_chegada": {
        "dia": "../evolucao/gente/campo_chegada.webp", "noite": None,
        "ceu": [(60, 0), (1536, 0), (1536, 420), (1440, 330), (1210, 270), (1110, 390), (1000, 415), (560, 415), (500, 300), (60, 300)],
        "tapa": [[(1237, 286), (1300, 307), (1356, 325), (1356, 334), (1324, 332), (1314, 339), (1290, 339), (1288, 316), (1238, 296)]],
        "mar": [(540, 432), (1536, 432), (1536, 498), (540, 484)],
        "tronco": [[(0, 60), (70, 130), (60, 0), (110, 0), (100, 130), (170, 130), (260, 130), (420, 90), (560, 60), (700, 30), (860, 0), (900, 0), (760, 42), (600, 86), (450, 118), (330, 158), (170, 166), (110, 235), (70, 330), (60, 600), (0, 600)]],
        "plantas": [
            {**_copa, "contorno": [(60, 0), (1440, 0), (1440, 75), (1140, 140), (930, 200), (640, 245), (360, 240), (150, 180), (60, 220)]},
            {"contorno": [(70, 190), (220, 230), (290, 330), (285, 430), (70, 420)], "pe": (200, 480), "peso": .22, "fase": .4, "flor": True},
            {"contorno": [(290, 250), (480, 240), (630, 290), (625, 390), (480, 400), (290, 390)], "pe": (458, 490), "peso": .26, "fase": .7},
            {"contorno": [(620, 260), (900, 245), (905, 400), (620, 410)], "pe": (742, 490), "peso": .24, "fase": .25},
            {"contorno": [(850, 180), (1025, 180), (1025, 330), (900, 320), (850, 290)], "pe": (932, 270), "peso": .45, "fase": .55},
            {"contorno": [(940, 335), (1038, 335), (1038, 420), (940, 420)], "pe": (988, 385), "peso": .34, "fase": .8},
            {"contorno": [(1445, 215), (1536, 215), (1536, 400), (1445, 385)], "pe": (1536, 480), "peso": .30, "fase": .15},
        ],
    },
    "campo_beira": {
        "dia": "../evolucao/gente/campo_beira.webp", "noite": None,
        "ceu": [(200, 0), (1536, 0), (1536, 420), (1420, 340), (1180, 285), (1080, 420), (960, 430), (560, 430), (540, 260), (200, 200)],
        "tapa": [[(1196, 300), (1300, 326), (1370, 343), (1370, 351), (1306, 342), (1312, 356), (1330, 364), (1300, 357), (1286, 357), (1284, 342), (1206, 312)]],
        "mar": [(600, 455), (1536, 460), (1536, 496), (600, 490)],
        "tronco": [[(60, 0), (330, 0), (330, 60), (470, 55), (700, 20), (760, 0), (800, 0), (640, 60), (440, 98), (300, 120), (220, 190), (150, 300), (120, 450), (120, 700), (0, 700), (0, 200)]],
        "plantas": [
            {**_copa, "pe": (200, 120), "contorno": [(280, 0), (1390, 0), (1390, 95), (1150, 130), (920, 200), (560, 270), (300, 190)]},
            {"contorno": [(165, 190), (400, 200), (420, 330), (420, 400), (130, 440), (130, 330)], "pe": (120, 480), "peso": .26, "fase": .35, "flor": True},
            {"contorno": [(380, 265), (610, 265), (605, 390), (430, 400)], "pe": (512, 490), "peso": .24, "fase": .7},
            {"contorno": [(605, 320), (780, 318), (790, 420), (605, 420)], "pe": (705, 490), "peso": .24, "fase": .2},
            {"contorno": [(765, 315), (855, 315), (855, 410), (765, 410)], "pe": (812, 365), "peso": .34, "fase": .5},
            {"contorno": [(800, 200), (975, 200), (975, 350), (860, 330), (800, 310)], "pe": (890, 285), "peso": .45, "fase": .85},
            {"contorno": [(900, 362), (990, 362), (990, 430), (900, 430)], "pe": (946, 400), "peso": .32, "fase": .1},
        ],
    },
    "campo_gol": {
        "dia": "../evolucao/gente/campo_gol.webp", "noite": None,
        "ceu": [(0, 0), (1536, 0), (1536, 250), (1400, 215), (1170, 150), (1050, 275), (800, 290), (560, 305), (330, 350), (0, 360)],
        "tapa": [[(1207, 176), (1320, 211), (1392, 230), (1388, 236), (1330, 222), (1332, 236), (1352, 243), (1332, 244), (1326, 241), (1308, 241), (1306, 218), (1212, 188)]],
        "mar": [(0, 394), (1536, 394), (1536, 520), (0, 500)],
        "plantas": [
            {"contorno": [(0, 50), (190, 55), (350, 190), (345, 260), (150, 290), (0, 280)], "pe": (146, 430), "peso": .30, "fase": .1},
            {"contorno": [(0, 265), (140, 280), (140, 400), (0, 400)], "pe": (52, 480), "peso": .22, "fase": .45, "flor": True},
            {"contorno": [(150, 300), (310, 310), (310, 410), (150, 410)], "pe": (212, 470), "peso": .24, "fase": .7},
            {"contorno": [(305, 10), (565, 10), (565, 225), (460, 200), (305, 190)], "pe": (432, 130), "peso": .45, "fase": .3},
            {"contorno": [(440, 215), (590, 215), (590, 300), (480, 315), (440, 315)], "pe": (510, 275), "peso": .36, "fase": .8},
        ],
    },
    "campo_mar": {
        "dia": "../evolucao/gente/campo_mar.webp", "noite": None, "rosada": True,
        "ceu": [(0, 0), (1536, 0), (1536, 400), (1400, 345), (1160, 290), (1060, 440), (900, 465), (0, 470)],
        "tapa": [[(1187, 302), (1292, 337), (1372, 361), (1370, 369), (1305, 348), (1302, 366), (1332, 380), (1296, 369), (1280, 369), (1278, 345), (1192, 314)]],
        "mar": [(260, 502), (1536, 502), (1536, 712), (0, 712), (0, 524), (260, 524)], "dourado": True,
        "tronco": [[(0, 110), (100, 0), (200, 0), (110, 78), (300, 90), (520, 140), (600, 175), (590, 185), (420, 140), (250, 110), (90, 120), (0, 140)]],
        "plantas": [
            {"contorno": [(0, 0), (740, 0), (740, 130), (610, 240), (330, 300), (0, 310)], "pe": (30, 90), "peso": .42, "fase": .1, "flor": True},
            {"contorno": [(780, 0), (870, 0), (870, 40), (780, 40)], "pe": (825, -30), "peso": .30, "fase": .5},
        ],
    },
    # O jardim de Joice, também nublado, na semana de chuva. As folhas de lá de fora ficam atrás do muro.
    "jardim": {
        "dia": "../favores/bg/jardim_joice", "noite": "../favores/bg/jardim_joice_noite",
        "irmaos": {"jardim_chuva": "../favores/bg/jardim_joice_chuva.webp"},
        "ceu": [(1209, 0), (1536, 0), (1536, 200), (1400, 225), (1290, 250), (1209, 250)],
        "tronco": [[(0, 0), (30, 90), (70, 0), (330, 0), (230, 90), (300, 95), (440, 20), (470, 0), (500, 0), (440, 50), (300, 120), (150, 165), (70, 220), (40, 420), (30, 760), (0, 760)]],
        "plantas": [
            {"contorno": [(60, 0), (820, 0), (880, 20), (875, 110), (825, 180), (720, 215), (640, 200), (530, 200), (500, 180), (404, 180), (340, 190), (230, 140), (130, 60)], "pe": (150, 60), "peso": .40, "fase": .1, "matiz": 22},
            {"contorno": [(1335, 0), (1536, 0), (1536, 215), (1335, 125)], "pe": (1560, 30), "peso": .45, "fase": .45},
            {"contorno": [(740, 400), (765, 362), (878, 362), (880, 400), (927, 410), (927, 454), (947, 470), (945, 510), (890, 560), (715, 550), (702, 470), (720, 448), (738, 444)], "pe": (825, 565), "peso": .22, "fase": .7},
            {"contorno": [(880, 530), (1055, 530), (1055, 645), (880, 645)], "pe": (965, 650), "peso": .12, "fase": .3, "flor": True},
            {"contorno": [(1025, 472), (1265, 480), (1265, 620), (1025, 590)], "pe": (1110, 620), "peso": .14, "fase": .55},
            {"contorno": [(0, 660), (190, 660), (190, 880), (0, 895)], "pe": (80, 890), "peso": .18, "fase": .85, "flor": True},
            {"contorno": [(1450, 610), (1536, 610), (1536, 790), (1450, 790)], "pe": (1536, 800), "peso": .18, "fase": .2},
        ],
    },
    "feira": {
        "dia": "../favores/bg/praca_feira", "noite": "../favores/bg/praca_feira_noite",
        "ceu": [(440, 0), (1536, 0), (1536, 240), (1330, 250), (1040, 270), (1000, 330), (680, 335), (600, 290), (440, 200)],
        "tronco": [[(0, 400), (60, 280), (30, 200), (80, 245), (130, 190), (250, 100), (330, 60), (400, 0), (430, 0), (400, 50), (520, 36), (520, 52), (390, 92), (270, 160), (180, 215), (110, 330), (60, 490), (0, 490)],
            [(1018, 150), (1050, 150), (1054, 510), (1016, 510)], [(1108, 95), (1146, 95), (1160, 585), (1095, 585)], [(1268, 0), (1324, 0), (1350, 605), (1258, 605)],
            [(930, 215), (954, 215), (958, 495), (930, 495)], [(884, 262), (904, 262), (906, 495), (884, 495)], [(1030, 262), (1290, 225), (1290, 350), (1030, 350)]],
        "plantas": [
            {"contorno": [(0, 0), (830, 0), (775, 70), (690, 200), (510, 150), (380, 110), (270, 200), (200, 190), (60, 210), (0, 330)], "pe": (90, 280), "peso": .40, "fase": .1, "flor": True, "matiz": 15},
            {"contorno": [(280, 130), (450, 130), (640, 250), (630, 340), (450, 345), (300, 250)], "pe": (476, 460), "peso": .22, "fase": .7, "matiz": 15},
            {"contorno": [(765, 90), (900, 90), (1000, 200), (1000, 330), (765, 350)], "pe": (890, 260), "peso": .35, "fase": .3, "matiz": 15},
            {"contorno": [(840, 0), (1060, 0), (1040, 130), (1120, 260), (1000, 260), (890, 180), (840, 80)], "pe": (1035, 140), "peso": .40, "fase": .55, "matiz": 15},
            {"contorno": [(1060, 0), (1230, 0), (1230, 215), (1120, 120), (1050, 130)], "pe": (1128, 80), "peso": .40, "fase": .8, "matiz": 15},
            {"contorno": [(1160, 0), (1500, 0), (1500, 130), (1236, 80)], "pe": (1298, -20), "peso": .45, "fase": .2, "matiz": 15},
            {"contorno": [(1330, 150), (1536, 145), (1536, 390), (1330, 385)], "pe": (1515, 520), "peso": .30, "fase": .45, "flor": True},
        ],
    },
    "terraco": {
        "dia": "../evolucao/interiores/startup_terraco_dia", "noite": None,
        "irmaos": {"terraco_poente": "../evolucao/interiores/startup_terraco_poente.webp"},
        "ceu": [(400, 0), (1536, 0), (1536, 380), (1400, 320), (1115, 262), (1010, 410), (900, 425), (780, 385), (520, 430), (400, 470), (340, 200)],
        # Os dois varais de lâmpadas: entre eles, só o azul é céu.
        "tronco": [[(256, 110), (700, 130), (1100, 60), (1536, -60), (1536, 40), (1100, 110), (700, 170), (430, 180), (256, 175)],
            [(290, 185), (560, 230), (900, 225), (1250, 165), (1536, 85), (1536, 160), (1250, 215), (900, 275), (560, 285), (290, 250)], [(1500, 85), (1536, 85), (1536, 540), (1500, 540)]],
        "tapa": [[(1140, 283), (1210, 312), (1312, 343), (1318, 349), (1294, 357), (1210, 331), (1146, 295)]],
        "mar": [(395, 497), (1505, 500), (1500, 540), (1405, 598), (640, 598), (640, 540), (395, 540)],
        "plantas": [
            {"contorno": [(0, 0), (190, 0), (260, 80), (240, 190), (60, 320), (0, 310)], "pe": (60, -20), "peso": .25, "fase": .1, "flor": True},
            {"contorno": [(300, 0), (600, 0), (560, 50), (440, 110), (380, 60)], "pe": (440, -30), "peso": .40, "fase": .4},
            {"contorno": [(335, 130), (400, 210), (530, 250), (530, 370), (490, 450), (330, 480)], "pe": (360, 470), "peso": .30, "fase": .7},
            {"contorno": [(0, 340), (175, 370), (175, 500), (140, 560), (0, 615)], "pe": (40, 620), "peso": .28, "fase": .2},
            {"contorno": [(272, 480), (395, 480), (395, 598), (272, 598)], "pe": (335, 605), "peso": .24, "fase": .5},
            {"contorno": [(718, 440), (865, 440), (865, 585), (718, 585)], "pe": (790, 590), "peso": .28, "fase": .85},
            {"contorno": [(0, 710), (175, 720), (175, 900), (60, 945), (0, 920)], "pe": (40, 930), "peso": .16, "fase": .3},
            {"contorno": [(1295, 580), (1410, 580), (1410, 690), (1295, 690)], "pe": (1350, 695), "peso": .20, "fase": .6},
            {"contorno": [(1425, 530), (1536, 530), (1536, 670), (1425, 660)], "pe": (1490, 675), "peso": .22, "fase": .15, "flor": True},
        ],
    },
    "copa": {
        "dia": "../favores/bg/copa_aterro_dia", "noite": "../favores/bg/copa_aterro_noite",
        "ceu": [(0, 125), (176, 220), (176, 380), (250, 250), (400, 285), (1150, 280), (1200, 290), (1285, 240), (1285, 440), (1362, 230), (1536, 130), (1536, 430), (1000, 440), (830, 440), (640, 400), (256, 400), (0, 400)],
        "tronco": [[(176, 180), (256, 180), (256, 700), (176, 700)], [(355, 285), (403, 285), (403, 450), (355, 450)], [(1150, 285), (1200, 285), (1200, 450), (1150, 450)], [(1284, 180), (1362, 180), (1362, 710), (1284, 710)]],
        "plantas": [
            {"contorno": [(0, 150), (175, 215), (175, 385), (70, 385), (0, 350)], "pe": (55, 300), "peso": .40, "fase": .1},
            {"contorno": [(318, 285), (355, 285), (355, 375), (318, 375)], "pe": (450, 340), "peso": .35, "fase": .6},
            {"contorno": [(403, 284), (515, 284), (510, 400), (403, 400)], "pe": (450, 345), "peso": .38, "fase": .6},
            {"contorno": [(497, 284), (630, 284), (630, 420), (497, 415)], "pe": (540, 350), "peso": .38, "fase": .3},
            {"contorno": [(555, 405), (692, 405), (692, 500), (555, 500)], "pe": (622, 545), "peso": .22, "fase": .8, "flor": True},
            {"contorno": [(630, 322), (820, 322), (820, 480), (690, 480), (630, 430)], "pe": (722, 545), "peso": .24, "fase": .45},
            {"contorno": [(890, 378), (1000, 378), (1000, 465), (890, 465)], "pe": (942, 420), "peso": .36, "fase": .15},
            {"contorno": [(1362, 160), (1536, 160), (1536, 370), (1362, 370)], "pe": (1437, 275), "peso": .40, "fase": .7},
        ],
    },
})
# À tarde é o mesmo prédio, com as folhas noutra posição e as nuvens rosadas do casarão.
LUGARES["casarao_tarde"] = {**LUGARES["casarao"], "dia": "casarao_exterior_tarde", "noite": None, "rosada": True}
# O abrigo do Aterro é o mesmo desenho da copa, depois da chuva. As nuvens carregadas ficam as da arte.
LUGARES["abrigo"] = {**LUGARES["copa"], "dia": "../favores/bg/aterro_abrigo", "noite": "../favores/bg/aterro_abrigo_noite", "ceu_parado": True,
    "irmaos": {"abrigo_exposicao": "../favores/bg/aterro_abrigo_exposicao.png"},
    "tronco": LUGARES["copa"]["tronco"] + [[(248, 440), (520, 440), (520, 700), (248, 700)], [(1024, 440), (1292, 440), (1292, 715), (1024, 715)]]}
for _nome in ("praca", "orla", "aterro"):
    LUGARES[_nome + "_tarde"] = {**LUGARES[_nome], "dia": LUGARES[_nome]["dia"].rsplit("_", 1)[0] + "_tarde", "noite": None, "rosada": True}
LUGARES["orla_tarde"]["nuvens"] = [[(610, 355), (700, 355), (700, 385), (610, 385)]]
LUGARES["instituto_tarde"] = {**LUGARES["instituto"], "dia": "fachada_instituto_tarde", "noite": None, "rosada": True}


def le(nome):
    return cv2.imread(str(RAIZ / "game/images/bg" / (nome if "." in nome.rsplit("/", 1)[-1] else nome + ".png")))


def area(pontos):
    m = np.zeros((A, L), np.uint8)
    cv2.fillPoly(m, [np.array(pontos, np.int32)], 255)
    return m


def macia(m, raio=1.1):
    return cv2.GaussianBlur(m, (0, 0), raio)


def ceu(arte, contorno, so_azul=(), rosada=False, nuvens=()):
    """Azul, ou claro sem cor: nuvem. Só o que fica ligado ao azul."""
    h, s, v = cv2.split(cv2.cvtColor(arte, cv2.COLOR_BGR2HSV))
    b, g, r = (c.astype(int) for c in cv2.split(arte))
    azul = (h > 92) & (h < 125) & (s > 28) & (v > 200) & (b > r + 14)
    nuvem = (s < 60) & (v > 205) & (b >= r - 4)
    if rosada:
        nuvem |= (s < 90) & (v > 170) & (b > r - 70)
    for pontos in so_azul:
        nuvem &= area(pontos) == 0
    # O contorno só diz onde começar: dali o céu vai pelo azul até encostar no telhado,
    # senão a nuvem acaba numa linha reta antes do prédio.
    perto = cv2.dilate(area(contorno), np.ones((181, 181), np.uint8)) > 0
    m = ((azul & (b > r + 24) & perto) | ((azul | nuvem) & (area(contorno) > 0))).astype(np.uint8)
    n, rotulos = cv2.connectedComponents(m)
    com_azul = np.bincount(rotulos[azul & (area(contorno) > 0)], minlength=n) > 12
    com_azul[0] = False
    m = com_azul[rotulos].astype(np.uint8)
    # Ponta de nuvem mais rosada que azul: ilha clara, pequena e cercada de céu.
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats(1 - m)
    for i in np.nonzero(dados[:, cv2.CC_STAT_AREA] < 900)[0]:
        ilha = rotulos == i
        if np.median(v[ilha]) > 165 and np.median(s[ilha]) < 90 and np.median(g[ilha] - np.maximum(r, b)[ilha]) <= 0:
            m[ilha] = 1
    # A que encosta no morro não é ilha: vem marcada.
    for pontos in nuvens:
        m[(area(pontos) > 0) & (v > 165) & (s < 90) & (g <= np.maximum(r, b))] = 1
    return m * 255


def folhagem(arte, planta, m_ceu, tronco):
    dentro = (area(planta["contorno"]) > 0) & (tronco == 0)
    h, s, v = cv2.split(cv2.cvtColor(arte, cv2.COLOR_BGR2HSV))
    b, g, r = (c.astype(int) for c in cv2.split(arte))
    cor = (h > planta.get("matiz", 19)) & (h < planta.get("matiz_fim", 92)) & (s > 62) & (g > b + 12)
    if planta.get("sombra"):
        cor |= (h > 34) & (h < 108) & (s > 40) & (v < 175)
    if planta.get("flor"):
        cor |= ((h > 145) | (h < 9)) & (s > 45) & (v > 110) & (r > g + 25)
    m = (cor & dentro & (m_ceu == 0)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    # Casca com manchas verdes não é folha, e galho fino no meio da copa vai com ela.
    fixo = np.where((m == 0) & (m_ceu == 0), 255, 0).astype(np.uint8)
    copa = macia(m, 5).astype(float) / np.maximum(1, macia(m, 5).astype(float) + macia(fixo, 5))
    m = np.where(((m > 0) & (copa > .35)) | ((fixo > 0) & dentro & (copa > .75)), 255, 0).astype(np.uint8)
    # O contorno escuro da folha faz parte dela.
    m = cv2.dilate(m, np.ones((3, 3), np.uint8)) & np.where(dentro & (m_ceu == 0), 255, 0).astype(np.uint8)
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats(m)
    grande = dados[:, cv2.CC_STAT_AREA] > 60
    grande[0] = False
    return grande[rotulos].astype(np.uint8) * 255


def sem_planta(arte, m):
    """Pinta por trás em meio tamanho: só aparece uma beirada, enquanto a folha se afasta."""
    p = cv2.resize(arte, (L // 2, A // 2), interpolation=cv2.INTER_AREA)
    k = cv2.dilate(cv2.resize(m, (L // 2, A // 2), interpolation=cv2.INTER_AREA), np.ones((5, 5), np.uint8))
    p = cv2.inpaint(p, (k > 20).astype(np.uint8), 5, cv2.INPAINT_TELEA)
    # Longe das plantas ninguém lê esta imagem: um cinza liso pesa pouco.
    perto = macia(cv2.dilate(m, np.ones((21, 21), np.uint8)), 4)[..., None] / 255
    return (cv2.resize(p, (L, A), interpolation=cv2.INTER_CUBIC) * perto + 110 * (1 - perto)).astype(np.uint8)


def sem_nuvem(arte, m):
    """Um degradê liso com as cores do céu, sem as nuvens pintadas."""
    y, x = np.nonzero(cv2.erode(m, np.ones((5, 5), np.uint8)))
    cor = arte[y, x].astype(float)
    # Fica com a parte mais azul de cada faixa de altura.
    vale = np.zeros(len(y), bool)
    for faixa in range(0, A, 32):
        i = np.nonzero((y >= faixa) & (y < faixa + 32))[0]
        if len(i):
            claro = cor[i].sum(1)
            vale[i[claro <= np.percentile(claro, 45)]] = True
    X = lambda x, y: np.stack([np.ones_like(x), x, y], 1)
    conta = np.linalg.lstsq(X(x[vale] / L, y[vale] / A), cor[vale], rcond=None)[0]
    gy, gx = np.mgrid[0:32, 0:48]
    gy = np.minimum(gy / 31, np.percentile(y, 97) / A)
    return np.clip(X((gx / 47).ravel(), gy.ravel()) @ conta, 0, 255).reshape(32, 48, 3).astype(np.uint8)


def suave(peso, planta, passo=8):
    """O peso não dá degrau dentro da planta: degrau dobra a folha."""
    p = np.where(planta, peso, 1000.)
    cone = [(dy, dx, passo * np.hypot(dy, dx)) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx]
    for _ in range(40):
        q = np.pad(p, 1, constant_values=1000.)
        p = np.minimum.reduce([p] + [q[1 + dy:q.shape[0] - 1 + dy, 1 + dx:q.shape[1] - 1 + dx] + c for dy, dx, c in cone])
    return np.where(peso > 0, np.minimum(peso, p), 0)


def grava(nome, r, g, b, perda=None):
    opcoes = [cv2.IMWRITE_WEBP_QUALITY, 101 if perda is None else perda]
    alvo = DESTINO / ("mov_%s.webp" % nome)
    alvo.write_bytes(cv2.imencode(".webp", cv2.merge([b, g, r]), opcoes)[1].tobytes())
    print(alvo.name, alvo.stat().st_size)
    # Lugar sem esta camada usa o arquivo comum (RW_AMBIENTES_SEM, em game/data/movimento_ambientes.rpy).
    comum = DESTINO / ("mov_sem_%s.webp" % nome.rsplit("_", 1)[-1])
    if comum.exists() and comum.read_bytes() == alvo.read_bytes():
        alvo.unlink()


def do_cafe():
    """Vidro e toldo do esboço da rodada 5, que usa a arte a 1600 de largura, a partir da linha 80."""
    texto = (RAIZ / "docs/evolucao-2026-12-28/prototipos/vivo5/cafe.js").read_text(encoding="utf-8")
    dados = re.search(r'"M":"data:image/webp;base64,([A-Za-z0-9+/=]+)"', texto).group(1)
    m = cv2.imdecode(np.frombuffer(base64.b64decode(dados), np.uint8), 1)
    inteira = np.zeros((A, L, 3), np.uint8)
    inteira[80:944] = cv2.resize(m, (L, 864), interpolation=cv2.INTER_AREA)
    return inteira[..., 2], inteira[..., 1]


def lugar(nome):
    regra = LUGARES[nome]
    dia = le(regra["dia"])
    zero = np.zeros((A, L), np.uint8)
    m_ceu = ceu(dia, regra["ceu"], regra.get("so_azul", ()), regra.get("rosada"), regra.get("nuvens", ()))
    if "morro" in regra:
        m_ceu[area(regra["morro"]) > 0] = 0
    tronco = np.maximum.reduce([area(t) for t in regra.get("tronco", ())] or [zero])
    # Tronco claro ao sol passa por nuvem: ali só o azul é céu.
    m_ceu[(tronco > 0) & (dia[..., 0].astype(int) < dia[..., 2].astype(int) + 24)] = 0
    for pontos in regra.get("tapa", ()):
        m_ceu[area(pontos) > 0] = 255
    verde = folhagem(dia, {"contorno": [(0, 0), (L, 0), (L, A), (0, A)], "flor": True}, m_ceu, zero)
    mascaras = [folhagem(dia, p, m_ceu, tronco) for p in regra["plantas"]]
    longe, junto = zero.copy(), zero.copy()
    peso, fase, dona = np.zeros((A, L)), np.zeros((A, L)), np.full((A, L), 1e9)
    y, x = np.mgrid[0:A, 0:L]
    for p, m in zip(regra["plantas"], mascaras):
        alvo = junto if p.get("junto") else longe
        np.maximum(alvo, m, out=alvo)
        # O peso passa do contorno, para a folha poder sair dele. Entre duas plantas, vale a mais perto.
        d = cv2.distanceTransform(255 - m, cv2.DIST_L2, 5)
        dist = np.hypot(x - p["pe"][0], y - p["pe"][1])
        ponta = dist[m > 0].max()
        # Onde o contorno corta uma planta pelo meio, os dois lados têm de estar parados.
        corte = m & cv2.dilate(np.where(area(p["contorno"]) > 0, 0, verde).astype(np.uint8), np.ones((5, 5), np.uint8))
        solta = np.clip(cv2.distanceTransform(255 - corte, cv2.DIST_L2, 5) / 30, 0, 1)
        meu = d < np.minimum(dona, 26)
        peso = np.where(meu, p["peso"] * np.clip(dist / ponta, 0, 1.05) * np.clip((26 - d) / 12, 0, 1) * solta, peso)
        # A fase corre um pouco dentro da copa, para os galhos não irem todos juntos.
        fase = np.where(d < dona, p["fase"] + .12 * np.sin(x * .011) * np.sin(y * .013 + p["fase"] * 9), fase)
        dona = np.minimum(dona, d)
    pequeno = lambda m, modo=cv2.INTER_AREA: cv2.resize(m, (L // 4, A // 4), interpolation=modo)
    toda = cv2.max(longe, junto)
    # Atrás de folha contra o céu há céu.
    # A beirada escura entre a folha e o céu também; tronco ou folha que ficou parada, não.
    um = np.ones((5, 5), np.uint8)
    parado = np.where((toda == 0) & (m_ceu == 0), 255, 0).astype(np.uint8)
    largo = cv2.dilate(cv2.morphologyEx(parado, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)) | (verde & parado), um)
    beira = toda | (cv2.dilate(toda, um) & cv2.dilate(m_ceu, um) & ~largo)
    longe_de = lambda m: cv2.distanceTransform(255 - m, cv2.DIST_L2, 5)
    # Encostada no tronco ou em folha parada, o que aparece atrás é o vizinho pintado, não um risco de céu.
    perto_do_ceu = np.where(longe_de(m_ceu) < np.minimum(20, longe_de(largo)), beira & area(regra["ceu"]), 0).astype(np.uint8)
    azul = cv2.max(m_ceu, perto_do_ceu)
    grava(nome + "_camadas", macia(longe), zero if regra.get("ceu_parado") else macia(azul, .9), macia(junto))
    p8 = np.round(suave(pequeno(peso) * 255, pequeno(toda) > 100)).astype(np.uint8)
    f8 = np.round(np.clip(pequeno(cv2.GaussianBlur(fase, (0, 0), 10)), 0, .92) * 255).astype(np.uint8)
    grava(nome + "_vento", p8, f8, pequeno(cv2.dilate(toda, np.ones((5, 5), np.uint8))))
    arvore, poste = zero, zero
    if "perto" in regra:
        arvore = np.maximum.reduce([area(regra["plantas"][0]["contorno"]), area(regra["tronco"][0])] + [area(c) for c in regra["perto"][0]])
        arvore[m_ceu > 0] = 0
        poste = np.maximum.reduce([area(c) for c in regra["perto"][1]])
        poste[m_ceu > 0] = 0
    for hora, arte in (("_dia", dia), ("_noite", le(regra["noite"]))) if regra.get("noite") else (("" if nome.endswith("_tarde") else "_dia", dia),):
        fundo = sem_planta(arte, toda)
        if "perto" in regra:
            # Atrás da folha fica como estava; o tronco e o poste ganham o que há atrás deles.
            so = cv2.dilate(cv2.max(arvore, poste), np.ones((9, 9), np.uint8))
            novo = sem_planta(arte, cv2.max(toda, so))
            folha = macia(cv2.dilate(toda, np.ones((5, 5), np.uint8)), 1)[..., None] / 255
            fundo = np.where(cv2.max(so, toda)[..., None] > 0, fundo * folha + novo * (1 - folha), fundo).astype(np.uint8)
        b, g, r = cv2.split(fundo)
        grava("%s_tras%s" % (nome, hora), r, g, b, 82)
        b, g, r = cv2.split(sem_nuvem(arte, m_ceu))
        grava("%s_ceu%s" % (nome, hora), r, g, b)
    for irmao, caminho in regra.get("irmaos", {}).items():
        arte = le(caminho)
        b, g, r = cv2.split(sem_planta(arte, toda))
        grava(irmao + "_tras_dia", r, g, b, 82)
        b, g, r = cv2.split(sem_nuvem(arte, m_ceu))
        grava(irmao + "_ceu_dia", r, g, b)
    meio = lambda m: cv2.resize(m, (L // 2, A // 2), interpolation=cv2.INTER_AREA)
    vidro, toldo = do_cafe() if nome == "cafe" else (zero, zero)
    if "mar" in regra:
        h, s, v = cv2.split(cv2.cvtColor(dia, cv2.COLOR_BGR2HSV))
        vidro = np.where((h > 82) & (h < 120) & (s > 50) & (v > 105) | bool(regra.get("dourado")), 255, 0).astype(np.uint8) & area(regra["mar"])
        # Reflexo claro e deitado também é água. Poste e tronco, em pé, continuam de fora.
        vidro = cv2.morphologyEx(vidro, cv2.MORPH_CLOSE, np.ones((9, 1), np.uint8))
    # O toldo ondula: a fase corre ao longo dele, uma volta só.
    onda = np.round(np.tile(np.linspace(.04, .90, L), (A, 1)) * 255).astype(np.uint8)
    balanco = toldo * .16
    for (x0, y0), (x1, y1) in regra.get("panos", ()):
        pano = np.where((x > x0) & (x < x1) & (y > y0) & (y < y1), (y - y0) / (y1 - y0), 0.)
        balanco = np.maximum(balanco, cv2.GaussianBlur(pano, (0, 0), 3) * 50)
        onda[y0 - 12:y1 + 12, x0 - 12:x1 + 12] = 247
    grava(nome + "_longe", meio(balanco.astype(np.uint8)), meio(onda), np.full((A // 2, L // 2), 255, np.uint8))
    if not nome.endswith("_tarde"):
        grava(nome + "_luzes", meio(vidro), meio(macia(arvore)), meio(macia(poste)), None if "perto" in regra else 90)


def jardim_nublado():
    """O jardim na semana de chuva: o traço da noite, que não tem mancha de sol, com a cor do dia, e o céu fechado."""
    dia, noite = [le("../favores/bg/jardim_joice" + n).astype(np.float32) for n in ("", "_noite")]
    regra = LUGARES["jardim"]
    m_ceu = ceu(dia.astype(np.uint8), regra["ceu"])
    tronco = np.maximum.reduce([area(t) for t in regra["tronco"]])
    folha = np.maximum.reduce([folhagem(dia.astype(np.uint8), p, m_ceu, tronco) for p in regra["plantas"]])
    # Morro e folhas ficam os do dia.
    fora = area([(1207, 0), (1536, 0), (1536, 416), (1484, 420), (1480, 432), (1207, 436), (1207, 215), (1180, 195), (1272, 158), (1207, 118)])
    fora = np.maximum(macia(folha, 1.5), macia(fora, 1.2))[..., None] / np.float32(255)
    peso = np.maximum(macia((1 - fora)[..., 0], 38)[..., None], .02)
    media = lambda a: macia(a * (1 - fora), 38) / peso
    a = np.clip(noite * np.clip(media(dia) / np.maximum(media(noite), 4), .3, 9), 0, 255) * (1 - fora) + dia * fora
    nublado = np.array([214., 206., 198.]) + (dia.mean(2, keepdims=True) - 200) * .35
    m = macia(m_ceu, .9)[..., None] / 255.
    a = a * (1 - m) + nublado * m
    # A cor que o jogo dava por cima da arte do dia.
    a = a / 255 - .1
    cinza = (a * np.array([.0722, .7152, .2126])).sum(2, keepdims=True)
    a = (cinza + (a - cinza) * .7) * np.array([0xdc, 0xd2, 0xc4])
    cv2.imwrite(str(RAIZ / "game/images/favores/bg/jardim_joice_chuva.webp"), np.clip(a, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 93])


if __name__ == "__main__":
    if "jardim" in sys.argv[1:]:
        jardim_nublado()
    for nome in sys.argv[1:]:
        lugar(nome)
