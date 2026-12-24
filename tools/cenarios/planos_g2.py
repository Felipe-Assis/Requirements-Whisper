"""Separa em planos as artes-chave das cenas externas (grupo 2) e grava em game/images/planos_g2/.

  python tools/cenarios/planos_g2.py <planos_g2.json> <staging> [nome ...] [--prova pasta]

Cada entrada do JSON tem "arte" (id no staging), "movel" (contorno do móvel, em pixels da
arte), "furos" (contornos a tirar) e "noite". O contorno é traçado à mão com folga de poucos
pixels e o GrabCut acerta a borda. Atrás do móvel o fundo é refeito só num anel estreito: é
o que a paralaxe da câmera chega a mostrar. A noite sai da mesma arte, por cor.
Saída: <nome>_fundo.webp, <nome>_meio.webp e as versões _noite. As de hoje foram repintadas
(docs/evolucao25d/prompts/cenarios-correcao.json): rodar de novo com --prova, para não perdê-las.
"""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, TELA  # noqa: E402

SAIDA = JOGO / "images" / "planos_g2"


def mascara(arte, movel, furos=(), folga=5):
    """Alfa 0 a 1 do móvel: o contorno manda, o GrabCut escolhe a borda dentro da folga."""
    alto, largo = arte.shape[:2]
    m = np.zeros((alto, largo), np.uint8)
    cv2.fillPoly(m, [np.int32(movel)], 255)
    for furo in furos:
        cv2.fillPoly(m, [np.int32(furo)], 0)
    k = np.ones((folga * 2 + 1,) * 2, np.uint8)
    dentro = cv2.erode(m, k, borderValue=255) > 0
    fora = cv2.dilate(m, k) == 0
    marcas = np.where(m > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
    marcas[dentro], marcas[fora] = cv2.GC_FGD, cv2.GC_BGD
    cv2.grabCut(arte, marcas, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    a = np.isin(marcas, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8) * 255
    a = cv2.morphologyEx(cv2.medianBlur(a, 5), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(a, (0, 0), 0.8).astype(np.float32) / 255


def tapar(arte, alfa):
    """O fundo sem o móvel, preenchido só com o que está em volta dele."""
    buraco = cv2.dilate((alfa > 0.02).astype(np.uint8) * 255, np.ones((13, 13), np.uint8))
    # Fecha os vãos (asa da xícara): dentro deles sobraria um pedaço do móvel.
    buraco = cv2.morphologyEx(buraco, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
    menor = (arte.shape[1] // 3, arte.shape[0] // 3)
    furo = (cv2.resize(buraco, menor, interpolation=cv2.INTER_AREA) > 0).astype(np.uint8) * 255
    cheio = cv2.inpaint(cv2.resize(arte, menor, interpolation=cv2.INTER_AREA), furo, 4, cv2.INPAINT_TELEA)
    cheio = cv2.GaussianBlur(cv2.resize(cheio, arte.shape[1::-1], interpolation=cv2.INTER_CUBIC), (0, 0), 3)
    peso = cv2.GaussianBlur(buraco, (0, 0), 1.2)[..., None].astype(np.float32) / 255
    return (arte * (1 - peso) + cheio * peso).astype(np.uint8)


def noite(bgr, luzes=(), escala=(1.0, 1.0), ceu=0):
    """Anoitece por cor: apaga o céu acima da linha "ceu", baixa e esfria o resto e acende
    as luminárias pedidas (x, y, raio, força)."""
    im = bgr.astype(np.float32) / 255
    alto, largo = im.shape[:2]
    y, x = np.mgrid[0:alto, 0:largo].astype(np.float32)
    b, r = im[..., 0], im[..., 2]
    claro = np.clip((b - 0.62) / 0.12, 0, 1) * np.clip((b - r + 0.14) / 0.06, 0, 1) * (y < ceu * escala[1])
    claro = np.maximum(claro, np.clip((im.min(axis=2) - 0.74) / 0.06, 0, 1) * (y < ceu * escala[1]))
    claro = cv2.GaussianBlur(claro.astype(np.float32), (0, 0), 1.2)[..., None]
    cinza = im.mean(axis=2, keepdims=True)
    chao = np.power(im * 0.62 + cinza * 0.38, 1.45) * np.float32([0.62, 0.42, 0.34])
    azul = np.float32([0.30, 0.16, 0.10]) * (0.75 + 0.5 * y[..., None] / max(1, ceu * escala[1])) + 0.07 * (cinza - 0.6)
    ganho = np.zeros((alto, largo), np.float32)
    for lx, ly, raio, forca in luzes:
        ganho += forca * np.exp(-(((x - lx * escala[0]) ** 2 + (y - ly * escala[1]) ** 2) / (2 * (raio * escala[0]) ** 2)))
    chao = chao * (1 + ganho[..., None] * np.float32([0.45, 1.05, 1.45]))
    return (np.clip(chao * (1 - claro) + azul * claro, 0, 1) * 255).astype(np.uint8)


def grava(nome, bgr, alfa=None):
    im = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    if alfa is not None:
        im.putalpha(Image.fromarray((alfa * 255).astype(np.uint8)))
    im.save(SAIDA / f"{nome}.webp", quality=90, method=6)


def main(receita, staging, nomes=(), prova=None):
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, d in json.loads(Path(receita).read_text("utf-8")).items():
        if nomes and nome not in nomes:
            continue
        arte = cv2.cvtColor(np.array(Image.open(Path(staging) / d["arte"] / "out.png").convert("RGB")), cv2.COLOR_RGB2BGR)
        fundo, alfa = arte, None
        if "movel" in d:
            alfa = mascara(arte, d["movel"], d.get("furos", ()))
            fundo = tapar(arte, alfa)
            alfa = cv2.resize(alfa, TELA, interpolation=cv2.INTER_CUBIC).clip(0, 1)
        fundo = cv2.resize(fundo, TELA, interpolation=cv2.INTER_LANCZOS4)
        cheia = cv2.resize(arte, TELA, interpolation=cv2.INTER_LANCZOS4)
        escala = (TELA[0] / arte.shape[1], TELA[1] / arte.shape[0])
        for sufixo, muda in (("", lambda i: i), ("_noite", lambda i: noite(i, d.get("luzes", ()), escala, d.get("ceu", 0)))):
            if sufixo and "luzes" not in d:
                continue
            grava(f"{nome}_fundo{sufixo}", muda(fundo))
            if alfa is not None:
                grava(f"{nome}_meio{sufixo}", muda(cheia), alfa)
            if prova:
                chapa = np.zeros_like(cheia)
                chapa[:] = (255, 0, 255)
                a = 0 if alfa is None else alfa[..., None]
                cv2.imwrite(f"{prova}/{nome}{sufixo}_fundo.jpg", muda(fundo))
                cv2.imwrite(f"{prova}/{nome}{sufixo}_meio.jpg", (muda(cheia) * a + chapa * (1 - a)).astype(np.uint8))


if __name__ == "__main__":
    arg = sys.argv[1:]
    prova = None
    if "--prova" in arg:
        i = arg.index("--prova")
        prova = arg[i + 1]
        del arg[i:i + 2]
    main(arg[0], arg[1], arg[2:], prova)
