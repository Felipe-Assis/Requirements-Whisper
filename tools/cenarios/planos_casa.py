"""Monta os planos separados (meio e frente) de um cenário a partir de folhas em magenta.

  python tools/cenarios/planos_casa.py <montagem.json> <pasta das folhas> [previa.png]

A montagem diz, por saída, a tela 1920x1080 e as peças de trás para a frente:
  {"fundo": "images/bg/...", "saidas": {"images/frente/x.webp": {"desfoque": 5, "pecas": [
      {"folha": "rua_meio", "caixa": [x0, y0, x1, y1], "escala": 0.5, "em": [x, y], "sombra": [cx, cy, larg, alt, alfa]}]}}}
"recorte_de": [cheio, limpo] com "contorno" (pontos na tela) recorta o que sumiu entre
dois fundos alinhados, em vez de usar peças. "tamanho" grava a peça sozinha nesse tamanho, fora da tela cheia.
Diferente de frente.py, só tira o magenta da borda: vermelhos e vinhos ficam intactos.
"""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from scipy import ndimage

RAIZ = Path(__file__).resolve().parents[2]
JOGO = RAIZ / "game"
TELA = (1920, 1080)


def sem_magenta(im):
    r, g, b = im.convert("RGB").split()
    excesso = ImageChops.subtract(ImageChops.darker(r, b), g)
    alfa = excesso.point(lambda v: max(0, min(255, (190 - v) * 255 // 110)))
    alfa = alfa.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    borda = alfa.filter(ImageFilter.MinFilter(9)).point(lambda v: 0 if v > 250 else 255)
    tira = ImageChops.multiply(excesso, borda)
    limpo = Image.merge("RGB", (ImageChops.subtract(r, tira), g, ImageChops.subtract(b, tira)))
    limpo.putalpha(alfa)
    return limpo


def recorte(cheio, limpo, contorno, sempre=()):
    """Máscara do objeto que existe em `cheio` e não em `limpo`. O contorno traçado manda;
    a diferença entre os dois fundos só decide a faixa de 5 px em volta dele."""
    traco = Image.new("L", cheio.size, 0)
    ImageDraw.Draw(traco).polygon([tuple(p) for p in contorno], fill=255)
    a, b = (np.asarray(im.filter(ImageFilter.GaussianBlur(0.8)), dtype=np.int16) for im in (cheio, limpo))
    dif = np.abs(a - b).max(axis=2) > 24
    traco = np.pad(np.asarray(traco) > 0, 20, mode="edge")
    dentro = ndimage.binary_erosion(traco, iterations=5)[20:-20, 20:-20]
    perto = ndimage.binary_dilation(traco, iterations=5)[20:-20, 20:-20]
    m = ndimage.binary_fill_holes(dentro | (perto & dif))
    m = np.pad(m, 20, mode="edge")
    m = ndimage.binary_opening(m, iterations=3)[20:-20, 20:-20]
    m = Image.fromarray((m * 255).astype(np.uint8))
    for parte in sempre:  # madeira contra madeira: a diferença não enxerga a borda
        ImageDraw.Draw(m).polygon([tuple(p) for p in parte], fill=255)
    return m.filter(ImageFilter.GaussianBlur(0.8))


def peca(folhas, p):
    im = sem_magenta(Image.open(folhas / p["folha"] / "out.png"))
    for vizinho in p.get("apaga", []):  # pedaço da peça ao lado que entrou na caixa
        im.paste((0, 0, 0, 0), tuple(vizinho))
    im = im.crop(p["caixa"])
    im = im.resize((round(im.width * p["escala"]), round(im.height * p["escala"])), Image.LANCZOS)
    if "estica" in p:  # a peça acaba na borda da folha; a última faixa vai até a base da tela
        faixa = im.crop((0, im.height - 12, im.width, im.height - 4)).resize((im.width, p["estica"]))
        maior = Image.new("RGBA", (im.width, im.height - 4 + p["estica"]), (0, 0, 0, 0))
        maior.paste(im, (0, 0))
        maior.paste(faixa, (0, im.height - 4))
        im = maior
    if "luz" in p:
        im = Image.merge("RGBA", [c.point(lambda v, k=k: min(255, round(v * k))) for c, k in zip(im.split(), (*p["luz"], 1.0))])
    return im


def cola(quadro, im, em):
    camada = Image.new("RGBA", quadro.size, (0, 0, 0, 0))
    camada.paste(im, tuple(em))
    quadro.alpha_composite(camada)


def desfoca(im, raio):
    """Desfoque com alfa pré-multiplicado e a borda da tela repetida, para não clarear os cantos."""
    m = raio * 4
    a = np.asarray(im, dtype=np.float32)
    a = np.pad(a, ((m, m), (m, m), (0, 0)), mode="edge")
    alfa = a[..., 3:] / 255
    cor = Image.fromarray((a[..., :3] * alfa).round().astype(np.uint8)).filter(ImageFilter.GaussianBlur(raio))
    al = Image.fromarray(a[..., 3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(raio))
    al_f = np.asarray(al, dtype=np.float32)[..., None] / 255
    rgb = np.where(al_f > 0.004, np.asarray(cor, dtype=np.float32) / np.maximum(al_f, 0.004), 0).clip(0, 255)
    fim = np.dstack([rgb, np.asarray(al, dtype=np.float32)]).round().astype(np.uint8)
    return Image.fromarray(fim[m:-m, m:-m], "RGBA")


def main(montagem, folhas, previa=None):
    dados = json.loads(Path(montagem).read_text("utf-8"))
    folhas = Path(folhas)
    tela = Image.open(JOGO / dados["fundo"]).convert("RGBA").resize(TELA, Image.LANCZOS)
    for destino, s in dados["saidas"].items():
        quadro = Image.new("RGBA", tuple(s.get("tamanho", TELA)), (0, 0, 0, 0))
        if "recorte_de" in s:
            cheio, limpo = (Image.open(JOGO / n).convert("RGB").resize(TELA, Image.LANCZOS) for n in s["recorte_de"])
            quadro = cheio.convert("RGBA")
            quadro.putalpha(recorte(cheio, limpo, s["contorno"], s.get("sempre", ())))
        for p in s.get("pecas", []):
            if "sombra" in p:
                x, y, w, h, alfa = p["sombra"]
                mancha = Image.new("L", quadro.size, 0)
                ImageDraw.Draw(mancha).ellipse((x - w // 2, y - h // 2, x + w // 2, y + h // 2), fill=alfa)
                sombra = Image.new("RGBA", quadro.size, (14, 10, 18, 0))
                sombra.putalpha(mancha.filter(ImageFilter.GaussianBlur(max(3, h // 4))))
                quadro.alpha_composite(sombra)
            im = peca(folhas, p)
            if "reflexo" in p:
                esp = im.transpose(Image.FLIP_TOP_BOTTOM)
                esp.putalpha(esp.getchannel("A").point(lambda v: round(v * p["reflexo"])))
                cola(quadro, esp.filter(ImageFilter.GaussianBlur(3)), (p["em"][0], p["em"][1] + round(im.height * 0.985)))
            cola(quadro, im, p["em"])
        if s.get("desfoque"):
            quadro = desfoca(quadro, s["desfoque"])
        arquivo = JOGO / destino
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        quadro.save(arquivo, quality=90, method=6)
        cola(tela, quadro, s.get("em", (0, 0)))
        print(destino, quadro.size, arquivo.stat().st_size // 1024, "KB")
    if previa:
        tela.convert("RGB").save(previa)


if __name__ == "__main__":
    main(*sys.argv[1:])
