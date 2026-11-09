"""Regressões do verificador estático; não executa o jogo nem o backend."""

import importlib.util
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("catalog_check", REPO / "tools/check_catalog_preservation.py")
CHECKER = importlib.util.module_from_spec(SPEC)


class CatalogPreservationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        SPEC.loader.exec_module(CHECKER)
        cls.contract = json.loads((REPO / "docs/catalogo/preservation-contract.json").read_text(encoding="utf-8"))
        cls.temp_root = Path("X:/dev-tmp/Requirements-Whisper/atlas-original/preservation-tests")
        if not Path("X:/").is_dir():
            raise RuntimeError("O X: precisa estar disponível para os temporários dos testes.")
        cls.temp_root.mkdir(parents=True, exist_ok=True)
        cls.addClassCleanup(cls.cleanup_temp_root)
        cls.asset_temp = tempfile.TemporaryDirectory(prefix="assets-", dir=cls.temp_root)
        cls.addClassCleanup(cls.asset_temp.cleanup)
        cls.asset_root = Path(cls.asset_temp.name)
        # A main fica no C: e as fixtures no X:. Copiar os assets uma vez
        # permite reutilizá-los por hardlink entre casos no mesmo volume.
        for relative in cls.contract["assets"]:
            target = cls.asset_root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / relative, target)

    @classmethod
    def cleanup_temp_root(cls):
        if cls.temp_root.is_dir() and not any(cls.temp_root.iterdir()):
            cls.temp_root.rmdir()

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="case-", dir=self.temp_root)
        self.addCleanup(self.temporary.cleanup)
        self.repo = Path(self.temporary.name)
        paths = set(self.contract["source_files"])
        paths.update(self.contract["documents"])
        paths.add("docs/catalogo/preservation-contract.json")
        for relative in paths:
            target = self.repo / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / relative, target)
        # Só os assets imutáveis usam hardlinks. O teste de ausência remove o
        # link da fixture; nunca escreve no conteúdo nem remove o original.
        for relative in self.contract["assets"]:
            target = self.repo / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            os.link(self.asset_root / relative, target)

    def findings(self):
        return CHECKER.check_repository(self.repo)["findings"]

    def change(self, relative, old, new):
        path = self.repo / relative
        text = path.read_text(encoding="utf-8-sig")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_baseline_passes(self):
        self.assertEqual([], self.findings())

    def test_redirected_intro_fails(self):
        self.change("game/script.rpy", "call scene_1_quarto from _scene_1_quarto", "jump scene_3_reuniao_inicial")
        self.assertIn("entry.intro", {f["code"] for f in self.findings()})

    def test_removed_backpack_hover_fails(self):
        self.change("game/scripts/mechanics/inventory_screen.rpy", 'hover "item mochila_aberta_vazia_idle"', 'hover "item mochila_idle"')
        self.assertIn("inventory.hover", {f["code"] for f in self.findings()})

    def test_missing_asset_fails_without_removing_original(self):
        relative = "game/images/bg/transicao_metro.png"
        (self.repo / relative).unlink()
        self.assertTrue((REPO / relative).is_file())
        self.assertIn("asset.missing", {f["code"] for f in self.findings()})

    def test_manifest_drift_requires_review_without_rewriting_it(self):
        path = self.repo / "docs/catalogo/visual-manifest.json"
        path.write_bytes(path.read_bytes() + b"\n")
        changed = path.read_bytes()
        self.assertIn("document.drift", {f["code"] for f in self.findings()})
        self.assertEqual(changed, path.read_bytes())

    def test_after_load_reset_cannot_disappear(self):
        self.change("game/python/chat_backend.rpy", "config.after_load_callbacks = config.after_load_callbacks + [__reset_chat_transient]", "pass")
        self.assertIn("chat.after_load", {f["code"] for f in self.findings()})

    def test_missing_eighth_week_fails(self):
        self.change("game/data/intermissoes_saude.rpy", "8: {", "9: {")
        self.assertIn("intermissions.saude", {f["code"] for f in self.findings()})

    def test_new_missing_map_reference_fails(self):
        path = self.repo / "docs/catalogo/map-manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["map"]["base"] = "images/mapa/inexistente.png"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("manifest.reference_missing", {f["code"] for f in self.findings()})


if __name__ == "__main__":
    unittest.main()
