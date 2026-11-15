import hashlib
import json
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs/arte/edson-revisao-20261115/manifesto.json"
HISTORY = ROOT / "docs/arte/distincao-otavio-edson-20261115/saidas.json"


class EdsonArtContract(unittest.TestCase):
    def test_provenance_and_image_format(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        history = {item["path"]: item["after_sha256"] for item in json.loads(HISTORY.read_text(encoding="utf-8"))["assets"]}
        self.assertEqual(len(manifest["assets"]), 8)
        for asset in manifest["assets"]:
            with self.subTest(path=asset["path"]):
                path = ROOT / asset["path"]
                reference = ROOT / asset["reference_asset"]
                if "co_solicitante" in asset["path"]:
                    self.assertEqual(asset["before_sha256"], history[asset["path"]])
                else:
                    self.assertEqual(asset["before_sha256"], hashlib.sha256(reference.read_bytes()).hexdigest())
                self.assertEqual(asset["after_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
                with Image.open(path) as image:
                    self.assertEqual(image.mode, "RGBA")
                    self.assertEqual(list(image.size), asset["dimensions"])
                    expected_size = (1254, 1254) if "garrafinha" in path.name else (520, 430) if path.name == "portrait.png" else (1024, 1536)
                    self.assertEqual(image.size, expected_size)
                    self.assertEqual(image.getchannel("A").getextrema()[0], 0)
                    self.assertGreaterEqual(image.getchannel("A").getextrema()[1], 250)


if __name__ == "__main__":
    unittest.main()
