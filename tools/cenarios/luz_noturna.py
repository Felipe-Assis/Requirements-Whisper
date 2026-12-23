"""Tira a luz de sol que sobrou nos planos noturnos feitos por cor a partir da arte do dia.

    python tools/cenarios/luz_noturna.py [nome ...]

Lê a primeira versão de cada arquivo no commit ORIGEM, então rodar de novo dá o mesmo resultado.
"sol": contornos (piso, tampo, parede) onde as manchas claras somem; "poupa": o que está em cima e fica como é.
"apaga": (contorno, cor), janela ou rua que ainda parece de dia. "luz": (x, y, rx, ry, força), poça de luminária.
"tom": multiplica a camada inteira. Medidas em 1920x1080.
"""
import io
import subprocess
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ORIGEM = "f46dc9e2"
RAIZ = Path(__file__).resolve().parents[2]
TUDO = [(0, 0), (1920, 0), (1920, 1080), (0, 1080)]
CALOR = np.float32([1.0, .80, .52])

ATELIE, G2, STARTUP = "favores/bg/planos/", "planos_g2/", "planos/startup_"
RECEITAS = {
    ATELIE + "atelie_livre_noite": {
        "sol": [[(300, 336), (1070, 336), (1070, 640), (300, 640)], [(250, 640), (1920, 640), (1920, 1080), (0, 1080), (0, 790)]],
        "poupa": [[(320, 400), (930, 430), (920, 660), (840, 660), (830, 610), (380, 610), (380, 660), (320, 660)], [(590, 330), (712, 330), (712, 436), (590, 436)]],
        "apaga": [([(0, -99), (1920, -99), (1920, 320), (1070, 330), (330, 330), (0, 360)], (.30, .31, .44)),
                  ([(1690, 220), (1860, 220), (1780, 730), (1640, 720)], (.42, .42, .55))],
        "luz": [(950, 640, 900, 470, .55), (950, 90, 420, 130, .8), (950, 108, 90, 36, 1.6)]},
    ATELIE + "atelie_mesa_noite": {
        "sol": [[(370, 318), (1220, 318), (1220, 470), (370, 470)], [(300, 462), (1920, 470), (1920, 1080), (0, 1080), (0, 530)]],
        "apaga": [([(0, -99), (1920, -99), (1920, 262), (1230, 318), (370, 318), (0, 350)], (.30, .31, .44)),
                  ([(1690, 200), (1830, 200), (1790, 560), (1670, 550)], (.42, .42, .55))],
        "luz": [(980, 500, 900, 420, .55), (975, 80, 420, 130, .8), (975, 92, 80, 32, 1.6)]},
    ATELIE + "atelie_mesa_tampo_noite": {"sol": [[(0, 520), (420, 560), (560, 680), (1000, 860), (1920, 940), (1920, 1080), (0, 1080)]],
        "poupa": [[(0, 540), (110, 540), (420, 545), (420, 660), (0, 660)]], "luz": [(980, 700, 900, 420, .35)]},
    G2 + "feira_mesa_fundo_noite": {"sol": [[(0, 1080), (430, 440), (520, 440), (560, 1080)]],
        "apaga": [(TUDO, (.80, .84, .96)), ([(980, -99), (1920, -99), (1920, 700), (980, 700)], (.74, .74, .84))], "luz": [(330, 470, 330, 190, 1.1), (900, 540, 420, 130, .7)]},
    G2 + "feira_mesa_meio_noite": {"sol": [[(350, 1080), (500, 660), (1920, 560), (1920, 1080)]],
        "poupa": [[(495, 535), (730, 535), (860, 560), (860, 655), (720, 670), (495, 660)]], "apaga": [(TUDO, (.86, .84, .88))], "luz": [(1000, 700, 800, 300, .25)]},
    G2 + "varal_corda_fundo_noite": {"sol": [[(300, 800), (940, 600), (1330, 600), (1920, 800), (1920, 1080), (300, 1080)], [(1640, 96), (1766, 96), (1766, 780), (1640, 780)]],
        "poupa": [[(1300, 590), (1560, 590), (1560, 760), (1300, 700)]],
        "apaga": [([(284, 180), (950, 340), (950, 620), (284, 880)], (.52, .58, .74)), ([(1000, 340), (1360, 340), (1360, 600), (1000, 600)], (.52, .58, .74)), ([(1390, 340), (1630, 170), (1630, 600), (1390, 600)], (.52, .58, .74)), ([(1774, 100), (1920, 60), (1920, 760), (1774, 720)], (.52, .58, .74))],
        "luz": [(1240, 80, 420, 200, .5), (1150, 760, 700, 260, .55)]},
    G2 + "animais_sala_fundo_noite": {"sol": [[(150, 480), (980, 470), (1920, 540), (1920, 1080), (90, 1080)]],
        "poupa": [[(320, 560), (870, 560), (870, 770), (320, 770)], [(1090, 300), (1850, 300), (1850, 545), (1090, 545)]],
        "apaga": [([(480, 90), (880, 120), (880, 470), (480, 480)], (.42, .46, .66)), ([(1145, 140), (1255, 140), (1255, 320), (1145, 320)], (.16, .22, .34)), ([(1300, 150), (1390, 150), (1390, 320), (1300, 320)], (.16, .22, .34))],
        "luz": [(1450, 420, 560, 260, .35), (900, 760, 800, 260, .4)]},
    G2 + "copa_mesa_fundo_noite": {"sol": [[(1330, 1080), (1520, 700), (1920, 580), (1920, 1080)]], "luz": [(1500, 900, 700, 300, .3)]},
    STARTUP + "mesa_noite_meio": {"sol": [[(140, 1080), (260, 740), (1920, 590), (1920, 1080)]],
        "poupa": [[(420, 500), (740, 500), (740, 760), (420, 760)], [(970, 510), (1290, 510), (1290, 716), (970, 716)], [(1360, 530), (1710, 530), (1710, 676), (1360, 676)]], "luz": [(1100, 760, 760, 260, .35)]},
    STARTUP + "janela_noite_meio": {"sol": [[(0, 590), (1660, 650), (1920, 1080), (0, 1080)]],
        "poupa": [[(20, 340), (380, 340), (380, 670), (20, 670)], [(400, 540), (780, 540), (780, 670), (400, 670)], [(1170, 530), (1620, 440), (1620, 700), (1170, 690)]], "luz": [(1150, 760, 760, 260, .35)]},
    # A sala fica acesa à noite: a mesa é a do dia, um pouco mais baixa e quente.
    "frente/sala_reunioes_mesa_noite": {"de": "frente/sala_reunioes_mesa_tarde", "tom": (.80, .74, .70), "sol": [[(0, 690), (1920, 700), (1920, 1080), (0, 1080)]],
        "poupa": [[(120, 460), (610, 460), (610, 700), (120, 690)], [(670, 500), (1150, 500), (1150, 700), (670, 700)], [(1190, 630), (1830, 660), (1830, 750), (1560, 780), (1190, 765)]]},
    "frente/saude_consultorio_mesa_noite": {"de": "frente/escritorio_medica_mesa", "tom": (.80, .76, .76), "sol": [[(660, 725), (900, 725), (1300, 775), (1300, 880), (950, 880), (950, 800), (660, 800)]],
        "poupa": [[(800, 760), (955, 760), (955, 910), (800, 910)], [(440, 800), (840, 800), (840, 900), (440, 900)]]},
}


