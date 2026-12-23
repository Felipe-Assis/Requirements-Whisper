import unittest
from pathlib import Path

from tools.cenarios.fusoes import fusoes

HISTORIA = Path(__file__).resolve().parents[1] / "game/story"
# Cenas já conferidas quadro a quadro. Acrescente a cena quando corrigir as fusões dela.
CENAS = (
    "joice.rpy",
    "favores/04_feira.rpy",
    "favores/07_varal.rpy",
    "favores/14_animais.rpy",
    "favores/16_campeonato.rpy",
    "interiores/cidade_aberta.rpy",
    "intermissoes/convivencia.rpy",
    "act1_descoberta/scene_1_quarto.rpy",
    "act1_descoberta/scene_2_escritorio.rpy",
    "act1_descoberta/scene_4_retorno_casa.rpy",
    "act2_levantamento/scene_8_cafe_informal.rpy",
    "act3_especificacao/scene_11_almoco_equipe.rpy",
    "act5_implementacao/scene_20_deploy_final.rpy",
    "rota_corporativo/co_01_chegada.rpy",
    "rota_corporativo/co_05_entrevista.rpy",
    "rota_startup/st_01_chegada.rpy",
    "favores/05_jantar.rpy",
    "favores/10_portfolio.rpy",
    "favores/11_catalogo.rpy",
    "favores/12_academia.rpy",
    "favores/13_voluntariado.rpy",
    "favores/15_epilogo.rpy",
)


class FusoesTests(unittest.TestCase):
    def motivos(self, *linhas):
        return [f[1] for f in fusoes("\n".join(("show co_dev neutral at left_zoom", "with dissolve", '"Fala."') + linhas))]

    def test_cenas_sem_personagem_dobrada(self):
        for cena in CENAS:
            with self.subTest(cena=cena):
                self.assertEqual(fusoes((HISTORIA / cena).read_text(encoding="utf-8-sig")), [])

    def test_o_que_dobra(self):
        self.assertEqual(self.motivos("show co_dev serious", "with dissolve"), ["pose"])
        self.assertEqual(self.motivos("show co_dev at right_zoom with dissolve"), ["posição"])
        self.assertEqual(self.motivos("scene bg sala", "show co_dev neutral at left_zoom", "with dissolve"), ["plano"])
        self.assertEqual(self.motivos("$ cam25_sai()", "show co_mentora neutral", "with dissolve"), ["câmera"])

    def test_o_que_nao_dobra(self):
        self.assertEqual(self.motivos("show co_dev serious", "with None", "show co_mentora neutral", "with dissolve"), [])
        self.assertEqual(self.motivos("hide co_dev with dissolve", "scene bg sala", "show co_dev serious", "with dissolve"), [])
        self.assertEqual(self.motivos("scene bg sala", "show co_dev serious", "with fade"), [])


if __name__ == "__main__":
    unittest.main()
