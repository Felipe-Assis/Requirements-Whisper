"""Outras expressões para uma pose só, a partir de uma folha com a mesma cabeça repetida.

  python tools/rostos/expressoes.py <staging> <expressoes.json>

O JSON lista {"pose", "caixa", "origem", "estado", "rosto", "olhos", "boca"}: a célula da
folha, o nome da expressão e os contornos do rosto, dos olhos e da boca, em pixels da
célula de 512. Grava <pose com o estado no lugar de neutral>.png e o piscar e a fala dela
em rostos.json. Rode depois de recortar.py, que faz os recortes da pose neutra.
"""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recortar import CELULA, JOGO, LIMIAR, REGISTRO, alinhar, conferencia, nome_da_peca, peca  # noqa: E402


def poligono(pontos, lado):
    m = np.zeros((lado, lado), np.uint8)
    for p in pontos:
        cv2.fillPoly(m, [np.round(np.array(p) * lado / CELULA).astype(np.int32)], 1)
    return m


def mudou(a, b, area):
    dif = cv2.GaussianBlur(np.abs(a.astype(int) - b.astype(int)).max(axis=2).astype(np.float32), (0, 0), 1.0)
    return ((dif > LIMIAR * 0.6) & (area > 0)).astype(np.uint8)


def main(staging, lista):
    registro = json.loads(REGISTRO.read_text("utf-8"))
    linhas = []
    for item in json.loads(Path(lista).read_text("utf-8")):
        folha = Image.open(staging / item.get("folha", "folha01") / "out.png").convert("RGB")
        x0, y0, x1, y1 = item["caixa"]
        lado, (ox, oy) = x1 - x0, item["origem"]
        corpo = Image.open(JOGO / item["pose"]).convert("RGBA")
        cabeca = corpo.crop((x0, y0, x1, y1))
        alfa = np.array(cabeca.getchannel("A"))
        cinza = Image.new("RGBA", cabeca.size, (200, 204, 200, 255))

        def liso(im):
            return np.array(Image.alpha_composite(cinza, im).convert("RGB"))

        base = liso(cabeca)
        nova = np.array(folha.crop((ox, oy, ox + CELULA, oy + CELULA)).resize((lado, lado), Image.LANCZOS))
        nova, _, cc = alinhar(base, nova)
        rosto = poligono([item["rosto"]], lado)
        recorte, pos, _ = peca(base, nova, alfa, mudou(base, nova, rosto))
        saida = corpo.copy()
        saida.alpha_composite(recorte, (pos[0] + x0, pos[1] + y0))
        pose = item["pose"].replace("neutral", item["estado"])
        saida.save(JOGO / pose, optimize=True)
        pecas = {}
        if item.get("olhos"):
            # Piscar: os olhos fechados da neutra. Falar: a boca aberta ou a fechada dela, a que
            # for diferente da boca desta expressão.
            fechado = cabeca.copy()
            for qual in ("olhos", "boca"):
                p = registro[item["pose"]][qual]
                fechado.alpha_composite(Image.open(JOGO / p["arquivo"]).convert("RGBA"), (p["pos"][0] - x0, p["pos"][1] - y0))
            atual = liso(saida.crop((x0, y0, x1, y1)))
            outra_boca = base if item["boca_fechada"] else liso(fechado)
            for qual, alvo in (("olhos", liso(fechado)), ("boca", outra_boca)):
                im, (px, py), _ = peca(atual, alvo, alfa, mudou(atual, alvo, poligono(item[qual], lado)))
                arquivo = nome_da_peca(pose, qual)
                im.save(JOGO / arquivo, lossless=True, method=6)
                pecas[qual] = {"arquivo": arquivo, "pos": [px + x0, py + y0]}
            registro[pose] = pecas
        print(f"{pose} cc {cc:.3f}")
        linhas.append(({"pose": pose, "caixa": item["caixa"]}, saida, pecas, []))
    REGISTRO.write_text(json.dumps(dict(sorted(registro.items())), indent=1) + "\n", encoding="utf-8")
    conferencia(linhas, staging / "conferencia-expressoes.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
