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

    def test_marker_points_to_its_own_place(self):
        for lid in self.ns["MAPA_LUGARES"]:
            with self.subTest(lid=lid):
                box = self.ns["_im_caixa"](lid)
                pos, anchor = self.ns["_im_pos_voce"](lid)
                self.assertLessEqual(abs(pos[0] - box["x"]), box["w"] // 4)
                self.assertLessEqual(box["y"] - 65, pos[1])
                self.assertLessEqual(pos[1], box["y"] + (5 if lid == "galeria" else -20))
                self.assertEqual((0.5, 1.0), anchor)
                self.assertGreaterEqual(pos[1] - 100, self.ns["IM_TOPO"])

    def test_balloon_does_not_cover_current_marker(self):
        box = {"x": 810, "y": 840, "w": 128, "h": 100}
        marker = (1000, 815)
        pos, anchor, _ = self.ns["_im_pos_balao"](box, "direita", 1, False, marker)
        self.assertTrue(all(isinstance(v, int) for v in pos))
        left, top = pos[0] - 330 * anchor[0], pos[1] - 76 * anchor[1]
        self.assertTrue(left + 330 <= marker[0] - 36 or left >= marker[0] + 36
                        or top + 76 <= marker[1] - 100 or top >= marker[1])
        pos, anchor, _ = self.ns["_im_pos_balao"](box, "direita", 1, False, marker, True)
        self.assertLessEqual(pos[0] - 330 * anchor[0] + 330, marker[0] - 36)

    def test_tall_balloon_can_move_horizontally(self):
        box = {"x": 1200, "y": 530, "w": 230, "h": 200}
        marker = (1200, 470)
        pos, anchor, _ = self.ns["_im_pos_balao"](box, "acima", 6, True, marker)
        left, top = pos[0] - 470 * anchor[0], pos[1] - 444 * anchor[1]
        self.assertTrue(left + 470 <= marker[0] - 36 or left >= marker[0] + 36
                        or top + 444 <= marker[1] - 100 or top >= marker[1])

    def test_casarao_label_stays_above_nearby_market_marker(self):
        places = self.ns["MAPA_LUGARES"]
        places["mercado"] = {"ancora": (1055, 1195), "largura": 200}
        marker, _ = self.ns["_im_pos_voce"]("mercado")
        _, label = self.ns["_im_rotulo_lugar"]("casarao", self.ns["_im_caixa"]("casarao"), "mercado")
        self.assertLessEqual(label[1] + 24, marker[1] - 100)

    def test_instituto_label_stays_above_bandejao_marker(self):
        marker, _ = self.ns["_im_pos_voce"]("bandejao")
        _, label = self.ns["_im_rotulo_lugar"]("instituto", self.ns["_im_caixa"]("instituto"), "bandejao")
        self.assertLessEqual(label[1] + 24, marker[1] - 100)

    def test_expanded_balloon_avoids_neighbour_label(self):
        position, anchor, detached = self.ns["_im_balao_livre"](
            (400, 700), (0.0, 0.5), 3, [(350, 640, 650, 670)], (800, 700))
        left, top = position[0] - 470 * anchor[0], position[1] - 234 * anchor[1]
        self.assertTrue(left + 470 <= 350 or left >= 650 or top + 234 <= 640 or top >= 670)
        self.assertTrue(detached)


if __name__ == "__main__":
    unittest.main()
