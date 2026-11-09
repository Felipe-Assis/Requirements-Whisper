"""O notebook não escolhe um projeto antes da vaga nem apaga o legado Saúde."""
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


class NotebookInicialTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(chosen_job="", registros=set(), contato_joice=True)
        self.ns = {"store": self.store, "ROUTES": {r: {} for r in ("saude", "startup", "corporativo")},
            "route_team": lambda rota: ["developer_requirements", "developer_test"],
            "route_data": lambda rota: {"stakeholders": ["doutora_1", "doutora_2"]},
            "route_records": lambda rota: [{"id": "saude_reg_ciclo"}, {"id": "saude_reg_testes"}]}
        load_init("game/logic/correspondencia.rpy", self.ns)

    def escolhido(self):
        return self.ns["notebook_projeto_escolhido"]()

    def test_antes_da_vaga_joice_e_faculdade_nao_definem_projeto(self):
        self.store.registros.update({"universidade_saude_hierarquia", "sa_extra_1"})
        self.assertFalse(self.escolhido())
        self.assertTrue(self.store.contato_joice)
        self.assertEqual("", self.store.chosen_job)

    def test_escolha_real_reconhece_as_tres_rotas_sem_mutacao(self):
        for rota in self.ns["ROUTES"]:
            with self.subTest(rota=rota):
                self.store.chosen_job = rota
                self.assertTrue(self.escolhido())
                self.assertEqual(rota, self.store.chosen_job)
                self.assertEqual(set(), self.store.registros)

    def test_save_legado_sem_flag_reconhece_contato_especifico_de_saude(self):
        del self.store.chosen_job
        self.store.contato_developer_requirements = True
        self.assertTrue(self.escolhido())
        self.assertFalse(hasattr(self.store, "chosen_job"))

    def test_save_legado_reconhece_registro_obrigatorio_do_projeto(self):
        self.store.registros.add("saude_reg_ciclo")
        self.assertTrue(self.escolhido())
        self.assertEqual("", self.store.chosen_job)

    def test_save_legado_so_com_companheira_permanece_sem_projeto(self):
        del self.store.chosen_job
        self.store.registros.add("universidade_saude_criterio")
        self.assertFalse(self.escolhido())


if __name__ == "__main__":
    unittest.main()
