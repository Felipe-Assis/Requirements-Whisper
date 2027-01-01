"""Executa as operações reais do relógio nos cinco retornos visuais revisados."""
from pathlib import Path
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


ROOT = Path(__file__).resolve().parents[1]


class CronologiaQuartoTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(game_hour=15, game_minute=52)
        self.ns = {"store": self.store, "config": SimpleNamespace(overlay_screens=[])}
        load_init("game/logic/state_time.rpy", self.ns)
        load_init("game/scripts/mechanics/interiores_exploracao.rpy", self.ns)

    def fundos(self, path, inicio, fim):
        source = (ROOT / path).read_text(encoding="utf-8-sig").split(inicio, 1)[1].split(fim, 1)[0]
        vistos = []
        for line in source.splitlines():
            line = line.strip()
            if line.startswith(("$ set_time(", "$ time_at_least(", "$ advance_minutes(")):
                exec(line[2:], self.ns)
            elif line.startswith("scene "):
                image = line[6:]
                if image.startswith("expression "):
                    self.assertTrue(image.endswith(" as bg"))
                    image = eval(image[11:-6], self.ns)
                vistos.append((image, self.store.game_hour, self.store.game_minute))
        return vistos

    def test_aniversario_chega_ao_fim_do_dia_antes_dos_fundos_noturnos(self):
        frames = self.fundos("game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
            "    $ flag_festa_seguranca = True", '    "{i}Mais tarde, em casa')
        self.assertEqual([("bg escritorio_noite_bancada", 19, 10), ("bg quarto_noite", 19, 10)], frames)

    def test_codificacao_conserva_17_e_12_minutos_antes_dos_fundos(self):
        self.ns["set_time"](8, 11)
        frames = self.fundos("game/story/act5_implementacao/scene_18_2_codificacao_final.rpy",
            '    play sound "audio/effects/feedback_positive.ogg"', "    $ set_available('all')")
        # O que o teste protege é o relógio (15:17 no escritório, 15:29 no quarto). O escritório de tarde com
        # gente é o fundo declarado desde cb9d801 (cenarios_novos.rpy); o nome antigo não existe mais na cena.
        self.assertEqual([("bg escritorio_interior_tarde_ocupado", 15, 17), ("bg quarto_manha", 15, 29)], frames)

    def test_avaliacao_nao_inventa_hora_noturna_ao_voltar(self):
        self.ns["set_time"](14, 0)
        frames = self.fundos("game/story/act5_implementacao/scene_21_avaliacao_final.rpy",
            "    # Reflexão e aprendizado final", '    "{i}De volta ao quarto')
        # Os dois primeiros são os ramos de sol_baixo(): só um aparece no jogo.
        self.assertEqual([("bg onibus_tarde", 14, 0), ("bg onibus_dia", 14, 0), ("bg quarto_manha", 14, 0)], frames)

    def test_startup_codificacao_define_hora_antes_do_fade(self):
        frames = self.fundos("game/story/rota_startup/st_16_codificacao.rpy",
            "call im_intermissao(6) from _im_startup_s6", '    $ set_available("all")')
        self.assertEqual([("bg quarto_noite", 21, 30)], frames)

    def test_startup_lancamento_define_hora_antes_do_fade(self):
        frames = self.fundos("game/story/rota_startup/st_18_lancamento.rpy",
            "call st_bastao_papel from _st18_bastao_papel", '    $ set_available("all")')
        self.assertEqual([("bg quarto_noite", 22, 0)], frames)

    def test_helper_considera_19_horas_noturnas(self):
        for hora, fundo in ((7, "bg quarto_manha"), (15, "bg quarto_manha"), (18, "bg quarto_manha"), (19, "bg quarto_noite")):
            with self.subTest(hora=hora):
                self.ns["set_time"](hora, 0)
                self.assertEqual(fundo, self.ns["interior_exploracao_fundo"]("quarto"))


if __name__ == "__main__":
    unittest.main()
