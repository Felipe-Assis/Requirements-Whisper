"""Joga as campanhas com o autopiloto e grava um print do motor por interação.

    python tools/guia/capturar.py --saida X:/dev-tmp/requirements-whisper/guia-visual

Copia game/ para uma pasta descartável, acrescenta fotografo.rpy e roda um processo do
Ren'Py por percurso, com saves isolados. Cada percurso deixa quadros.jsonl, mundo.json e
os PNGs em <saida>/<percurso>/. montar.py escolhe os quadros e gera o guia.
"""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor

RAIZ = Path(__file__).resolve().parents[2]
SDK = Path(r"C:\Program Files (x86)\renpy-8.5.3-sdk")
BASH = r"C:\Program Files\Git\bin\bash.exe"  # o bash do PATH pode ser o do WSL

# percurso: (rota, conjunto de rw_percursos, filtro de arquivos ou telas). Sem conjunto, é a campanha.
_FAVOR = "story/favores/,story/joice,favor_"
PERCURSOS = {
    "saude": ("saude", "", ""),
    "startup": ("startup", "", ""),
    "corporativo": ("corporativo", "", ""),
    "favores-a": ("saude", "A", _FAVOR),
    "favores-b": ("startup", "B", _FAVOR),
    "favores-c": ("corporativo", "C", _FAVOR),
    "favores-d": ("saude", "D", _FAVOR),
    "favores-e": ("startup", "E", _FAVOR),
    "favores-f": ("corporativo", "F", _FAVOR + ",copa_site"),
    "favores-g": ("startup", "H", _FAVOR),
    "favores-h": ("saude", "I", _FAVOR),
    "favores-i": ("corporativo", "J", _FAVOR),
    "convite": ("startup", "", "22_um_convite,encontro_convite,story/epilogue,resumo_rota,finais_album"),
    "salas-saude": ("saude", "visitas", "im_interior"),
    "salas-startup": ("startup", "visitas", "im_interior"),
    "salas-corporativo": ("corporativo", "visitas", "im_interior"),
}
# No percurso do convite o piloto procura Joice toda semana e pede namoro.
EXTRAS = {"convite": {"RW_AUTOPILOTO_JOICE": "3", "RW_AUTOPILOTO_FORCAR": "Quero namorar você."}}


def rodar(nome, base, limite, vez=None):
    rota, conjunto, filtro = PERCURSOS[nome]
    pasta = base / nome
    projeto = base / ("_projeto-" + nome)
    if pasta.exists():
        raise SystemExit(f"{pasta} já existe; apague ou use outra saída.")
    pasta.mkdir(parents=True)
    shutil.copytree(RAIZ / "game", projeto / "game",
                    ignore=shutil.ignore_patterns("saves", "__pycache__", "_deprecated"))
    shutil.copy2(Path(__file__).with_name("fotografo.rpy"), projeto / "game" / "tests" / "fotografo.rpy")
    perfil = projeto / "perfil"
    perfil.mkdir()
    ambiente = dict(os.environ, RW_AUTOPILOTO=f"{rota}:primeira", RW_AUTOPILOTO_RELATORIO=str(pasta / "relatorio.json"),
                    RW_FOTO_DIR=str(pasta), RW_FOTO_CONJUNTO=conjunto, RW_FOTO_SO=filtro, RENPY_PATH_TO_SAVES=str(perfil),
                    SDL_AUDIODRIVER="dummy", **EXTRAS.get(nome, {}))
    try:
        with open(pasta / "saida.txt", "w", encoding="utf-8") as saida:
            # Com fila, o limite conta também a espera; 75 é "sem vaga, repita".
            codigo = 75
            while codigo == 75:
                codigo = subprocess.run(([BASH, str(vez)] if vez else []) + [str(SDK / "lib/py3-windows-x86_64/python.exe"), str(SDK / "renpy.py"),
                                        str(projeto), "--savedir", str(perfil)],
                                        cwd=projeto, env=ambiente, stdin=subprocess.DEVNULL, stdout=saida, stderr=subprocess.STDOUT,
                                        timeout=limite, creationflags=subprocess.CREATE_NO_WINDOW).returncode
        for diagnostico in ("traceback.txt", "errors.txt"):
            if (projeto / diagnostico).exists():
                shutil.copy2(projeto / diagnostico, pasta / diagnostico)
    except subprocess.TimeoutExpired:
        codigo = "tempo esgotado"
    finally:
        shutil.rmtree(projeto, ignore_errors=True)
    return nome, codigo, len(list(pasta.glob("*.png")))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--saida", type=Path, required=True)
    p.add_argument("--percursos", default=",".join(PERCURSOS))
    p.add_argument("--paralelos", type=int, default=3)
    p.add_argument("--limite", type=int, default=5400, help="segundos por percurso")
    p.add_argument("--vez", type=Path, help="script que espera a vez de abrir o jogo")
    a = p.parse_args()
    if a.saida.resolve().is_relative_to(RAIZ):
        raise SystemExit("Use uma pasta fora do repositório.")
    with ThreadPoolExecutor(a.paralelos) as grupo:
        for nome, codigo, quadros in grupo.map(lambda n: rodar(n, a.saida, a.limite, a.vez), a.percursos.split(",")):
            print(f"{nome}: código {codigo}, {quadros} quadros", flush=True)


if __name__ == "__main__":
    main()
