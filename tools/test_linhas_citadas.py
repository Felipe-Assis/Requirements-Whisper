import unittest

from tools.linhas_citadas import erradas


class LinhasCitadasTests(unittest.TestCase):
    def test_indices_apontam_para_a_propria_fala(self):
        # Se falhar depois de mexer numa cena: python tools/linhas_citadas.py --corrige
        self.assertEqual([(i.name, c["source"], certa) for i, c, certa in erradas()], [])


if __name__ == "__main__":
    unittest.main()
