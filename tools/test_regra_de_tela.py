"""Contratos visuais compartilhados. O fluxo e o foco são exercitados no SDK."""
import re
import unittest
from pathlib import Path


MECANICAS = Path(__file__).resolve().parents[1] / "game/scripts/mechanics"


def propriedade(bloco, nome):
    valor = re.search(r'\b' + nome + r'\s+"?([\w.]+)', bloco)
    return valor[1] if valor else ""


def fonte_herdada(estilos, nome):
    vistos = set()
    while nome in estilos and nome not in vistos:
        vistos.add(nome)
        nome, fonte = estilos[nome]
        if fonte:
            return fonte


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
                        self.assertNotRegex(fonte, r'"(?:miudo|byebyefumo|compasso)_(?:texto|titulo|meta|botao|principal)"')
                    self.assertNotRegex(fonte, r'\bfont\s+(?:gui\.interface_text_font|"DejaVuSans)')

    def test_heranca_da_letra_nos_aparelhos(self):
        jogo = MECANICAS.parents[1]
        estilos = {}
        telas = {}
        for pasta in (MECANICAS, jogo / "ui/styles", jogo / "story/rota_startup"):
            for arquivo in pasta.glob("*.rpy"):
                codigo = arquivo.read_text(encoding="utf-8")
                for nome, pai, bloco in re.findall(
                    r"^style (\w+)(?: is (\w+))?:? *\n((?: +[^\n]*\n)*)", codigo, re.M
                ):
                    estilos[nome] = (pai, propriedade(bloco, "font"))
                for nome, bloco in re.findall(r"^screen (\w+)\(.*?\n(.*?)(?=^\S|\Z)", codigo, re.M | re.S):
                    telas[nome] = bloco

        aparelho = "gui.aparelho_text_font"
        sgc = "gui.sgc_text_font"
        self.assertIn("define gui.notebook_font = " + aparelho,
                      (MECANICAS / "notebook_screen.rpy").read_text(encoding="utf-8"))
        for nome, bloco in telas.items():
            if nome == "app_co_resolver":
                continue
            if nome.startswith(("app_", "celular_", "notebook_", "chat_")) or nome in (
                "st_bia_app", "st_plantao_alcance", "print_riscado", "print_botao",
                "rafa_linha_notebook", "rafa_granago", "outra_vaga_byebyefumo", "outra_vaga_compasso",
            ):
                esperada = sgc if nome in ("app_sgc_janela", "app_sgc_campo") else aparelho
                for chamada in re.findall(r"use produto_destaque\(.*?\)$", bloco, re.M | re.S):
                    with self.subTest(tela=nome, chamada=chamada):
                        self.assertIn("fonte=" + aparelho, chamada)
            elif nome in ("produto_destaque", "ta_app_chamado", "ta_resultado"):
                esperada = "fonte"
            else:
                continue
            self.conferir_letras(nome, bloco, estilos, esperada)
            for claro, forte in re.findall(r'use app_co_resolver\(vista, tam, "(\w+)", "(\w+)"\)', bloco):
                self.conferir_letras(nome, telas["app_co_resolver"], estilos, esperada, claro=claro, forte=forte)

        chamado = telas["ta_app_chamado"]
        self.assertIn("fonte = gui.sgc_text_font if antigo else gui.interface_text_font", chamado)
        self.assertIn("use ta_resultado(etiqueta, tam, fonte)", chamado)

    def conferir_letras(self, nome, bloco, estilos, esperada, **parametros):
        for _, tipo, linha, resto in re.findall(
            r"^( +)(textbutton|text) ([^\n]+)((?:\n\1 +[^\n]*)*)", bloco, re.M
        ):
            item = linha + resto
            botao = tipo == "textbutton"
            letra = propriedade(item, "text_font" if botao else "font")
            # Guardar fica fora da moldura do telefone.
            if 'id "celular_guardar"' in item:
                continue
            estilo = propriedade(item, "style")
            opcoes = [parametros.get(estilo, estilo)]
            sufixo = re.search(r'style \(estilo \+ "(_\w+)"\)', item)
            condicao = re.search(r'style \("(\w+)" if .*? else "(\w+)"\)', item)
            if sufixo:
                prefixos = ("caderno", "notebook_miudo", "notebook_compasso", "notebook_byebyefumo")
                opcoes = [prefixo + sufixo[1] for prefixo in prefixos]
            elif condicao:
                opcoes = condicao.groups()
            for opcao in opcoes:
                if botao:
                    opcao = propriedade(item, "text_style") or opcao + "_text"
                with self.subTest(tela=nome, texto=linha, estilo=opcao):
                    fonte = letra or fonte_herdada(estilos, opcao)
                    if fonte == "gui.notebook_font":
                        fonte = "gui.aparelho_text_font"
                    self.assertEqual(fonte, esperada)
