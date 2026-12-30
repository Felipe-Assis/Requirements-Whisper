"""Geometria e regras do varal de Iara sem SDK; execução: python -m unittest tools.test_varal_serie."""
import importlib.util
import unittest
from unittest.mock import MagicMock
from types import SimpleNamespace

from PIL import Image

from tools.test_world_routine import load_init, ROOT

MEDIR = ROOT / "docs/arte/varal-serie-2026-11-13/integracao/medir_corda.py"


def carregar_medidor():
    spec = importlib.util.spec_from_file_location("medir_corda_varal", MEDIR)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def tamanho_do_arquivo(caminho):
    with Image.open(ROOT / "game" / caminho) as imagem:
        return imagem.size


class VaralSerieTests(unittest.TestCase):
    def setUp(self):
        self.valores = {}
        self.ns = {"_": lambda s: s, "__": lambda s: s,
                   "favor_historia_valor": lambda favor, chave, padrao=None: self.valores.get(chave, padrao),
                   "FontGroup": MagicMock(),
                   "renpy": SimpleNamespace(image_size=tamanho_do_arquivo)}
        load_init("game/scripts/mechanics/materiais_cenas.rpy", self.ns)
        self.medidor = carregar_medidor()

    def test_corda_da_funcao_bate_com_os_cinco_fundos(self):
        # A mesma corda nos cinco fundos: se uma arte nova mudar a altura, este teste acusa.
        for nome in self.medidor.FUNDOS:
            y, colunas = self.medidor.corda_central(ROOT / "game/images/favores/bg" / (nome + ".png"))
            self.assertGreaterEqual(colunas, 12, nome)
            for contexto, desloc in (("cena", -200), ("mapa", 0)):
                esperado = y * 1.25 + desloc
                x_central = (516 + 1040) / 2 * 1.25
                self.assertAlmostEqual(self.ns["varal_corda_y"](x_central, contexto), esperado, delta=2.0, msg=nome + contexto)

    def test_cena_e_mapa_diferem_pelo_alinhamento_do_fundo(self):
        for x in (700, 972, 1250):
            self.assertAlmostEqual(self.ns["varal_corda_y"](x, "mapa") - self.ns["varal_corda_y"](x, "cena"), 200.0)

    def test_corda_medida_nas_capturas_do_motor(self):
        # Medido nas capturas 1920×1080: corda em y 387 na cena e 587 no mapa (docs/.../qa-motor.md).
        self.assertAlmostEqual(self.ns["varal_corda_y"](972, "cena"), 387, delta=2)
        self.assertAlmostEqual(self.ns["varal_corda_y"](972, "mapa"), 587, delta=2)

    def test_fotos_penduradas_na_corda_dentro_dos_paineis(self):
        for contexto in ("cena", "mapa"):
            itens = self.ns["varal_exposicao_layout"](contexto, ("manha", "tarde", "noite"))
            self.assertEqual(len(itens), 3)
            x0, x1 = 516 * 1.25, 1040 * 1.25
            anterior = None
            for item in itens:
                x, y, w, h = item["foto"]
                xc = x + w / 2.0
                self.assertGreater(x, x0 + 20, contexto)
                self.assertLess(x + w, x1 - 20, contexto)
                corda = self.ns["varal_corda_y"](xc, contexto)
                self.assertLessEqual(abs(y - (corda - 2)), 1.0)
                px, py, pw, ph = item["pregador"]
                self.assertLess(py, corda)
                self.assertGreater(py + ph, corda)
                self.assertAlmostEqual(px + pw / 2.0, xc, delta=1.0)
                if anterior:
                    self.assertGreaterEqual(x - anterior, 20, "fotos não se sobrepõem")
                anterior = x + w

    def test_proporcao_da_foto_vem_do_arquivo_sem_padding(self):
        itens = self.ns["varal_exposicao_layout"]("cena", ("tarde",), tamanho=lambda p: (1000, 500))
        self.assertEqual(itens[0]["foto"][2:], (150, 75))
        itens = self.ns["varal_exposicao_layout"]("cena", ("tarde",), tamanho=lambda p: (1536, 1024))
        self.assertEqual(itens[0]["foto"][2:], (150, 100))

    def test_foto_unica_fica_no_centro_da_corda(self):
        (item,) = self.ns["varal_exposicao_layout"]("cena", ("tarde",))
        x, _, w, _ = item["foto"]
        self.assertAlmostEqual(x + w / 2.0, (516 + 1040) / 2 * 1.25, delta=1.0)

    def test_gates_do_roteiro_nao_antecipam_a_troca(self):
        f = self.ns["varal_periodos"]
        self.assertEqual(f(), ())
        self.valores = {"composicao": "rodizio"}
        self.assertEqual(f(), ())
        self.valores = {"composicao": "rodizio", "etapa_posterior": "pendente"}
        self.assertEqual(f(), ())
        self.valores = {"composicao": "rodizio", "etapa_posterior": "troca_realizada"}
        self.assertEqual(f(), ("manha", "tarde", "noite"))
        self.valores = {"composicao": "historia"}
        self.assertEqual(f(), ("tarde",))
        self.valores = {"composicao": "segunda_etapa", "etapa_posterior": "pendente"}
        self.assertEqual(f(), ())

    def test_folha_da_serie_so_mostra_o_que_esta_na_linha(self):
        f = self.ns["varal_serie_dados"]
        self.assertIsNone(f())
        self.valores = {"composicao": "historia"}
        dados = f()
        self.assertEqual(len(dados["imagem"]), 1)
        self.assertTrue(dados["imagem"][0].endswith("varal_impressao_tarde.png"))
        self.assertIn("ficam protegidas com Iara", dados["cartoes"][1][1])
        self.valores = {"composicao": "rodizio", "etapa_posterior": "troca_realizada"}
        dados = f()
        self.assertEqual(len(dados["imagem"]), 3)
        self.assertIn("cortina", dados["cartoes"][1][1])
        self.assertIn("reflexo", dados["cartoes"][1][1])
        self.assertEqual(dados["cartoes"][0][0], "Autoria")
        self.assertIn("Iara", dados["cartoes"][0][1])
        self.assertNotIn("Nara", str(dados))
        self.assertNotIn("Joice", str(dados))

    def test_fotos_sem_padding_nem_margem_clara(self):
        # Vale para a arte atual e para a que o artista entregar (manifesto: borda a borda, sem transparência).
        self.assertEqual(self.medidor.conferir_fotos(), [])


if __name__ == "__main__":
    unittest.main()
