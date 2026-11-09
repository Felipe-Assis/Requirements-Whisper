"""Rótulos visuais não mudam os destinos ou a geometria do mapa."""
from copy import deepcopy
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


class MapaRotulosTests(unittest.TestCase):
    def setUp(self):
        self.ns = {"_": lambda text: text, "__": lambda text: text,
                   "config": SimpleNamespace(screen_width=1920, overlay_screens=[]),
                   "renpy": SimpleNamespace(loadable=lambda path: False)}
        load_init("game/data/mapa_cidade.rpy", self.ns)
        load_init("game/scripts/mechanics/mapa_screen.rpy", self.ns)

    def test_visual_names_preserve_full_destination_names(self):
        places = self.ns["MAPA_LUGARES"]
        before = deepcopy(places)
        for lid, full, short in (
            ("predio_projeto", "Prédio da equipe (Polo de Tecnologia)", "Prédio da equipe"),
            ("bandejao", "Bandejão da universidade", "Bandejão"),
        ):
            with self.subTest(lid=lid):
                name, _ = self.ns["_im_rotulo_lugar"](lid, self.ns["_im_caixa"](lid))
                self.assertEqual(short, name)
                self.assertEqual(full, places[lid]["nome"])
        self.assertEqual(before, places)

    def test_existing_building_positions_and_widths_stay_unchanged(self):
        expected = {
            "republica": ((620, 800), 220), "predio_projeto": ((1960, 585), 300),
            "praca_campus": ((2130, 690), 220), "instituto": ((2390, 520), 270),
            "bandejao": ((2370, 700), 230), "casarao": ((1000, 1090), 330),
            "cafe_esquina": ((1225, 1120), 170), "orla": ((1440, 1260), 280),
            "aterro": ((1420, 860), 300), "torre_vertice": ((1180, 600), 270),
            "aceleradora": ((1590, 470), 320), "subestacao": ((1380, 270), 260),
        }
        for lid, (anchor, width) in expected.items():
            with self.subTest(lid=lid):
                box = self.ns["_im_caixa"](lid)
                original = deepcopy(box)
                self.ns["_im_rotulo_lugar"](lid, box)
                self.assertEqual((int(anchor[0] * .75), int(anchor[1] * .75), int(width * .75)),
                                 (box["x"], box["y"], box["w"]))
                self.assertEqual(original, box)

    def test_name_fallback_and_label_only_offsets(self):
        places = self.ns["MAPA_LUGARES"]
        for lid in places:
            with self.subTest(lid=lid):
                box = self.ns["_im_caixa"](lid)
                name, position = self.ns["_im_rotulo_lugar"](lid, box)
                if "rotulo" not in places[lid]:
                    self.assertEqual(places[lid]["nome"], name)
                dx, dy = {"predio_projeto": (-48, 0), "orla": (0, -48)}.get(lid, (0, 0))
                self.assertEqual((box["x"] + dx, box["y"] + 4 + dy), position)
        self.assertLess(self.ns["_im_rotulo_lugar"]("orla", self.ns["_im_caixa"]("orla"))[1][1] + 24,
                        self.ns["IM_RODAPE"])


if __name__ == "__main__":
    unittest.main()
