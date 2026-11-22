"""Objetos de cena sem mapa (CENA_OLHAR): olhar não muda progresso; só o gesto muda a sala."""
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init

ARTE = (1536, 1024)
# Faixa de tela livre entre o título (até ~150 px) e as barras de baixo (a partir de ~930 px).
TELA_LIVRE = (150, 930)


class SceneLookTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(cena_olhar_vistos=set(), cena_olhar_gestos=set())
        self.ns = dict(store=self.store, _=lambda s: s, __=lambda s: s)
        load_init('game/data/interiores_exploracao.rpy', self.ns)
        load_init('game/logic/interiores_exploracao.rpy', self.ns)
        self.dados = self.ns['CENA_OLHAR']

    def f(self, nome, *args):
        return self.ns[nome](*args)

    def test_duas_cenas_cedo_com_tres_objetos_cada(self):
        self.assertEqual({'saude_escritorio', 'startup_coworking'}, set(self.dados))
        for cena, dados in self.dados.items():
            with self.subTest(cena=cena):
                self.assertEqual(3, len(dados['ordem']))
                self.assertEqual(set(dados['ordem']), set(dados['objetos']))

    def test_areas_e_zooms_ficam_na_arte_e_na_faixa_livre(self):
        for cena, dados in self.dados.items():
            for obj, dado in dados['objetos'].items():
                for campo in ('area', 'zoom', 'zoom_feito'):
                    ret = dado.get(campo)
                    if ret:
                        x, y, w, h = ret
                        self.assertTrue(0 <= x and x + w <= ARTE[0] and 80 <= y and y + h <= ARTE[1] - 80, (cena, obj, campo))
                with self.subTest(cena=cena, obj=obj):
                    x, y, w, h = self.f('cena_olhar_area', cena, obj)
                    # O realce tem 14 px de margem; precisa ser tocável (>= 48 px) e livre das barras.
                    self.assertGreaterEqual(min(w, h) + 28, 48)
                    self.assertGreaterEqual(y - 14, TELA_LIVRE[0])
                    self.assertLessEqual(y + h + 14, TELA_LIVRE[1])

    def test_conversao_da_arte_para_a_tela(self):
        self.assertEqual((612, 190, 360, 220), self.f('cena_olhar_area', 'saude_escritorio', 'quadro'))

    def test_olhar_so_marca_visto(self):
        self.assertTrue(self.f('cena_olhar_examinar', 'saude_escritorio', 'pastas'))
        self.assertFalse(self.f('cena_olhar_examinar', 'saude_escritorio', 'inexistente'))
        self.assertEqual({'saude_escritorio:pastas'}, self.store.cena_olhar_vistos)
        self.assertEqual(set(), self.store.cena_olhar_gestos)
        self.assertIsNone(self.f('cena_olhar_gesto', 'saude_escritorio', 'pastas'))

    def test_colar_postit_muda_quadro_nome_e_ponto_uma_vez(self):
        cena = 'saude_escritorio'
        antes = self.f('cena_olhar_texto', cena, 'quadro')
        self.assertEqual('colar', self.f('cena_olhar_gesto', cena, 'postit')['id'])
        self.assertFalse(self.f('cena_olhar_fazer', cena, 'tocar'))
        self.assertTrue(self.f('cena_olhar_fazer', cena, 'colar'))
        self.assertFalse(self.f('cena_olhar_fazer', cena, 'colar'))
        self.assertEqual({'saude_escritorio:colar'}, self.store.cena_olhar_gestos)
        self.assertNotEqual(antes, self.f('cena_olhar_texto', cena, 'quadro'))
        self.assertEqual('Post-it da reunião', self.f('cena_olhar_nome', cena, 'postit'))
        self.assertIsNone(self.f('cena_olhar_area', cena, 'postit'))
        self.assertIsNone(self.f('cena_olhar_gesto', cena, 'postit'))

    def test_tocar_celular_e_por_cena(self):
        self.assertFalse(self.f('cena_olhar_fazer', 'saude_escritorio', 'tocar'))
        antes = self.f('cena_olhar_texto', 'startup_coworking', 'celulares')
        self.assertTrue(self.f('cena_olhar_fazer', 'startup_coworking', 'tocar'))
        self.assertNotEqual(antes, self.f('cena_olhar_texto', 'startup_coworking', 'celulares'))
        self.assertFalse(self.f('cena_olhar_feito', 'saude_escritorio', 'tocar'))


if __name__ == '__main__':
    unittest.main()
