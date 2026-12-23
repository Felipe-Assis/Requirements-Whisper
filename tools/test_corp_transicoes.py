"""Transições da rota corporativa: nenhuma funde duas poses da mesma pessoa e toda cena tem movimento.

python -B -m unittest tools.test_corp_transicoes
"""
import re
import unittest
from pathlib import Path

HISTORIA = Path(__file__).resolve().parent.parent / "game" / "story"
# co_01 e co_05 já estavam aprovadas; co_03, co_08 e co_12 se passam em casa (cenários da rota de saúde).
FORA = ("co_01_", "co_03_", "co_05_", "co_08_", "co_12_")
CENAS = [f for f in sorted((HISTORIA / "rota_corporativo").glob("co_*.rpy")) if not f.name.startswith(FORA)]
CONVERSAS = sorted((HISTORIA / "intermissoes" / "corporativo").glob("*.rpy"))


def fusoes(arquivo):
    """Linhas em que um dissolve junta duas poses, ou dois lugares, da mesma pessoa."""
    cena, mudou, anterior, achadas = {}, [], {}, []
    for n, linha in enumerate(arquivo.read_text(encoding="utf-8").splitlines(), 1):
        s = linha.strip()
        if s.startswith("label "):
            cena, mudou, anterior = {}, [], {}
        elif re.match(r"(if|elif|else)\b", s):
            # Ramos alternativos: o que um mostra não estava em cena no outro.
            mudou = []
            if not s.startswith("if"):
                cena = {}
        elif re.match(r"scene\b|\$ (corp_plano|im_mostrar_local)", s):
            anterior, cena, mudou = cena, {}, []
        elif s.startswith("hide co_"):
            cena.pop(s.split()[1], None)
        elif s.startswith("with "):
            if mudou and not re.search(r"fade|corp_corte", s):
                achadas.append("%s:%d %s" % (arquivo.name, n, ", ".join(mudou)))
            mudou, anterior = [], {}
        elif re.match(r'(\w+ )?"', s):
            mudou, anterior = [], {}
        else:
            m = re.match(r"show (co_\w+)((?: \w+)*?)(?: at (.+?))?(?: (?:zorder|behind) .+)?$", s)
            if m and "portrait" not in s:
                tag, pose, lugar = m[1], m[2].strip(), m[3]
                velho = cena.get(tag)
                if tag in anterior or (velho and (velho[0] != pose or (lugar and velho[1] != lugar))):
                    mudou.append(tag)
                cena[tag] = (pose, lugar or (velho or (None, None))[1])
    return achadas


class TransicoesCorporativo(unittest.TestCase):
    def test_nenhuma_transicao_funde_poses(self):
        self.assertEqual([], [x for f in CENAS + CONVERSAS for x in fusoes(f)])

    def test_toda_cena_move_a_camera_durante_o_texto(self):
        paradas = [f.name for f in CENAS if len(re.findall(r"(?:corp|cam25)_foco\(", f.read_text(encoding="utf-8"))) < 2]
        self.assertEqual([], paradas)


if __name__ == "__main__":
    unittest.main()
