"""J05 na Saúde: a opção certa não se entrega sozinha, e todo engano tem resposta, registro e volta."""

import math
import re
import unittest
from pathlib import Path

CENAS = Path(__file__).resolve().parents[1] / "game/story"
S6, S7 = "act2_levantamento/scene_6_entrevista_stakeholders.rpy", "act2_levantamento/scene_7_avaliacao_requisitos.rpy"
S12, S17B = "act3_especificacao/scene_12_especificacao_requisitos.rpy", "act5_implementacao/scene_17b_resumos_ia.rpy"
# pergunta -> (cena, label do caso)
PERGUNTAS = {
    "saude_d6_abertura": (S6, "sa_caso_abertura"),
    "saude_d6_ambiguidade": (S6, "sa_caso_pratico"),
    "saude_d7_desempenho": (S7, "sa_caso_espera"),
    "saude_d12_had": (S12, "sa_caso_had"),
    "saude_d12_substancias": (S12, "sa_caso_cerveja"),
    "saude_d12_fagerstrom": (S12, "sa_caso_faixas"),
    "saude_d12_desempenho": (S12, "sa_caso_medicao"),
    "sa_ia_ok_hoje": (S17B, "sa_caso_catorze"),
    "sa_ia_ok_requisito": (S17B, "sa_caso_origem"),
}
# "Não funcional" é o nome da categoria.
ACEITAS = {("saude_d7_desempenho", "a certa é a única com negativa")}
NEGATIVAS = {"não", "nem", "nenhum", "nenhuma", "sem", "nunca"}
NUMEROS = {"um", "uma", "dois", "duas", "três", "cinco", "oito", "dez", "mil", "cem"}


def ler(cena):
    return (CENAS / cena).read_text(encoding="utf-8")


def menus(texto, pergunta):
    """[(opções, linha)] de cada menu da pergunta. Opção: (texto, certa, corpo)."""
    linhas, achados = texto.splitlines(), []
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
            elif opcoes and abaixo.strip():
                opcoes[-1][2].append(abaixo.strip())
        achados.append((opcoes, n))
    return achados


def palavras(texto):
    return re.findall(r"\w+", texto.lower())


def pares_em_comum(opcoes):
    """Quantos pares de palavras seguidas cada opção divide com cada uma das outras, somados."""
    pares = [set(zip(p, p[1:])) for p in (palavras(t) for t, _c, _b in opcoes)]
    return [sum(len(a & b) for j, b in enumerate(pares) if j != i) for i, a in enumerate(pares)]


def pistas(opcoes):
    """O que deixaria acertar lendo só as respostas."""
    achados, certa = [], [c for _t, c, _b in opcoes].index(True)
    comuns = pares_em_comum(opcoes)
    if comuns[certa] > max(v for i, v in enumerate(comuns) if i != certa):
        achados.append("a certa junta pedaços das outras duas %r" % comuns)
    for nome, conjunto in (("negativa", NEGATIVAS), ("número", NUMEROS)):
        tem = [bool(set(palavras(t)) & conjunto) or (nome == "número" and bool(re.search(r"\d", t))) for t, _c, _b in opcoes]
        if tem[certa] and sum(tem) == 1:
            achados.append("a certa é a única com " + nome)
    tamanhos = [len(t) for t, _c, _b in opcoes]
    if max(tamanhos) / min(tamanhos) > 1.35:
        achados.append("tamanhos muito diferentes %r" % tamanhos)
    return achados


def fala(corpo):
    return next((c for c in corpo if re.match(r'(developer|doutora)_\w+ "', c)), None)


