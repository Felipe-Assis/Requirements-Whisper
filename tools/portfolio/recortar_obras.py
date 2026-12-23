"""Recorta só o desenho das fotos dos trabalhos de Joice e grava o que o jogo usa.

  python tools/portfolio/recortar_obras.py <pasta das fotos> <pasta de saída>

As fotos ficam fora do repositório. A ferramenta corrige perspectiva e luz, tira o que o aplicativo
pôs por cima da foto e não redesenha nada da obra.
"""
import os
import sys

import cv2
import numpy as np

# quad: cantos do papel na foto (TL, TR, BR, BL). limpar: retângulos (x0, y0, x1, y1, modo); "traco" apaga só as letras
# claras finas que passam sobre o desenho, "bloco" troca a área lisa inteira. luz: quanto da sombra da foto sai (0 a 1).
OBRAS = {
    "moda_colete": dict(foto="1png.png", quad=((40, 168), (1030, 168), (1030, 1748), (3, 1748)), luz=.95, ajuste=(29, 5), cinza=True,
                        limpar=((595, 250, 930, 358, "bloco"),)),
    "moda_jaqueta": dict(foto="2.png", quad=((20, 172), (1074, 172), (1074, 1856), (20, 1856)), luz=.75, cinza=True,
                         limpar=((40, 60, 122, 140, "bloco"), (672, 124, 924, 214, "bloco"), (890, 1755, 1074, 1856, "bloco"),
                                 (75, 1795, 372, 1852, "bloco"), (40, 1768, 890, 1856, "traco"))),
    "bruxa_lua": dict(foto="3.png", quad=((32, 104), (1084, 104), (1084, 1620), (32, 1620)), luz=.90, ajuste=(33, 7), cinza=True,
                      limpar=((52, 72, 128, 150, "bloco"), (862, 88, 1045, 135, "bloco"), (130, 100, 850, 150, "traco"))),
    "cerejas_processo": dict(foto="4.png", quad=((30, 172), (1084, 172), (1084, 1690), (30, 1690)), luz=.55,
                             limpar=((135, 1425, 458, 1485, "bloco"),)),
    "cerejas": dict(foto="5.png", quad=((36, 193), (1082, 193), (1068, 1806), (46, 1806)), luz=.0,
                    limpar=((770, 1660, 960, 1770, "bloco"), (40, 1785, 890, 1806, "traco"))),
    "tulipas_processo": dict(foto="6.png", quad=((30, 178), (1084, 178), (1084, 1700), (30, 1700)), luz=.45, limpar=()),
    "tulipas": dict(foto="7.png", quad=((40, 290), (1074, 290), (1074, 1904), (22, 1904)), luz=.0,
                    limpar=((44, 252, 120, 334, "bloco"), (850, 255, 1040, 325, "bloco"), (124, 294, 420, 334, "traco"))),
    "girassol": dict(foto="8.png", quad=((40, 398), (1036, 384), (1070, 1886), (18, 1890)), luz=.0, limpar=()),
    "cogumelos": dict(foto="9.png", quad=((30, 408), (1062, 410), (1076, 1916), (22, 1916)), luz=.0, limpar=()),
}
# Fotos como saíram do celular, para a mesa de digitalização: só o recorte, sem corrigir.
FOTOS = {"girassol_foto": ("8.png", (16, 332, 1070, 1918)), "cogumelos_foto": ("9.png", (22, 330, 1076, 1918)),
         "moda_foto": ("1png.png", (3, 168, 1030, 1748))}
LADO = 1500
# Partes da bruxa que podem receber cor, em pontos do recorte de 1041 x 1500.
PARTES = {
    "chapeu": [[(250, 200), (420, 190), (420, 160), (430, 130), (455, 90), (480, 60), (540, 30), (600, 5), (640, 15), (700, 60), (732, 115),
                (715, 145), (675, 160), (645, 140), (640, 120), (660, 110), (672, 118), (665, 98), (615, 85), (602, 110), (600, 150), (615, 198),
                (660, 220), (745, 252), (700, 270), (655, 278), (640, 260), (560, 252), (460, 264), (400, 240), (345, 238), (340, 255), (285, 230)]],
    "lua": [[(275, 232), (200, 270), (140, 325), (85, 390), (50, 455), (30, 520), (23, 590), (25, 650), (40, 715), (60, 760), (90, 805),
             (130, 860), (180, 915), (240, 955), (300, 973), (312, 935), (290, 905), (245, 870), (222, 825), (222, 795), (260, 770), (330, 755),
             (300, 740), (270, 712), (210, 672), (110, 615), (130, 590), (155, 592), (215, 640), (275, 665), (320, 703), (365, 738), (368, 702),
             (335, 680), (300, 610), (270, 500), (262, 470), (225, 455), (195, 410), (185, 380), (195, 373), (225, 380), (270, 415), (272, 390),
             (285, 380), (275, 350), (280, 330), (305, 300), (320, 270), (340, 254)],
            [(745, 253), (800, 285), (860, 335), (905, 390), (940, 460), (960, 540), (972, 620), (972, 690), (965, 750), (945, 800), (905, 860),
             (800, 828), (740, 828), (702, 795), (702, 700), (690, 640), (695, 665), (715, 660), (715, 607), (745, 602), (750, 580), (722, 560),
             (735, 520), (722, 494), (755, 494), (764, 455), (722, 440), (738, 420), (738, 385), (704, 330), (662, 300), (660, 280)]],
    "roupa": [[(335, 510), (355, 492), (440, 535), (530, 505), (555, 520), (560, 560), (590, 600), (560, 640), (560, 680), (470, 712), (445, 700),
               (415, 640), (395, 580), (345, 555), (335, 530)],
              [(470, 712), (560, 680), (625, 690), (650, 740), (655, 860), (640, 885), (600, 825), (540, 797), (500, 768), (455, 742)],
              [(702, 800), (800, 830), (900, 868), (850, 920), (780, 945), (702, 890)],
              [(185, 380), (225, 380), (270, 415), (272, 385), (285, 385), (285, 450), (335, 560), (385, 600), (390, 640), (375, 700), (335, 680),
               (300, 610), (265, 470), (225, 455), (195, 410)],
              [(590, 605), (655, 580), (700, 690), (700, 880), (740, 950), (795, 980), (780, 985), (690, 985), (665, 950), (655, 800), (640, 730),
               (600, 640)]],
}


