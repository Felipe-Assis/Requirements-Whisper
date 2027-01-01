"""As máscaras da copa atrás do vidro: só o vidro balança, até a borda, e o arquivo é o que o gerador faz."""
import unittest

import cv2
import numpy as np

from tools.movimento.janelas import JANELAS, SOBRA, mascara, pinta

ARQUIVO = "game/images/movimento/vivo_janela_%s.webp"


class Janelas(unittest.TestCase):
    def test_mascaras(self):
        for nome, dados in JANELAS.items():
            with self.subTest(nome=nome):
                feita = mascara(dados)
                salva = cv2.imread(ARQUIVO % nome)[..., 2]
                self.assertEqual(salva.shape, (900, 1600))
                self.assertLess(np.abs(salva.astype(int) - feita).mean(), 1)
                livre = cv2.bitwise_and(pinta(dados["vidros"]), cv2.bitwise_not(pinta(dados.get("fixo", ()))))
                corta = (slice(SOBRA, -SOBRA),) * 2
                # Caixilho, poste, luminária e prédio: nada anda. A compressão da imagem deixa até dois níveis.
                self.assertLessEqual(feita[livre[corta] == 0].max(), 0)
                self.assertLessEqual(np.percentile(salva[livre[corta] == 0], 99.99), 4)
                # Uma folha anda no máximo cinco pixels; perto da borda, menos que a distância até ela.
                dentro = cv2.distanceTransform(livre, cv2.DIST_L2, 5)[corta]
                self.assertTrue((feita / 255. * 5 <= dentro + .5).all())
                # E o balanço chega à borda de algum vidro, não só ao meio dele.
                self.assertTrue((feita[(dentro > 1) & (dentro <= 4)] > 10).any())


if __name__ == "__main__":
    unittest.main()
