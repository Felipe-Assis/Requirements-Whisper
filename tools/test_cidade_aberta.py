"""Acesso público sem misturar as agendas e recompensas das rotas."""
import unittest
from types import SimpleNamespace

try:
    from tools.test_world_routine import load_init
except ImportError:  # executado de dentro de tools/
    from test_world_routine import load_init


class CidadeAbertaTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(
            im_semana_atual=2, im_local="cidade_oficina", im_minutos=120,
            im_fim=(18, 0), im_feitas={}, im_blocos={}, im_bloco_atual="principal",
            game_hour=16, game_minute=0, energia_semana=8, registros=set(),
            cidade_oficinas={}, pistas=set(), contacts=set())
        self.routes = {r: {"mapa": {"pois": []}, "intermissoes": {
            n: {"inicio": (16, 0), "bloco": 120} for n in range(1, 9)}}
            for r in ("saude", "startup", "corporativo")}
        self.rota = "saude"
        self.ns = {
            "store": self.store, "_": lambda s: s, "__": lambda s: s,
            "ROUTES": self.routes, "current_route": lambda: self.rota,
            "route_data": lambda r=None: self.routes[r or self.rota],
            "renpy": SimpleNamespace(log=lambda *a: None, has_label=lambda *a: False),
            "energia_cansaco": lambda: False,
            "energia_gastar": lambda n, why: setattr(self.store, "energia_semana", self.store.energia_semana - n),
            "mentoria_dados": lambda r=None: None, "mentoria_proximo": lambda r=None: None,
            "MAPA_ICONE_ACAO": {}, "MAPA_LUGARES": {}, "MAPA_MEIOS": {},
        }
        load_init("game/logic/state_time.rpy", self.ns)
        load_init("game/logic/intermissao.rpy", self.ns)
        load_init("game/logic/cenarios_novos.rpy", self.ns)
        self.ns.setdefault("CENARIOS_ACOES", {})
        load_init("game/logic/joice.rpy", self.ns)
        load_init("game/data/cidade_aberta.rpy", self.ns)
        load_init("game/logic/cidade_aberta.rpy", self.ns)
        for p in self.routes["saude"]["mapa"]["pois"]:
            self.ns["MAPA_LUGARES"][p["lugar"]] = {"bairro": "centro"}
        self.ns["im_trajeto"] = lambda origem, destino, rota=None: {"minutos": 0, "meio": None}

    def test_public_rooms_are_distinct_from_private_route_rooms(self):
        for rota in self.routes:
            with self.subTest(rota=rota):
                self.rota = rota
                pois = self.ns["im_pois"](1)
                self.assertEqual({"casarao", "torre_vertice", "instituto"},
                                 {p["lugar"] for p in pois if p["estado"] == "aberto"})
                self.assertFalse(any(p["id"] in ("central", "ambulatorio", "mesa", "servidores", "sala_cab") for p in pois))
                self.assertEqual([], self.ns["im_quem_esta"]("cidade_torre", 2))
                self.assertEqual({"visita_publica"}, {o["acao"] for o in self.ns["im_opcoes"](1)})

    def test_workshop_cost_and_repeat_guard_use_existing_week_record(self):
        self.assertIsNone(self.ns["im_preparar"](1, ("acao", "cidade_oficina", "oficina", "cidade_oficina")))
        op = self.ns["im_preparar"](2, ("acao", "cidade_oficina", "oficina", "cidade_oficina"))
        self.ns["im_pagar_acao"](op)
        self.assertTrue(self.ns["cidade_oficina_escolher"]("escuta"))
        self.ns["im_aplicar_recompensa"](op)
        self.ns["im_aplicar_recompensa"](op)
        self.assertEqual((16, 45, 75, 7), (self.store.game_hour, self.store.game_minute, self.store.im_minutos, self.store.energia_semana))
        self.assertIsNone(self.ns["im_preparar"](2, op["valor"]))
        self.assertEqual("escuta", self.ns["cidade_oficina_anterior"](3))
        self.assertEqual(set(), self.store.registros | self.store.contacts | self.store.pistas)
        self.assertEqual("cidade_oficina", self.ns["im_label_conteudo"](op))

    def test_invalid_choice_and_other_route_do_not_overwrite_memory(self):
        self.assertFalse(self.ns["cidade_oficina_escolher"]("invalida"))
        self.assertTrue(self.ns["cidade_oficina_escolher"]("prototipo"))
        self.assertFalse(self.ns["cidade_oficina_escolher"]("escuta"))
        self.rota = "startup"
        self.assertIsNone(self.ns["cidade_oficina_anterior"](3))
        self.store.im_local = "cidade_torre"
        self.assertFalse(self.ns["cidade_oficina_escolher"]("escuta"))

    def test_nights_and_insufficient_budget_cannot_start_workshop(self):
        self.store.im_bloco_atual = "terca"
        self.assertEqual([], self.ns["im_opcoes"](2))
        self.assertFalse(self.ns["cidade_oficina_escolher"]("escuta"))
        self.store.im_bloco_atual = "principal"
        self.store.im_minutos = 44
        self.assertIsNone(self.ns["im_preparar"](2, ("acao", "cidade_oficina", "oficina", "cidade_oficina")))
        self.store.im_minutos = 120
        self.store.energia_semana = 0
        self.assertIsNone(self.ns["im_preparar"](2, ("acao", "cidade_oficina", "oficina", "cidade_oficina")))


if __name__ == "__main__":
    unittest.main()
