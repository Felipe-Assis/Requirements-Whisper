"""Recorta os planos de um cenário gerados sobre magenta e os grava no tamanho da tela.

  python tools/cenarios/planos.py <montagem.json> [previa.png]

A montagem (docs/evolucao25d/prompts/*-planos.json) lista os planos de trás para a frente:
{"planos": [{"origem": "st/x/out.png", "saida": "images/...webp"}, ...]}. Caminho de
origem relativo à pasta da montagem ou absoluto. "opaco": o plano é o fundo, sem magenta.
"desfocado": primeiro plano com desfoque de lente, de borda larga.
"sobe": pixels para subir a mesa, que senão fica atrás da caixa de fala.
"tela": [x, y, zoom] recorta um personagem para uma tela 1024x1536 cujo canto
superior esquerdo cai em (x, y) da tela 1920x1080 quando mostrado com esse zoom.
A prévia empilha os planos como o jogo faz com a câmera parada.
"""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

RAIZ = Path(__file__).resolve().parents[2]
JOGO = RAIZ / "game"
TELA = (1920, 1080)


def sem_magenta(im, desfocado=False):
    """Troca o magenta por transparência, sem franja rosa na borda."""
    cor = np.asarray(im.convert("RGB")).astype(np.float32)
    r, g, b = cor[..., 0], cor[..., 1], cor[..., 2]
    excesso = np.minimum(r, b) - g
    a = np.clip((232 - excesso) / (232 - 34), 0, 1)
    fora = cv2.distanceTransform((a > 0.9).astype(np.uint8), cv2.DIST_L2, 5)
    if desfocado:
        # O desfoque da lente vira transparência gradual, com a cor do desenho logo ao lado.
        solido = (fora > 5) & (excesso < 14)
        iy, ix = ndimage.distance_transform_edt(~solido, return_distances=False, return_indices=True)
        vizinho = cv2.GaussianBlur(cor[iy, ix], (0, 0), 2.5)
        limpo = np.where(((fora < 12) & ~solido)[..., None], vizinho, cor)
    else:
        limpo = (cor - (1 - a[..., None]) * np.array([255, 0, 255])) / np.maximum(a, 0.05)[..., None]
        # O gerador pinta reflexo roxo na contraluz. Sai perto da borda, e só do que é roxo
        # mesmo (vermelho e azul parecidos) ou escuro, para não mexer em rosa, pele e vinho.
        r, g, b = limpo[..., 0], limpo[..., 1], limpo[..., 2]
        peso = np.where((limpo.max(axis=2) < 125) | (a < 0.97), 1.0, np.clip(1 - np.abs(r - b) / 45, 0, 1))
        roxo = np.clip(np.minimum(r, b) - g, 0, None) * peso * (fora < 18)
        limpo = np.dstack([r - roxo, g, b - roxo])
    saida = np.dstack([np.clip(limpo, 0, 255), a * 255]).astype(np.uint8)
    saida[saida[..., 3] < 6] = 0
    return Image.fromarray(saida, "RGBA")


def main(montagem, previa=None):
    montagem = Path(montagem)
    quadro = Image.new("RGBA", TELA)
    for p in json.loads(montagem.read_text("utf-8"))["planos"]:
        im = Image.open(montagem.parent / p["origem"])
        im = im.convert("RGBA") if p.get("opaco") else sem_magenta(im, p.get("desfocado"))
        im = im.resize(TELA, Image.LANCZOS)
        if "sobe" in p:
            # O que falta embaixo é o próprio tampo espelhado; a caixa de fala o cobre.
            n = p["sobe"]
            base = im.crop((0, TELA[1] - n, TELA[0], TELA[1])).transpose(Image.FLIP_TOP_BOTTOM)
            im = im.transform(TELA, Image.AFFINE, (1, 0, 0, 0, 1, n))
            im.paste(base, (0, TELA[1] - n))
        quadro.alpha_composite(im)
        saida = JOGO / p["saida"]
        saida.parent.mkdir(parents=True, exist_ok=True)
        if "tela" in p:
            x, y, zoom = p["tela"]
            im = im.crop((x, y, x + round(1024 * zoom), y + round(1536 * zoom))).resize((1024, 1536), Image.LANCZOS)
        im = im.convert("RGB") if p.get("opaco") else im
        im.save(saida, **({"quality": 92, "method": 6} if saida.suffix == ".webp" else {}))
        print(p["saida"], im.size, saida.stat().st_size // 1024, "KB")
    if previa:
        quadro.convert("RGB").save(previa)


if __name__ == "__main__":
    main(*sys.argv[1:])
