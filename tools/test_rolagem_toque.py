"""Toda lista com barra precisa aceitar o gesto sobre o conteúdo."""

import re
import unittest
from pathlib import Path


class RolagemToque(unittest.TestCase):
    def test_listas_com_barra(self):
        game = Path(__file__).resolve().parents[1] / "game"
        faltam = []
        for arquivo in game.rglob("*.rpy"):
            if "tl" in arquivo.parts or "tests" in arquivo.parts:
                continue
            linhas = arquivo.read_text(encoding="utf-8-sig").splitlines()
            for numero, linha in enumerate(linhas, 1):
                lista = re.match(r"^( *)(?:viewport|vpgrid)\b", linha)
                if not lista:
                    continue
                propriedades = [linha.split("#", 1)[0]]
                recuo = len(lista[1])
                for i in range(numero, len(linhas)):
                    texto = linhas[i].split("#", 1)[0].rstrip()
                    if not texto:
                        continue
                    nivel = len(texto) - len(texto.lstrip())
                    if nivel <= recuo:
                        break
                    if nivel == recuo + 4:
                        propriedades.append(texto)
                bloco = " ".join(propriedades)
                # Só este painel compartilha a área com os ícones que se arrastam.
                if arquivo.name == "celular_home.rpy" and 'id "celular_painel"' in bloco and "draggable False" in bloco:
                    continue
                if re.search(r"\bscrollbars\b", bloco) and not re.search(r"\bdraggable +True\b", bloco):
                    faltam.append(f"{arquivo.relative_to(game)}:{numero}")
        self.assertEqual(faltam, [])
