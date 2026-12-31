"""Dois arquivos com a mesma função: o motor fica com a última e a outra some sem aviso."""
import collections
import pathlib
import re
import unittest

GAME = pathlib.Path(__file__).resolve().parents[1] / "game"
# logic/intermissao.rpy traz a versão vazia; logic/favores_mundo.rpy a substitui de propósito.
DE_PROPOSITO = {"favor_pares", "favor_poi_estado"}


def funcoes(texto):
    """(store, nome) das funções e classes no primeiro nível dos blocos init python."""
    store = nivel = None
    for linha in texto.splitlines():
        if not linha.strip() or linha.lstrip().startswith("#"):
            continue
        recuo = len(linha) - len(linha.lstrip())
        if recuo == 0:
            bloco = re.match(r"(?:init\b[^:]*)?python\b(.*):", linha)
            nivel = 0 if bloco else None
            if bloco:
                nome = re.search(r"\bin\s+([\w.]+)", bloco[1])
                store = nome[1] if nome else "store"
        elif nivel is not None:
            nivel = nivel or recuo
            achado = re.match(r"\s*(?:def|class)\s+(\w+)", linha)
            if achado and recuo == nivel:
                yield store, achado[1]


class NomesUnicos(unittest.TestCase):
    def test_leitura(self):
        texto = "init -2 python in a:\n    def x():\n        def y(): pass\ninit python:\n    class Z: pass\nlabel b:\n    pass\n"
        self.assertEqual(list(funcoes(texto)), [("a", "x"), ("store", "Z")])

    def test_uma_definicao_por_nome(self):
        onde = collections.defaultdict(list)
        for arquivo in GAME.rglob("*.rpy"):
            if "tl" in arquivo.relative_to(GAME).parts:
                continue
            for chave in funcoes(arquivo.read_text(encoding="utf-8-sig")):
                onde[chave].append(str(arquivo.relative_to(GAME)))
        self.assertGreater(len(onde), 1000)
        repetidos = {k: v for k, v in onde.items() if len(v) > 1 and k[1] not in DE_PROPOSITO}
        self.assertEqual(repetidos, {})


if __name__ == "__main__":
    unittest.main()
