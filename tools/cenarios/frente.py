"""Monta a camada de primeiro plano de um cenário a partir de uma folha de peças.

  python tools/cenarios/frente.py <folha.png> <montagem.json> <saida.webp> [previa.png]

A folha tem objetos sobre magenta puro (prompts em docs/evolucao25d/prompts/).
A montagem lista as peças de trás para a frente, em pixels da folha e da tela
1920x1080: {"cenario": "images/bg/...", "pecas": [{"caixa": [x0, y0, x1, y1],
"escala": 1.2, "em": [x, y]}]}. A prévia mostra o cenário com a camada e com
dois personagens nas posições left_zoom e right_zoom, para conferir mãos e rostos.
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
JOGO = RAIZ / "game"
TELA = (1920, 1080)


def sem_magenta(im):
    r, g, b = im.convert("RGB").split()
    excesso = ImageChops.subtract(ImageChops.darker(r, b), g)
    alfa = excesso.point(lambda v: max(0, min(255, (150 - v) * 255 // 110)))
    # Um pixel para dentro: a borda do recorte guarda reflexo do magenta.
    alfa = alfa.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6))
    limpo = Image.merge("RGB", (ImageChops.subtract(r, excesso), g, ImageChops.subtract(b, excesso)))
    limpo.putalpha(alfa)
    return limpo


def cobrir(im):
    alto = im.width * 9 // 16
    topo = (im.height - alto) // 2
    return im.convert("RGB").crop((0, topo, im.width, topo + alto)).resize(TELA, Image.LANCZOS)


def main(folha, montagem, saida, previa=None):
    folha = sem_magenta(Image.open(folha))
    dados = json.loads(Path(montagem).read_text("utf-8"))
    quadro = Image.new("RGBA", TELA, (0, 0, 0, 0))
    for p in dados["pecas"]:
        peca = folha.crop(p["caixa"])
        peca = peca.resize((round(peca.width * p["escala"]), round(peca.height * p["escala"])), Image.LANCZOS)
        x, y = p["em"]
        recorte = peca.crop((max(0, -x), max(0, -y), min(peca.width, TELA[0] - x), min(peca.height, TELA[1] - y)))
        quadro.alpha_composite(recorte, (max(0, x), max(0, y)))
    limpo = Image.new("RGBA", TELA, (0, 0, 0, 0))
    limpo.paste(quadro, mask=quadro.getchannel("A").point(lambda v: 255 if v > 3 else 0))
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    limpo.save(saida, quality=90, method=6)
    if previa:
        tela = cobrir(Image.open(JOGO / dados["cenario"])).convert("RGBA")
        for nome, lado in dados.get("previa", []):
            s = Image.open(JOGO / nome).convert("RGBA").resize((614, 922), Image.LANCZOS)
            tela.alpha_composite(s, (round((TELA[0] - 614) * lado), TELA[1] - 922))
        tela.alpha_composite(limpo)
        tela.convert("RGB").save(previa)


if __name__ == "__main__":
    main(*sys.argv[1:])
