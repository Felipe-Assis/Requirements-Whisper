"""Confere as linhas citadas em emotes_cenas.json e nos índices de som.

  python tools/linhas_citadas.py            # lista as que não batem
  python tools/linhas_citadas.py --corrige  # aponta para a linha atual da mesma fala
"""

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
INDICES = [RAIZ / "game/data" / n for n in ("emotes_cenas.json", "audio_voice_cues.json", "audio_sfx_cues.json")]


CITADAS = {}  # índice -> citações na ordem do arquivo, preenchido por erradas()


def citacoes(dado):
    if isinstance(dado, dict):
        if isinstance(dado.get("source"), str):
            yield dado
        for valor in dado.values():
            yield from citacoes(valor)
    elif isinstance(dado, list):
        for valor in dado:
            yield from citacoes(valor)


def limpa(texto):
    return re.sub(r"\s+", " ", re.sub(r"\{/?i\}", "", texto.replace('\\"', '"').replace("\\n", "\n"))).strip()


def erradas():
    """(índice, citação, linha certa ou None) de cada citação que não aponta para a própria fala."""
    linhas, achadas = {}, []
    for indice in INDICES:
        CITADAS[indice] = list(citacoes(json.loads(indice.read_text(encoding="utf-8"))))
        for c in CITADAS[indice]:
            if not c.get("text"):
                continue
            arquivo, numero = c["source"].rsplit(":", 1)
            if arquivo not in linhas:
                caminho = RAIZ / arquivo
                linhas[arquivo] = [limpa(l) for l in caminho.read_text(encoding="utf-8-sig").splitlines()] if caminho.exists() else []
            onde = [n for n, l in enumerate(linhas[arquivo], 1) if limpa(c["text"]) in l]
            if int(numero) not in onde:
                achadas.append((indice, c, min(onde, key=lambda n: abs(n - int(numero)), default=None)))
    return achadas


def corrige(achadas):
    """Troca só os números, na ordem em que as citações aparecem, para não reformatar o arquivo."""
    for indice in {i for i, c, certa in achadas}:
        novas = {id(c): certa for i, c, certa in achadas if i == indice and certa}
        bruto = indice.read_bytes().decode("utf-8")
        ordem = iter(CITADAS[indice])

        def troca(m):
            c = next(ordem)
            return re.sub(r":\d+\"$", f':{novas[id(c)]}"', m[0]) if id(c) in novas else m[0]

        indice.write_bytes(re.sub(r'"source": "[^"]*"', troca, bruto).encode("utf-8"))


def main():
    achadas = erradas()
    for indice, c, certa in achadas:
        print(f"{indice.name}: {c['source']} -> {certa} | {c['text'][:60]}")
    if "--corrige" in sys.argv:
        corrige(achadas)


if __name__ == "__main__":
    main()
