"""O que a câmera descobre atrás da peça da frente: nem o móvel repetido, nem um borrão no lugar do que havia ali."""
import os
import unittest

import cv2
import numpy as np

from tools.cenarios import atras_moveis as moveis
from tools.movimento import mascaras


def fino(im):
    """Só o desenho miúdo: linha, textura e contorno, sem a cor de fundo."""
    cinza = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
    return cinza - cv2.GaussianBlur(cinza, (0, 0), 3)


def iguais(a, b, onde):
    """1 quando o desenho das duas é o mesmo; perto de 0 quando uma não tem nada da outra."""
    a, b = fino(a)[onde], fino(b)[onde]
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-6))


class AtrasDaPecaDaFrente(unittest.TestCase):
    def test_fundo_da_camera_nao_repete_o_movel(self):
        for nome, regra in moveis.LUGARES.items():
            with self.subTest(nome):
                fundo, meio, atras = (moveis.le(os.path.join(moveis.JOGO, regra[qual])) for qual in ("fundo", "meio", "atras"))
                alto, largo = fundo.shape[:2]
                meio = cv2.resize(meio, (largo, alto), interpolation=cv2.INTER_AREA)
                a = meio[..., 3:] / 255.
                cena = (meio[..., :3] * a + fundo[..., :3] * (1 - a)).astype(np.uint8)
                dentro = cv2.erode((meio[..., 3] > 250).astype(np.uint8), np.ones((9, 9))) > 0
                self.assertLess(iguais(atras, cena, dentro), .25)
                # Longe do móvel é o mesmo lugar: só a compressão muda.
                fora = cv2.dilate((meio[..., 3] > 0).astype(np.uint8), np.ones((41, 41))) == 0
                self.assertLess(np.abs(atras[..., :3].astype(int) - fundo[..., :3])[fora].mean(), 4)

    def test_atras_da_arvore_do_aterro_ha_parque(self):
        regra = mascaras.LUGARES["aterro"]
        tronco = mascaras.area(regra["tronco"][0]) | mascaras.area(regra["perto"][0][0])
        tronco = cv2.erode(tronco, np.ones((25, 25), np.uint8)) > 0
        for luz, nome in (("dia", "tras_dia"), ("tarde", "tarde_tras"), ("noite", "tras_noite")):
            with self.subTest(luz):
                arte = mascaras.le("aterro_parque_" + luz)
                tras = moveis.le(os.path.join(moveis.JOGO, "movimento", "mov_aterro_%s.webp" % nome))
                self.assertLess(iguais(tras, arte, tronco), .25)
                # Um borrão tem um sétimo do desenho miúdo da arte; o parque pintado tem metade ou mais.
                self.assertGreater(np.abs(fino(tras))[tronco].mean(), .35 * np.abs(fino(arte))[tronco].mean())


if __name__ == "__main__":
    unittest.main()
