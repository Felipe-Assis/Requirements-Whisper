"""Integração dos 4 BG aprovados (consultório dia/noite, quarto manhã/noite): bytes, originais e aliases."""
from pathlib import Path
import hashlib
import json
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MANIFESTO = ROOT / "docs/arte/interiores-piloto/integracao-manifesto.json"
CONTRATO = ROOT / "docs/catalogo/preservation-contract.json"
SUBSTITUICOES = ROOT / "docs/arte/mainquests-progresso-2026-11-13/snapshot-qa-sete-quarto.json"


def sha(caminho):
    return hashlib.sha256((ROOT / caminho).read_bytes()).hexdigest()


class IntegracaoInteriores(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dados = json.loads(MANIFESTO.read_text(encoding="utf-8-sig"))
        cls.itens = cls.dados["itens"]

    def test_quatro_bgs(self):
        self.assertEqual(
            ["saude_consultorio_dia", "saude_consultorio_noite", "quarto_manha_base", "quarto_noite_base"],
            [i["id"] for i in self.itens])

    def test_ativo_e_copia_exata_do_candidato_aprovado(self):
        # Os dois fundos do quarto foram substituídos de propósito pela frente "sete quarto" (13/11); o
        # snapshot dela registra o hash ativo. Qualquer outro desvio continua reprovando.
        trocados = {a["path"]: a["sha256"] for a in json.loads(SUBSTITUICOES.read_text(encoding="utf-8-sig"))["assets"]}
        for i in self.itens:
            with self.subTest(i["id"]):
                self.assertEqual(sha(i["origem"]["caminho"]), i["origem"]["sha256"])
                self.assertTrue(i["bytes_copiados_sem_reencode"])
                caminho = i["destino"]["caminho"]
                if caminho in trocados and trocados[caminho] != i["destino"]["sha256_depois"]:
                    self.assertEqual(sha(caminho), trocados[caminho])
                    self.assertNotEqual(sha(caminho), i["destino"]["sha256_antes"])
                    continue
                self.assertEqual(sha(caminho), i["destino"]["sha256_depois"])
                self.assertEqual(i["origem"]["sha256"], i["destino"]["sha256_depois"])

    def test_original_preservado_com_hash_do_contrato(self):
        contrato = json.loads(CONTRATO.read_text(encoding="utf-8-sig"))["assets"]
        for i in self.itens:
            with self.subTest(i["id"]):
                self.assertEqual(sha(i["original_preservado"]["caminho"]), i["original_preservado"]["sha256"])
                self.assertEqual(i["original_preservado"]["sha256"], i["destino"]["sha256_antes"])
                self.assertEqual(contrato[i["destino"]["caminho"]], i["destino"]["sha256_antes"])
                self.assertNotEqual(i["destino"]["sha256_antes"], i["destino"]["sha256_depois"])

    def test_geometria_igual_a_do_original(self):
        for i in self.itens:
            with self.subTest(i["id"]):
                with Image.open(ROOT / i["destino"]["caminho"]) as novo, Image.open(ROOT / i["original_preservado"]["caminho"]) as antigo:
                    self.assertEqual((1672, 941), novo.size)
                    self.assertEqual(antigo.size, novo.size)
                    self.assertEqual(antigo.mode, novo.mode)

    def test_aliases_continuam_nos_mesmos_arquivos(self):
        fundos = (ROOT / "game/data/backgrounds.rpy").read_text(encoding="utf-8-sig")
        for i in self.itens:
            with self.subTest(i["id"]):
                relativo = i["destino"]["caminho"].split("game/", 1)[1]
                # Recomposto em planos separados em 22/12 (docs/evolucao25d/casa-rua/).
                if i["id"] == "quarto_manha_base":
                    relativo = "images/bg/planos/quarto_manha.webp"
                linhas = [l for l in fundos.splitlines() if relativo in l and l.startswith("image bg ")]
                self.assertEqual(1, len(linhas), relativo)
                self.assertIn("largura=1672, altura=941", linhas[0])
                self.assertIn(i["alias_ativo"].split(" (")[0].replace("bg ", "image bg "), linhas[0])


if __name__ == "__main__":
    unittest.main()
