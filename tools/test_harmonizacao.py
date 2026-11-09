"""Os novos desenhos chegam às cenas e retratos sem apagar os originais."""
from pathlib import Path
import hashlib
import json
import re
import unittest
from PIL import Image
from tools.test_figurinos import REGISTERED

ROOT = Path(__file__).resolve().parents[1]


class HarmonizacaoTests(unittest.TestCase):
    def test_fifteen_deliverables_are_registered_and_match_provenance(self):
        hashes = set()
        for name, count in (("bia", 7), ("lorena", 8)):
            manifest = json.loads((ROOT / f"docs/arte/harmonizacao-{name}-proveniencia.json").read_text(encoding="utf-8"))
            self.assertEqual(count, len(manifest["assets"]))
            for row in manifest["assets"]:
                with self.subTest(asset=row["asset"]):
                    path = ROOT / row["asset"]
                    digest = hashlib.sha256(path.read_bytes()).hexdigest()
                    self.assertEqual(row["sha256"], digest)
                    self.assertNotIn(digest, hashes)
                    hashes.add(digest)
                    self.assertIn(row["asset"].removeprefix("game/"), REGISTERED.values())
                    for ref, expected in row["source_sha256"].items():
                        self.assertEqual(expected, hashlib.sha256((ROOT / ref).read_bytes()).hexdigest())
                    with Image.open(path) as im:
                        self.assertEqual("RGBA", im.mode)
                        self.assertGreater(im.getchannel("A").histogram()[0], 0)
                        if not row["id"].endswith("portrait"):
                            self.assertEqual((1024, 1536), im.size)

    def test_scene_aliases_and_contact_portraits_use_same_identity(self):
        for cid, prefix, outfit in (("st_qualidade", "lorena", "original"), ("st_estudante", "bia", "base")):
            for state in ("neutral", "thinking", "positive"):
                self.assertEqual(f"images/evolucao/harmonizacao/{prefix}_{outfit}_{state}.png", REGISTERED[cid, state])
            portrait = f"images/evolucao/harmonizacao/{prefix}_portrait.png"
            self.assertEqual(portrait, REGISTERED[cid, "portrait"])
            friends = (ROOT / "game/data/friends_data.rpy").read_text(encoding="utf-8")
            block = re.search(r'"' + cid + r'": \{(.*?)\n        \}', friends, re.S).group(1)
            self.assertIn('"portrait": "' + portrait + '"', block)

    def test_original_pngs_remain_intact(self):
        contract = json.loads((ROOT / "docs/catalogo/preservation-contract.json").read_text(encoding="utf-8"))
        originals = {p: h for p, h in contract["assets"].items()
                     if p.startswith(("game/images/characters/st_qualidade/", "game/images/characters/st_estudante/"))}
        self.assertEqual(7, len(originals))
        for path, expected in originals.items():
            self.assertEqual(expected, hashlib.sha256((ROOT / path).read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
