"""Encontros e retornos opcionais, sem iniciar o SDK."""
from pathlib import Path
from types import SimpleNamespace
import unittest
from tools.test_world_routine import load_init

ROOT = Path(__file__).resolve().parents[1]


class RetornosPessoasTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(npc_encontros={}, mentoria_passos={}, im_semana_atual=4)
        self.route = "saude"
        self.dados = {"retornos_pessoas": {4: {"ambulatorio": ["saude_npc_ivo"]}, 5: {"ambulatorio": ["saude_npc_ivo"]}}}
        self.ns = {"store": self.store, "current_route": lambda: self.route,
                   "route_data": lambda rota=None: self.dados}
        load_init("game/logic/retornos_pessoas.rpy", self.ns)

    def test_retorno_exige_apresentacao(self):
        self.assertFalse(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 5))
        self.assertFalse(self.ns["npc_retorno_disponivel"]("desconhecido", 5))
        self.assertEqual([], self.ns["npc_retornos_no_local"]("ambulatorio", 5))

    def test_retorno_exige_passagem_de_tempo(self):
        self.ns["npc_encontro_registrar"]("saude_npc_ivo", 3)
        self.assertFalse(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 3))
        self.assertFalse(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 4))
        self.assertTrue(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 5))
        self.ns["npc_encontro_registrar"]("saude_npc_ivo", 5)
        self.assertEqual(3, self.store.npc_encontros["saude_npc_ivo"]["primeira_semana"])

    def test_retorno_opcional_nao_bloqueia_rota(self):
        self.ns["npc_encontro_registrar"]("saude_npc_ivo", 3)
        self.assertEqual(["saude_npc_ivo"], self.ns["npc_retornos_no_local"]("ambulatorio", 5))
        self.assertEqual([], self.ns["npc_retornos_no_local"]("cafe", 5))
        self.assertEqual({}, self.store.mentoria_passos)
        self.ns["npc_retorno_concluir"]("saude_npc_ivo", 5)
        self.assertFalse(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 6))
        self.assertEqual({}, self.store.mentoria_passos)
        self.assertEqual(5, self.store.npc_encontros["saude_npc_ivo"]["retorno_semana"])

    def test_save_antigo_nao_inventa_encontro(self):
        self.ns["npc_encontros_migrar"](6)
        self.assertEqual({}, self.store.npc_encontros)
        self.store.mentoria_passos = {"saude": 2}
        self.ns["npc_encontros_migrar"](6)
        self.assertNotIn("saude_npc_celia", self.store.npc_encontros)
        self.assertIsNone(self.store.npc_encontros["saude_npc_ivo"]["primeira_semana"])
        self.assertFalse(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 6))
        self.ns["npc_encontros_migrar"](7)
        self.assertTrue(self.ns["npc_retorno_disponivel"]("saude_npc_ivo", 7))

    def test_retornos_ignoram_outra_rota_e_nao_concluem_antes_da_hora(self):
        self.ns["npc_encontro_registrar"]("st_npc_italo", 3)
        self.assertFalse(self.ns["npc_retorno_disponivel"]("st_npc_italo", 4))
        self.assertFalse(self.ns["npc_retorno_concluir"]("st_npc_italo", 4))
        self.assertNotIn("retorno_semana", self.store.npc_encontros["st_npc_italo"])
        self.route = "startup"
        self.assertTrue(self.ns["npc_retorno_disponivel"]("st_npc_italo", 4))

    def test_roupa_so_muda_depois_de_encontro_em_semana_anterior(self):
        self.assertEqual("st_npc_joana neutral", self.ns["npc_sprite"]("st_npc_joana", "neutral", 3))
        self.ns["npc_encontro_registrar"]("st_npc_joana", 3)
        self.assertEqual("st_npc_joana thinking", self.ns["npc_sprite"]("st_npc_joana", "thinking", 3))
        self.assertEqual("st_npc_joana retorno_positive", self.ns["npc_sprite"]("st_npc_joana", "positive", 4))


if __name__ == "__main__":
    unittest.main()
