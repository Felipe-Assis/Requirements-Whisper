"""Troca o atendente pintado dos cafés pelo redesenhado no traço do elenco, em todos os horários.

  python tools/cenarios/figurantes.py recortes <staging>   # grava as referências do pedido (rec_*.png)
  python tools/cenarios/figurantes.py aplicar <staging>    # usa bar_*/out.png (docs/evolucao25d/prompts/figurantes.json)

Só a área da pessoa muda. A luz de cada horário sai da razão entre o fundo daquele horário e o de referência.
Parte sempre do fundo original (commit ORIGEM), então pode ser repetido.
"""

import io
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
ORIGEM = "e6563980"
# nome: horários (o primeiro é a referência), recorte no fundo 1536x1024, contorno da pessoa no recorte 1536x1024, pele
CAFES = {
    "esquina": (("manha", "tarde", "noite", "chuva", "chuva_noite"), (40, 230, 460, 510),
                [(560, 70), (780, 70), (930, 380), (940, 730), (830, 860), (560, 860), (560, 760), (400, 440), (400, 330)], 0.84),
    "casarao": (("dia", "tarde", "noite"), (1060, 320, 1480, 600),
                [(570, 100), (880, 100), (980, 430), (970, 830), (560, 850), (440, 830), (470, 620)], 1.0),
    "torre_terreo": (("dia", "noite"), (1000, 270, 1360, 510),
                     [(740, 160), (980, 160), (1040, 660), (880, 790), (600, 790), (460, 620), (460, 500)], 1.0),
}


def original(nome):
    dados = subprocess.check_output(["git", "show", f"{ORIGEM}:game/images/bg/{nome}.png"], cwd=RAIZ)
    return Image.open(io.BytesIO(dados)).convert("RGB")


def aplicar(staging, cafe, horarios, caixa, contorno, pele):
    ref = original(f"cafe_{cafe}_{horarios[0]}").crop(caixa)
    novo = Image.open(staging / f"bar_{cafe}/out.png").convert("RGB")
    e = novo.width / 1536
    forma = Image.new("L", novo.size, 0)
    ImageDraw.Draw(forma).polygon([(x * e, y * e) for x, y in contorno], fill=255)
    larg, alt = ref.size
    n = np.asarray(novo.resize(ref.size, Image.LANCZOS), np.float32)
    r = np.asarray(ref, np.float32)
    # O gerador repinta de leve o que devia ficar igual: só entra o que mudou de fato, dentro do contorno.
    mudou = (np.abs(cv2.GaussianBlur(n, (0, 0), 1) - cv2.GaussianBlur(r, (0, 0), 1)).max(axis=2) > 14).astype(np.uint8)
    mudou = cv2.morphologyEx(mudou, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    mudou = cv2.dilate(cv2.morphologyEx(mudou, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((3, 3), np.uint8))
    m = mudou * (np.asarray(forma.resize(ref.size)) > 127)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8)[..., None]
    if pele != 1.0:
        tom = ((n[..., 0] - n[..., 2] > 45) & (n[..., 0] > n[..., 1] + 18)).astype(np.float32)
        n = n * (1 - (1 - pele) * cv2.GaussianBlur(tom, (0, 0), 0.6)[..., None])
    for h in horarios:
        arquivo = f"cafe_{cafe}_{h}"
        fundo = original(arquivo)
        v = np.asarray(fundo.crop(caixa), np.float32)
        (dx, dy), _ = cv2.phaseCorrelate(r.mean(axis=2), v.mean(axis=2), cv2.createHanningWindow((larg, alt), cv2.CV_32F))
        leva = np.float32([[1, 0, dx], [0, 1, dy]])
        rv, nv, mv = (cv2.warpAffine(a, leva, (larg, alt), borderMode=cv2.BORDER_REPLICATE) for a in (r, n, m))
        luz = cv2.GaussianBlur(v, (0, 0), 25) / np.maximum(cv2.GaussianBlur(rv, (0, 0), 25), 1)
        mv = mv[..., None] if mv.ndim == 2 else mv
        fim = v * (1 - mv) + np.clip(nv * luz, 0, 255) * mv
        fundo.paste(Image.fromarray(fim.round().astype(np.uint8)), caixa[:2])
        fundo.save(RAIZ / f"game/images/bg/{arquivo}.png", optimize=True)
        print(arquivo, f"deslocamento {dx:.2f},{dy:.2f}", f"área {mv.mean():.3f}")


if __name__ == "__main__":
    pasta = Path(sys.argv[2])
    for cafe, (horarios, caixa, contorno, pele) in CAFES.items():
        if sys.argv[1] == "recortes":
            original(f"cafe_{cafe}_{horarios[0]}").crop(caixa).resize((1536, 1024), Image.LANCZOS).save(pasta / f"rec_{cafe}.png")
        else:
            aplicar(pasta, cafe, horarios, caixa, contorno, pele)
