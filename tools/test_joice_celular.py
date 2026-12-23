"""Contatos de Joice pelo celular: um gancho por contato, na cena certa, com quem reage fora do celular."""
from pathlib import Path
import re
import unittest

HISTORIA = Path(__file__).resolve().parents[1] / "game" / "story"
# id -> (cena, quem reage na sala)
CONTATOS = {
    "sa_s2": ("scene_7_avaliacao_requisitos", None), "sa_s3": ("scene_10_criacao_casos_uso", None),
    "sa_s5": ("scene_16_reuniao_gerenciamento", "developer_coding"), "sa_s6": ("scene_18_codificacao_implementacao", None),
    "st_s2": ("st_04_preparacao", None), "st_s3": ("st_09_historias", "st_mobile"),
    "st_s4": ("st_13_arquitetura", "st_techlead"), "st_s5": ("st_15_gestao", None),
    "co_s2": ("co_04_preparacao", "co_legado"), "co_s3": ("co_09_historias", "co_dev"),
    "co_s4": ("co_13_arquitetura", None), "co_s5": ("co_15_gestao", "co_legado"),
}


class JoiceCelularTests(unittest.TestCase):
    def setUp(self):
        self.textos = {p.stem: p.read_text(encoding="utf-8-sig") for p in HISTORIA.rglob("*.rpy")}
        self.blocos = dict(re.findall(r"^label joice_cel_(\w+):\n(.*?)(?=^label |^# ---|\Z)", self.textos["joice_celular"], re.M | re.S))

    def test_um_gancho_por_contato(self):
        self.assertEqual(set(CONTATOS), set(self.blocos))
        for mid, (cena, _) in CONTATOS.items():
            onde = [n for n, t in self.textos.items() for _ in re.findall(r"call joice_cel_%s\b" % mid, t)]
            self.assertEqual([cena], onde, mid)

    def test_quem_reage_esta_na_sala_e_nao_recebe_mensagem(self):
        for mid, (cena, colega) in CONTATOS.items():
            with self.subTest(contato=mid):
                falantes = set(re.findall(r'^\s+(\w+) "', self.blocos[mid], re.M)) - {"joice"}
                self.assertEqual({colega} - {None}, falantes)
                antes = self.textos[cena].split("call joice_cel_" + mid)[0]
                livres = re.findall(r"\$ set_available\((.*?)\)", antes)
                if colega:
                    self.assertNotIn('"%s"' % colega, livres[-1])
                    self.assertNotIn("all", livres[-1])


if __name__ == "__main__":
    unittest.main()
