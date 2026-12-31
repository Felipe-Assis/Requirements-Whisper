"""Rótulos do menu do notebook: pelo menos 4,5:1 sobre o ponto mais claro do fundo, em cada rota."""
import re
import unittest
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[1]
TELA = (RAIZ / "game/scripts/mechanics/notebook_screen.rpy").read_text(encoding="utf-8")
PAGINAS = (RAIZ / "game/scripts/mechanics/notebook_paginas.rpy").read_text(encoding="utf-8")


def rgb(cor):
    return tuple(int(cor[i:i + 2], 16) for i in range(1, len(cor), 2))


def luz(cor):
    canais = [c / 255 for c in cor[:3]]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    a, b = sorted((luz(a), luz(b)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def pior_contraste(rota, area, faixa):
    """Branco sobre o fundo da rota, já coberto pela faixa escura (#rrggbbaa)."""
    with Image.open(RAIZ / f"game/gui/notebook/fundo_{rota}.png") as fundo:
        parte = fundo.convert("RGB").resize((1620, 966)).crop(area)
    *cor, alfa = rgb(faixa)
    veu = Image.new("RGB", parte.size, tuple(cor))
    cores = Image.blend(parte, veu, alfa / 255).getcolors(parte.width * parte.height)
    return min(contraste((255, 255, 255), c) for _n, c in cores)


class ContrasteDoMenu(unittest.TestCase):
    def test_rotulos_do_menu_lateral(self):
        faixa = re.search(r'add Solid\("(#\w{8})"\) xysize \(196, 966\)', TELA)
        for rota in ("saude", "startup", "corporativo", "neutro"):
            with self.subTest(rota=rota):
                self.assertGreaterEqual(pior_contraste(rota, (0, 0, 196, 966), faixa.group(1) if faixa else "#00000000"), 4.5)

    def test_rotulos_das_pastas_da_mesa(self):
        placas = re.findall(r'^ +background Transform\(Flatten\(rw_placa\("(#\w{6})"\)\), alpha=([\d.]+)\)', PAGINAS, re.M)
        for rota in ("saude", "startup", "corporativo", "neutro"):
            with self.subTest(rota=rota):
                pior = min("%s%02x" % (cor, int(float(alfa) * 255)) for cor, alfa in placas) if len(placas) == 2 else "#00000000"
                self.assertGreaterEqual(pior_contraste(rota, (196, 0, 1620, 966), pior), 4.5)

    def test_rotulos_com_foco(self):
        self.assertEqual((TELA + PAGINAS).count('rw_placa(cores["barra"], "#ffffff")'), 3)
        for cor in re.findall(r'"barra": "(#\w{6})"', TELA):
            self.assertGreaterEqual(contraste((255, 255, 255), rgb(cor)), 4.5, cor)

    def test_rotulo_da_aba_aberta(self):
        bloco = PAGINAS + TELA
        cores = re.findall(r'"(?:saude|startup|corporativo|neutro)": \{[^}]*?"cor": "(#\w{6})"', bloco)
        self.assertGreaterEqual(len(cores), 3)
        for cor in cores:
            self.assertGreaterEqual(contraste((255, 255, 255), rgb(cor)), 4.5, cor)


if __name__ == "__main__":
    unittest.main()
