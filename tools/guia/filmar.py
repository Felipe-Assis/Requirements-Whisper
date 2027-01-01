"""Grava os clipes de curadoria/movimento.json no próprio motor.

    python tools/guia/filmar.py --saida X:/dev-tmp/requirements-whisper/guia/clipes --ffmpeg <ffmpeg.exe>
    python tools/guia/filmar.py ... --clipes movimento-camera-1,movimento-cidade-2   só esses

Copia game/ para uma pasta descartável, acrescenta filmador.rpy e grava um clipe por vez, com
saves isolados. Cada clipe sai mudo, em 24 quadros por segundo, com uma imagem parada de capa.
Os arquivos vão para docs/catalogo/guia/clipes/; montar.py os põe na página.
"""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageChops

RAIZ = Path(__file__).resolve().parents[2]
SDK = Path(r"C:\Program Files (x86)\renpy-8.5.3-sdk")
BASH = r"C:\Program Files\Git\bin\bash.exe"  # o bash do PATH pode ser o do WSL
DESTINO = RAIZ / "docs/catalogo/guia/clipes"
FPS = 24


def clipes():
    """Os clipes da curadoria, com o id que montar.py espera: <bloco>-<posição>."""
    blocos = json.loads((Path(__file__).parent / "curadoria/movimento.json").read_text(encoding="utf-8"))["blocos"]
    return [dict(c["gravar"], id=f"{b['id']}-{n}") for b in blocos for n, c in enumerate(b["clipes"], 1)]


def codificar(clipe, quadros, ffmpeg):
    nome = clipe["id"]
    esperado, achado = clipe["segundos"] * FPS, len(list(quadros.glob("*.png")))
    if achado < esperado:
        print(f"ERRO {nome}: {achado} de {esperado:.0f} quadros. Veja saida.txt.")
        return False
    # Três instantes: um brilho que pulsa pode estar igual no começo e no meio.
    inicio, *depois = (Image.open(quadros / f"{int(esperado * p):04d}.png").convert("L") for p in (0, 0.2, 0.35, 0.5))
    mudou = max((ImageChops.difference(inicio, q).histogram() for q in depois), key=lambda h: sum(h[13:]))
    if sum(mudou[13:]) < 0.001 * sum(mudou):  # parado dá 0,002%; uma pessoa respirando, mais de 1%
        print(f"ERRO {nome}: nada se mexe na primeira metade.")
        return False
    filtros = ["crop={2}:{3}:{0}:{1}".format(*clipe["corte"])] if clipe.get("corte") else []
    filtros += ["scale=960:540:flags=lanczos", "format=yuv420p"]
    DESTINO.mkdir(parents=True, exist_ok=True)
    subprocess.run([ffmpeg, "-nostdin", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(quadros / "%04d.png"),
                    "-vf", ",".join(filtros), "-an", "-c:v", "libx264", "-preset", "veryslow", "-crf", "27",
                    "-movflags", "+faststart", str(DESTINO / f"{nome}.mp4")], check=True)
    capa = Image.open(quadros / f"{round(clipe.get('capa', clipe['segundos'] / 2) * FPS):04d}.png").convert("RGB")
    if clipe.get("corte"):
        x, y, l, a = clipe["corte"]
        capa = capa.crop((x, y, x + l, y + a))
    capa.resize((960, 540), Image.LANCZOS).save(DESTINO / f"{nome}.webp", quality=80, method=6)
    print(f"{nome}: {achado} quadros, {(DESTINO / f'{nome}.mp4').stat().st_size // 1024} KB", flush=True)
    return True


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--saida", type=Path, required=True)
    p.add_argument("--ffmpeg", required=True)
    p.add_argument("--vez", type=Path, help="script que espera a vez de abrir o jogo")
    p.add_argument("--clipes", help="ids separados por vírgula; sem isso, todos")
    a = p.parse_args()
    if a.saida.resolve().is_relative_to(RAIZ):
        raise SystemExit("Use uma pasta fora do repositório.")
    lista = [c for c in clipes() if not a.clipes or c["id"] in a.clipes.split(",")]
    projeto, quadros, perfil = a.saida / "_projeto", a.saida / "quadros", a.saida / "_perfil"
    for pasta in (quadros, perfil):
        if pasta.exists():
            raise SystemExit(f"{pasta} já existe; apague ou use outra saída.")
        pasta.mkdir(parents=True)
    if not projeto.exists():
        shutil.copytree(RAIZ / "game", projeto / "game", ignore=shutil.ignore_patterns("saves", "cache", "__pycache__", "_deprecated", "*.rpyc"))
    shutil.copy2(Path(__file__).with_name("filmador.rpy"), projeto / "game/tests/filmador.rpy")
    # A lista de clipes é lida na compilação; o .rpyc antigo repetiria a rodada anterior.
    (projeto / "game/tests/filmador.rpyc").unlink(missing_ok=True)
    (a.saida / "clipes.json").write_text(json.dumps(lista, ensure_ascii=False), encoding="utf-8")
    ambiente = dict(os.environ, RW_FILME_LISTA=str(a.saida / "clipes.json"), RW_FILME_DIR=str(quadros), RENPY_HIGHDPI="1",
                    RENPY_PATH_TO_SAVES=str(perfil), SDL_AUDIODRIVER="dummy")
    with open(a.saida / "saida.txt", "w", encoding="utf-8") as saida:
        codigo = 75  # com fila, 75 é "sem vaga, repita"
        while codigo == 75:
            codigo = subprocess.run(([BASH, str(a.vez)] if a.vez else []) + [
                str(SDK / "lib/py3-windows-x86_64/python.exe"), str(SDK / "renpy.py"), str(projeto), "test", "guia_clipes",
                "--savedir", str(perfil), "--report-detailed"], cwd=projeto, env=ambiente, stdin=subprocess.DEVNULL, stdout=saida,
                stderr=subprocess.STDOUT, timeout=3000, creationflags=subprocess.CREATE_NO_WINDOW).returncode
    prontos = [codificar(clipe, quadros / clipe["id"], a.ffmpeg) for clipe in lista]
    return 0 if all(prontos) else 1


if __name__ == "__main__":
    raise SystemExit(main())
