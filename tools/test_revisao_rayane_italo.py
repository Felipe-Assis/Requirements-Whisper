"""A revisão de Rayane e Ítalo mantém os estados e suas referências anteriores."""
from pathlib import Path
import hashlib
import json
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IDS = ("st_npc_rayane", "st_npc_italo")
STATES = ("neutral", "thinking", "positive", "retorno_neutral", "retorno_thinking", "retorno_positive")


class RevisaoRayaneItaloTests(unittest.TestCase):
    def test_twelve_states_have_new_art_and_preserved_references(self):
        manifest = json.loads((ROOT / "docs/arte/rayane-italo-revisao-2026-11-10.json").read_text(encoding="utf-8"))
        expected = {(cid, state) for cid in IDS for state in STATES}
        self.assertEqual(expected, {(row["id"], row["variant"]) for row in manifest["assets"]})
        self.assertEqual(12, len(manifest["assets"]))
        # A direção aprovada em 14/11 encurtou o cabelo de Ítalo. A revisão
        # antiga continua sendo a origem verificável, não o PNG ativo final.
        latest = json.loads((ROOT / "docs/arte/convivencia-2026-11-14/procedencia.json").read_text(encoding="utf-8"))
        superseded = {item["path"]: item for item in latest.values()
                      if item["path"].startswith("game/images/characters/st_npc_italo/")}
        self.assertEqual(6, len(superseded))
        declarations = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/data").glob("*.rpy"))
        hashes = set()
        for row in manifest["assets"]:
            with self.subTest(character=row["id"], state=row["variant"]):
                current = ROOT / row["asset"]
                previous = ROOT / row["previous_asset"]
                digest = hashlib.sha256(current.read_bytes()).hexdigest()
                if row["id"] == "st_npc_italo":
                    revision = superseded[row["asset"]]
                    self.assertEqual(row["sha256"], revision["sha256_antes"])
                    self.assertEqual(revision["sha256_final"], digest)
                    self.assertEqual("aprovado", revision["qa_visual"])
                    self.assertTrue(revision["sessions"])
                    self.assertTrue(revision["supersede"])
                else:
                    self.assertEqual(row["sha256"], digest)
                self.assertEqual(row["previous_sha256"], hashlib.sha256(previous.read_bytes()).hexdigest())
                self.assertNotEqual(row["previous_sha256"], digest)
                self.assertNotIn(digest, hashes)
                hashes.add(digest)
                self.assertTrue(row["prompt"])
                self.assertEqual("built-in image_gen", row["generator"])
                declaration = 'image %s %s = "%s"' % (row["id"], row["variant"], row["asset"].removeprefix("game/"))
                self.assertIn(declaration, declarations)
                with Image.open(current) as sprite:
                    self.assertEqual((1024, 1536), sprite.size)
                    self.assertEqual("RGBA", sprite.mode)
                    alpha = sprite.getchannel("A")
                    histogram = alpha.histogram()
                    self.assertGreater(histogram[0], sprite.width * sprite.height * .35)
                    self.assertGreater(sum(histogram[240:]), sprite.width * sprite.height * .12)
                    left, top, right, bottom = alpha.point(lambda value: 255 if value >= 240 else 0).getbbox()
                    self.assertGreaterEqual(min(left, top, sprite.width - right, sprite.height - bottom), 2)

    def test_previous_images_match_original_generation_record(self):
        original = json.loads((ROOT / "docs/arte/elenco-continuidade-proveniencia.json").read_text(encoding="utf-8"))
        revisions = json.loads((ROOT / "docs/arte/rayane-italo-revisao-2026-11-10.json").read_text(encoding="utf-8"))
        old_by_path = {row["asset"]: row for row in original["assets"]}
        for row in revisions["assets"]:
            seen = set()
            while "previous_generation" in row:
                self.assertNotIn(row["sha256"], seen, "Ciclo na cadeia de procedência")
                seen.add(row["sha256"])
                prior = row["previous_generation"]
                self.assertEqual(row["previous_sha256"], prior["sha256"])
                self.assertEqual(row["previous_sha256"], hashlib.sha256((ROOT / row["previous_asset"]).read_bytes()).hexdigest())
                row = prior
            old = old_by_path.get(row["previous_asset"], old_by_path.get(row["asset"]))
            self.assertIsNotNone(old)
            self.assertEqual(row["previous_sha256"], old["sha256"])

    def test_rayane_study_is_preserved_but_not_adopted(self):
        data = json.loads((ROOT / "docs/arte/rayane-italo-revisao-2026-11-10.json").read_text(encoding="utf-8"))
        study = data["study_assets"]
        self.assertEqual(set(STATES), {row["variant"] for row in study})
        self.assertEqual(6, len(study))
        current = {row["variant"]: row for row in data["assets"] if row["id"] == "st_npc_rayane"}
        for row in study:
            self.assertEqual("st_npc_rayane", row["id"])
            self.assertFalse(row["adopted"])
            self.assertEqual(row["sha256"], hashlib.sha256((ROOT / row["asset"]).read_bytes()).hexdigest())
            self.assertNotEqual(row["sha256"], current[row["variant"]]["sha256"])
        self.assertEqual("loiro escuro", data["final_direction"]["st_npc_rayane"]["hair"])
        self.assertTrue(all(row["adopted"] for row in data["assets"]))
        self.assertEqual({row["sha256"] for row in data["assets"]},
                         {row["generated_sha256"] for row in data["generation_history"] if row["adopted"]})


if __name__ == "__main__":
    unittest.main()
