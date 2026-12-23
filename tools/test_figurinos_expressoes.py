"""Expressões reais e continuidade das 23 roupas alternativas existentes."""
from pathlib import Path
import ast
import hashlib
import json
import re
import sys
import unittest
from PIL import Image

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.test_figurinos import scene

ROOT = Path(__file__).resolve().parents[1]


class ExpressoesFigurinosTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "docs/arte/figurinos-expressoes-proveniencia.json").read_text(encoding="utf-8"))
        source = (ROOT / "game/tests/figurinos.rpy").read_text(encoding="utf-8")
        self.cases = ast.literal_eval(re.search(r"RW_FIGURINOS_CASOS = (\[.*?\n    \])", source, re.S).group(1))[:23]
        self.declarations = (ROOT / "game/data/figurinos_expressoes.rpy").read_text(encoding="utf-8")

    def test_43_variations_have_distinct_sources_alpha_and_declarations(self):
        self.assertEqual(43, len(self.data["assets"]))
        hashes, sources = set(), set()
        for row in self.data["assets"]:
            with self.subTest(character=row["id"], expression=row["attr"]):
                path = ROOT / row["asset"]
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertNotIn(digest, hashes)
                self.assertNotEqual(digest, hashlib.sha256((ROOT / row["reference"]).read_bytes()).hexdigest())
                hashes.add(digest)
                self.assertNotIn(row["generated_source"], sources)
                sources.add(row["generated_source"])
                current = row["asset"].removeprefix("game/")
                if row["id"] == "st_estudante":
                    current = "images/evolucao/harmonizacao/bia_" + row["attr"] + ".png"
                elif row["id"] == "st_qualidade":
                    current = "images/evolucao/harmonizacao/lorena_" + row["attr"] + ".png"
                self.assertIn('image %s %s = "%s"' % (row["id"], row["attr"], current), self.declarations)
                with Image.open(path) as sprite:
                    self.assertEqual((1024, 1536), sprite.size)
                    self.assertEqual("RGBA", sprite.mode)
                    alpha = sprite.getchannel("A").histogram()
                    self.assertGreater(alpha[0], sprite.width * sprite.height * .35)
                    self.assertGreater(sum(alpha[240:]), sprite.width * sprite.height * .12)

    def test_new_states_are_used_in_the_same_outfit_after_menus(self):
        for case in self.cases:
            if case["attr"] == "neutral":  # roupa do trabalho na semana 4
                continue
            block = scene(case)
            attrs = re.findall(r"(?m)^\s*show " + case["id"] + r" (\w+)", block)
            outfit = case["attr"].split("_")[0]
            self.assertTrue(attrs, case["id"])
            self.assertTrue(all(attr == outfit or attr.startswith(outfit + "_") for attr in attrs), (case["id"], attrs))
            self.assertIn(outfit + "_positive", attrs, case["id"])
            self.assertIn(outfit + "_thinking", attrs, case["id"])
            for row in self.data["assets"]:
                if row["id"] == case["id"]:
                    self.assertIn(row["attr"], attrs)

    def test_original_outfits_also_have_three_distinct_states(self):
        declarations = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/data").glob("*.rpy"))
        for case in self.cases:
            distinct = set()
            for attr, path in re.findall(r'^image ' + case["id"] + r' (\w+) = "([^"]+)"', declarations, re.M):
                if attr == "portrait" or attr.startswith(("retorno", "campo_", "pesquisa_", "arquivo_")):
                    continue
                distinct.add(hashlib.sha256((ROOT / "game" / path).read_bytes()).hexdigest())
            self.assertGreaterEqual(len(distinct), 3, case["id"])

    def test_eight_missing_original_states_are_generated_and_consumed(self):
        manifest = ROOT / "docs/arte/figurinos-originais-proveniencia.json"
        self.assertTrue(manifest.exists(), "Faltam oito estados das roupas originais")
        data = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual(8, len(data["assets"]))
        story = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/story").rglob("*.rpy"))
        hashes = set()
        for row in data["assets"]:
            self.assertIn("show %s %s" % (row["id"], row["attr"]), story)
            digest = hashlib.sha256((ROOT / row["asset"]).read_bytes()).hexdigest()
            self.assertNotIn(digest, hashes)
            self.assertNotEqual(digest, hashlib.sha256((ROOT / row["reference"]).read_bytes()).hexdigest())
            hashes.add(digest)
            with Image.open(ROOT / row["asset"]) as sprite:
                self.assertEqual((1024, 1536), sprite.size)
                self.assertEqual("RGBA", sprite.mode)
                alpha = sprite.getchannel("A").histogram()
                self.assertGreater(alpha[0], sprite.width * sprite.height * .35)
                self.assertGreater(sum(alpha[240:]), sprite.width * sprite.height * .12)


if __name__ == "__main__":
    unittest.main()
