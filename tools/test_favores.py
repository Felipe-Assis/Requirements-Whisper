"""Aceites de favores pertencem à partida e não revelam convites futuros."""
from pathlib import Path
from types import SimpleNamespace
import unittest
import xml.etree.ElementTree as ET

from tools.test_world_routine import ROOT, load_init


class FavoresTests(unittest.TestCase):
    def setUp(self):
        for path in ("game/data/favores.rpy", "game/logic/favores.rpy"):
            self.assertTrue((ROOT / path).is_file(), f"Falta implementar {path}")
        self.shown = []
        self.sounds = []
        self.store = SimpleNamespace(favores_aceitos={}, im_semana_atual=3,
                                     game_hour=15, game_minute=10)
        self.ns = {
            "store": self.store, "_": lambda text: text, "__": lambda text: text,
            "current_route": lambda: "saude",
            "renpy": SimpleNamespace(
                show_screen=lambda *args, **kwargs: self.shown.append((args, kwargs)),
                sound=SimpleNamespace(play=lambda *args, **kwargs: self.sounds.append((args, kwargs))),
            ),
        }
        load_init("game/data/favores.rpy", self.ns)
        load_init("game/logic/favores.rpy", self.ns)

    def test_catalogo_tem_dezesseis_simbolos_distintos_validos(self):
        catalogo = self.ns["FAVORES"]
        self.assertEqual(len(catalogo), 17)
        self.assertIn("copa_aterro", catalogo)
        icons = [ROOT / "game" / favor["icone"] for favor in catalogo.values()]
        self.assertEqual(len(set(icons)), 17)
        self.assertEqual(len({path.read_text(encoding="utf-8") for path in icons}), 17)
        for icon in icons:
            self.assertEqual(ET.parse(icon).getroot().tag, "{http://www.w3.org/2000/svg}svg")

    def test_aceite_repetido_nao_toca_som_ou_notifica_ou_substitui_memoria(self):
        aceitar = self.ns["favor_aceitar"]
        self.assertTrue(aceitar("concurso_joice"))
        primeiro = dict(self.store.favores_aceitos["concurso_joice"])
        self.store.im_semana_atual = 4
        self.assertFalse(aceitar("concurso_joice"))
        self.assertEqual(self.store.favores_aceitos["concurso_joice"], primeiro)
        self.assertEqual(len(self.shown), 1)
        self.assertEqual(len(self.sounds), 1)

    def test_invalido_nao_cria_estado_ou_feedback(self):
        self.assertFalse(self.ns["favor_aceitar"]("inexistente"))
        self.assertEqual(self.store.favores_aceitos, {})
        self.assertEqual(self.shown, [])
        self.assertEqual(self.sounds, [])

    def test_lista_so_mostra_aceitos_e_nao_altera_catalogo(self):
        self.assertEqual(self.ns["favores_lista_dados"](), [])
        self.ns["favor_aceitar"]("concurso_joice")
        dados = self.ns["favores_lista_dados"]()
        self.assertEqual([favor["id"] for favor in dados], ["concurso_joice"])
        self.assertEqual(dados[0]["semana"], 3)
        self.assertEqual(dados[0]["rota"], "saude")
        dados[0]["titulo"] = "alteração externa"
        self.assertNotEqual(self.ns["FAVORES"]["concurso_joice"]["titulo"], "alteração externa")

    def test_escrita_preserva_snapshot_e_nova_partida_nao_herda_aceites(self):
        anterior = self.store.favores_aceitos
        self.ns["favor_aceitar"]("concurso_joice")
        self.assertEqual(anterior, {})
        self.store.favores_aceitos = {}
        self.assertEqual(self.ns["favores_lista_dados"](), [])
        self.assertTrue(self.ns["favor_aceitar"]("concurso_joice"))


if __name__ == "__main__":
    unittest.main()
