"""Transições da rota corporativa: nenhuma funde duas poses da mesma pessoa e toda cena tem movimento.

python -B -m unittest tools.test_corp_transicoes
"""
import re
import unittest
from pathlib import Path

from tools.cenarios.fusoes import fusoes

HISTORIA = Path(__file__).resolve().parent.parent / "game" / "story"
# co_01 e co_05 já estavam aprovadas; co_03, co_08 e co_12 se passam em casa (cenários da rota de saúde).
FORA = ("co_01_", "co_03_", "co_05_", "co_08_", "co_12_")
CENAS = [f for f in sorted((HISTORIA / "rota_corporativo").glob("co_*.rpy")) if not f.name.startswith(FORA)]
CONVERSAS = sorted((HISTORIA / "intermissoes" / "corporativo").glob("*.rpy"))


class TransicoesCorporativo(unittest.TestCase):
    def test_nenhuma_transicao_funde_poses(self):
        self.assertEqual([], [(f.name,) + x for f in CENAS + CONVERSAS for x in fusoes(f.read_text(encoding="utf-8-sig"))])

    def test_toda_cena_move_a_camera_durante_o_texto(self):
        paradas = [f.name for f in CENAS if len(re.findall(r"(?:corp|cam25)_foco\(", f.read_text(encoding="utf-8"))) < 2]
        self.assertEqual([], paradas)


if __name__ == "__main__":
    unittest.main()
