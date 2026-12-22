"""Captura as variantes da câmera 2.5D e monta animações, fotos e manifesto.

  python tools/camera25d/capturar.py               # tudo
  python tools/camera25d/capturar.py --variantes e # só a variante E
  python tools/camera25d/capturar.py --demo        # abre a demonstração

Precisa de Pillow. Os quadros ficam em X:/dev-tmp e são apagados no fim, salvo
com --manter. O SDK também grava em game/saves: rode numa cópia ou worktree.
"""

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "docs" / "camera25d"
FPS = 15
# Quadro de cada foto: geral, foco na Emily, foco no Lucas (câmera já parada).
FOTOS = {"geral": 10, "esquerda": 60, "direita": 108}


def tem_borda_vazia(imagem):
    """A captura põe magenta atrás do fundo; ele só aparece se faltar cenário."""
    r, g, b = imagem.split()
    excesso = ImageChops.subtract(ImageChops.darker(r, b), g)
    largura, altura = imagem.size
    faixas = [(0, 0, largura, 3), (0, altura - 3, largura, altura),
              (0, 0, 3, altura), (largura - 3, 0, largura, altura)]
    return max(excesso.crop(f).getextrema()[1] for f in faixas) > 60


def monta(quadros, variante):
    vid = variante["id"]
    nomes = sorted(quadros.glob(vid + "_[0-9]*.png"))
    imagens = [Image.open(n).convert("RGB") for n in nomes]
    if not imagens:
        raise SystemExit(f"Sem quadros da variante {vid}.")
    bordas = [i for i, im in enumerate(imagens) if tem_borda_vazia(im)]
    arquivo = f"{vid}.webp"
    pequenas = [im.resize((960, 540), Image.LANCZOS) for im in imagens]
    pequenas[0].save(SAIDA / arquivo, save_all=True, append_images=pequenas[1:],
                     duration=round(1000 / FPS), loop=0, quality=72, method=4)
    fotos = {}
    for nome, n in FOTOS.items():
        fotos[nome] = f"{vid}-{nome}.webp"
        imagens[n].save(SAIDA / fotos[nome], quality=88, method=6)
    print(vid, len(imagens), "quadros", imagens[0].size,
          (SAIDA / arquivo).stat().st_size // 1024, "KB", "bordas vazias:", bordas or "nenhuma")
    return {"id": vid, "nome": variante["nome"],
            "ajustes": {k: v for k, v in variante.items() if k not in ("id", "nome")},
            "animacao": arquivo, "fotos": fotos, "quadros": len(imagens), "fps": FPS,
            "captura": list(imagens[0].size), "quadros_com_borda_vazia": len(bordas)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sdk", default="C:/Program Files (x86)/renpy-8.5.3-sdk")
    p.add_argument("--variantes", default="abcde")
    p.add_argument("--temp", default="X:/dev-tmp/requirements-whisper/camera25d")
    p.add_argument("--manter", action="store_true", help="não apaga os quadros")
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    motor = [f"{a.sdk}/lib/py3-windows-x86_64/python.exe", f"{a.sdk}/renpy.py", str(RAIZ)]
    pasta = Path(tempfile.mkdtemp(prefix="captura-", dir=a.temp))
    ambiente = dict(os.environ, RW_CAM25_DIR=pasta.as_posix(), RW_CAM25_VARIANTES=a.variantes,
                    RENPY_HIGHDPI="1")  # janela de 1920x1080 reais, sem a escala do Windows
    saves = ["--savedir", str(pasta / "saves")]
    try:
        if a.demo:
            return subprocess.call(motor + saves, env=dict(ambiente, RW_CAM25_DEMO="1"))
        subprocess.run(motor + ["test", "camera25d_capturas", *saves], env=ambiente, check=True, timeout=900)
        SAIDA.mkdir(parents=True, exist_ok=True)
        arquivo = SAIDA / "manifest.json"
        antigo = json.loads(arquivo.read_text("utf-8")) if arquivo.exists() else {"variantes": []}
        anteriores = {v["id"]: v for v in antigo["variantes"]}
        for v in json.loads((pasta / "variantes.json").read_text("utf-8")):
            if v["id"] in a.variantes:
                novo = monta(pasta, v)
                # As observações são escritas à mão e sobrevivem à recaptura.
                novo["observacoes"] = anteriores.get(v["id"], {}).get("observacoes", "")
                anteriores[v["id"]] = novo
        antigo["variantes"] = [anteriores[k] for k in sorted(anteriores)]
        arquivo.write_text(json.dumps(antigo, ensure_ascii=False, indent=2) + "\n", "utf-8")
        if any(v["quadros_com_borda_vazia"] for v in antigo["variantes"]):
            raise SystemExit("Há quadros com borda vazia.")
    finally:
        if a.manter:
            print("Quadros em", pasta)
        else:
            shutil.rmtree(pasta, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
