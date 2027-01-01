"""Compara o que o guia cita com o roteiro de hoje.

    python tools/guia/citacoes.py             lista o que não bate; sai com 1 se houver algo
    python tools/guia/citacoes.py --json X    grava a lista, com a frase de hoje mais parecida

Confere três coisas: as opções de escolha da curadoria, que precisam ser iguais às do jogo; os
trechos entre aspas dos textos e legendas; e a fala guardada de cada print em quadros.json.
Fala de print que mudou quer dizer print velho: capture de novo antes de trocar o texto.
"""

import argparse
from collections import Counter, defaultdict
from difflib import SequenceMatcher
import json
from pathlib import Path
import re
import sys

AQUI = Path(__file__).parent
RAIZ = AQUI.parents[1]
LITERAL = re.compile(r'"(?:[^"\\]|\\.)*"')
FORA = {"tl", "tests", "_deprecated", "saves", "cache"}


def limpa(texto):
    texto = re.sub(r"\{[^}]*\}", "", texto.replace("{{", "{").replace("[[", "[").replace("%%", "%"))
    for a, b in (("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"), ("…", "..."), ("\xa0", " ")):
        texto = texto.replace(a, b)
    return re.sub(r"\s+", " ", texto).strip()


def ler_roteiro():
    """[(arquivo, linha, frase)] de todo o jogo, com os nomes do elenco no lugar."""
    nomes, frases = {}, []
    for arquivo in sorted((RAIZ / "game").rglob("*.rpy")):
        partes = arquivo.relative_to(RAIZ / "game").parts
        if FORA & set(partes):
            continue
        codigo = arquivo.read_text(encoding="utf-8-sig")
        nomes.update(re.findall(r'^\s*define (NOME_\w+)\s*=\s*_\("([^"]+)"\)', codigo, re.M))
        for n, linha in enumerate(codigo.splitlines(), 1):
            if linha.lstrip().startswith("#"):
                continue
            for literal in LITERAL.findall(linha):
                if len(literal) > 3:
                    frases.append((arquivo.relative_to(RAIZ).as_posix(), n, literal[1:-1].replace('\\"', '"').replace("\\n", " ").replace("\\", "")))
    def com_nomes(texto):
        return limpa(re.sub(r"\[(NOME_\w+)(?:!\w+)?\]", lambda m: nomes.get(m[1], m[0]), texto))
    return [(a, n, com_nomes(f)) for a, n, f in frases]


class Roteiro:
    def __init__(self):
        self.frases = ler_roteiro()
        self.iguais = {f for _, _, f in self.frases}
        self.tudo = "\n".join(f for _, _, f in self.frases).lower()
        # [player_name] e outros valores só existem com o jogo aberto: a frase vira molde, achado pelo pedaço fixo maior.
        self.moldes = []
        for f in self.iguais:
            partes = re.split(r"\[[^\]]+\]", f)
            if len(partes) > 1 and len(max(partes, key=len)) > 8:
                self.moldes.append((max(partes, key=len), re.compile(".+?".join(map(re.escape, partes)), re.S)))
        self.palavras = defaultdict(list)
        for i, (_, _, f) in enumerate(self.frases):
            for palavra in set(re.findall(r"\w{3,}", f.lower())):
                self.palavras[palavra].append(i)

    def existe(self, texto):
        texto = limpa(texto)
        return texto in self.iguais or any(fixo in texto and molde.fullmatch(texto) for fixo, molde in self.moldes)

    def contem(self, trecho):
        return limpa(trecho).lower().rstrip(".,!?") in self.tudo

    def parecida(self, texto, arquivo=None):
        """(nota, arquivo, linha, frase) mais próxima; no mesmo arquivo vale um pouco mais."""
        texto, pontos = limpa(texto), Counter()
        for palavra in set(re.findall(r"\w{3,}", texto.lower())):
            for i in self.palavras[palavra]:
                pontos[i] += 1 / len(self.palavras[palavra])
        for i in pontos:
            pontos[i] += (self.frases[i][0] == arquivo) / 2
        melhor = (0, "", 0, "")
        for i, _ in pontos.most_common(40):
            a, n, f = self.frases[i]
            melhor = max(melhor, (round(min(1, SequenceMatcher(None, f, texto, autojunk=False).ratio() + 0.05 * (a == arquivo)), 2), a, n, f))
        return melhor


def textos(no, caminho=""):
    """Todos os textos da curadoria, com o caminho até eles."""
    if isinstance(no, dict):
        for k, v in no.items():
            if k not in ("gravar", "quadro", "id", "cena", "cg", "arte", "roteiro"):
                yield from textos(v, f"{caminho}.{k}")
    elif isinstance(no, list):
        for i, v in enumerate(no):
            yield from textos(v, f"{caminho}[{v.get('id') or i}]" if isinstance(v, dict) else f"{caminho}[{i}]")
    elif isinstance(no, str):
        yield caminho, no


def conferir():
    roteiro, achados = Roteiro(), []
    def anota(tipo, onde, texto, arquivo=None):
        nota, a, n, frase = roteiro.parecida(texto, arquivo)
        achados.append({"tipo": tipo, "onde": onde, "guia": texto, "nota": nota, "hoje": frase, "fonte": f"{a}:{n}"})
    quadros = json.loads((AQUI / "quadros.json").read_text(encoding="utf-8"))
    for arquivo in sorted((AQUI / "curadoria").glob("*.json")):
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
        for cena in dados.get("cenas", []):
            fonte = quadros.get(f"{cena['id']}-1", {}).get("arquivo")
            for opcao in (cena.get("escolha") or {}).get("opcoes", []):
                if not roteiro.existe(opcao["texto"]):
                    anota("escolha", f"{arquivo.stem}:{cena['id']}", opcao["texto"], fonte)
        for caminho, texto in textos(dados):
            if ".opcoes" in caminho and caminho.endswith(".texto"):
                continue
            for trecho in re.findall(r'[“"]([^”"]+)[”"]', texto):
                if not roteiro.contem(trecho):
                    anota("trecho", f"{arquivo.stem}{caminho}", trecho)
    for nome, fato in quadros.items():
        if (fato["fala"] or "").strip() and not roteiro.existe(fato["fala"]):
            anota("print", nome, fato["fala"], fato["arquivo"])
    return achados


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", type=Path)
    a = p.parse_args()
    achados = conferir()
    for x in achados:
        print(f"{x['tipo']} {x['onde']}\n  guia: {x['guia']}\n  hoje: ({x['nota']}) {x['hoje']}  {x['fonte']}")
    if a.json:
        a.json.write_text(json.dumps(achados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print({t: sum(x["tipo"] == t for x in achados) for t in ("escolha", "trecho", "print")})
    return 1 if achados else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
