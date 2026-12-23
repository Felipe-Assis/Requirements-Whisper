"""Monta os planos da rota startup a partir das artes geradas pelo Codex.

  python tools/cenarios/planos_startup.py <staging> [<plano> ...]     # grava em game/images/planos/
  python tools/cenarios/planos_startup.py <staging> --previa <saida.jpg> <plano> <lugar=sprite> ...

As receitas ficam em docs/evolucao25d/prompts/startup_rota-planos.json. "atras" são os
polígonos do móvel que ficam atrás das pessoas (cadeiras do outro lado da mesa): saem do
"meio" e entram no fundo. As posições vêm de PLANOS_STARTUP (game/data/planos_startup.rpy),
então a prévia usa os mesmos números do jogo, sem abrir o jogo.
"""

import ast
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, TELA, sem_magenta  # noqa: E402
from planos_escritorios import frente, subir  # noqa: E402

RECEITAS = JOGO.parent / "docs" / "evolucao25d" / "prompts" / "startup_rota-planos.json"
PLANOS = JOGO / "images" / "planos"


def registro():
    """PLANOS_STARTUP, lido do próprio arquivo do jogo."""
    texto = (JOGO / "data" / "planos_startup.rpy").read_text("utf-8")
    return ast.literal_eval(re.search(r"define PLANOS_STARTUP = (\{.*?\n\})", texto, re.S).group(1))


def tingir(im, cor, luz=1.0):
    """Multiplica pela cor da hora do dia; o alfa fica."""
    a = np.array(im.convert("RGBA")).astype(float)
    a[..., :3] *= np.array(cor) / 255 * luz
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def recorta_movel(nome, receita):
    """O móvel de um cenário que já existe, para as pessoas ficarem atrás dele."""
    arte = ImageOps.fit(Image.open(JOGO / "images" / receita["cenario"]).convert("RGB"), TELA, Image.LANCZOS)
    mascara = Image.new("L", (TELA[0] * 3, TELA[1] * 3))
    for poligono in receita["movel"]:
        ImageDraw.Draw(mascara).polygon([(x * 3, y * 3) for x, y in poligono], fill=255)
    arte.putalpha(mascara.resize(TELA, Image.LANCZOS))
    arte.save(PLANOS / f"{nome}_meio.webp", quality=90, method=6)


def montar(nome, receita, staging):
    if "cenario" in receita:
        recorta_movel(nome, receita)
        return
    abre = lambda chave: Image.open(Path(staging) / chave / "out.png")  # noqa: E731
    arte = abre(receita["fundo"]).convert("RGB")
    # "recorte": frações x0, y0, x1, y1. Sobe a linha do horizonte dos planos à mesa.
    x0, y0, x1, y1 = receita.get("recorte", (0, 0, 1, 1))
    arte = arte.crop((round(x0 * arte.width), round(y0 * arte.height), round(x1 * arte.width), round(y1 * arte.height)))
    fundo = arte.resize(TELA, Image.LANCZOS).convert("RGBA")
    if "meio" in receita:
        meio = subir(sem_magenta(abre(receita["meio"])).resize(TELA, Image.LANCZOS),
                     receita.get("sobe", 0), receita.get("estica", 850))
        for poligono in receita.get("atras", []):
            mascara = Image.new("L", TELA)
            ImageDraw.Draw(mascara).polygon([tuple(p) for p in poligono], fill=255)
            fundo.alpha_composite(Image.composite(meio, Image.new("RGBA", TELA), mascara))
            meio = Image.composite(Image.new("RGBA", TELA), meio, mascara)
        meio.save(PLANOS / f"{nome}_meio.webp", quality=90, method=6)
    for saida, origem, cor, luz in receita.get("tinge", []):
        tingir(Image.open(PLANOS / origem), cor, luz).save(PLANOS / saida, quality=88, method=6)
    if "pecas" in receita:
        frente(sem_magenta(abre(receita["folha"])), receita["pecas"]).save(PLANOS / f"{nome}_frente.webp", quality=88, method=6)
    fundo.convert("RGB").save(PLANOS / f"{nome}_fundo.webp", quality=90, method=6)


def previa(nome, pessoas, saida):
    dados = registro()[nome]
    tela = ImageOps.fit(Image.open(JOGO / dados["fundo"]).convert("RGBA"), TELA)
    horizonte, por_zoom = dados["piso"]
    for pessoa in pessoas:
        lugar, sprite = pessoa.split("=")
        x, z, desce = (tuple(dados["lugares"][lugar]) + (0,))[:3]
        s = Image.open(JOGO / "images" / "characters" / f"{sprite}.png").convert("RGBA")
        s = s.resize((round(s.width * z), round(s.height * z)), Image.LANCZOS)
        camada = Image.new("RGBA", TELA)
        camada.paste(s, (round(x - s.width / 2), round(horizonte + (por_zoom + desce) * z) - s.height))
        tela.alpha_composite(camada)
    for chave in ("meio", "frente"):
        if dados.get(chave):
            tela.alpha_composite(Image.open(JOGO / dados[chave]).convert("RGBA"))
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((40, 728, 1880, 1060), fill=(18, 40, 38, 150))
    for y in (580, 728):
        d.line((0, y, 1920, y), fill=(255, 0, 0, 160))
    tela.convert("RGB").save(saida, quality=88)


def main(args):
    staging = args.pop(0)
    if args and args[0] == "--previa":
        previa(args[2], args[3:], args[1])
        return
    receitas = json.loads(RECEITAS.read_text("utf-8"))
    for nome in args or receitas:
        montar(nome, receitas[nome], staging)
        print(nome)


if __name__ == "__main__":
    main(sys.argv[1:])
