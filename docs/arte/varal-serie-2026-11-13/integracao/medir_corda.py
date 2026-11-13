"""Mede a corda do abrigo nos PNG de fundo e confere as fotos do varal.

Uso (da raiz do repositório, sem SDK):
    python -I docs/arte/varal-serie-2026-11-13/integracao/medir_corda.py            # imprime o JSON
    python -I docs/arte/varal-serie-2026-11-13/integracao/medir_corda.py --fotos    # confere as 3 fotos

A corda é uma linha tan, quase horizontal, entre dois painéis. A detecção usa só o trecho central
(x 700–1000, sem postes nem árvores) e devolve a mediana do centroide vertical por coluna.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parents[4]
FUNDOS = ("aterro_abrigo", "aterro_abrigo_exposicao", "aterro_abrigo_noite", "copa_aterro_dia", "copa_aterro_noite")
ESCALA = 1920 / 1536          # fit="cover" de 1536×1024 em 1920×1080 → 1920×1280
DESLOC = {"cena": -200, "mapa": 0}


def corda_central(caminho):
    a = np.array(Image.open(caminho).convert("RGB")).astype(float)
    ys = []
    for x in range(700, 1001, 20):
        col = a[440:500, x, :]
        tan = ((col[:, 0] - col[:, 2]) > 40) & (col[:, 0] > 100) & (col[:, 0] >= col[:, 1] - 6)
        achados = np.where(tan)[0]
        if len(achados):
            ys.append(440 + achados.mean())
    return float(np.median(ys)), len(ys)


def medir():
    saida = {"escala_cover": ESCALA, "deslocamento_y": DESLOC, "fundos": {}}
    for nome in FUNDOS:
        caminho = RAIZ / "game/images/favores/bg" / (nome + ".png")
        y, n = corda_central(caminho)
        saida["fundos"][nome] = {
            "arquivo": "game/images/favores/bg/%s.png" % nome,
            "sha256": hashlib.sha256(caminho.read_bytes()).hexdigest(),
            "tamanho": list(Image.open(caminho).size),
            "corda_y_fonte_central": round(y, 1), "colunas": n,
            "corda_y_1920_cena": round(y * ESCALA + DESLOC["cena"], 1),
            "corda_y_1920_mapa": round(y * ESCALA + DESLOC["mapa"], 1),
        }
    return saida


def conferir_fotos():
    problemas = []
    for periodo in ("manha", "tarde", "noite"):
        caminho = RAIZ / ("game/images/favores/artefatos/varal_impressao_%s.png" % periodo)
        im = Image.open(caminho)
        a = np.array(im.convert("RGBA")).astype(int)
        h, w = a.shape[:2]
        if not 1.2 <= w / h <= 1.8:
            problemas.append("%s: proporção %.2f fora de 1,2–1,8" % (periodo, w / h))
        if a[..., 3].min() < 255:
            problemas.append("%s: há pixels transparentes (padding)" % periodo)
        branco = a[..., :3].min(axis=2) > 235
        for lado, serie in (("alto", branco.mean(axis=1)), ("base", branco.mean(axis=1)[::-1]),
                            ("esquerda", branco.mean(axis=0)), ("direita", branco.mean(axis=0)[::-1])):
            margem = next((i for i, v in enumerate(serie) if v < 0.5), 0)
            if margem > 16:
                problemas.append("%s: margem clara de %d px em %s" % (periodo, margem, lado))
        print(periodo, im.size, im.mode, "ok" if not any(p.startswith(periodo) for p in problemas) else "PROBLEMA")
    return problemas


if __name__ == "__main__":
    if "--fotos" in sys.argv:
        ruins = conferir_fotos()
        print("\n".join(ruins) if ruins else "fotos sem padding nem margem clara")
        sys.exit(1 if ruins else 0)
    print(json.dumps(medir(), ensure_ascii=False, indent=2))
