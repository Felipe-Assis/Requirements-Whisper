"""Âncoras de cabeça dos sprites para os emotes (offline, CPU).

Lê as declarações `image <tag> <atributos> = "images/..."` das pastas de pose e mede no
canal alpha de cada PNG o topo real da cabeça (incluindo cabelo/penteado) e o
centro horizontal da cabeça. Grava proporções do canvas em
game/data/emotes_cabecas.json; o runtime multiplica pelos limites atuais do
sprite (posição, zoom e transformações), então a âncora acompanha a pose.

Uso: py -3 tools/emotes_cabecas.py [--check]
"""
import argparse
import json
from pathlib import Path
import re

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "game/data/emotes_cabecas.json"
FAVOR_PESSOAS = ("aline", "bento", "helena", "malu", "nara", "sergio")
DECL = re.compile(r'^\s*image\s+(\w+)\s+([\w ]+?)\s*=\s*"(images/(?:characters/|evolucao/(?:figurinos|harmonizacao|gente)/)[^"]+\.png)"', re.M)
TELAO = re.compile(r'^\s*image\s+(\w+)\s+(telao [\w ]+?)\s*=\s*telao_chamada\("\w+ (\w+)"\)', re.M)


def measure(path):
    alpha = np.asarray(Image.open(path).getchannel("A"), dtype=np.uint8)
    height, width = alpha.shape
    solid = alpha > 40
    rows = np.where(solid.sum(axis=1) >= 6)[0]
    if not len(rows):
        return None
    top = int(rows[0])
    # Faixa do rosto/cabeça logo abaixo do topo: evita que rabo de cavalo ou
    # mão levantada puxem o centro para o lado.
    band = solid[top + int(.03 * height): top + int(.10 * height)]
    centers, widths = [], []
    for row in band:
        xs = np.where(row)[0]
        if len(xs):
            centers.append((xs[0] + xs[-1]) / 2)
            widths.append(xs[-1] - xs[0])
    center = float(np.median(centers)) if centers else width / 2
    head = float(np.median(widths)) if widths else width * .2
    return [round(center / width, 4), round(top / height, 4), round(head / width, 4)]


def no_telao(path):
    """Medida da pessoa dentro da moldura de telao_chamada (cenas_saude.rpy)."""
    centro, topo, cabeca = measure(path)
    largura, altura = (.92 * lado for lado in Image.open(path).size)
    return [round((30 + 400 + (centro - .5) * largura) / 860, 4), round((34 + 24 + topo * altura) / 510, 4),
            round(cabeca * largura / 860, 4)]


def build():
    data = {}
    # Looks que joice.rpy declara em laço.
    for look in ("casual_preto", "praia"):
        for png in sorted((ROOT / "game/images/evolucao/figurinos").glob(f"joice_{look}_*.png")):
            data.setdefault("joice", {})[png.stem[len("joice_"):]] = measure(png)
    for rpy in sorted((ROOT / "game").rglob("*.rpy")):
        if "/tests/" in rpy.as_posix():
            continue
        texto = rpy.read_text(encoding="utf-8")
        for tag, attrs, pose in TELAO.findall(texto):
            data.setdefault(tag, {})[attrs] = no_telao(ROOT / f"game/images/characters/{tag}/{pose}.png")
        for tag, attrs, image in DECL.findall(texto):
            # As poses de cena única (gente_*) entram com o tag de quem fala e usam a medida padrão dele.
            if "portrait" in attrs.split() or tag.startswith("gente_"):
                continue
            path = ROOT / "game" / image
            if not path.is_file():
                continue
            value = measure(path)
            if value:
                data.setdefault(tag, {})[" ".join(attrs.split())] = value
    result = {}
    for tag, poses in sorted(data.items()):
        values = np.array(list(poses.values()))
        result[tag] = {"default": [round(float(v), 4) for v in np.median(values, axis=0)],
                       "poses": dict(sorted(poses.items()))}
    # Favores exibem a pessoa com a tag genérica favor_pessoa (Image(caminho));
    # a âncora usa a medida do próprio arquivo mostrado.
    arquivos = {}
    for nome in FAVOR_PESSOAS:
        for png in sorted((ROOT / "game/images/characters" / nome).glob("*.png")):
            if png.stem == "portrait":
                continue
            value = measure(png)
            if value:
                arquivos[f"{nome}/{png.stem}"] = value
    return {"about": "Proporções [centro_x, topo_y, largura_cabeca] do canvas do sprite; geradas por tools/emotes_cabecas.py.",
            "tags": result, "arquivos_favor_pessoa": arquivos}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="falha se o JSON não corresponder aos sprites atuais")
    args = parser.parse_args()
    data = build()
    text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            raise SystemExit("emotes_cabecas.json desatualizado")
        print("ok")
        return
    OUT.write_text(text, encoding="utf-8")
    print(json.dumps({"tags": len(data["tags"]), "poses": sum(len(t["poses"]) for t in data["tags"].values())}))


if __name__ == "__main__":
    main()
