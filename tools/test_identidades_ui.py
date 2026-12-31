"""Contraste dos produtos nos estados de interação, sem substituir QA no motor."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
STYLES = ROOT / "game/ui/styles/produtos.rpy"


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(v * weight for v, weight in zip(linear, (.2126, .7152, .0722)))


class IdentidadesUITests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(STYLES.exists(), "Faltam os estilos dos três produtos")
        self.styles = {}
        for block in re.finditer(r"^style (\w+)(?: is (\w+))?:\n((?:[ \t].*\n|\n)*)", STYLES.read_text(encoding="utf-8"), re.M):
            name, parent, body = block.groups()
            props = dict(re.findall(r'^\s+(\w+) (?:(?:Solid|pal_caixa)\()?"(#[0-9a-fA-F]{6})"', body, re.M))
            self.styles[name] = (parent, props)

    def color(self, name, prop):
        parent, props = self.styles[name]
        if prop in props:
            return props[prop]
        self.assertIn(parent, self.styles, f"{name}.{prop} depende de uma cor externa não verificada")
        return self.color(parent, prop)

    def contrast(self, foreground, background):
        a, b = sorted((luminance(foreground), luminance(background)))
        self.assertGreaterEqual((b + .05) / (a + .05), 4.5, f"{foreground} sobre {background}")

    def test_botoes_legiveis_inclusive_indisponiveis(self):
        for product in ("miudo", "compasso", "byebyefumo"):
            for state in ("", "hover_", "selected_", "selected_hover_", "insensitive_"):
                with self.subTest(product=product, state=state or "idle"):
                    self.contrast(self.color(product + "_botao_text", state + "color"),
                                  self.color(product + "_botao", state + "background"))

    def test_texto_e_metadados_legiveis_nas_superficies_do_produto(self):
        for product in ("miudo", "compasso", "byebyefumo"):
            for role in ("texto", "titulo", "meta"):
                with self.subTest(product=product, role=role):
                    self.contrast(self.color(product + "_" + role, "color"),
                                  self.color(product + "_documento", "background"))

    def test_assinatura_legivel_no_cabecalho(self):
        for product in ("miudo", "compasso", "byebyefumo"):
            with self.subTest(product=product):
                self.contrast(self.color(product + "_marca", "color"),
                              self.color(product + "_cabecalho", "background"))


if __name__ == "__main__":
    unittest.main()
