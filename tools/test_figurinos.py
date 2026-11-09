"""Cobertura, continuidade e integridade dos figurinos consumidos pelas cenas."""
from pathlib import Path
import ast
import json
import re
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "game/tests/figurinos.rpy").read_text(encoding="utf-8")
MATCH = re.search(r"RW_FIGURINOS_CASOS = (\[.*?\n    \])", TEXT, re.S)
CASES = ast.literal_eval(MATCH.group(1))
DECLARATIONS = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/data").glob("*.rpy"))


def scene(case):
    content = (ROOT / case["path"]).read_text(encoding="utf-8-sig")
    return re.search(r"^label " + re.escape(case["label"]) + r":\n(.*?)(?=^label |\Z)", content, re.M | re.S).group(1)


class FigurinosTests(unittest.TestCase):
    def test_all_visual_identities_have_a_real_playable_outfit(self):
        identities = set(re.findall(r'^define (\w+) = Character\(.*image=', DECLARATIONS, re.M))
        self.assertEqual(23, len(identities))
        self.assertEqual(identities, {c["id"] for c in CASES})
        for c in CASES:
            with self.subTest(identity=c["id"]):
                self.assertIn("show " + c["id"] + " " + c["attr"], scene(c))
                self.assertTrue(re.search(r"(?m)^image " + c["id"] + " " + c["attr"] + r" = ", DECLARATIONS), c["id"])

    def test_clothing_stays_consistent_inside_each_selected_encounter(self):
        for c in CASES:
            with self.subTest(identity=c["id"]):
                attrs = re.findall(r"(?m)^\s*show " + c["id"] + r" (\w+)", scene(c))
                expected = {c["attr"]}
                if c["id"] in {"developer_requirements", "st_qualidade", "co_legado"}:
                    expected.add(c["attr"].replace("neutral", "thinking"))
                self.assertTrue(set(attrs) <= expected, attrs)
                self.assertTrue(attrs)

    def test_new_art_is_distinct_and_alpha_is_usable(self):
        data = json.loads((ROOT / "docs/arte/figurinos-proveniencia.json").read_text(encoding="utf-8"))
        self.assertEqual(20, len(data["assets"]))
        sources = set()
        for row in data["assets"]:
            with self.subTest(identity=row["id"]):
                asset = ROOT / row["asset"]
                self.assertNotEqual(asset.read_bytes(), (ROOT / row["reference"]).read_bytes())
                with Image.open(asset) as im:
                    self.assertEqual("RGBA", im.mode)
                    self.assertEqual((1024, 1536), im.size)
                    alpha = im.getchannel("A").histogram()
                    self.assertGreater(alpha[0], im.width * im.height * .40)
                    self.assertGreater(sum(alpha[240:]), im.width * im.height * .15)
                self.assertNotIn(row["generated_source"], sources)
                sources.add(row["generated_source"])
                self.assertTrue('image ' + row["id"] + ' retorno = "images/evolucao/figurinos/' + row["id"] + '_retorno.png"' in DECLARATIONS, row["id"])

    def test_original_poses_are_still_declared_and_used_elsewhere(self):
        story = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/story").rglob("*.rpy"))
        for c in CASES:
            with self.subTest(identity=c["id"]):
                self.assertTrue(re.search(r"(?m)^image " + c["id"] + r" (neutral|positive|serious|confident|thinking) = ", DECLARATIONS), c["id"])
                self.assertTrue(re.search(r"\bshow " + c["id"] + r" (neutral|positive|serious|confident|thinking)\b", story), c["id"])


if __name__ == "__main__":
    unittest.main()
