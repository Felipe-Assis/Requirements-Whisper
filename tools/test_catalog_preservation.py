"""Regressões do verificador estático; não executa o jogo nem o backend."""

import importlib.util
import hashlib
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
        cls.media = set(cls.contract["assets"])
        for review in cls.contract.get("reviewed_asset_changes", {}).values():
            if review.get("preserved_original"):
                cls.media.add(review["preserved_original"]["path"])
        for relative in cls.contract["source_files"]:
            cls.media.update(CHECKER._source_file_references((REPO / relative).read_text(encoding="utf-8-sig")))
        for relative in cls.media:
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
        paths.update(review["review_document"] for review in self.contract.get("reviewed_source_changes", {}).values())
        paths.update(review["review_document"] for review in self.contract.get("reviewed_asset_changes", {}).values())
        paths.add("docs/catalogo/preservation-contract.json")
        for review in list(self.contract.get("reviewed_source_changes", {}).values()) + list(self.contract.get("reviewed_asset_changes", {}).values()):
            paths.update(e["path"] for e in review.get("evidence", []))
        paths.update(e["manifest"] for e in self.contract.get("archived_references", {}).values())
        for relative in paths:
            target = self.repo / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / relative, target)
        # Só os assets imutáveis usam hardlinks. O teste de ausência remove o
        # link da fixture; nunca escreve no conteúdo nem remove o original.
        for relative in self.media:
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

    def review_background(self, original=None):
        relative = "game/data/backgrounds.rpy"
        doc = "docs/validacao/revisao-de-teste.md"
        (self.repo / doc).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / doc).write_text("Revisão explícita do cenário, preservando seus aliases.", encoding="utf-8")
        path = self.repo / "docs/catalogo/preservation-contract.json"
        contract = json.loads(path.read_text(encoding="utf-8"))
        contract.setdefault("reviewed_source_changes", {})[relative] = {
            "original_sha256": original or "5425d8e92f16abf28206dfe4a5e54e3a9829e38ec558decc9204f3f1b0d7039c",
            "reviewed_sha256": hashlib.sha256((self.repo / relative).read_bytes()).hexdigest(),
            "justification": "Cenários revistos com a geometria e os lugares originais.",
            "review_document": doc,
        }
        path.write_text(json.dumps(contract, ensure_ascii=False), encoding="utf-8")
        return contract["reviewed_source_changes"][relative]

    def test_reviewed_source_pair_passes_without_rewriting_history(self):
        original = (self.repo / "docs/catalogo/visual-manifest.json").read_bytes()
        self.review_background()
        self.assertEqual([], self.findings())
        self.assertEqual(original, (self.repo / "docs/catalogo/visual-manifest.json").read_bytes())

    def test_future_source_change_still_requires_review(self):
        self.review_background()
        path = self.repo / "game/data/backgrounds.rpy"
        path.write_bytes(path.read_bytes() + b"\n# Another revision, not yet reviewed.\n")
        report = CHECKER.check_repository(self.repo)
        self.assertEqual("REVIEW", report["status"])
        self.assertIn("source.review_drift", {f["code"] for f in report["findings"]})

    def test_review_cannot_forge_original_manifest_hash(self):
        self.review_background(original="0" * 64)
        self.assertIn("contract.review_original", {f["code"] for f in self.findings()})

    def test_review_document_must_exist(self):
        entry = self.review_background()
        (self.repo / entry["review_document"]).unlink()
        self.assertIn("contract.review_invalid", {f["code"] for f in self.findings()})

    def test_new_source_image_reference_must_exist(self):
        self.change("game/data/backgrounds.rpy", 'images/evolucao/quarto/quarto_manha_base.png', 'images/evolucao/quarto/ausente.png')
        self.assertIn("source.reference_missing", {f["code"] for f in self.findings()})

    def test_reviewed_asset_future_change_requires_review(self):
        relative = next(iter(self.contract["reviewed_asset_changes"]))
        target = self.repo / relative
        original = target.read_bytes()
        target.unlink()
        target.write_bytes(original + b"unreviewed")
        report = CHECKER.check_repository(self.repo)
        self.assertIn("source.review_drift", {row["code"] for row in report["findings"]})

    def test_asset_review_preserves_original_contract_hash(self):
        contract = json.loads((self.repo / "docs/catalogo/preservation-contract.json").read_text(encoding="utf-8"))
        relative = next(iter(contract["reviewed_asset_changes"]))
        contract["reviewed_asset_changes"][relative]["original_sha256"] = "0" * 64
        (self.repo / "docs/catalogo/preservation-contract.json").write_text(json.dumps(contract), encoding="utf-8")
        report = CHECKER.check_repository(self.repo)
        self.assertIn("contract.review_invalid", {row["code"] for row in report["findings"]})

    def test_baseline_passes(self):
        self.assertEqual([], self.findings())

    def test_archive_mapping_must_match_preserved_manifest(self):
        path = self.repo / "docs/catalogo/preservation-contract.json"
        contract = json.loads(path.read_text(encoding="utf-8"))
        next(iter(contract["archived_references"].values()))["sha256"] = "0" * 64
        path.write_text(json.dumps(contract), encoding="utf-8")
        self.assertIn("contract.archive_invalid", {f["code"] for f in self.findings()})

    def test_changed_review_evidence_fails(self):
        review = next(r for r in self.contract["reviewed_source_changes"].values() if r.get("evidence"))
        path = self.repo / review["evidence"][0]["path"]
        path.write_bytes(path.read_bytes() + b"\n")
        self.assertIn("contract.review_invalid", {f["code"] for f in self.findings()})

    def test_archive_mapping_does_not_allow_missing_runtime_media(self):
        self.change("game/data/backgrounds.rpy", 'images/evolucao/quarto/quarto_manha_base.png', 'images/bg/quarto_manha.png')
        self.assertIn("source.reference_missing", {f["code"] for f in self.findings()})

    def test_preserved_original_bytes_are_checked(self):
        review = next(r for r in self.contract["reviewed_asset_changes"].values() if r.get("preserved_original"))
        target = self.repo / review["preserved_original"]["path"]
        original = target.read_bytes()
        target.unlink()  # Não escrever pelo hardlink compartilhado da fixture.
        target.write_bytes(original + b"changed")
        self.assertIn("contract.review_invalid", {f["code"] for f in self.findings()})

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
