"""Confere OBJETOS_APOIO (game/data/objetos_apoio.rpy) com os arquivos e as posições que dependem dele."""
import ast
import re
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

JOGO = Path(__file__).resolve().parents[1] / "game"


def ler(caminho):
    return (JOGO / caminho).read_text(encoding="utf-8")


def bloco(texto, nome):
    inicio = texto.index(nome + " = {") + len(nome) + 3
    fim = texto.index("\n    }", inicio) + 6
    return ast.literal_eval(texto[inicio:fim])


class ObjetosApoio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.apoio = bloco(ler("data/objetos_apoio.rpy"), "OBJETOS_APOIO")

    def test_area_e_o_que_aparece_no_arquivo(self):
        # Área maior que o desenho faz o objeto flutuar; menor corta a peça.
        for caminho, (area, _sombra) in self.apoio.items():
            with self.subTest(caminho):
                alfa = np.array(Image.open(JOGO / caminho).convert("RGBA"))[..., 3] > 40
                ys, xs = np.nonzero(alfa)
                real = (xs.min(), ys.min(), xs.max() + 1 - xs.min(), ys.max() + 1 - ys.min())
                for pedido, medido in zip(area, real):
                    self.assertLessEqual(abs(pedido - medido), 12, (area, real))

    def test_exploracao_cobre_os_objetos_de_cada_sala(self):
        dados = bloco(ler("data/interiores_exploracao.rpy"), "INTERIOR_EXPLORACAO_APOIO")
        for fundo, objetos in dados.items():
            for nome, medida in objetos.items():
                if nome in ("lado", "painel"):
                    continue
                with self.subTest(fundo=fundo, objeto=nome):
                    x, base, largura, altura = medida
                    # O painel de leitura (620 px) nunca cobre o objeto.
                    painel = objetos.get("painel", 1260)
                    self.assertTrue(x + largura / 2 <= painel or x - largura / 2 >= painel + 620)
                    self.assertTrue(altura <= base <= 1080)

    def test_feira_tem_recorte_de_dia_e_de_noite(self):
        texto = ler("data/planos_g2.rpy")
        nomes = re.findall(r'\("(feira_\w+)", \d+, \d+\)', texto)
        self.assertEqual(len(nomes), 6)
        for nome in nomes:
            for luz in ("", "_noite"):
                self.assertTrue((JOGO / ("images/planos_g2/feira/%s%s.webp" % (nome, luz))).is_file(), nome + luz)
        for item in bloco(texto, "G2_FEIRA_TROCAS"):
            self.assertIn("images/favores/objetos/%s.png" % item, self.apoio)

    def test_noite_dos_favores_tem_arte_propria(self):
        for linha in ler("data/favores_mundo.rpy").splitlines():
            if linha.startswith("image bg favor_") and "_noite = " in linha:
                self.assertNotIn("TintMatrix", linha)
                if "ladeira_quadro(" in linha:
                    # O largo é montado em camadas: cada uma tem a pintura da noite.
                    for nome in ("ceu", "morro", "casas", "chao", "muro", "birosca", "domino"):
                        dia, noite = (JOGO / ("images/planos_g2/ladeira/%s%s.webp" % (nome, luz)) for luz in ("", "_noite"))
                        self.assertNotEqual(dia.read_bytes(), noite.read_bytes(), nome)
                    continue
                self.assertTrue((JOGO / re.search(r'"(images/[^"]+)"', linha)[1]).is_file(), linha)


if __name__ == "__main__":
    unittest.main()
