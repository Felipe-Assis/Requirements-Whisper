"""Regras de seleção sem SDK; save/load e rollback são conferidos no motor."""
import copy
from pathlib import Path
from types import SimpleNamespace
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PresencaTest(unittest.TestCase):
    def setUp(self):
        self.s = SimpleNamespace(contacts=set(), im_feitas={}, presenca_elenco_memoria={},
                                 game_hour=22, game_minute=10, energia_semana=5)
        self.route = "saude"
        self.ns = {"store": self.s, "current_route": lambda: self.route}
        src = ROOT / "game/logic/presenca_elenco.rpy"
        self.assertTrue(src.exists(), "Seletor ainda não implementado")
        exec(textwrap.dedent(src.read_text(encoding="utf-8").split("init python:\n", 1)[1]), self.ns)

    def add(self, cid, affinity=0, available=True):
        self.s.contacts.add(cid)
        setattr(self.s, "disponivel_" + cid, available)
        setattr(self.s, "amizade_" + cid, affinity)

    def pick(self, week=2):
        return self.ns["presenca_elenco_escolher"](week)

    def test_sem_contato_fallback(self):
        self.assertIsNone(self.pick())

    def test_nao_conhecido_indisponivel_e_outra_rota(self):
        self.add("developer_coding", 10, False)
        self.add("st_mobile", 10)
        self.s.amizade_developer_test = 10
        self.s.disponivel_developer_test = True
        self.assertIsNone(self.pick())

    def test_participacao_real_supera_afinidade(self):
        self.add("developer_coding", 0)
        self.add("developer_requirements", 10)
        self.s.im_feitas = {"saude": {2: {"acoes": [["escritorio", "ajudar", "developer_coding"]]}}}
        self.assertEqual(self.pick(), "developer_coding")

    def test_opcao_nao_realizada_e_semana_futura_nao_contam(self):
        self.add("developer_coding", 0)
        self.add("developer_requirements", 8)
        self.s.im_feitas = {"saude": {3: {"acoes": [["x", "conversar", "developer_coding"]]}}}
        self.assertEqual(self.pick(), "developer_requirements")
        self.assertFalse(self.ns["presenca_elenco_participou"]("developer_coding", 2))

    def test_empate_estavel_e_consulta_pura(self):
        self.add("developer_coding", 4)
        self.add("developer_test", 4)
        before = copy.deepcopy(vars(self.s))
        first = self.pick()
        self.assertEqual([self.pick() for _ in range(10)], [first] * 10)
        self.assertEqual(vars(self.s), before)

    def test_recencia_e_memoria_por_copia(self):
        self.add("developer_coding", 4)
        self.add("developer_test", 4)
        first = self.pick()
        old = self.s.presenca_elenco_memoria
        self.assertTrue(self.ns["presenca_elenco_registrar"](2, first))
        self.assertEqual(old, {})
        self.assertNotEqual(self.pick(3), first)
        self.assertFalse(self.ns["presenca_elenco_registrar"](2, first))

    def test_semana_fora_do_contrato(self):
        self.add("developer_coding")
        self.assertIsNone(self.pick(1))
        self.assertIsNone(self.pick(8))

    def test_aceite_nao_muda_custos_nem_amizade(self):
        self.add("developer_test", 4)
        before = copy.deepcopy(vars(self.s))
        self.ns["presenca_elenco_registrar"](2, self.pick())
        after = dict(vars(self.s))
        after.pop("presenca_elenco_memoria")
        before.pop("presenca_elenco_memoria")
        self.assertEqual(before, after)

    def test_outras_rotas_e_mulheres_elegiveis(self):
        for route, cid in [("startup", "st_qualidade"), ("corporativo", "co_mentora")]:
            self.route = route
            self.add(cid)
            self.assertEqual(self.pick(3), cid)
            self.assertIsNone(self.pick(2))

    def test_save_antigo_sem_memoria(self):
        del self.s.presenca_elenco_memoria
        self.add("developer_test")
        self.assertEqual(self.pick(), "developer_test")


if __name__ == "__main__":
    unittest.main()
