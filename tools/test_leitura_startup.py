"""J05 na Startup: a opção certa não se entrega pelo tamanho nem pelo lugar, e todo engano tem resposta."""

import re
import unittest
from pathlib import Path

CENAS = Path(__file__).resolve().parents[1] / "game/story/rota_startup"
# pergunta -> (cena, label do caso)
PERGUNTAS = {
    "st_d09_historia": ("st_09_historias.rpy", "st_caso_historia"),
    "st_d09_criterio": ("st_09_historias.rpy", "st_caso_criterio"),
    "st_d11_ausente": ("st_11_inspecao.rpy", "st_caso_rf05"),
    "st_d16_review": ("st_16_codificacao.rpy", "st_caso_review"),
    "st_d17_carga": ("st_17_testes_seguranca.rpy", "st_caso_carga"),
    "st_d17_token": ("st_17_testes_seguranca.rpy", "st_caso_token"),
    "st_d18_rollout": ("st_18_lancamento.rpy", "st_caso_rollout"),
}


def menus(cena, pergunta):
    """[(opções, linha)] de cada menu da pergunta. Opção: (texto, certa, corpo)."""
    linhas = (CENAS / cena).read_text(encoding="utf-8").splitlines()
    achados = []
    for n, linha in enumerate(linhas):
        m = re.match(r'( *)menu \(.*questao="%s"' % pergunta, linha)
        if not m:
            continue
        recuo, opcoes = len(m[1]), []
        for abaixo in linhas[n + 1:]:
            if abaixo.strip() and len(abaixo) - len(abaixo.lstrip()) <= recuo:
                break
            opcao = re.match(r' {%d}"((?:\\.|[^"\\])*)"(.*):$' % (recuo + 4), abaixo)
            if opcao:
                opcoes.append((opcao[1].replace("%%", "%"), "ajuda=True" in opcao[2], []))
            elif opcoes:
                opcoes[-1][2].append(abaixo.strip())
        achados.append((opcoes, n))
    return achados


class LeituraStartupTests(unittest.TestCase):
    def test_tamanho_parecido_e_uma_certa(self):
        for pergunta, (cena, _caso) in PERGUNTAS.items():
            achados = menus(cena, pergunta)
            self.assertEqual(len(achados), 2, pergunta)
            for opcoes, linha in achados:
                with self.subTest(pergunta=pergunta, linha=linha + 1):
                    self.assertEqual(len(opcoes), 3)
                    self.assertEqual(sum(certa for _t, certa, _c in opcoes), 1)
                    tamanhos = [len(texto) for texto, _certa, _corpo in opcoes]
                    self.assertLessEqual(max(tamanhos) / min(tamanhos), 1.35, tamanhos)

    def test_a_certa_muda_de_lugar(self):
        for vez in (0, 1):
            lugares = [[certa for _t, certa, _c in menus(cena, p)[vez][0]].index(True)
                       for p, (cena, _caso) in PERGUNTAS.items()]
            self.assertEqual(set(lugares), {0, 1, 2})
            self.assertLessEqual(max(lugares.count(n) for n in range(3)), 3, lugares)

    def test_a_certa_nao_e_sempre_a_mais_longa(self):
        todas = [opcoes for p, (cena, _caso) in PERGUNTAS.items() for opcoes, _n in menus(cena, p)]
        longas = sum(max(o, key=lambda x: len(x[0]))[1] for o in todas)
        self.assertLessEqual(longas, len(todas) // 2)

    def test_todo_engano_tem_resposta_e_volta_ao_caso(self):
        for pergunta, (cena, caso) in PERGUNTAS.items():
            (primeira, _n), (segunda, _m) = menus(cena, pergunta)
            respostas = []
            for opcoes, volta in ((primeira, False), (segunda, True)):
                for texto, certa, corpo in opcoes:
                    if certa:
                        self.assertIn('$ st_decidir("%s", True)' % pergunta, corpo)
                        continue
                    with self.subTest(pergunta=pergunta, opcao=texto):
                        falas = [c for c in corpo if re.match(r'st_\w+ "', c)]
                        self.assertTrue(falas)
                        respostas.append(falas[0])
                        self.assertEqual(any(c.startswith("jump " + caso) for c in corpo), volta)
            self.assertEqual(len(set(respostas)), len(respostas), pergunta)


if __name__ == "__main__":
    unittest.main()
