import unittest
from pathlib import Path

from tools.cenarios.fusoes import fusoes

JOGO = Path(__file__).resolve().parents[1] / "game"


class FusoesTests(unittest.TestCase):
    def motivos(self, *linhas):
        return [f[1] for f in fusoes("\n".join(("show co_dev neutral at left_zoom", "with dissolve", '"Fala."') + linhas))]

    def test_cenas_sem_personagem_dobrada(self):
        for cena in sorted((JOGO / "story").rglob("*.rpy")) + sorted((JOGO / "scripts").rglob("*.rpy")):
            with self.subTest(cena=cena.relative_to(JOGO).as_posix()):
                self.assertEqual(fusoes(cena.read_text(encoding="utf-8-sig")), [])

    def test_o_que_dobra(self):
        self.assertEqual(self.motivos("show co_dev serious", "with dissolve"), ["pose"])
        self.assertEqual(self.motivos("show co_dev at right_zoom with dissolve"), ["posição"])
        self.assertEqual(self.motivos("scene bg sala", "show co_dev neutral at left_zoom", "with dissolve"), ["plano"])
        self.assertEqual(self.motivos("$ cam25_sai()", "show co_mentora neutral", "with dissolve"), ["câmera"])

    def test_o_que_nao_dobra(self):
        self.assertEqual(self.motivos("show co_dev serious", "with None", "show co_mentora neutral", "with dissolve"), [])
        self.assertEqual(self.motivos("hide co_dev with dissolve", "scene bg sala", "show co_dev serious", "with dissolve"), [])
        self.assertEqual(self.motivos("scene bg sala", "show co_dev serious", "with fade"), [])


if __name__ == "__main__":
    unittest.main()
