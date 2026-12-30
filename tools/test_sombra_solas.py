"""Verifica inclusive poses novas ou alteradas que continuam sem dois apoios."""

import unittest

from tools import sombra_solas


class SombraSolasTest(unittest.TestCase):
    def test_tabela_atualizada(self):
        self.assertTrue(
            sombra_solas.DESTINO.is_file()
            and sombra_solas.DESTINO.read_text(encoding="utf-8") == sombra_solas.gerar(),
            "A tabela de apoios mudou. Rode python tools/sombra_solas.py e confira o diff.",
        )
