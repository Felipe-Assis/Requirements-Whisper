"""Gera as peças da arena de "Feche a saída" em game/images/evolucao/rede/.

  python tools/rede/sprites.py [--chrome <chrome-headless-shell>] [--so fundo1 malha ...]

O desenho está em sprites.html, com o mesmo traço do protótipo aprovado. Na arena do jogo
nada é desenhado a cada quadro: só se colam estas imagens (game/scripts/mechanics/rede_arena.rpy).
Peças com "@2" têm o dobro da resolução, e o Ren'Py já mostra no tamanho certo.
"""
import argparse
import base64
import io
import json
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
SAIDA = AQUI.parents[1] / "game" / "images" / "evolucao" / "rede"
FUNDOS = {"fundo1", "fundo2", "fundo3"}
# Sem "@2": as de luz podem esticar; fundo e malha já saem na resolução da arena.
UM_PARA_UM = {"halo", "clarao", "brasa", "malha"} | FUNDOS | {"feixe_" + k for k in ("senha", "email", "sms", "app", "chave")}


def navegador():
    achados = sorted((Path.home() / "AppData/Local/ms-playwright").glob("chromium_headless_shell-*/*/*headless*shell*.exe"))
    if not achados:
        raise SystemExit("Informe --chrome: não achei o chrome-headless-shell do Playwright.")
    return achados[-1]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--chrome", type=Path)
    p.add_argument("--so", nargs="+", help="grava só estas peças; as outras ficam como estão")
    op = p.parse_args()
    chrome = op.chrome or navegador()
    with tempfile.TemporaryDirectory() as perfil:
        dom = subprocess.run([str(chrome), "--headless", "--disable-gpu", "--user-data-dir=" + perfil, "--dump-dom",
                              (AQUI / "sprites.html").as_uri()], capture_output=True, timeout=120).stdout.decode("utf-8")
    SAIDA.mkdir(parents=True, exist_ok=True)
    pecas = re.findall(r'<pre id="(\w+)">([^<]+)</pre>', dom)
    if "<title>pronto</title>" not in dom or not pecas:
        raise SystemExit("A página não terminou de desenhar.")
    gravadas = 0
    for nome, dados in pecas:
        if op.so and nome not in op.so:
            continue
        im = Image.open(io.BytesIO(base64.b64decode(dados)))
        destino = SAIDA / (nome + ("" if nome in UM_PARA_UM else "@2") + ".webp")
        if nome in FUNDOS:
            im.convert("RGB").save(destino, quality=90, method=6)
        else:
            # A brasa é só um brilho borrado: com perda fica igual e bem menor.
            im.save(destino, lossless=nome != "brasa", quality=90, method=6)
        gravadas += 1
    if not op.so or "etiqueta" in op.so:
        # Fundo dos textos da arena, esticado por Frame.
        etiqueta = Image.new("RGBA", (48, 48), (4, 18, 26, 0))
        ImageDraw.Draw(etiqueta).rounded_rectangle((0, 0, 47, 47), 16, fill=(4, 18, 26, 224))
        etiqueta.save(SAIDA / "etiqueta@2.webp", lossless=True, method=6)
        gravadas += 1
    print(json.dumps({"gravadas": gravadas, "bytes": sum(f.stat().st_size for f in SAIDA.glob("*.webp"))}))


if __name__ == "__main__":
    main()
