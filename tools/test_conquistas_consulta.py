"""A consulta mostra somente conquistas obtidas nesta partida, sem concedê-las."""
from copy import deepcopy
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


class ConquistasConsultaTests(unittest.TestCase):
    def setUp(self):
        self.rota = "saude"
        self.projeto_escolhido = True
        self.store = SimpleNamespace(inventario=[], conquista_projeto=False,
                                     conquista_extra=False, minutos=120, energia=3)
        self.projeto = {
            "saude": [dict(id="estudo", inv="estudo", title="Estudo", desc="Estudou."),
                      dict(id="segredo", inv="segredo", title="Nome oculto", desc="Final futuro.")],
            "startup": [dict(id="st_conquista", var="conquista_projeto", title="Startup", desc="Revisou.")],
            "corporativo": [dict(id="co_conquista", var="conquista_projeto", title="Corporativo", desc="Conferiu.")],
        }
        self.extra = {rota: [dict(id=rota + "_extra", var="conquista_extra",
                                  title="Encontros", desc="Participou dos encontros.")]
                      for rota in self.projeto}
        self.ns = {
            "store": self.store, "_": lambda s: s, "__": lambda s: s,
            "route_data": lambda rota=None: {"achievements": self.projeto[rota or self.rota]},
            "notebook_projeto_escolhido": lambda: self.projeto_escolhido,
            "conquistas_extra": lambda: list(self.extra[self.rota]),
        }
        load_init("game/logic/learning.rpy", self.ns)
        load_init("game/scripts/mechanics/conquistas_consulta.rpy", self.ns)

    def consultar(self):
        return self.ns["notebook_conquistas"]()

    def test_sem_vaga_nao_apresenta_a_rota_padrao_como_escolhida(self):
        self.projeto_escolhido = False
        self.store.inventario.append("estudo")
        self.store.conquista_extra = True
        self.assertEqual([], self.consultar())

    def test_conquistas_bloqueadas_nao_revelam_nome_descricao_ou_total(self):
        self.assertEqual([], self.consultar())
        self.store.inventario.append("estudo")
        dados = self.consultar()
        self.assertEqual(["estudo"], [d["id"] for d in dados])
        self.assertNotIn("Nome oculto", repr(dados))
        self.assertNotIn("Final futuro", repr(dados))
        self.assertNotIn("total", dados[0])

    def test_le_itens_e_flags_existentes_sem_misturar_as_rotas(self):
        self.store.inventario.append("estudo")
        self.store.conquista_projeto = True
        self.store.conquista_extra = True
        for rota, esperado in (("saude", "estudo"), ("startup", "st_conquista"),
                               ("corporativo", "co_conquista")):
            with self.subTest(rota=rota):
                self.rota = rota
                dados = self.consultar()
                self.assertEqual([esperado, rota + "_extra"], [d["id"] for d in dados])
                self.assertEqual(["Projeto", "Tempo livre"], [d["origem"] for d in dados])

    def test_conquista_repetida_entre_catalogos_aparece_uma_vez(self):
        self.store.inventario.append("estudo")
        self.extra["saude"].append(dict(self.projeto["saude"][0]))
        self.assertEqual(["estudo"], [d["id"] for d in self.consultar()])

    def test_consultar_nao_muda_estado_nem_expoe_dicionarios_do_catalogo(self):
        self.store.inventario.append("estudo")
        antes = deepcopy((vars(self.store), self.projeto, self.extra))
        self.consultar()[0]["title"] = "Outra coisa"
        self.consultar()
        self.assertEqual(antes, (vars(self.store), self.projeto, self.extra))

    def test_resultado_acompanha_o_save_atual_sem_cache_de_desbloqueio(self):
        self.store.inventario.append("estudo")
        self.assertEqual(1, len(self.consultar()))
        self.store.inventario.clear()
        self.assertEqual([], self.consultar())
        self.store.conquista_extra = True
        self.assertEqual(["saude_extra"], [d["id"] for d in self.consultar()])


if __name__ == "__main__":
    unittest.main()
