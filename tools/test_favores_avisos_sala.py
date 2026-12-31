"""Avisos da HUD e o botão "Objetos desta sala", sem abrir o motor.

A coluna de avisos começa abaixo do botão enquanto ele está na tela e os avisos esperam (fila intacta) quando
a exploração da sala ocupa a interface. A posição e o tamanho do botão vivem em dois arquivos de outras frentes;
estes testes impedem que os números da HUD divirjam deles. O que depende de tela roda em
game/tests/favores_avisos_sala.rpy.
"""
import re
import unittest

from tools.test_world_routine import ROOT

HUD = (ROOT / "game/scripts/mechanics/hud_faixa.rpy").read_text(encoding="utf-8")
FAVORES = (ROOT / "game/scripts/mechanics/favores_interacao.rpy").read_text(encoding="utf-8")
INTERIORES = (ROOT / "game/scripts/mechanics/interiores_exploracao.rpy").read_text(encoding="utf-8")


def bloco(texto, inicio, fim):
    a = texto.index(inicio)
    b = texto.find(fim, a)
    return texto[a:] if b < 0 else texto[a:b]


class AvisosEBotaoDeObjetosTests(unittest.TestCase):
    def test_telas_que_pausam_incluem_as_antigas_e_as_quatro_de_exploracao(self):
        lista = re.search(r"HUD_TELAS_QUE_PAUSAM = \((.*?)\)", HUD, re.S).group(1)
        nomes = re.findall(r'"(\w+)"', lista)
        antigas = ["notebook_registros", "inventory_screen", "contacts_screen", "choice"]
        novas = ["favor_explorar", "interior_explorar", "interior_observar", "quarto_objetos"]
        self.assertEqual(antigas + novas + ["im_resumo", "co_cartao_confirmacao", "lugar_titulo"], nomes)

    def test_cada_tela_que_pausa_existe(self):
        todos = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "game").rglob("*.rpy") if "tests" not in p.parts)
        for nome in ("favor_explorar", "interior_explorar", "interior_observar", "quarto_objetos"):
            self.assertRegex(todos, r"(?m)^screen %s\(" % nome)

    def test_tela_de_avisos_usa_os_ajudantes_e_mantem_o_mapa(self):
        tela = bloco(HUD, "screen hud_avisos():", "\nscreen ")
        self.assertIn("not hud_avisos_esperam()", tela)
        self.assertIn("xpos 16 ypos hud_avisos_topo()", tela)
        # O ramo do mapa, os tempos e a remoção por timer seguem como estavam.
        self.assertIn("$ mx, my, mw = HUD_MAPA_SLOT", tela)
        self.assertIn("timer (3.2 * t) action Function(hud_aviso_remover, a[\"id\"])", tela)
        self.assertIn("timer (a[\"atraso\"] + (4.4 if voa else (4.2 if a[\"tipo\"] == \"conquista\" else 3.6)) * t)", tela)

    def test_pausar_nao_remove_avisos(self):
        funcao = bloco(HUD, "    def hud_avisos_esperam():", "\n    # ")
        self.assertNotIn("hud_avisos_limpar", funcao)
        self.assertNotIn("hud_aviso_remover", funcao)
        self.assertNotIn("itens", funcao)

    def test_numeros_do_botao_na_hud_batem_com_os_dois_botoes_reais(self):
        topo = bloco(HUD, "    def hud_avisos_topo():", "\n    def hud_notificar")
        self.assertIn("y_botao = 130", topo)
        self.assertIn('y_botao = 155 if interior_sala_atual() == "quarto" else 130', topo)
        favor = bloco(FAVORES, "screen favor_objetos_entrada():", "\ninit python:")
        self.assertIn("xpos 180", favor)
        self.assertIn("ypos 130", favor)
        self.assertIn("text_size (30 if texto_maior_ativo() else 25)", favor)
        interior = bloco(INTERIORES, "screen interior_exploracao_entrada():", "\ninit python:")
        self.assertIn("xpos 180", interior)
        self.assertIn('ypos (130 if sala != "quarto" else 155)', interior)
        self.assertIn("text_size (30 if texto_maior_ativo() else 25)", interior)
        altura = bloco(HUD, "    def _hud_botao_objetos_altura():", "\n    def hud_avisos_topo")
        self.assertIn("30 if texto_maior_ativo() else 25", altura)
        self.assertIn('style="nb_botao_text"', altura)

    def test_zona_segura_so_vale_com_o_botao_na_tela(self):
        topo = bloco(HUD, "    def hud_avisos_topo():", "\n    def hud_notificar")
        self.assertIn("favor_objetos_botao_visivel()", topo)
        self.assertIn("interior_exploracao_overlay_visivel()", topo)
        self.assertIn("if y_botao is None:\n            return topo", topo)

    def test_chips_tempos_e_fila_nao_mudaram(self):
        for trecho in ("define HUD_TOPO = 10", "define HUD_ALTURA = 80",
                       "define HUD_VISIVEIS = 3", "define HUD_MAPA_SLOT = (1904, 936, 384)", "define HUD_TEMPO = 1.0"):
            self.assertIn(trecho, HUD)

    def test_fila_de_pendentes_nao_descarta_avisos(self):
        # Contrato atual: no máximo 3 cartões visíveis, mas a fila de pendentes não tem teto nem corte.
        self.assertNotIn("HUD_FILA_MAX", HUD)
        enfileira = bloco(HUD, "    def hud_avisar(dados):", "\n    def hud_aviso_remover")
        self.assertIn("hud_fila.itens.append(dados)", enfileira)
        self.assertNotIn("del hud_fila.itens[", enfileira)
        visiveis = bloco(HUD, "    def hud_visiveis():", "\n    # Telas que ocupam")
        self.assertIn("hud_fila.itens[:1 if renpy.get_screen(\"im_mapa\") else HUD_VISIVEIS]", visiveis)


if __name__ == "__main__":
    unittest.main()
