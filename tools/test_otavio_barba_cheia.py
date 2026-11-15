import hashlib
import json
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'docs/arte/otavio-barba-cheia-20261115/manifesto.json'
HISTORY = ROOT / 'docs/arte/distincao-otavio-edson-20261115/saidas.json'


class OtavioArtContract(unittest.TestCase):
    def test_assets_match_provenance_and_preserve_format(self):
        manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
        historical = {item['path']: item['after_sha256'] for item in json.loads(HISTORY.read_text(encoding='utf-8'))['assets']}
        self.assertEqual(len(manifest['assets']), 7)
        for asset in manifest['assets']:
            with self.subTest(path=asset['path']):
                self.assertEqual(asset['before_sha256'], historical[asset['path']])
                path = ROOT / asset['path']
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), asset['after_sha256'])
                with Image.open(path) as image:
                    self.assertEqual(image.mode, 'RGBA')
                    self.assertEqual(list(image.size), asset['dimensions'])
                    self.assertEqual(image.size, (520, 430) if path.name == 'portrait.png' else (1024, 1536))
                    self.assertEqual(image.getchannel('A').getextrema()[0], 0)
                    self.assertGreaterEqual(image.getchannel('A').getextrema()[1], 250)


if __name__ == '__main__':
    unittest.main()
