"""Confere as regras dos jogos de "Uma página para os desenhos" sem abrir o motor."""
import itertools
import re
import textwrap
import unittest
from pathlib import Path

JOGO = Path(__file__).resolve().parents[1] / "game"


def carrega():
    """Executa os blocos python dos dados e da lógica, com o mínimo que eles pedem ao motor."""
    mundo = {"_": lambda s: s, "__": lambda s: s, "ROUTES": {r: {} for r in ("saude", "startup", "corporativo")}, "atelie_pecas": [], "atelie_versoes": {}}
    for nome in ("NOME_JOICE", "NOME_FAVOR_NAIR", "NOME_FAVOR_GUTO", "NOME_FAVOR_DORA", "NOME_FAVOR_ADEMAR", "NOME_FAVOR_BENTO"):
        mundo[nome] = nome[5:].replace("FAVOR_", "").title()
    for arquivo in ("data/pagina_joice.rpy", "logic/pagina_joice.rpy"):
        texto = (JOGO / arquivo).read_text(encoding="utf-8")
        for bloco in re.findall(r"^init(?: -?\d+)? python:\n((?:[ \t].*\n|\n|#.*\n)*)", texto, re.M):
            exec(compile(textwrap.dedent(re.sub(r"^#.*$", "", bloco, flags=re.M)), arquivo, "exec"), mundo)
    return mundo


J = carrega()


class Telas(unittest.TestCase):
    def test_acao_de_botao_nao_devolve_valor(self):
        """No Ren'Py, Function com retorno diferente de None encerra a tela no meio do jogo."""
        fontes = [(JOGO / a).read_text(encoding="utf-8") for a in ("scripts/mechanics/pagina_joice.rpy", "scripts/mechanics/atelie_tela.rpy", "logic/pagina_joice.rpy", "logic/atelie.rpy")]
        usadas = set(re.findall(r"(?:Function\(|, \()((?:pagina|painel|robo|volta|atelie)_\w+), ", "".join(fontes[:2])))
        achadas = {}
        for f in fontes:
            for nome, corpo in re.findall(r"^    def (\w+)\(.*?\n((?:(?:        .*)?\n)+)", f, re.M):
                achadas[nome] = re.findall(r"\breturn [^\n]+", corpo)
        self.assertGreater(len(usadas), 25)
        self.assertEqual({n: achadas[n] for n in usadas if achadas[n]}, {})


class Historia(unittest.TestCase):
    def test_todo_encontro_pergunta_algo_ao_jogador(self):
        """Cada encontro tem menu próprio, além do convite, e toda resposta recebe uma reação."""
        texto = (JOGO / "story/favores/21_pagina_joice.rpy").read_text(encoding="utf-8")
        encontros = re.findall(r"^label pagina_joice_(sombra|olhos|cor|bilhetes|painel|robo|tulipas):\n(.*?)(?=^label |\Z)", texto, re.M | re.S)
        self.assertEqual(len(encontros), 7)
        for nome, corpo in encontros:
            respostas = re.findall(r'^ +"[^{\n]+":\n +\$ favor_escolher\([^\n]+\n +(\S+)', corpo, re.M)
            self.assertGreaterEqual(len(respostas), 3, nome)
            self.assertTrue(all(r.startswith(("joice", '"{i}')) for r in respostas), nome)


