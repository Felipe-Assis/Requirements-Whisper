"""Conferência da tinta real de cada peça, independente do cálculo da âncora."""
import json
from pathlib import Path
import sys
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path.cwd() / "game/python-packages"))
import vn_sinais as sinais

CATALOGO = json.loads(Path(__file__).with_name("emotes.json").read_text(encoding="utf8"))
ARTES = Path("game/images/evolucao/jogabilidade/emotes")


def contorno(im):
    # Primeiro e último pixel opaco de cada linha. Inclui a ponta dos balões.
    alpha = np.asarray(im.getchannel("A")) > 100
    linhas = np.flatnonzero(alpha.any(axis=1))
    x = np.r_[alpha[linhas].argmax(axis=1), im.width-1-alpha[linhas, ::-1].argmax(axis=1)]
    return x+.5-im.width/2, np.tile(linhas, 2)+.5-im.height/2


def pecas(tipo, f):
    with Image.open(ARTES / (tipo+".png")) as im:
        partes = {-1: contorno(im.crop(f["visivel"]))}
    if tipo == "coracao_partido":
        partes[-2] = pecas("coracao", CATALOGO["coracao"])[-1]
    if "partes" in f:
        with Image.open(Path("game/gui/emotes") / (tipo+".png")) as atlas:
            linha = 2
            for i, (_, _, w, h) in enumerate(f["partes"]):
                partes[i] = contorno(atlas.crop((2, linha, w+2, linha+h)))
                linha += h+4
    return partes


def posicao(tipo, d, lado, maior=False, obstaculos=()):
    return sinais.lugar(tipo, CATALOGO[tipo], (500-d/2, 310, 500+d/2, 310+d),
                        lado, maior, obstaculos, (16, 16, 1904, 690))


class TestSinais(unittest.TestCase):
    def test_distancia_e_rosto_durante_o_gesto(self):
        for tipo, f in CATALOGO.items():
            formas = pecas(tipo, f)
            for lado in (-1, 1):
                for d in (110, 175, 235):
                    for maior in (False, True):
                        with self.subTest(tipo=tipo, lado=lado, d=d, maior=maior):
                            p = posicao(tipo, d, lado, maior)
                            self.assertIsNotNone(p)
                            self.assertEqual(p.lado, 0 if f["referencia"] == "topo" else lado)
                            a, b, c, e = f["visivel"]
                            piso = 60 if tipo in ("irritado", "gota") else 84
                            self.assertGreaterEqual(p.escala * max(c-a, e-b) + .001,
                                                    piso * (130/112 if maior else 1))
                            self.assertEqual(bool(p.vira), lado < 0 and f["espelhar"])
                            self.assertEqual(list(sinais.quadro(tipo, f, p, f["duracao"])), [])
                            for t in [None] + [i/24 for i in range(1, 30)]:
                                for parte, x, y, sx, sy, giro, alpha in sinais.quadro(tipo, f, p, t):
                                    if alpha <= 0:
                                        continue
                                    px, py = formas[parte]
                                    dx, dy = sinais.girar(px*sx, py*sy, giro)
                                    dx += x-500
                                    dy += y-310
                                    olho_boca = (abs(dx)<.36*d) & (dy>.275*d) & (dy<.94*d)
                                    self.assertFalse(olho_boca.any(), (parte, t))
                                    if t is None:
                                        distancia = np.hypot(dx, dy-d/2).min()-d/2
                                        self.assertLess(distancia, .11*d, "longe do cabelo")

    def test_bolinha_e_ponta_apontam_para_dentro(self):
        for tipo in ("pensamento", "reticencias"):
            f = CATALOGO[tipo]
            # Centros da bolinha menor e da ponta no PNG de 512 px.
            px, py = (133, 417) if tipo == "pensamento" else (257, 379)
            a,b,c,d = f["visivel"]
            for lado in (-1, 1):
                p = posicao(tipo, 175, lado)
                _,x,y,sx,sy,giro,_ = next(sinais.quadro(tipo, f, p))
                dx,dy = sinais.girar((px-(a+c)/2)*sx, (py-(b+d)/2)*sy, giro)
                self.assertLess(lado*dx, -2, (tipo, lado))
                self.assertLess(np.hypot(x+dx-500, y+dy-397.5), 105)
        for tipo in ("exclamacao", "interrogacao", "nota", "sono"):
            self.assertFalse(posicao(tipo, 175, -1).vira)

    def test_folha_corta_a_lateral_da_cabeca_de_taina(self):
        folha = (630, 175, 1290, 1080)
        placa = (1392, 137, 1492, 201)
        for maior in (False, True):
            p = sinais.lugar("pensamento", CATALOGO["pensamento"], (1232, 174.6, 1386, 328.6),
                             -1, maior, [placa, folha], (16, 16, 1904, 645))
            self.assertIsNotNone(p)
            self.assertLessEqual(p.caixa[3], folha[1])
            self.assertGreater(p.caixa[3], 160)
            self.assertFalse(sinais.cruza(p.caixa, placa))

    def test_obstaculos_trocam_lado_depois_topo_ou_ocultam(self):
        direita = (570, 200, 690, 410)
        esquerda = (310, 200, 430, 410)
        self.assertEqual(posicao("pensamento", 165, 1, False, [direita]).lado, -1)
        self.assertEqual(posicao("pensamento", 165, 1, False, [direita, esquerda]).lado, 0)
        self.assertIsNone(posicao("pensamento", 165, 1, False, [(260, 40, 740, 570)]))
