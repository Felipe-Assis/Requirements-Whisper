"""Fotografa a chegada ao escritório antes e depois da evolução visual.

  python tools/evolucao25d/capturar.py <pasta> [--anima]
  python tools/evolucao25d/capturar.py <pasta> --casa-rua   # quarto da manhã e avenida à noite

Grava <pasta>/antes e <pasta>/depois em PNG 1920x1080; com --anima, também
<pasta>/fala.webp (Emily se apresentando, depois). Abre a janela do jogo.
"""

import os
import subprocess
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
SDK = os.environ.get("RENPY_SDK", "C:/Program Files (x86)/renpy-8.5.3-sdk")


SUITE = "casa_rua_capturas" if "--casa-rua" in sys.argv else "evolucao25d_capturas"


def rodar(pasta, **extra):
    pasta.mkdir(parents=True, exist_ok=True)
    ambiente = dict(os.environ, RW_EV_DIR=pasta.as_posix(), RENPY_HIGHDPI="1", **extra)
    subprocess.run([f"{SDK}/lib/py3-windows-x86_64/python.exe", f"{SDK}/renpy.py", str(RAIZ), "test",
                    SUITE, "--savedir", str(pasta / "saves")], env=ambiente, check=True, timeout=600)


def main():
    pasta = Path(sys.argv[1]).resolve()
    if "--anima" in sys.argv:
        rodar(pasta / "anima", RW_EV_ANIMA="1")
        nomes = sorted((pasta / "anima").glob("anima_*.png"))
        if len(nomes) != 75:
            raise SystemExit(f"{len(nomes)} quadros em vez de 75: algo avançou a cena.")
        quadros = [Image.open(n).convert("RGB").resize((960, 540), Image.LANCZOS) for n in nomes]
        quadros[0].save(pasta / "fala.webp", save_all=True, append_images=quadros[1:], duration=67, loop=0, quality=75)
        return
    rodar(pasta / "antes", RW_EV_ANTES="1")
    rodar(pasta / "depois")


if __name__ == "__main__":
    main()
