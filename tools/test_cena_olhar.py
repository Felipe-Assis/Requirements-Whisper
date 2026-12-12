"""Objetos de cena sem mapa (CENA_OLHAR): olhar não muda progresso; só o gesto muda a sala."""
import struct
from types import SimpleNamespace
import unittest

from tools.test_world_routine import ROOT, load_init

ORDEM = {
    'saude_escritorio': ['quadro', 'postit', 'pastas'],
    'startup_coworking': ['parede', 'celulares', 'caneca'],
    'corporativo_andar': ['calendario', 'mesa', 'manual'],
    'campus_noite': ['quadro_branco', 'mural', 'postits'],
    'saude_refeitorio': ['relogio', 'oferta', 'gravuras'],
}
TELA = (1920, 1080)
# Folga para o título e as barras de baixo, inclusive com fonte maior.
TELA_LIVRE = (150, 930)
MARGEM_REALCE = 14


class SceneLookTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(cena_olhar_vistos=set(), cena_olhar_gestos=set())
        self.ns = dict(store=self.store, _=lambda s: s, __=lambda s: s)
        load_init('game/data/interiores_exploracao.rpy', self.ns)
        load_init('game/logic/interiores_exploracao.rpy', self.ns)
        self.dados = self.ns['CENA_OLHAR']

    def f(self, nome, *args):
        return self.ns[nome](*args)

    def test_cenas_com_tres_objetos_na_ordem_da_lista(self):
        self.assertEqual(set(ORDEM), set(self.dados))
        for cena, ordem in ORDEM.items():
            with self.subTest(cena=cena):
                self.assertEqual(ordem, self.f('cena_olhar_objetos', cena))
                self.assertEqual(set(ordem), set(self.dados[cena]['objetos']))

    def test_areas_e_zooms_ficam_na_arte_e_na_faixa_livre(self):
        for cena, dados in self.dados.items():
            with (ROOT / 'game' / dados['arquivo']).open('rb') as arquivo:
                cabecalho = arquivo.read(24)
            self.assertEqual(b'\x89PNG\r\n\x1a\n', cabecalho[:8], cena)
            largura, altura = struct.unpack('>II', cabecalho[16:])
            escala, (cx, cy) = self.f('cena_olhar_escala', cena)
            direita = min(largura, cx + TELA[0] / escala)
            base = min(altura, cy + TELA[1] / escala)

            for depois in (False, True):
                if depois:
                    for dado in dados['objetos'].values():
                        if 'gesto' in dado:
                            self.assertTrue(self.f('cena_olhar_fazer', cena, dado['gesto']['id']))
                for obj in dados['objetos']:
                    with self.subTest(cena=cena, obj=obj, depois=depois):
                        area = self.f('cena_olhar_area', cena, obj)
                        if depois and (cena, obj) == ('saude_escritorio', 'postit'):
                            self.assertIsNone(area)
                        else:
                            self.assertIsNotNone(area)
                            x, y, w, h = area
                            self.assertGreaterEqual(min(w, h) + 2 * MARGEM_REALCE, 48)
                            self.assertGreaterEqual(x - MARGEM_REALCE, 0)
                            self.assertLessEqual(x + w + MARGEM_REALCE, TELA[0])
                            self.assertGreaterEqual(y - MARGEM_REALCE, TELA_LIVRE[0])
                            self.assertLessEqual(y + h + MARGEM_REALCE, TELA_LIVRE[1])

                        for campo in ('area', 'zoom'):
                            with self.subTest(campo=campo):
                                ret = self.f('_cena_olhar_campo', cena, obj, campo)
                                if campo == 'area' and area is None:
                                    self.assertIsNone(ret)
                                    continue
                                self.assertIsNotNone(ret)
                                x, y, w, h = ret
                                self.assertGreater(min(w, h), 0)
                                self.assertTrue(cx <= x and x + w <= direita, ret)
                                self.assertTrue(cy <= y and y + h <= base, ret)

    def test_conversao_da_arte_para_a_tela(self):
        self.assertEqual((612, 190, 360, 220), self.f('cena_olhar_area', 'saude_escritorio', 'quadro'))
        self.assertEqual((960, 540), self.f('cena_olhar_tela', 836, 470, 'campus_noite'))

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
