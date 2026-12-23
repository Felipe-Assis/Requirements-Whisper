"""Fotografa as cenas recompostas em planos (sala do campus e chegada ao escritório).

  python tools/evolucao25d/capturar_profundidade.py <pasta> [campus] [escritorio] [--anima]

Grava PNG 1920x1080 em <pasta>; com --anima, grava <cena>.webp com a câmera em
movimento. Abre a janela do jogo. Para comparar, rode também num checkout anterior.
"""

import os
import subprocess
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capturar import RAIZ, SDK  # noqa: E402

QUADROS = {"campus": 90, "escritorio": 180}
CENAS = tuple(QUADROS)


def main():
    pasta = Path(sys.argv[1]).resolve()
    pasta.mkdir(parents=True, exist_ok=True)
    anima = "--anima" in sys.argv
    ambiente = dict(os.environ, RW_EV_DIR=pasta.as_posix(), RENPY_HIGHDPI="1")
    if anima:
        ambiente["RW_EV_ANIMA"] = "1"
    cenas = [c for c in CENAS if c in sys.argv] or list(CENAS)
    ambiente["RW_PF_CENAS"] = " ".join(cenas)
    subprocess.run([f"{SDK}/lib/py3-windows-x86_64/python.exe", f"{SDK}/renpy.py", str(RAIZ), "test",
                    "profundidade_capturas", "--savedir", str(pasta / "saves")], env=ambiente, check=True, timeout=600)
    for cena in cenas:
        if anima:
            nomes = sorted(pasta.glob(cena + "[_-]*_*.png") if cena == "escritorio" else pasta.glob(cena + "_*.png"))
            if len(nomes) != QUADROS[cena]:
                raise SystemExit(f"{len(nomes)} quadros em vez de {QUADROS[cena]}: algo avançou a cena.")
            quadros = [Image.open(n).convert("RGB").resize((960, 540), Image.LANCZOS) for n in nomes]
            quadros[0].save(pasta / f"{cena}.webp", save_all=True, append_images=quadros[1:], duration=67, loop=0, quality=78)


if __name__ == "__main__":
    main()
