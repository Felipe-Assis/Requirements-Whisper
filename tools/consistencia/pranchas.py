"""py -3 -B tools/consistencia/pranchas.py <lote> [--percursos saude startup]

Um processo por vez na fila. Sem filtro, percorre as rotas, inspeções, favores,
visitas, convite e últimas escolhas. --todas inclui também as demais suítes de
captura isoláveis. Para continuar um lote, indique os percursos restantes.
--montar apenas refaz as folhas com os quadros já fotografados.
"""
import argparse
from functools import cache
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

GUIA = Path(__file__).resolve().parents[1] / "guia"
sys.path.insert(0, str(GUIA))
from capturar import EXTRAS, PERCURSOS, RAIZ, SDK
from folhas import distinta, ler

BASE = Path("X:/dev-tmp/requirements-whisper/evolucao")
PROVAS = BASE / "provas/consistencia"
ROTAS = ("saude", "startup", "corporativo")
PLANOS = dict(PERCURSOS)
INSPECOES = ("inspecao", "inspecao_integracao", "inspecao_joice", "inspecao_continuidade",
             "dispositivos_capturas", "chat_roteiro", "retomada_interface", "teclado_toque")
for rota in ROTAS:
    PLANOS[rota + "-ultima"] = PLANOS[rota]


def suites_de_captura():
    # Um mesmo arquivo pode definir várias suítes. Excluir destinos fixos,
    # gravações próprias e capturas que não passam por rw_insp.cap.
    suites = {}
    for arquivo in sorted((RAIZ / "game/tests").glob("*.rpy")):
        texto = arquivo.read_text(encoding="utf-8-sig")
        if "screenshot rw_insp.cap(" not in texto:
            continue
        codigo = re.sub(r"(?m)^\s*#.*$", "", texto)
        if arquivo.name != "inspecao.rpy" and re.search(
                r"""(?m)["'][A-Za-z]:[/\\]|\bopen\(|\bscreenshot\(|^\s*screenshot (?!rw_insp\.cap\()""", codigo):
            continue
        for m in re.finditer(r"(?ms)^testsuite (\w+):.*?(?=^\S|\Z)", codigo):
            if "screenshot rw_insp.cap(" in m[0]:
                suites[m[1]] = arquivo.name
    return suites


SUITES = suites_de_captura()

# Nas suítes o nome do PNG identifica o caso, mas só o motor sabe quais
# telas estavam abertas. Guardar as tags no instante da captura.
TELAS = """
init 1002 python in rw_insp:
    import store
    def com_linha(linha, nome, maior=False):
        caminho = cap(str(linha) + "-" + nome, maior)
        tags = sorted(store.renpy.get_showing_tags("screens"))
        with open(os.path.join(os.path.dirname(caminho), "tags.tsv"), "a", encoding="utf-8") as f:
            print(os.path.basename(caminho), ",".join(tags), sep="\\t", file=f)
        return caminho
"""


