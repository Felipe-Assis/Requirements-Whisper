"""Fotografa o café e o refeitório antes e depois (1920x1080, com a caixa de fala).

  python tools/cenarios/capturar_cafes.py <pasta>

Abre a janela do jogo duas vezes. Grava <pasta>/antes e <pasta>/depois.
"""

import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SDK = os.environ.get("RENPY_SDK", "C:/Program Files (x86)/renpy-8.5.3-sdk")

base = Path(sys.argv[1]).resolve()
for nome, suite in (("depois", "cenas_cafes"), ("antes", "cenas_cafes_antes")):
    pasta = base / nome
    pasta.mkdir(parents=True, exist_ok=True)
    subprocess.run([f"{SDK}/lib/py3-windows-x86_64/python.exe", f"{SDK}/renpy.py", str(RAIZ), "test", suite,
                    "--savedir", str(base / "saves")], check=True, timeout=600,
                   env=dict(os.environ, RW_CAFES_DIR=pasta.as_posix(), RENPY_HIGHDPI="1"))
