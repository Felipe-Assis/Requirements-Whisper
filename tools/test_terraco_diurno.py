"""Arte diurna e ligação ao seletor existente do terraço."""
from pathlib import Path
import hashlib
import json
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


class TerracoDiurno(unittest.TestCase):
    def test_arte_e_original_conferem_com_manifesto(self):
        manifesto = json.loads((ROOT / "docs/arte/terraco-diurno-20261115/manifesto.json").read_text(encoding="utf-8"))
        for item in manifesto["assets"]:
            with self.subTest(item["path"]):
                p = ROOT / item["path"]
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), item["sha256"])
                with Image.open(p) as img:
                    self.assertEqual(list(img.size), item["size"])

    def test_poi_usa_par_dia_noite(self):
        dados = (ROOT / "game/data/intermissoes_startup.rpy").read_text(encoding="utf-8-sig")
        linha = next(l for l in dados.splitlines() if '"id": "terraco"' in l)
        self.assertIn('"bg": "startup_terraco_dia"', linha)
        self.assertIn('"bg_noite": "startup_terraco_noite"', linha)
        self.assertNotIn('"bg_semana"', linha)

    def test_festa_e_alias_original_preservados(self):
        festa = (ROOT / "game/story/rota_startup/st_14_comemoracao.rpy").read_text(encoding="utf-8-sig")
        self.assertIn("scene bg startup_terraco_noite", festa)
        fundos = (ROOT / "game/data/backgrounds.rpy").read_text(encoding="utf-8-sig")
        self.assertIn('image bg startup_terraco_noite = bg_cobrir("images/bg/startup_terraco_noite.png")', fundos)
        self.assertIn('image bg startup_terraco_dia = bg_cobrir("images/evolucao/interiores/startup_terraco_dia.png")', fundos)


if __name__ == "__main__":
    unittest.main()
