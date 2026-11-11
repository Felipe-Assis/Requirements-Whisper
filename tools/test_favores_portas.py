"""Passagens entre salas dos favores, sem abrir o motor.

Cada passagem é um hotspot sobre uma porta que existe na arte do fundo ou um atalho de saída (pílula fora da
arte). As faixas genéricas nas bordas viraram atalho porque a porta pintada fica atrás do painel da sala, ou é
janela, estante, ferramenta ou tela (levantamento em docs/validacao/interiores-hotspots-impacto.md).
O que depende de tela, foco e retorno roda em game/tests/favores_portas.rpy.
"""
import unittest

from tools import test_favores_integracao as base
from tools.test_world_routine import ROOT

# Hotspots conferidos sobre o PNG: porta ou abertura que existe e fica na área livre da tela.
HOTSPOTS_DE_PORTA = {
    ("favor_galeria_corredor", "favor_galeria_mesa"),
    ("favor_academia_recepcao", "favor_academia_estudio"),
    ("favor_cine_foyer", "favor_cine_sala"),
    ("favor_pontes_entrada", "favor_pontes_sala"),
    ("favor_pontes_sala", "favor_pontes_fazer"),
}
# Zonas da interface em im_interior (1920x1080) que uma passagem não pode cobrir.
PAINEL_DA_SALA = (1260, 190, 1880, 900)
TITULO = (180, 24, 1560, 120)
BOTAO_OBJETOS = (180, 130, 520, 190)
LISTA_DE_SALAS = (40, 610, 1200, 900)


def cruza(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def caixa(rect):
    x, y, w, h = rect
    return (x, y, x + w, y + h)


class PortasDosFavoresTests(unittest.TestCase):
    def setUp(self):
        base.FavoresNucleoTests.setUp(self)
        self.portas = self.f["FAVORES_PORTAS"]
        self.atalhos = self.f["FAVORES_ATALHOS"]

    def passagens(self):
        for sala, lista in self.portas.items():
            for destino, rect, rotulo in lista:
                yield sala, destino, rect, rotulo

    def test_cada_passagem_e_atalho_ou_hotspot_conferido(self):
        for sala, destino, rect, _r in self.passagens():
            atalho = self.f["favor_porta_atalho"](rect)
            self.assertEqual((sala, destino) not in HOTSPOTS_DE_PORTA, atalho, (sala, destino))

    def test_nenhuma_faixa_generica_sobre_a_arte(self):
        # As faixas antigas de 150x400 nas bordas não podem voltar.
        for sala, destino, rect, _r in self.passagens():
            self.assertNotEqual((150, 400), tuple(rect[2:]), (sala, destino))

    def test_atalhos_ficam_na_faixa_livre_acima_da_lista_de_salas(self):
        for encaixe in self.atalhos:
            x0, y0, x1, y1 = caixa(encaixe)
            self.assertTrue(x0 >= 40 and x1 <= 1240 and y0 >= 130 and y1 < LISTA_DE_SALAS[1], encaixe)
            for zona in (PAINEL_DA_SALA, TITULO, BOTAO_OBJETOS, LISTA_DE_SALAS):
                self.assertFalse(cruza(caixa(encaixe), zona), (encaixe, zona))
        a, b = self.atalhos
        self.assertFalse(cruza(caixa(a), caixa(b)))

    def test_hotspots_de_porta_ficam_longe_do_painel_e_da_lista(self):
        for sala, destino, rect, _r in self.passagens():
            if (sala, destino) not in HOTSPOTS_DE_PORTA:
                continue
            for zona in (PAINEL_DA_SALA, TITULO, LISTA_DE_SALAS):
                self.assertFalse(cruza(caixa(rect), zona), (sala, destino, zona))

    def test_passagens_de_uma_sala_nao_se_sobrepoem(self):
        for sala, lista in self.portas.items():
            rects = [caixa(r) for _d, r, _n in lista]
            for i, a in enumerate(rects):
                for b in rects[i + 1:]:
                    self.assertFalse(cruza(a, b), (sala, a, b))

    def test_no_maximo_dois_atalhos_por_sala_e_em_encaixes_diferentes(self):
        for sala, lista in self.portas.items():
            usados = [tuple(r) for _d, r, _n in lista if self.f["favor_porta_atalho"](r)]
            self.assertLessEqual(len(usados), 2, sala)
            self.assertEqual(len(usados), len(set(usados)), sala)

    def test_rotulo_do_atalho_cabe_na_pilula_com_fonte_maior(self):
        # Fonte maior: 24 px, ~13 px por letra; a pílula tem 440 px, menos 20 de margem e a seta.
        for sala, destino, rect, rotulo in self.passagens():
            if self.f["favor_porta_atalho"](rect):
                self.assertLessEqual(len("→ " + rotulo) * 13, rect[2] - 20, (sala, rotulo))

    def test_passagens_sao_de_ida_e_volta_no_mesmo_predio(self):
        for sala, destino, _rect, _r in self.passagens():
            self.assertIn(sala, [d for d, _x, _n in self.portas[destino]], (sala, destino))
            self.assertEqual(self.f["FAVORES_SALAS"][sala]["lugar"], self.f["FAVORES_SALAS"][destino]["lugar"])

    def test_tela_so_muda_aparencia_e_alt_do_atalho(self):
        tela = (ROOT / "game/scripts/mechanics/favores_interacao.rpy").read_text(encoding="utf-8")
        trecho = tela[tela.index("screen favor_portas_overlay"):tela.index("screen favores_quarto_ambiente")]
        self.assertIn('id ("favor_porta_" + destino)', trecho)
        self.assertIn('action Return(("visitar", destino))', trecho)
        self.assertIn("favor_porta_atalho(rect)", trecho)
        self.assertIn("Atalho para {sala}", trecho)


if __name__ == "__main__":
    unittest.main()
