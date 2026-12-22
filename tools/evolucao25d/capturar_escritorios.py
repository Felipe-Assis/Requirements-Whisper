"""Fotografa a chegada nos escritórios das rotas startup e corporativo.

  python tools/evolucao25d/capturar_escritorios.py <pasta> [startup] [corporativo] [--antes] [--anima]

Grava PNG 1920x1080 em <pasta>. Com --antes, usa a arte original, sem primeiro plano nem
câmera; com --anima, grava <cena>.webp com seis segundos de câmera. Abre a janela do jogo.
"""

import os
import subprocess
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capturar import RAIZ, SDK  # noqa: E402

CENAS = ("startup", "corporativo")


def main():
    pasta = Path(sys.argv[1]).resolve()
    pasta.mkdir(parents=True, exist_ok=True)
    cenas = [c for c in CENAS if c in sys.argv] or list(CENAS)
    anima = "--anima" in sys.argv
    ambiente = dict(os.environ, RW_EV_DIR=pasta.as_posix(), RENPY_HIGHDPI="1", RW_PF_CENAS=" ".join(cenas))
    if anima:
        ambiente["RW_EV_ANIMA"] = "1"
    if "--antes" in sys.argv:
        ambiente["RW_EV_ANTES"] = "1"
    subprocess.run([f"{SDK}/lib/py3-windows-x86_64/python.exe", f"{SDK}/renpy.py", str(RAIZ), "test",
                    "prof_escritorios_capturas", "--savedir", str(pasta / "saves")], env=ambiente, check=True, timeout=900)
    for cena in cenas if anima else ():
        nomes = sorted(pasta.glob(cena + "_*.png"))
        if len(nomes) != 90:
            raise SystemExit(f"{len(nomes)} quadros em vez de 90: algo avançou a cena.")
        quadros = [Image.open(n).convert("RGB").resize((960, 540), Image.LANCZOS) for n in nomes]
        quadros[0].save(pasta / f"{cena}.webp", save_all=True, append_images=quadros[1:], duration=67, loop=0, quality=78)
        for n in nomes:
            n.unlink()


if __name__ == "__main__":
    main()
