"""Captura as variantes de camadas e rostos e monta animações e fotos.

  python tools/camadas/capturar.py          # tudo
  python tools/camadas/capturar.py --demo   # abre a demonstração

Precisa de Pillow e da pasta de --temp.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools" / "camera25d"))
from capturar import FPS, tem_borda_vazia  # noqa: E402

SAIDA = RAIZ / "docs" / "camadas"
# Quadro de cada foto, ligado às falas da demonstração (câmera já parada).
FOTOS = {"geral": 10, "esquerda": 108, "direita": 156, "sem-caixa": 221, "sem-caixa-dir": 257}
# Soma dos fala(n) da demonstração.
QUADROS = 285
# Rosto de Emily no quadro geral de 1920x1080 (câmera parada).
ROSTO = (250, 165, 450, 345)


def anima(imagens, arquivo, tamanho, passo=1):
    quadros = [im.resize(tamanho, Image.LANCZOS) for im in imagens]
    quadros[0].save(SAIDA / arquivo, save_all=True, append_images=quadros[1:],
                    duration=round(1000 * passo / FPS), loop=0, quality=72, method=4)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sdk", default="C:/Program Files (x86)/renpy-8.5.3-sdk")
    p.add_argument("--temp", default="X:/dev-tmp/requirements-whisper/camadas")
    p.add_argument("--demo", action="store_true")
    p.add_argument("--quadros", help="pasta de quadros já gravados: só monta, sem abrir o jogo")
    a = p.parse_args()
    motor = [f"{a.sdk}/lib/py3-windows-x86_64/python.exe", f"{a.sdk}/renpy.py", str(RAIZ)]
    pasta = Path(a.quadros or tempfile.mkdtemp(prefix="captura-", dir=a.temp))
    ambiente = dict(os.environ, RW_CAM25_DIR=pasta.as_posix(), RENPY_HIGHDPI="1")
    saves = ["--savedir", str(pasta / "saves")]
    try:
        if a.demo:
            return subprocess.call(motor + saves, env=dict(ambiente, RW_CAMADAS_DEMO="1"))
        if not a.quadros:
            subprocess.run(motor + ["test", "camadas_capturas", *saves], env=ambiente, check=True, timeout=900)
        SAIDA.mkdir(parents=True, exist_ok=True)
        ruins = []
        for vid in "abcde":
            imagens = [Image.open(n).convert("RGB") for n in sorted(pasta.glob(vid + "_[0-9]*.png"))]
            if not imagens:
                raise SystemExit(f"Sem quadros da variante {vid}.")
            if len(imagens) != QUADROS:
                raise SystemExit(f"Variante {vid}: {len(imagens)} quadros em vez de {QUADROS}. Algo avançou a cena.")
            bordas = sum(tem_borda_vazia(im) for im in imagens)
            # Um quadro sim, um não: em 15 qps as cinco animações passavam de 35 MB.
            anima(imagens[::2], f"{vid}.webp", (800, 450), passo=2)
            for nome, n in FOTOS.items():
                imagens[n].save(SAIDA / f"{vid}-{nome}.webp", quality=88, method=6)
            if vid in "ab":
                # Só a parte com a câmera parada, para o recorte do rosto não sair do lugar.
                anima([im.crop(ROSTO) for im in imagens[:66]], f"{vid}-rosto.webp", (400, 360))
            print(vid, len(imagens), "quadros", imagens[0].size,
                  (SAIDA / f"{vid}.webp").stat().st_size // 1024, "KB, bordas vazias:", bordas)
            if bordas:
                ruins.append(vid)
        if ruins:
            raise SystemExit(f"Há quadros com borda vazia: {ruins}")
    finally:
        shutil.rmtree(pasta, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
