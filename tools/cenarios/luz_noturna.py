"""Tira a luz de sol que sobrou nos planos noturnos feitos por cor a partir da arte do dia.

    python tools/cenarios/luz_noturna.py [nome ...]

Lê a primeira versão de cada arquivo no commit ORIGEM, então rodar de novo dá o mesmo resultado.
Ateliê, feira, varal, Pontes, Copa e café ganharam noite pintada (docs/evolucao25d/prompts/cenarios-correcao.json) e saíram daqui.
"sol": contornos (piso, tampo, parede) onde as manchas claras somem; "poupa": o que está em cima e fica como é.
"apaga": (contorno, cor), janela ou rua que ainda parece de dia. "mantem": o que está na frente dela. "luz": (x, y, rx, ry, força), poça de luminária.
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

STARTUP = "planos/startup_"
RECEITAS = {
    STARTUP + "mesa_noite_meio": {"sol": [[(140, 1080), (260, 740), (1920, 590), (1920, 1080)]],
        "poupa": [[(420, 500), (740, 500), (740, 760), (420, 760)], [(970, 510), (1290, 510), (1290, 716), (970, 716)], [(1360, 530), (1710, 530), (1710, 676), (1360, 676)]], "luz": [(1100, 760, 760, 260, .35)]},
    STARTUP + "janela_noite_meio": {"sol": [[(0, 590), (1660, 650), (1920, 1080), (0, 1080)]],
        "poupa": [[(20, 340), (380, 340), (380, 670), (20, 670)], [(400, 540), (780, 540), (780, 670), (400, 670)], [(1170, 530), (1620, 440), (1620, 700), (1170, 690)]], "luz": [(1150, 760, 760, 260, .35)]},
    # A sala fica acesa à noite: a mesa é a do dia, um pouco mais baixa e quente.
    "frente/sala_reunioes_mesa_noite": {"de": "frente/sala_reunioes_mesa_tarde", "tom": (.80, .74, .70), "sol": [[(0, 690), (1920, 700), (1920, 1080), (0, 1080)]],
        "poupa": [[(120, 460), (610, 460), (610, 700), (120, 690)], [(670, 500), (1150, 500), (1150, 700), (670, 700)], [(1190, 630), (1830, 660), (1830, 750), (1560, 780), (1190, 765)]]},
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
    # O contorno do que se mantém é folgado: dentro dele, só o que tem cor de madeira.
    quente = (cor[..., 0] - cor[..., 2] > 62) & (cor[..., 0] > cor[..., 1] * 1.32) | (cor.max(axis=2) < 60)
    madeira = cv2.GaussianBlur(cv2.morphologyEx(quente.astype(np.float32), cv2.MORPH_CLOSE, np.ones((5, 5))), (0, 0), .8)[..., None]
    if "sol" in r:
        onde = mascara(r["sol"], 5)
        if "poupa" in r:
            onde = onde * (1 - mascara(r["poupa"], 5))
        cor = sem_sol(cor, alfa, onde)
    for contorno, tom in r.get("apaga", ()):
        m = mascara([contorno], 2)
        if "mantem" in r and contorno is not TUDO:
            m = m * (1 - mascara(r["mantem"], 1) * madeira)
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