class Robo(unittest.TestCase):
    def test_so_as_regras_certas_vencem(self):
        """Solto deixa passar, duro perde cliente: a única combinação que fecha é a certa em tudo."""
        ids = [r[0] for r in J["ROBO_REGRAS"]]
        vence = []
        for combo in itertools.product(*(range(len(r[3])) for r in J["ROBO_REGRAS"])):
            linhas = J["robo_relatorio"](dict(zip(ids, combo)))
            if all(l["ok"] for l in linhas):
                vence.append(combo)
        self.assertEqual(vence, [(1,) * len(ids)])

    def test_recusar_tudo_perde_cliente(self):
        linhas = J["robo_relatorio"]({r[0]: 2 for r in J["ROBO_REGRAS"]})
        self.assertTrue(all(l["ok"] for l in linhas if l["quem"] == "caio"))
        self.assertFalse(any(l["ok"] for l in linhas if l["quem"] != "caio"))

    def test_volta_tem_uma_saida_e_recusar_tudo_nao_e_ela(self):
        regras = [r[0] for r in J["VOLTA_REGRAS"]]
        vence = [c for n in range(J["VOLTA_VAGAS"] + 1) for c in itertools.combinations(regras, n)
                 if all(l["ok"] for l in J["volta_relatorio"](c))]
        self.assertEqual(vence, [("junta", "recado", "partes", "canal", "tres")])
        duras = J["volta_relatorio"](("bloqueia", "estranho", "comprador", "nada"))
        self.assertTrue(all(l["ok"] for l in duras if l["quem"] == "caio"))
        self.assertFalse(any(l["ok"] for l in duras if l["quem"] != "caio"))

    def test_os_onze_testes_nao_bastam_na_volta(self):
        linhas = J["volta_relatorio"](())
        self.assertFalse(any(l["ok"] for l in linhas if l["quem"] == "caio"))
        self.assertTrue(all(l["porque"] and l["dica"] for l in linhas if not l["ok"]))

    def test_ajuda_em_tres_passos_leva_ate_o_fim(self):
        """Seguir só o terceiro passo da ajuda, a partir de qualquer erro, resolve o desafio."""
        for inicio in ([], ["bloqueia", "estranho", "comprador", "nada"], ["senha", "repete", "nada", "bloqueia", "estranho"]):
            e = J["robo_novo"]()
            J["volta_comeca"](e)
            for rid in inicio:
                J["volta_marca"](e, rid)
            for _tentativa in range(30):
                J["volta_testa"](e)
                if e["venceu"]:
                    break
                for passo in (1, 2, 3):
                    J["volta_ajuda"](e)
                    self.assertIn("Ajuda %d de 3" % passo, e["ajuda"])
                rid = next(r[0] for r in J["VOLTA_REGRAS"] if "“%s”" % r[1] in e["ajuda"])
                if rid not in e["novas"] and len(e["novas"]) == J["VOLTA_VAGAS"]:
                    J["volta_marca"](e, next(r for r in e["novas"] if r not in ("junta", "recado", "partes", "canal", "tres")))
                J["volta_marca"](e, rid)
            self.assertTrue(e["venceu"], inicio)


class Painel(unittest.TestCase):
    def joga(self, escolhe, move):
        """Joga a semana inteira; devolve o estado, ou falha se ela não acabar."""
        e = J["painel_novo"]()
        while e["regra"] < len(J["PAGINA_REGRAS"]):
            opcoes = J["PAGINA_REGRAS"][e["regra"]][2]
            J["painel_regra"](e, next(i for i, o in enumerate(opcoes) if o[1]))
            J["painel_regra_segue"](e)
        for _passo in range(400):
            if e["aberto"]:
                opcoes = [(i, o) for i, o in J["painel_recado"](e, e["aberto"])[5] if i not in e["riscos"]]
                self.assertTrue(opcoes, e["aberto"])
                J["painel_responde"](e, escolhe(opcoes))
                continue
            for n in sorted(e["pedidos"]):
                while move(e["pedidos"][n]):
                    J["painel_move"](e, n)
            J["painel_fecha"](e)
            if e["fim"]:
                return e
        self.fail("a semana não acabou")

    def test_caminho_certo_fecha_sem_erro(self):
        e = self.joga(lambda ops: next((i for i, o in ops if o[1]), ops[0][0]), lambda o: o["prova"] and o["estado"] != "enviado")
        self.assertEqual(e["erros"], 0)
        self.assertTrue(all(feito for feito, _t in J["painel_criterios"](e)))

    def test_errar_sempre_ainda_termina(self):
        """Quem escolhe a pior opção toda vez também chega ao fim: o conserto volta para a caixa."""
        e = self.joga(lambda ops: next((i for i, o in ops if not o[1]), ops[0][0]), lambda o: o["prova"] and o["estado"] != "enviado")
        self.assertGreater(e["erros"], 0)
        self.assertTrue(all(feito for feito, _t in J["painel_criterios"](e)))


class Textos(unittest.TestCase):
    def test_obras_existem_e_tem_descricao(self):
        for obra in J["PAGINA_OBRAS"]:
            self.assertTrue((JOGO / "images/evolucao/portfolio/obras" / (obra[0] + ".webp")).is_file(), obra[0])
            self.assertGreater(len(obra[3]), 40)

    def test_conquistas_tem_variavel(self):
        texto = (JOGO / "data/pagina_joice.rpy").read_text(encoding="utf-8")
        for c in J["PAGINA_CONQUISTAS"]:
            self.assertIn("default %s = False" % c["var"], texto)


if __name__ == "__main__":
    unittest.main()