def limpar(img, areas):
    rng = np.random.default_rng(7)
    for x0, y0, x1, y1, modo in areas:
        mascara = np.zeros(img.shape[:2], np.uint8)
        if modo == "bloco":
            mascara[y0:y1, x0:x1] = 255
        else:
            area = img[y0:y1, x0:x1].astype(np.int16)
            fundo = cv2.medianBlur(img[y0:y1, x0:x1], 31).astype(np.int16)
            claro = (area.min(2) - fundo.min(2)) > 22
            mascara[y0:y1, x0:x1] = cv2.dilate(claro.astype(np.uint8) * 255, np.ones((5, 5), np.uint8))
        novo = cv2.inpaint(img, mascara, 7, cv2.INPAINT_TELEA)
        if modo == "bloco":
            # Preenche o papel com o grão dele, para não ficar uma mancha lisa.
            novo = novo.astype(np.float32)
            borrado = cv2.GaussianBlur(novo, (0, 0), 22)
            suave = cv2.GaussianBlur(mascara.astype(np.float32) / 255, (0, 0), 3)[..., None]
            grao = cv2.GaussianBlur(rng.normal(0, 7, img.shape[:2]).astype(np.float32), (0, 0), .9)[..., None]
            novo = np.clip(novo * (1 - suave) + (borrado + grao) * suave, 0, 255).astype(np.uint8)
        img = novo
    return img


def luz(img, quanto, area=61, borrao=14):
    if not quanto:
        return img
    baixo = cv2.resize(img, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
    papel = cv2.morphologyEx(baixo.max(2), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (area, area)))
    papel = cv2.GaussianBlur(papel.astype(np.float32), (0, 0), borrao)
    papel = cv2.resize(papel, (img.shape[1], img.shape[0]))
    ganho = (np.percentile(papel, 92) / np.maximum(papel, 30)) ** quanto
    return np.clip(img * ganho[..., None], 0, 255).astype(np.uint8)


def obra(pasta, dados):
    img = cv2.imdecode(np.fromfile(os.path.join(pasta, dados["foto"]), np.uint8), cv2.IMREAD_COLOR)
    img = limpar(img, dados["limpar"])
    quad = np.float32(dados["quad"])
    w = int(max(np.linalg.norm(quad[1] - quad[0]), np.linalg.norm(quad[2] - quad[3])))
    h = int(max(np.linalg.norm(quad[3] - quad[0]), np.linalg.norm(quad[2] - quad[1])))
    img = cv2.warpPerspective(img, cv2.getPerspectiveTransform(quad, np.float32([(0, 0), (w, 0), (w, h), (0, h)])), (w, h),
                              flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    img = luz(img, dados["luz"], *dados.get("ajuste", ()))
    if dados.get("cinza"):
        img = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    return img


def gravar(img, destino):
    if img.shape[0] > LADO:
        img = cv2.resize(img, (round(img.shape[1] * LADO / img.shape[0]), LADO), interpolation=cv2.INTER_AREA)
    cv2.imencode(".webp", img, (cv2.IMWRITE_WEBP_QUALITY, 88))[1].tofile(destino)


def partes(bruxa, saida):
    """Cada parte sai em cinza com transparência; a cor entra multiplicando, e o lápis continua visível."""
    cinza = np.clip(bruxa[..., 0].astype(np.float32) * 1.28, 0, 255)
    for nome, formas in PARTES.items():
        alfa = np.zeros(bruxa.shape[:2], np.uint8)
        for forma in formas:
            cv2.fillPoly(alfa, [np.int32(forma)], 255)
        alfa = cv2.GaussianBlur(alfa, (0, 0), 1.6)
        img = np.dstack([cinza.astype(np.uint8)] * 3 + [alfa])
        cv2.imencode(".webp", img, (cv2.IMWRITE_WEBP_QUALITY, 90))[1].tofile(os.path.join(saida, "bruxa_parte_%s.webp" % nome))


def main():
    pasta, saida = sys.argv[1:3]
    os.makedirs(saida, exist_ok=True)
    for nome, dados in OBRAS.items():
        gravar(obra(pasta, dados), os.path.join(saida, nome + ".webp"))
    partes(cv2.imdecode(np.fromfile(os.path.join(saida, "bruxa_lua.webp"), np.uint8), cv2.IMREAD_COLOR), saida)
    for nome, (foto, (x0, y0, x1, y1)) in FOTOS.items():
        img = cv2.imdecode(np.fromfile(os.path.join(pasta, foto), np.uint8), cv2.IMREAD_COLOR)
        if nome == "moda_foto":
            img = limpar(img, OBRAS["moda_colete"]["limpar"])
        gravar(img[y0:y1, x0:x1], os.path.join(saida, nome + ".webp"))


if __name__ == "__main__":
    main()
