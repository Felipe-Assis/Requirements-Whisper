"""As telas desenhadas que aparecem soltas sobre a cena não podem perder o recorte."""
import unittest
from pathlib import Path

from PIL import Image

PASTA = Path(__file__).resolve().parents[1] / "game/images/artifacts"
SOLTAS = ("st_app_gastos", "st_app_gastos_beta", "st_diagrama_arquitetura", "st_painel_metricas", "st_quadro_kanban",
          "co_sgc_legado", "co_farol_arquitetura", "co_farol_auditoria", "co_farol_consulta", "co_porta_invasor")


class ArtefatosTransparentes(unittest.TestCase):
    def test_cantos_vazios(self):
        for nome in SOLTAS:
            with self.subTest(nome), Image.open(PASTA / (nome + ".png")) as imagem:
                alfa = imagem.convert("RGBA").getchannel("A")
                largura, altura = alfa.size
                cantos = [alfa.getpixel((x, y)) for x in (0, largura - 1) for y in (0, altura - 1)]
                self.assertEqual(cantos, [0, 0, 0, 0])


if __name__ == "__main__":
    unittest.main()