def fotografar(nome, pasta):
    modo = "ultima" if nome.endswith("-ultima") else "primeira"
    # Se a fila expirou antes de abrir o motor, a pasta reservada segue vazia.
    pasta.mkdir(parents=True, exist_ok=True)
    if pasta.resolve() != pasta or any(pasta.iterdir()):
        raise FileExistsError(f"Use um destino vazio e sem redirecionamento: {pasta}")
    with TemporaryDirectory(dir=BASE, prefix="consistencia-") as tmp:
        projeto = Path(tmp) / "projeto"
        print(nome, projeto, flush=True)
        game = projeto / "game"
        rc = subprocess.run(["robocopy", RAIZ / "game", game, "/E", "/XJ", "/XD",
                             "saves", "cache", "__pycache__", "_deprecated", "/XF",
                             "*.rpyc", "/NFL", "/NDL", "/NJH", "/NJS", "/R:1", "/W:1"])
        if rc.returncode >= 8 or (game / "saves").exists():
            raise RuntimeError("Falha ao isolar game/")
        perfil = projeto / "perfil"
        perfil.mkdir()
        rel = pasta / "relatorio.json"
        env = dict(os.environ, RW_COBERTURA_DIR=tmp, RW_INSPECAO_DIR=pasta.parent.as_posix(),
                   RW_INSPECAO_FASE=nome, RENPY_PATH_TO_SAVES=str(perfil), SDL_AUDIODRIVER="dummy")
        cmd = ["C:/Program Files/Git/bin/bash.exe", (BASE / "vez.sh").as_posix(), SDK / "lib/py3-windows-x86_64/python.exe",
               SDK / "renpy.py", projeto]
        if nome in SUITES:
            # Prefixar o nome no destino, inclusive em casos parametrizados.
            fonte = game / "tests" / SUITES[nome]
            linhas = fonte.read_text(encoding="utf-8").splitlines(True)
            fonte.write_text("".join(l.replace("screenshot rw_insp.cap(",
                             f'screenshot rw_insp.com_linha({i}, ') for i, l in enumerate(linhas, 1)),
                             encoding="utf-8")
            (game / "tests/telas_fotografadas.rpy").write_text(TELAS, encoding="utf-8")
            cmd.extend(["test", nome, "--overwrite-screenshots", "--report-detailed"])
        else:
            rota, grupo, filtro = PLANOS[nome]
            foto = (GUIA / "fotografo.rpy").read_text(encoding="utf-8")
            # O piloto já corta as transições. Deixar o motor desenhar antes do print.
            foto = foto.replace("ESPERA = 6", "ESPERA = 3")
            # top_right_clock permanece na camada mesmo quando show_clock é falso.
            foto = foto.replace('"hora": "%02d:%02d"', '"relogio": store.show_clock, "hora": "%02d:%02d"')
            (game / "tests/fotografo.rpy").write_text(foto, encoding="utf-8")
            env.update(RW_AUTOPILOTO=f"{rota}:{modo}", RW_AUTOPILOTO_RELATORIO=str(rel),
                       RW_FOTO_DIR=str(pasta), RW_FOTO_CONJUNTO=grupo, RW_FOTO_SO=filtro,
                       **EXTRAS.get(nome, {}))
        cmd.extend(["--savedir", perfil])
        try:
            subprocess.run([a.as_posix() if isinstance(a, Path) else a for a in cmd], cwd=projeto, env=env, check=True)
        finally:
            for arq in ("traceback.txt", "errors.txt"):
                if (projeto / arq).exists():
                    shutil.copy2(projeto / arq, pasta)
        if nome in SUITES:
            if not list(pasta.glob("*.png")):
                raise RuntimeError(f"Sem capturas em {pasta}")
            return
        dados = json.loads(rel.read_text(encoding="utf-8"))
        if not dados["chegou_epilogo"] or dados["erros"] or dados["cenas_faltando"]:
            raise RuntimeError(f"Percurso incompleto, veja {rel}")
        print(nome, dados["interacoes"], dados["segundos"], flush=True)


def quadros(pasta):
    if pasta.name in SUITES:
        tags = pasta / "tags.tsv"
        telas = dict(l.split("\t", 1) for l in tags.read_text(encoding="utf-8").splitlines()) if tags.exists() else {}
        for f in sorted(pasta.glob("*.png")):
            yield dict(arquivo=f"game/tests/{SUITES[pasta.name]}", linha=int(f.name.split("-")[0]),
                       quadro=f.name, telas=telas.get(f.name, "").split(",") if telas.get(f.name) else [],
                       cena={}, fala=None)
    else:
        yield from ler(pasta)


@cache
def direcao(arquivo):
    # Não descartar uma mudança pequena de pose, câmera ou posição como se
    # fosse só outra fala. A comparação de pixels cobre os efeitos dinâmicos.
    fonte = RAIZ / arquivo
    if not fonte.is_file():
        return {}
    marco = 0
    marcos = {}
    for i, linha in enumerate(fonte.read_text(encoding="utf-8-sig").splitlines(), 1):
        if re.match(r'\s*(?:scene |show |hide |camera |\$ .*(?:cam25|plano|figurino|renpy\.show))', linha):
            marco = i
        marcos[i] = marco
    return marcos


