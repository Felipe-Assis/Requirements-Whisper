"""Monta os planos de um cenário recomposto: fundo, móvel do meio e primeiríssimo plano.

  python tools/cenarios/planos_escritorios.py <planos.json> <staging> [previa.png]

O fundo e o móvel (sobre magenta) saem da mesma arte-chave, então ficam alinhados pixel
a pixel. Grava em game/images/planos/: <nome>_fundo.webp, <nome>_meio.webp,
<nome>_frente.webp e, com "composto", <nome>.webp (fundo + móvel, para as ampliações do
cena_olhar quando ele acontece neste plano).
planos.json: {"nome", "fundo", "meio", "folha": ids no staging, "sobe": pixels que o móvel
sobe, "estica": altura abaixo da qual ele se alonga, "retoques": [[de x0,y0,x1,y1, para x,y]], "pecas": [{"caixa", "escala", "em",
"desfoque", "luz"}], "telas": [quatro cantos de cada celular aceso, no staging],
"previa": [["images/characters/...", x, zoom]], "piso": [horizonte, altura]}.
"""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, TELA, sem_magenta  # noqa: E402


def subir(im, dy, estica):
    # De "estica" para baixo o tampo se alonga para cobrir o que o móvel subiu.
    if not dy:
        return im
    fora = Image.new("RGBA", TELA, (0, 0, 0, 0))
    fora.paste(im.crop((0, dy, TELA[0], estica)), (0, 0))
    base = im.crop((0, estica, TELA[0], TELA[1]))
    fora.paste(base.resize((TELA[0], TELA[1] - estica + dy), Image.LANCZOS), (0, estica - dy))
    return fora


def so_a_peca(im):
    """Tira os pedaços das peças vizinhas que entraram na caixa."""
    a = np.array(im)
    n, grupos, dados, _ = cv2.connectedComponentsWithStats((a[..., 3] > 20).astype(np.uint8))
    if n > 2:
        maior = 1 + int(np.argmax(dados[1:, cv2.CC_STAT_AREA]))
        a[cv2.dilate((grupos == maior).astype(np.uint8), np.ones((3, 3))) == 0] = 0
    return Image.fromarray(a)


def tela_do_app():
    """A lista do mês do app, sem texto: neste tamanho ele não se leria nem se traduz."""
    im = Image.new("RGB", (300, 620), "#f4f0fb")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 300, 120), fill="#5b2bb0")
    d.rounded_rectangle((70, 66, 230, 88), 8, fill="#e9e0fa")
    d.rounded_rectangle((18, 142, 282, 226), 14, fill="#b9ec62")
    d.rounded_rectangle((80, 174, 220, 196), 8, fill="#2a1d45")
    for y in range(250, 590, 84):
        d.rounded_rectangle((18, y, 282, y + 66), 10, fill="#ffffff", outline="#b9ec62", width=4)
        d.rounded_rectangle((30, y + 12, 72, y + 54), 8, fill="#b9ec62")
        d.rounded_rectangle((88, y + 26, 168, y + 40), 5, fill="#4a3f63")
        d.rounded_rectangle((210, y + 26, 268, y + 40), 5, fill="#4a3f63")
    return im


def acende(im, quad):
    """Projeta o app na tela clara de um celular; moldura, recorte e dedos ficam."""
    a = np.array(im.convert("RGBA"))
    app = np.array(tela_do_app())
    alto, largo = app.shape[:2]
    origem = np.float32([(0, 0), (largo, 0), (largo, alto), (0, alto)])
    m = cv2.getPerspectiveTransform(origem, np.float32(quad))
    proj = cv2.warpPerspective(app, m, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    dentro = np.zeros(a.shape[:2], np.uint8)
    cv2.fillConvexPoly(dentro, np.int32(np.round(quad)), 1)
    clara = np.clip((a[..., :3].min(axis=2).astype(float) - 120) / 60, 0, 1) * dentro
    a[..., :3] = (a[..., :3] * (1 - clara[..., None]) + proj * clara[..., None]).astype(np.uint8)
    return Image.fromarray(a)


def frente(folha, pecas):
    quadro = Image.new("RGBA", TELA, (0, 0, 0, 0))
    for p in pecas:
        peca = so_a_peca(folha.crop(p["caixa"]))
        peca = peca.resize((round(peca.width * p["escala"]), round(peca.height * p["escala"])), Image.LANCZOS)
        if p.get("espelha"):
            peca = peca.transpose(Image.FLIP_LEFT_RIGHT)
        alfa = peca.getchannel("A")
        peca = ImageEnhance.Brightness(peca.convert("RGB")).enhance(p.get("luz", 1.0))
        peca.putalpha(alfa)
        # Margem maior que a tela: o desfoque não clareia o que sai pela borda.
        plano = Image.new("RGBA", (TELA[0] + 400, TELA[1] + 400), (0, 0, 0, 0))
        plano.paste(peca, (p["em"][0] + 200, p["em"][1] + 200))
        # Cor pré-multiplicada, senão a borda desfocada escurece.
        r = p.get("desfoque", 6)
        plano = plano.convert("RGBa").filter(ImageFilter.GaussianBlur(r)).convert("RGBA")
        quadro.alpha_composite(plano.crop((200, 200, 200 + TELA[0], 200 + TELA[1])))
    return quadro


def main(planos, staging, previa=None):
    dados = json.loads(Path(planos).read_text("utf-8"))
    abre = lambda chave: Image.open(Path(staging) / dados[chave] / "out.png")  # noqa: E731
    fundo = abre("fundo").convert("RGB")
    for x0, y0, x1, y1, x, y in dados.get("retoques", []):
        fundo.paste(fundo.crop((x0, y0, x1, y1)), (x, y))
    fundo = fundo.resize(TELA, Image.LANCZOS)
    meio = sem_magenta(abre("meio"))
    for quad in dados.get("telas", []):
        meio = acende(meio, quad)
    meio = subir(meio.resize(TELA, Image.LANCZOS), dados.get("sobe", 0), dados.get("estica", 850))
    perto = frente(sem_magenta(abre("folha")), dados["pecas"])
    inteiro = fundo.convert("RGBA")
    inteiro.alpha_composite(meio)
    saida = JOGO / "images" / "planos"
    saida.mkdir(parents=True, exist_ok=True)
    nome = dados["nome"]
    fundo.save(saida / f"{nome}_fundo.webp", quality=90, method=6)
    meio.save(saida / f"{nome}_meio.webp", quality=90, method=6)
    perto.save(saida / f"{nome}_frente.webp", quality=88, method=6)
    if dados.get("composto"):
        inteiro.convert("RGB").save(saida / f"{nome}.webp", quality=90, method=6)
    if previa:
        tela = fundo.convert("RGBA")
        horizonte, por_zoom = dados["piso"]
        for arquivo, x, z in dados["previa"]:
            s = Image.open(JOGO / arquivo).convert("RGBA")
            s = s.resize((round(s.width * z), round(s.height * z)), Image.LANCZOS)
            y = round(horizonte + por_zoom * z) - s.height
            s = s.crop((0, 0, s.width, min(s.height, TELA[1] - y)))
            tela.alpha_composite(s, (max(0, round(x - s.width / 2)), max(0, y)))
        tela.alpha_composite(meio)
        tela.alpha_composite(perto)
        tela.convert("RGB").save(previa)


if __name__ == "__main__":
    main(*sys.argv[1:])
