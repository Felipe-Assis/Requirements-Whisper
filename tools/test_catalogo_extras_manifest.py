"""Gerador do manifesto das capturas extras: guardas de commit/proveniência e de saída.

Caixa-preta: roda uma cópia do script em pasta temporária (a "pasta publicada" é a do script), com entradas
sintéticas pequenas. Nada toca docs/catalogo nem os PNG originais. Precisa do git do repositório e dos commits
abaixo (existem na história da main); sem eles os testes são pulados.
Rodar na raiz do repositório: python -B -m unittest tools.test_catalogo_extras_manifest
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[1]
SCRIPT = RAIZ / "docs" / "catalogo" / "capturas-interacoes-extras" / "build_manifest.py"
TESTE = "game/tests/catalogo_extras_capturas.rpy"
COMMIT_INSTRUMENTO = "6752d3891d7fb4c209a82169ad011af636447f20"
COMMIT_SEM_INSTRUMENTO = "6afb020302804bcd3940bf2408fffcb08bd9799b"
BRANCH = "teste"


def git_ok(*args):
    return subprocess.run(["git", *args], cwd=RAIZ, capture_output=True).returncode == 0


def hashes(pasta):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(pasta).iterdir()) if p.is_file()}


class GeradorManifestoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (git_ok("cat-file", "-e", COMMIT_INSTRUMENTO + ":" + TESTE) and git_ok("cat-file", "-e", COMMIT_SEM_INSTRUMENTO + "^{commit}")):
            raise unittest.SkipTest("os commits de referência não estão neste repositório")

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="manifesto-teste-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.pub = self.tmp / "publicada"
        self.pub.mkdir()
        shutil.copy(SCRIPT, self.pub / "build_manifest.py")
        self.entrada = self.tmp / "entrada"
        (self.entrada / "extras").mkdir(parents=True)
        notas = []
        for nome, cor, maior, base in (("a", (200, 10, 10), False, "a"), ("a_maior", (10, 200, 10), True, "a"), ("b", (10, 10, 200), False, "b")):
            Image.new("RGB", (2880, 1620), cor).save(self.entrada / "extras" / (nome + ".png"))
            notas.append({"id": nome, "base": base, "familia": "universidade", "rota": "startup", "texto_maior": maior,
                          "estado": "estado " + nome, "tela": "universidade_aula", "hora": "18:30"})
        (self.entrada / "notas.jsonl").write_text("\n".join(json.dumps(n) for n in notas) + "\n", encoding="utf8")

    def rodar(self, *args, commit=COMMIT_INSTRUMENTO, env=None, sem_git=False):
        cmd = [sys.executable, "-B", str(self.pub / "build_manifest.py"), str(self.entrada), commit, BRANCH, TESTE, *args]
        ambiente = dict(os.environ if env is None else env)
        if sem_git:
            ambiente["PATH"] = str(self.tmp)
        return subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, env=ambiente)

    def publicar(self):
        r = self.rodar()
        self.assertEqual(0, r.returncode, r.stderr)
        return hashes(self.pub)

    # ---------- positivos ----------

    def test_regeneracao_isolada_preserva_metadados_e_e_deterministica(self):
        publicado = self.publicar()
        a, b = self.tmp / "regen_a", self.tmp / "regen_b"
        for pasta in (a, b):
            r = self.rodar("--saida", str(pasta), "--comparar")
            self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertEqual(publicado, hashes(self.pub))
        self.assertEqual((a / "manifest.json").read_bytes(), (b / "manifest.json").read_bytes())
        self.assertEqual((a / "manifest.json").read_bytes(), (self.pub / "manifest.json").read_bytes())
        m = json.loads((a / "manifest.json").read_text(encoding="utf8"))
        self.assertEqual(["b"], m["somente_texto_normal"]["ids"])
        self.assertEqual("2880x1620", m["dimensoes"]["png_original"])
        self.assertIn("1920x1080", m["descricao"])
        self.assertEqual(COMMIT_INSTRUMENTO, m["fonte"]["head_do_codigo"])
        ins = m["fonte"]["instrumento"]
        self.assertEqual(COMMIT_INSTRUMENTO, ins["commit_do_instrumento"])
        self.assertEqual(ins["sha256"], ins["sha256_arquivo_fisico_worktree_crlf"])
        self.assertIn("não medidos", ins["bytes_executados_pelo_renpy"])

    # ---------- commit e blob ----------

    def test_commit_sem_o_instrumento_e_recusado_antes_de_gravar(self):
        publicado = self.publicar()
        for extra in ((), ("--saida", str(self.tmp / "nova"))):
            r = self.rodar(*extra, commit=COMMIT_SEM_INSTRUMENTO)
            self.assertNotEqual(0, r.returncode)
            self.assertIn("não contém", r.stderr)
        self.assertEqual(publicado, hashes(self.pub))
        self.assertFalse((self.tmp / "nova").exists())

    def test_commit_diferente_do_do_manifesto_anterior_e_recusado(self):
        publicado = self.publicar()
        r = self.rodar("--saida", str(self.tmp / "nova"), commit="1685a9823bee78f57776b9307721ac2d470ed49c")
        if r.returncode == 0:
            self.fail("aceitou um commit diferente do registrado no manifesto anterior")
        self.assertRegex(r.stderr, "difere|mudou|não contém|não encontrado")
        self.assertEqual(publicado, hashes(self.pub))
        self.assertFalse((self.tmp / "nova").exists())

    def test_commit_inexistente_e_recusado_com_mensagem_clara(self):
        r = self.rodar("--saida", str(self.tmp / "nova"), commit="0" * 40)
        self.assertNotEqual(0, r.returncode)
        self.assertIn("não encontrado", r.stderr)
        self.assertFalse((self.tmp / "nova").exists())

    def test_git_indisponivel_falha_claro_sem_falsa_identidade(self):
        publicado = self.publicar()
        r = self.rodar("--saida", str(self.tmp / "nova"), sem_git=True)
        self.assertNotEqual(0, r.returncode)
        self.assertRegex(r.stderr, "git")
        self.assertEqual(publicado, hashes(self.pub))
        self.assertFalse((self.tmp / "nova").exists())

    # ---------- combinações inseguras da CLI ----------

    def test_comparar_sem_saida_e_recusado_sem_gravar_nada(self):
        publicado = self.publicar()
        # a entrada muda um PNG: se o gerador gravasse na pasta publicada, os JPEG mudariam.
        Image.new("RGB", (2880, 1620), (1, 2, 3)).save(self.entrada / "extras" / "a.png")
        r = self.rodar("--comparar")
        self.assertEqual(publicado, hashes(self.pub))
        self.assertNotEqual(0, r.returncode)
        self.assertIn("--saida", r.stderr)

    def test_saida_igual_a_publicada_com_comparar_e_recusada_mesmo_por_caminho_relativo(self):
        publicado = self.publicar()
        Image.new("RGB", (2880, 1620), (1, 2, 3)).save(self.entrada / "extras" / "a.png")
        for saida in (str(self.pub), str(self.pub / ".." / "publicada"), str(self.pub) + os.sep + "."):
            r = self.rodar("--comparar", "--saida", saida)
            self.assertEqual(publicado, hashes(self.pub), saida)
            self.assertNotEqual(0, r.returncode, saida)
            self.assertIn("publicada", r.stderr)

    def test_entrada_alterada_com_saida_isolada_acusa_diferenca_sem_tocar_a_publicada(self):
        publicado = self.publicar()
        Image.new("RGB", (2880, 1620), (1, 2, 3)).save(self.entrada / "extras" / "a.png")
        r = self.rodar("--comparar", "--saida", str(self.tmp / "isolada"))
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertEqual(publicado, hashes(self.pub))


if __name__ == "__main__":
    unittest.main()
