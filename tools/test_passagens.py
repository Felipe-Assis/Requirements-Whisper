"""Uma peça de passagem para cada sentido (docs/arte/regra-de-cena.md, game/ui/styles/passagens.rpy)."""
import re
import unittest
from pathlib import Path

from tools.cenarios.estalos import estalos, pulos

JOGO = Path(__file__).resolve().parents[1] / "game"
COMUNS = {"None", "dissolve", "corte_de_plano", "fade", "passa_o_tempo"}
# Passagens com medida própria, por gosto ou por ofício. Entrada nova aqui pede motivo.
PROPRIAS = {
    "vn_reacao_suave": "reação do rosto, mais curta que uma entrada",
    "surge_g1": "a Joice chega; se já estava em cena, troca de pose de uma vez",
}
# Cenas que outra frente está mudando agora. A lista some quando elas entrarem na junta.
ESPERA = {"22_um_convite", "momentos_curtos", "joice_tintas", "rede"}
WITH = re.compile(r"(?:^\s*|\s)with ([^#:]+?)\s*$")
FALA = re.compile(r'(\w+ )*"')


def cenas():
    for arquivo in sorted((JOGO / "story").rglob("*.rpy")):
        if arquivo.stem in ESPERA:
            continue
        yield arquivo.relative_to(JOGO).as_posix(), arquivo.read_text(encoding="utf-8-sig").splitlines()


def comando_with(linha):
    texto = linha.strip()
    if texto.startswith(("#", "$", '"', "label", "python")) or FALA.match(texto):
        return None
    achado = WITH.search(linha)
    return achado[1] if achado else None


def passagem_estranha(linhas):
    return [(n, w) for n, w in ((n, comando_with(l)) for n, l in enumerate(linhas, 1))
            if w and w not in COMUNS and w not in PROPRIAS]


def cenario_por_dissolve(linhas):
    """Trocar o cenário é corte_de_plano, fade ou passa_o_tempo; dissolve é de quem entra e sai."""
    achados, aberto = [], 0
    for n, linha in enumerate(linhas, 1):
        texto = linha.strip()
        w = comando_with(linha)
        if re.match(r"scene\b", texto):
            aberto = n
        if w:
            if aberto and w == "dissolve":
                achados.append((aberto, texto))
            aberto = 0
        elif FALA.match(texto) or re.match(r"(label|menu|call|jump|return|pause|if|else|elif)\b", texto):
            aberto = 0
    return achados


def sala_vazia(linhas):
    """As pessoas somem e só depois o cenário troca: a sala fica vazia sem motivo. É um corte só."""
    achados = []
    for i, linha in enumerate(linhas):
        if comando_with(linha) and linha.strip().startswith("with") and i and re.match(r"\s*hide \w+", linhas[i - 1]):
            recuo = len(linha) - len(linha.lstrip())
            for depois in linhas[i + 1:]:
                texto = depois.strip()
                if texto and not texto.startswith(("#", "$")):
                    if re.match(r"scene\b", texto) and len(depois) - len(depois.lstrip()) == recuo:
                        achados.append((i + 1, texto))
                    break
    return achados


def passagem_sem_nada(linhas):
    """dissolve logo depois de uma fala não muda a tela: só para o jogo por meio segundo."""
    return [(n, linhas[n - 2].strip()[:60]) for n in range(2, len(linhas) + 1)
            if linhas[n - 1].strip() == "with dissolve" and re.match(r'(?!show|scene)(\w+ )*"', linhas[n - 2].strip())]


class Passagens(unittest.TestCase):
    def confere(self, regra):
        achados = [f"{nome}:{n} {texto}" for nome, linhas in cenas() for n, texto in regra(linhas)]
        self.assertEqual(achados, [], "\n" + "\n".join(achados))

    def test_so_as_pecas_comuns(self):
        self.confere(passagem_estranha)

    def test_trocar_o_cenario_nao_e_dissolve(self):
        self.confere(cenario_por_dissolve)

    def test_ninguem_some_antes_do_corte(self):
        self.confere(sala_vazia)

    def test_ninguem_aparece_de_estalo(self):
        textos = {nome: "\n".join(linhas) for nome, linhas in cenas()}
        alvos = pulos(textos.values())
        achados = [f"{nome}:{n} {quem}" for nome, texto in textos.items() for n, quem in estalos(texto, alvos)]
        self.assertEqual(achados, [], "\n" + "\n".join(achados))

    def test_fusao_que_nao_muda_nada(self):
        self.confere(passagem_sem_nada)

    def test_estalo_e_ramo(self):
        fala = '    "Oi."\n'
        self.assertTrue(estalos("label a:\n    show joice neutral at x\n" + fala))
        self.assertFalse(estalos("label a:\n    show joice neutral at x\n    with dissolve\n" + fala))
        self.assertFalse(estalos("label a:\n    show joice neutral at x\n    with dissolve\n" + fala + "    show joice laugh at x\n" + fala))
        ramos = "label a:\n    if x:\n        show joice neutral at x\n        with dissolve\n        \"Oi.\"\n    else:\n        show joice laugh at x\n        \"Oi.\"\n"
        self.assertEqual(estalos(ramos), [(7, [("entra", "joice")])])

    def test_o_dia_nao_volta_depois_das_19h(self):
        for arquivo in sorted(JOGO.rglob("*.rpy")):
            if "tests" not in arquivo.parts:
                self.assertNotIn('ConditionSwitch("sol_baixo()"', arquivo.read_text(encoding="utf-8-sig"), arquivo.name)

    def test_as_regras_acusam(self):
        self.assertTrue(passagem_estranha(["    with Dissolve(0.3)"]))
        self.assertTrue(passagem_estranha(["    with (fade if im_animacoes_ligadas() else None)"]))
        self.assertTrue(cenario_por_dissolve(["    scene bg quarto_noite", "    with dissolve"]))
        self.assertTrue(sala_vazia(["    hide joice", "    with dissolve", "    scene bg quarto_noite"]))
        self.assertFalse(cenario_por_dissolve(["    scene bg quarto_noite", "    with fade", "    show joice", "    with dissolve"]))


if __name__ == "__main__":
    unittest.main()