def le(nome):
    return np.asarray(Image.open(io.BytesIO(subprocess.run(["git", "show", f"{ORIGEM}:game/images/{nome}.webp"],
        cwd=RAIZ, capture_output=True, check=True).stdout)).convert("RGBA")).astype(np.float32)


def mascara(contornos, borda):
    m = np.zeros((1080, 1920), np.float32)
    for c in contornos:
        cv2.fillPoly(m, [np.int32(c)], 1.0)
    return cv2.GaussianBlur(m, (0, 0), borda)[..., None]


def sem_sol(cor, alfa, onde):
    """Leva cada mancha clara ao tom da sombra em volta, sem apagar o veio nem o traço."""
    dentro = (onde[..., 0] > .5) & (alfa > 200)
    peso = cv2.GaussianBlur(dentro.astype(np.float32), (0, 0), 5) + 1e-3
    suave = np.dstack([cv2.GaussianBlur(cor[..., i] * dentro, (0, 0), 5) / peso for i in range(3)])
    # A cor da sombra mais próxima: mínimo de cada canal numa vizinhança larga, alisado. Por canal, senão
    # a mancha escurece mas continua com a cor do sol.
    vizinha = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (71, 41))
    ganho = np.empty_like(cor)
    for i in range(3):
        canal = cv2.resize(np.where(dentro, suave[..., i], 255).astype(np.float32), (480, 270), interpolation=cv2.INTER_AREA)
        sombra = cv2.resize(cv2.GaussianBlur(cv2.erode(canal, vizinha), (0, 0), 16), (1920, 1080))
        ganho[..., i] = np.clip(sombra * 1.12 / np.maximum(suave[..., i], 1), .25, 1.1)
    return cor * (1 - onde + onde * ganho)


def acerta(nome, r):
    a = le(r.get("de", nome))
    cor, alfa = a[..., :3].copy(), a[..., 3]
    if "sol" in r:
        onde = mascara(r["sol"], 5)
        if "poupa" in r:
            onde = onde * (1 - mascara(r["poupa"], 5))
        cor = sem_sol(cor, alfa, onde)
    for contorno, tom in r.get("apaga", ()):
        m = mascara([contorno], 2)
        cor = cor * (1 - m + m * np.float32(tom))
    y, x = np.mgrid[:1080, :1920].astype(np.float32)
    for lx, ly, rx, ry, forca in r.get("luz", ()):
        cor = cor * (1 + forca * np.exp(-(((x - lx) / rx) ** 2 + ((y - ly) / ry) ** 2))[..., None] * CALOR)
    cor = np.clip(cor * np.float32(r.get("tom", (1, 1, 1))), 0, 255)
    im = Image.fromarray(np.dstack([cor, alfa]).astype(np.uint8), "RGBA")
    if alfa.min() == 255:
        im = im.convert("RGB")
    im.save(RAIZ / "game/images" / (nome + ".webp"), quality=92, method=6)


if __name__ == "__main__":
    for nome, receita in RECEITAS.items():
        if len(sys.argv) < 2 or any(p in nome for p in sys.argv[1:]):
            acerta(nome, receita)
