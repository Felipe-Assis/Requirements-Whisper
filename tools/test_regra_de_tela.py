"""Contratos visuais compartilhados. O fluxo e o foco são exercitados no SDK."""
import unittest
from pathlib import Path


MECANICAS = Path(__file__).resolve().parents[1] / "game/scripts/mechanics"


class RegraDeTela(unittest.TestCase):
    def test_consultas_usam_a_mesma_saida(self):
        for arquivo, saida in (
            ("agenda_semanal", "agenda_fechar"),
            ("artefatos_vivos", "av_voltar"),
            ("joice", "joice_caderno_fechar"),
            ("learning_activities", "oficina_orientacao_voltar"),
            ("learning_activities", "evidencia_voltar"),
            ("objetos_uso", "objeto_voltar"),
        ):
            with self.subTest(saida=saida):
                fonte = (MECANICAS / f"{arquivo}.rpy").read_text(encoding="utf-8")
                self.assertRegex(fonte, rf'use painel_cabecalho\([^\n]*"{saida}"')

    def test_letra_dos_aparelhos_nao_fica_presa_a_do_menu(self):
        for padrao in ("app*.rpy", "notebook*.rpy", "celular*.rpy", "chat_screen.rpy"):
            for arquivo in MECANICAS.glob(padrao):
                with self.subTest(arquivo=arquivo.name):
                    fonte = arquivo.read_text(encoding="utf-8")
                    if arquivo.name.startswith("app_"):
                        self.assertNotRegex(fonte, r'style "(?:miudo|byebyefumo|compasso)_(?:texto|titulo|meta|botao|principal)"')
                    self.assertNotRegex(fonte, r'\bfont\s+(?:gui\.interface_text_font|"DejaVuSans)')
