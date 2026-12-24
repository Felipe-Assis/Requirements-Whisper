"""Câmera andando durante um dissolve mostra a mesma pessoa em dois enquadramentos."""

import re
import unittest
from pathlib import Path

HISTORIA = Path(__file__).resolve().parents[1] / "game" / "story"
CENAS = sorted(HISTORIA.rglob("*.rpy"))
# cam25_sai(0) e t=0 cortam na hora: não há movimento para misturar.
ANDA = re.compile(r"\$ (?:cam25_(?:sai|foco)|corp_foco)\((?!.*\bt=0[,)])(?!0\))")
# Passam por uma cor ou trocam a imagem de uma vez.
SEM_MISTURA = re.compile(r"with (None|fade\b|Fade\(|corte_com_gente|corte_g1|surge_g1|corp_corte|cidade_corte)")
FALA = re.compile(r'("|\w+ "|\w+ \w+ "|menu\b|call\b|pause\b|label |jump |return|elif |else:)')


def camera_dentro_de_transicao(texto):
    """Linhas em que um "with" começa antes de a próxima fala dar tempo à câmera."""
    camera, achados = False, []
    for numero, linha in enumerate(texto.splitlines(), 1):
        linha = linha.strip()
        if ANDA.match(linha):
            camera = True
        elif linha.startswith("with ") and linha != "with None":
            if camera and not SEM_MISTURA.match(linha):
                achados.append(numero)
            camera = False
        elif FALA.match(linha) or linha.startswith("$ cam25_corta"):
            camera = False
    return achados


class TransicoesCameraTests(unittest.TestCase):
    def test_camera_so_anda_depois_da_transicao(self):
        self.assertTrue(CENAS)
        for cena in CENAS:
            with self.subTest(cena=cena.relative_to(HISTORIA).as_posix()):
                self.assertEqual(camera_dentro_de_transicao(cena.read_text(encoding="utf-8-sig")), [])

    def test_reconhece_o_defeito(self):
        self.assertEqual(camera_dentro_de_transicao("$ cam25_sai(1.0)\nhide bia\nwith dissolve"), [3])
        self.assertEqual(camera_dentro_de_transicao("$ cam25_foco(0.2, 0.4, 1.1, t=0)\nwith dissolve"), [])
        self.assertEqual(camera_dentro_de_transicao("$ cam25_sai(0)\nwith dissolve"), [])
        self.assertEqual(camera_dentro_de_transicao("$ cam25_sai()\nwith corte_com_gente"), [])


if __name__ == "__main__":
    unittest.main()
