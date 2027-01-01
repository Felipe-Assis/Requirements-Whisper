"""Contrato entre a arte, os efeitos do jogo e os planos irmãos."""
import json
from pathlib import Path
import re
import unittest

GAME = Path(__file__).resolve().parents[1] / "game"
PLANOS = json.loads((GAME / "data/vida_lugares.json").read_text(encoding="utf8"))
EFEITOS = {
    "luz": "claridade", "céu": "nuvens", "copa": "vento", "vidro": "brilho",
    "noite": "janelas", "sol": "sombra", "equipamento": "monitor", "chuva": "gotas",
    "reflexo": "reflexo", "vapor": "vapor", "água": "ondas", "tecido": "brisa",
    "racks": "servidores", "máquina": "rack",
}


class VidaLugares(unittest.TestCase):
    def test_cobertura(self):
        usados = set()
        for p in GAME.rglob("*.rpy"):
            if {"tl", "tests", "saves"} & set(p.parts):
                continue
            texto = p.read_text(encoding="utf-8-sig")
            usados.update(re.findall(r"^\s*(?:image|scene|show)\s+bg\s+([a-z0-9_]+)\b", texto, re.M))
            usados.update(re.findall(r"""renpy\.show\(\(\s*["']bg["'],\s*["']([a-z0-9_]+)["']\)\)""", texto))
        cidade = (GAME / "data/cidade_viva.rpy").read_text(encoding="utf8")
        usados.update("cidade_" + b for b in re.findall(r'"(\w+)": \{"tipo":', cidade))
        ambientes = (GAME / "data/movimento_ambientes.rpy").read_text(encoding="utf8")
        fachadas = ambientes.split("define RW_AMBIENTES_ARTE = {")[1].split("}")[0]
        usados.update(re.findall(r'"images/bg/(\w+)\.\w+"', fachadas))
        self.assertEqual(sorted(usados - PLANOS.keys()), [])

    def test_arte_e_efeitos(self):
        for nome, p in PLANOS.items():
            with self.subTest(nome=nome):
                self.assertTrue(p["janela"].strip())
                if p["grupo"] == "painel":
                    self.assertIn(nome, ("creditos", "tela_conquistas"))
                    self.assertTrue(p["motivo"])
                    continue
                self.assertTrue(p["acontecimento"])
                self.assertIn("luz", p["arte"])
                self.assertEqual({EFEITOS[e] for e in p["arte"]}, set(p["efeitos"]))
                if p["arte"] == ["luz"]:
                    self.assertTrue(p["motivo"])
                if p["grupo"] == "interiores":
                    for chave, elemento in (("pano", "tecido"), ("vapor", "vapor"), ("água", "água")):
                        self.assertEqual(chave in p, elemento in p["arte"])
                    if {"céu", "copa", "vidro"} & set(p["arte"]):
                        self.assertIn("vista", p)
                        self.assertTrue(1 <= len(p["vaos"]) <= 2)
                        for l, t, r, u, v, z in p["vaos"]:
                            self.assertTrue(0 <= l < r <= 1600)
                            self.assertTrue(0 <= t < z <= 900 and 0 <= u < v <= 900)
                    for chave in ("vista", "pano", "água"):
                        if chave in p:
                            x, y, x1, y1 = p[chave]
                            self.assertTrue(0 <= x < x1 <= 160 and 0 <= y < y1 <= 90)

    def test_janelas_e_acontecimentos(self):
        lugares = {}
        for nome, p in PLANOS.items():
            if p["grupo"] != "interiores":
                continue
            with self.subTest(nome=nome):
                lugares.setdefault(p["lugar"], set()).add(p["acontecimento"])
                self.assertEqual(bool(p.get("pontos")), "janelas" in p["efeitos"])
                self.assertLessEqual(len(p.get("pontos", [])), 3)
                for x, y, rx, ry in p.get("pontos", []):
                    self.assertTrue(0 < rx <= 20 and 0 < ry <= 20)
                    self.assertTrue(0 <= x < 1600 and 0 <= y < 900)
                # O ônibus usa a máscara desenhada em vivo_onibus, com os
                # montantes inclinados. Os outros vidros têm caixilhos retos.
                if nome != "cidade_onibus_janela_chuva":
                    self.assertEqual(bool(p.get("vidros")), "gotas" in p["efeitos"])
                self.assertLessEqual(len(p.get("vidros", [])), 2)
                for x, y, x1, y1 in p.get("vidros", []):
                    self.assertTrue(0 <= x < x1 <= 160 and 0 <= y < y1 <= 90)
        for lugar, eventos in lugares.items():
            self.assertTrue(1 <= len(eventos) <= 3, (lugar, eventos))

    def test_irmaos(self):
        # Um recorte sem janela não deve ganhar céu. Mas o que continua
        # visível no contraplano precisa do mesmo efeito do plano aberto.
        por_lugar = {}
        for nome, p in PLANOS.items():
            comuns = por_lugar.setdefault(p["lugar"], {})
            for elemento in p["arte"]:
                efeito = comuns.setdefault(elemento, EFEITOS[elemento])
                self.assertIn(efeito, p["efeitos"], nome)
            if nome.startswith("sala_servidores"):
                self.assertIn("racks", p["arte"], nome)
            if nome.startswith("quarto_manha"):
                self.assertTrue({"copa", "tecido", "céu"} <= set(p["arte"]), nome)