def problemas(texto, pergunta, caso):
    """Tudo o que quebraria a pergunta: alternativas, registro, papel na tela e caminho do engano."""
    achados, encontrados = [], menus(texto, pergunta)
    if len(encontrados) != 2:
        return ["esperava a pergunta e o caso, achei %d menus" % len(encontrados)]
    (primeira, linha), (segunda, linha_caso) = encontrados
    linhas, respostas = texto.splitlines(), []
    for opcoes in (primeira, segunda):
        if len(opcoes) != 3 or sum(c for _t, c, _b in opcoes) != 1:
            return ["cada menu tem três opções e uma certa"]
        if len({" ".join(palavras(t)) for t, _c, _b in opcoes}) != 3:
            achados.append("opções repetidas")
        achados += [p for p in pistas(opcoes) if (pergunta, p) not in ACEITAS]

    for opcao, certa, corpo in primeira:
        chama = 'decisao("%s", %s)' % (pergunta, certa)
        if [c for c in corpo if "decisao(" in c] not in (["$ " + chama], ["if %s:" % chama]):
            achados.append("registro errado em %r" % opcao)
        if any(c.startswith("jump ") for c in corpo):
            achados.append("a primeira resposta segue a cena, sem saltar: %r" % opcao)
        if not certa:
            respostas.append(fala(corpo))

    enganos = []
    for opcao, certa, corpo in segunda:
        if any("decisao(" in c for c in corpo):
            achados.append("o caso não registra de novo: %r" % opcao)
        if certa:
            if "$ leitura_certo()" not in corpo or any(c.startswith("jump ") for c in corpo):
                achados.append("a certa fecha o caso: %r" % opcao)
            continue
        engano = re.match(r'if leitura_errar\("(\w+)"\):$', corpo[0])
        if not engano or corpo[1] != "jump %s.outra_vez" % caso or corpo[-1] != "jump %s.pergunta" % caso:
            achados.append("o engano precisa voltar ao caso: %r" % opcao)
        enganos.append(engano and engano[1])
        respostas.append(fala(corpo))
    if len(set(enganos)) != 2:
        achados.append("cada engano do caso tem o próprio nome")
    if None in respostas or len(set(respostas)) != 4:
        achados.append("cada engano tem a própria resposta")

    # O caso só abre para quem errou, logo depois da pergunta.
    chamada = r"    if not (?:%s|decisao_adequada\(\"%s\"\)):\n        call %s from \w+\n" % (pergunta, pergunta, caso)
    if len(re.findall(chamada, texto)) != 1 or len(re.findall(r"\b(?:call|jump) %s\b(?!\.)" % caso, texto)) != 1:
        achados.append("o caso abre uma vez, e só depois do engano")
    # Quem repete ouve o dado a olhar ou a lembrança da orientação, e volta à pergunta.
    de_novo = re.search(r"^label %s\.outra_vez:\n    if leitura_dica\(\):\n        \w+ \".+\"\n    else:\n"
                        r"        call leitura_lembrar from \w+\n    jump %s\.pergunta$" % (caso, caso), texto, re.M)
    if not de_novo:
        achados.append("falta a resposta ao engano repetido")
    # O papel está na tela na pergunta e no caso. Sem trocar de papel, o caso herda o da pergunta.
    def papel(inicio, fim):
        trechos = re.findall(r"(show|hide) screen leitura_papel\b", "\n".join(linhas[inicio:fim]))
        return trechos[-1] if trechos else None
    if papel(0, linha) != "show":
        achados.append("a pergunta aparece sem o papel")
    chama = next((n for n, l in enumerate(linhas) if "call %s from" % caso in l), linha)
    entra = next((n for n, l in enumerate(linhas) if l == "label %s:" % caso), linha_caso)
    if "hide" in (papel(linha, chama), papel(entra, linha_caso)):
        achados.append("o caso aparece sem o papel")
    return achados


class LeituraSaudeTests(unittest.TestCase):
    def test_cada_pergunta(self):
        for pergunta, (cena, caso) in PERGUNTAS.items():
            with self.subTest(pergunta=pergunta):
                self.assertEqual(problemas(ler(cena), pergunta, caso), [])

    def test_a_certa_muda_de_lugar_e_nao_e_a_mais_longa(self):
        for vez in (0, 1):
            rodada = [menus(ler(cena), p)[vez][0] for p, (cena, _caso) in PERGUNTAS.items()]
            lugares = [[certa for _t, certa, _c in opcoes].index(True) for opcoes in rodada]
            self.assertEqual(set(lugares), {0, 1, 2})
            self.assertLessEqual(max(lugares.count(n) for n in range(3)), math.ceil(len(rodada) / 3), lugares)
            # Só conta quando a certa é a mais longa sozinha; empate não é pista.
            longas = sum([len(t) for t, _c, _b in o].count(max(len(t) for t, _c, _b in o)) == 1
                         and max(o, key=lambda x: len(x[0]))[1] for o in rodada)
            self.assertLessEqual(longas, len(rodada) // 2)

    def test_defeitos_simulados_falham(self):
        """Cada defeito plantado numa pergunta precisa ser visto."""
        cena, caso = PERGUNTAS["saude_d12_had"]
        texto = ler(cena)
        (primeira, _n), _segunda = menus(texto, "saude_d12_had")
        certa = next(t for t, c, _b in primeira if c)
        errada = next(t for t, c, _b in primeira if not c)
        defeitos = {
            "sem o registro dos enganos": texto.replace('            $ decisao("saude_d12_had", False)\n', ""),
            "sem a chamada do caso": re.sub(r"    if not decisao_adequada\(\"saude_d12_had\"\):\n        call .+\n", "", texto),
            "a certa repetida no lugar de uma errada": texto.replace('"%s"' % errada, '"%s"' % certa),
            "sem o papel": re.sub(r"    show screen leitura_papel\(_\(\"RF05A.+\n", "", texto),
        }
        antes, no_caso = texto.split("label %s:\n" % caso)
        defeitos["sem o papel só no caso"] = antes + "label %s:\n" % caso + no_caso.replace("show screen leitura_papel", "hide screen leitura_papel", 1)
        for nome, estragado in defeitos.items():
            with self.subTest(defeito=nome):
                self.assertNotEqual(estragado, texto)
                self.assertNotEqual(problemas(estragado, "saude_d12_had", caso), [])


if __name__ == "__main__":
    unittest.main()