def montar(base, nomes=None):
    fonte = ImageFont.truetype("arial.ttf", 14)
    telas = {}
    for pasta in sorted(base.iterdir()):
        if not pasta.is_dir() or not (pasta.name in SUITES or (pasta / "quadros.jsonl").exists()):
            continue
        for q in quadros(pasta):
            if "_console" in q["telas"]:
                print(f"{pasta.name}/{q['quadro']}: console aberto, captura não comprova a tela", file=sys.stderr)
                continue
            for tag in q["telas"]:
                telas.setdefault(tag, (pasta.name, q["quadro"]))
        if nomes and pasta.name not in nomes:
            continue
        anterior = chave = None
        n = 0
        with (pasta / "indice.tsv").open("w", encoding="utf-8") as f, \
                (pasta / "leitura.txt").open("w", encoding="utf-8") as leitura:
            for q in quadros(pasta):
                arq = Path(q["arquivo"])
                if q["fala"] or q.get("menu"):
                    print(q["quadro"], f"{arq}:{q['linha']}", q["hora"], q["quem"] or "",
                          q["fala"] or "", " / ".join(v or "" for v in q["menu"] or []),
                          sep="\t", file=leitura)
                with Image.open(pasta / q["quadro"]) as im:
                    mini = im.convert("RGB").resize((480, 270))
                atual = (arq, q["cena"], q["telas"], direcao(arq).get(q["linha"]))
                if (pasta.name not in SUITES and atual == chave and q["fala"]
                        and not q.get("menu") and not distinta(mini, anterior)):
                    continue
                chave, anterior = atual, mini
                i = n % 25
                if not i:
                    folha = Image.new("RGB", (1600, 1000), "#191923")
                    d = ImageDraw.Draw(folha)
                x, y = i % 5 * 320, i // 5 * 200
                folha.paste(mini.resize((320, 180)), (x, y))
                ref = f"{arq.stem[:29]}:{q['linha']}"
                d.text((x + 3, y + 181), f"{q['quadro'][:5]} {ref}", font=fonte, fill="white")
                print(n // 25 + 1, i + 1, q["quadro"], q["arquivo"], q["linha"],
                      ",".join(q["telas"]), q["cena"], sep="\t", file=f)
                n += 1
                if i == 24:
                    folha.save(pasta / f"folha-{n // 25:03}.jpg", quality=92)
            if n % 25:
                folha.save(pasta / f"folha-{n // 25 + 1:03}.jpg", quality=92)
        print(pasta.name, n, "quadros", flush=True)
    with (base / "telas.tsv").open("w", encoding="utf-8") as f:
        for arq in sorted((RAIZ / "game").rglob("*.rpy")):
            if {"tests", "tl"} & set(arq.parts):
                continue
            for i, linha in enumerate(arq.read_text(encoding="utf-8-sig").splitlines(), 1):
                m = re.match(r"screen (\w+)", linha)
                if m:
                    print(m[1], arq.relative_to(RAIZ), i, "/".join(telas[m[1]]) if m[1] in telas
                          else "verificar uso interno, suíte ou lacuna", sep="\t", file=f)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lote")
    grupo = p.add_mutually_exclusive_group()
    grupo.add_argument("--percursos", nargs="+", choices=[*PLANOS, *SUITES])
    grupo.add_argument("--todas", action="store_true")
    p.add_argument("--montar", action="store_true")
    args = p.parse_args()
    pasta = (PROVAS / args.lote).resolve()
    if pasta.parent != PROVAS.resolve():
        p.error("Dê apenas um nome para o lote.")
    if not args.montar:
        nomes = [*ROTAS, *INSPECOES, *(n for n in PLANOS if n not in ROTAS)]
        if args.todas:
            nomes.extend(n for n in SUITES if n not in INSPECOES)
        for nome in args.percursos or nomes:
            fotografar(nome, pasta / nome)
            montar(pasta, [nome])
    else:
        montar(pasta, args.percursos)


if __name__ == "__main__":
    main()
