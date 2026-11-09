"""Arte da Joice: cobertura, transparência e procedência sem fotos pessoais."""
from pathlib import Path
import hashlib
import json
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUTFITS = ("campus", "casa", "passeio", "chuva", "celebracao")
ATTRS = {outfit + "_" + state for outfit in OUTFITS for state in ("neutral", "thinking", "positive")}
ATTRS |= {"campus_caring", "campus_laugh", "portrait"}


class JoiceArteTests(unittest.TestCase):
    def test_all_five_outfits_and_extra_states_have_real_alpha_art(self):
        hashes = set()
        for attr in sorted(ATTRS):
            with self.subTest(asset=attr):
                path = ROOT / "game/images/characters/joice" / (attr + ".png")
                self.assertTrue(path.is_file(), str(path))
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertNotIn(digest, hashes)
                hashes.add(digest)
                with Image.open(path) as sprite:
                    self.assertEqual("RGBA", sprite.mode)
                    if attr == "portrait":
                        self.assertEqual(sprite.width, sprite.height)
                        self.assertGreaterEqual(sprite.width, 512)
                    else:
                        self.assertEqual((1024, 1536), sprite.size)
                    alpha = sprite.getchannel("A").histogram()
                    self.assertGreater(alpha[0], sprite.width * sprite.height * .25)
                    self.assertGreater(sum(alpha[240:]), sprite.width * sprite.height * .12)

    def test_provenance_covers_the_actual_art_without_private_photo_paths(self):
        manifest = ROOT / "docs/arte/joice-proveniencia.json"
        self.assertTrue(manifest.is_file())
        source = manifest.read_text(encoding="utf-8")
        for private in ("Downloads", "portrait.jpg", "joice 6.png", "joice 7.png"):
            self.assertNotIn(private, source)
        data = json.loads(source)
        self.assertEqual("referência pessoal fornecida pelo usuário", data["authorization"])
        self.assertEqual(ATTRS, {row["attr"] for row in data["assets"]})
        generated_sources = set()
        for row in data["assets"]:
            self.assertTrue(row["prompt"])
            self.assertEqual("built-in image_gen", row["generator"])
            self.assertEqual(hashlib.sha256((ROOT / row["asset"]).read_bytes()).hexdigest(), row["sha256"])
            self.assertNotIn(row["generated_source"], generated_sources)
            generated_sources.add(row["generated_source"])


if __name__ == "__main__":
    unittest.main()
