"""Sprites dinâmicos participam do foco; objetos conservam seus transforms."""
import ast
from pathlib import Path
from types import SimpleNamespace
import textwrap
import unittest


class FalaDinamicaTests(unittest.TestCase):
    def setUp(self):
        source = (Path(__file__).resolve().parents[1] / "game/ui/styles/fala_destaque.rpy").read_text(encoding="utf-8")
        block = source.split("init -1 python:\n", 1)[1].split("\ninit 3 python:", 1)[0]
        tree = ast.parse(textwrap.dedent(block))
        tree.body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("fala_tag", "fala_show")]
        self.calls = []
        self.ns = {"FALA_TAGS": {"st_npc_joana"}, "persistent": SimpleNamespace(vida_movimento=True),
                   "fala_foco": lambda tag: ("foco", tag), "vida_respira_para": lambda tag: ("respira", tag),
                   "_fala_show_original": lambda name, **kw: self.calls.append((name, kw))}
        exec(compile(tree, "fala_show", "exec"), self.ns)

    def test_personagem_dinamico_recebe_foco_sem_mudar_posicao(self):
        pos = ["center_zoom"]
        self.ns["fala_show"]("expression", at_list=pos, tag="st_npc_joana", what="st_npc_joana retorno_thinking")
        self.assertEqual(self.calls[0][1]["at_list"], ["center_zoom", ("foco", "st_npc_joana"), ("respira", "st_npc_joana")])
        self.assertEqual(pos, ["center_zoom"])

    def test_objeto_nao_recebe_efeitos_de_pessoa(self):
        self.ns["fala_show"]("expression", at_list=["mesa"], tag="tablet", what="tablet.png")
        self.assertEqual(self.calls[0][1]["at_list"], ["mesa"])

    def test_troca_sem_posicao_nao_acumula_transform(self):
        self.ns["fala_show"]("st_npc_joana positive")
        self.assertEqual(self.calls[0][1]["at_list"], [])

    def test_movimento_desligado_conserva_apenas_foco(self):
        self.ns["persistent"].vida_movimento = False
        self.ns["fala_show"]("expression", at_list=["center_zoom"], tag="st_npc_joana", what="st_npc_joana neutral")
        self.assertEqual(self.calls[0][1]["at_list"], ["center_zoom", ("foco", "st_npc_joana")])


if __name__ == "__main__":
    unittest.main()
