"""Contratos estáticos dos fontes recuperados; o motor valida IDs e save/load."""
from pathlib import Path
import ast
import collections
import hashlib
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENGLISH = ROOT / "game/tl/english"


def fala_recuperada(line):
    match = re.match(r'^(?:(\w+)(?:\s+\w+)*\s+)?("(?:\\.|[^"\\])*")(?:\s|$)', line.strip())
    if not match:
        return None
    return match[1], match[2].replace(r"\%", "%").replace("%%", "%")


class LocalizacaoTests(unittest.TestCase):
    def test_placeholders_narrativos_ainda_correspondem_ao_roteiro(self):
        # O acervo recuperado repete o português; revisão editorial não pode manter a fala antiga.
        stale = []
        for path in ENGLISH.rglob("*.rpy"):
            source = ROOT / "game" / path.relative_to(ENGLISH)
            if not source.exists():
                continue
            current = {fala_recuperada(line) for line in source.read_text(encoding="utf-8-sig").splitlines()}
            text = path.read_text(encoding="utf-8-sig")
            for identifier, block in re.findall(r"^translate english (\w+):\s*\n(.*?)(?=^translate english |\Z)", text, re.M | re.S):
                if identifier == "strings":
                    continue
                original = [fala_recuperada(line.strip()[2:]) for line in block.splitlines() if line.strip().startswith("# ")]
                if any(fala and fala not in current for fala in original):
                    stale.append(identifier)
        self.assertEqual([], stale, "Falas recuperadas sem correspondência no roteiro atual")

    def test_atributos_do_ingles_resolvem(self):
        declarations = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/data").glob("*.rpy"))
        images = set(re.findall(r"^image (\w+ \w+)\s*=", declarations, re.M))
        for path in ENGLISH.rglob("*.rpy"):
            for image in re.findall(r'^\s*(developer_\w+ \w+) "', path.read_text(encoding="utf-8-sig"), re.M):
                with self.subTest(path=path.name, image=image):
                    self.assertTrue(image in images, "Imagem não declarada: " + image)

    def test_snapshot_permite_recuperar_todos_os_fontes(self):
        snapshot = json.loads((ROOT / "docs/validacao/recuperacao-ingles-local.json").read_text(encoding="utf-8"))
        self.assertEqual(36, len(snapshot["files"]))
        for item in snapshot["files"]:
            with self.subTest(path=item["path"]):
                data = item["source"].encode("utf-8-sig" if item["bom_utf8"] else "utf-8")
                self.assertEqual(item["bytes"], len(data))
                self.assertEqual(item["sha256"], hashlib.sha256(data).hexdigest())

    def test_interpolacoes_e_tags_das_strings_preservadas(self):
        tokens = re.compile(r"\[[^\]]+\]|\{/?[^{}]+\}")
        for path in ENGLISH.rglob("*.rpy"):
            for old, new in re.findall(r"^    old (.+)\n    new (.+)", path.read_text(encoding="utf-8-sig"), re.M):
                with self.subTest(path=path.name, old=old):
                    self.assertEqual(collections.Counter(tokens.findall(ast.literal_eval(old))), collections.Counter(tokens.findall(ast.literal_eval(new))))

    def test_strings_nao_duplicam_chave_entre_arquivos(self):
        seen = {}
        for path in ENGLISH.rglob("*.rpy"):
            for old in re.findall(r"^    old (.+)", path.read_text(encoding="utf-8-sig"), re.M):
                key = ast.literal_eval(old)
                self.assertFalse(key in seen, "String repetida: %s em %s e %s" % (key, path, seen.get(key)))
                seen[key] = path

    def test_orfaos_recuperaveis_ficam_fora_do_runtime(self):
        snapshot = json.loads((ROOT / "docs/validacao/recuperacao-ingles-local.json").read_text(encoding="utf-8"))
        original = {identifier for item in snapshot["files"] for identifier in re.findall(r"^translate english (\w+):", item["source"], re.M) if identifier != "strings"}
        mapped = {item["legacy_id"] for item in snapshot["narrative_mapping"]}
        self.assertEqual(original, mapped, "Todo bloco original precisa de um destino ou de arquivamento explícito")
        active = {identifier for path in ENGLISH.rglob("*.rpy") for identifier in re.findall(r"^translate english (\w+):", path.read_text(encoding="utf-8-sig"), re.M) if identifier != "strings"}
        for item in snapshot["narrative_mapping"]:
            with self.subTest(identifier=item["legacy_id"]):
                if "current_id" in item:
                    self.assertIn(item["current_id"], active)
                else:
                    self.assertFalse(item["legacy_id"] in active)
                if item["status"] == "arquivado_revisao_narrativa":
                    self.assertNotIn("current_id", item)
                    self.assertTrue(item["previous_current_id"])
                    self.assertNotIn(item["previous_current_id"], active)
                    self.assertTrue(item["reason"].strip())


if __name__ == "__main__":
    unittest.main()
