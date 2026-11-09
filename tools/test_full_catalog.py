"""Regressões do inventário: fontes reais e fixture isolada, sem Ren'Py."""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("full_catalog", ROOT / "tools/build_full_catalog.py")
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)


class CurrentCheckoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = catalog.build_data(ROOT)

    def test_all_tracked_media_have_one_entry_and_valid_local_urls(self):
        expected = set(catalog.media_paths(catalog.tracked_files(ROOT)))
        self.assertEqual(expected, {a["path"] for a in self.data["assets"]})
        self.assertEqual(len(expected), len(self.data["assets"]))
        for asset in self.data["assets"]:
            self.assertEqual((ROOT / asset["path"]).resolve(),
                             (ROOT / "docs/catalogo" / unquote(asset["url"])).resolve())
            self.assertEqual((ROOT / asset["path"]).stat().st_size, asset["bytes"])
            self.assertEqual(64, len(asset["sha256"]))

    def test_all_current_characters_and_additional_outfits_are_present(self):
        import re
        ids = set()
        for path in catalog.tracked_files(ROOT):
            if path.startswith("game/") and path.endswith(".rpy"):
                ids.update(re.findall(r"^define\s+(\w+)\s*=\s*Character\(", (ROOT / path).read_text(encoding="utf-8-sig"), re.M))
        self.assertEqual(ids, {c["id"] for c in self.data["characters"]})
        sprites = {a["id"] for a in self.data["assets"] if a["category"] == "sprite"}
        expected = {p for p in catalog.media_paths(catalog.tracked_files(ROOT))
                    if "/characters/" in p or "/figurinos/" in p}
        self.assertEqual(expected, sprites)
        outfits = {a["id"] for a in self.data["assets"] if a["variantType"] == "figurino"}
        expected_outfits = {p for p in catalog.media_paths(catalog.tracked_files(ROOT))
                            if "/figurinos/" in p}
        self.assertEqual(expected_outfits, outfits)
        self.assertEqual(outfits, {a for c in self.data["characters"] for a in c["outfitAssetIds"]})
        self.assertTrue(all(not a.endswith("/thinking.png") for a in outfits))

    def test_map_and_schedules_come_from_current_source(self):
        self.assertEqual(12, len(self.data["maps"]["locations"]))
        self.assertEqual({"saude", "startup", "corporativo"}, {p["route"] for p in self.data["maps"]["pois"]})
        for route in ("saude", "startup", "corporativo"):
            self.assertEqual(set(range(1, 9)), {w["week"] for w in self.data["maps"]["weeks"] if w["route"] == route})
            self.assertEqual(1, sum(p["id"] == "campus_sala" and p["route"] == route
                                    for p in self.data["maps"]["pois"]))
        self.assertEqual(8, len(self.data["routes"]["saude"]["team"]))

    def test_references_and_aliases_point_to_existing_sources(self):
        assets = {a["id"]: a for a in self.data["assets"]}
        for alias in self.data["aliases"]:
            self.assertTrue((ROOT / alias["source"]).is_file())
            for asset in alias["assetIds"]:
                self.assertIn(asset, assets)
        for asset in assets.values():
            for ref in asset["references"]:
                self.assertGreater(ref["line"], 0)
                self.assertIn(ref["kind"], {"literal", "alias em dados", "alias em comando"})

    def test_output_is_deterministic_and_does_not_expose_backend_identifiers(self):
        serialized = catalog.serialize(self.data)
        self.assertEqual(serialized, catalog.serialize(catalog.build_data(ROOT)))
        self.assertNotIn("asst_", serialized)
        self.assertNotIn("assistant_id", serialized)
        self.assertTrue(serialized.startswith("// Gerado"))
        self.assertIn("window.RW_FULL_DATA = ", serialized)

    def test_historical_manifests_are_read_only(self):
        for source in self.data["meta"]["historicalSources"]:
            self.assertEqual(source["sha256"], hashlib.sha256((ROOT / source["path"]).read_bytes()).hexdigest())
        before = {p: (ROOT / p).read_bytes() for p in catalog.HISTORICAL}
        catalog.build_data(ROOT)
        self.assertEqual(before, {p: (ROOT / p).read_bytes() for p in catalog.HISTORICAL})


class IsolatedSourceTests(unittest.TestCase):
    def setUp(self):
        # Todo conteúdo descartável fica no X:, inclusive as fixtures Git.
        temporary_root = Path("X:/dev-tmp/Requirements-Whisper/atlas-integral/tests")
        if os.name != "nt":
            temporary_root = Path(os.environ.get("TMPDIR", "/tmp")) / "rw-full-catalog-tests"
        temporary_root.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=temporary_root)
        self.addCleanup(self.temporary.cleanup)
        self.repo = Path(self.temporary.name)
        (self.repo / "game/images").mkdir(parents=True)
        (self.repo / "docs/catalogo").mkdir(parents=True)
        (self.repo / "game/images/a.png").write_bytes(b"\x89PNG\r\n\x1a\n" + b"\0" * 8 + b"\0\0\0\x02\0\0\0\x03" + b"\0" * 8)
        (self.repo / "game/demo.rpy").write_text('image demo neutral = "images/a.png"\nlabel start:\n    show demo neutral\n    "Uma fala."\n', encoding="utf-8")
        for path in catalog.HISTORICAL:
            (self.repo / path).write_text("{}", encoding="utf-8")
        self.command("init", "-q")
        self.command("add", ".")
        self.command("-c", "user.name=Catalog tests", "-c", "user.email=catalog@example.invalid", "commit", "-qm", "Fixture")

    def command(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True)

    def test_check_detects_stale_source_media_and_new_tracked_media(self):
        original = {p: (self.repo / p).read_bytes() for p in catalog.HISTORICAL}
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(0, catalog.main(["--repo", str(self.repo)]))
            self.assertEqual(0, catalog.main(["--repo", str(self.repo), "--check"]))
            script = self.repo / "game/demo.rpy"
            script.write_text(script.read_text(encoding="utf-8") + "# alteração atual\n", encoding="utf-8")
            self.assertEqual(1, catalog.main(["--repo", str(self.repo), "--check"]))
            catalog.main(["--repo", str(self.repo)])
            image = self.repo / "game/images/a.png"
            image.write_bytes(image.read_bytes() + b"new")
            self.assertEqual(1, catalog.main(["--repo", str(self.repo), "--check"]))
            catalog.main(["--repo", str(self.repo)])
            new = self.repo / "game/images/new.png"
            new.write_bytes(image.read_bytes())
            self.assertEqual(0, catalog.main(["--repo", str(self.repo), "--check"]))
            self.command("add", "game/images/new.png")
            self.assertEqual(1, catalog.main(["--repo", str(self.repo), "--check"]))
        self.assertEqual(original, {p: (self.repo / p).read_bytes() for p in catalog.HISTORICAL})

    def test_alias_is_evidence_and_does_not_invent_a_second_asset(self):
        data = catalog.build_data(self.repo)
        self.assertEqual(1, len(data["assets"]))
        asset = data["assets"][0]
        self.assertEqual((2, 3), (asset["width"], asset["height"]))
        self.assertEqual(["demo neutral"], asset["aliases"])
        self.assertEqual(["literal", "alias em comando"], [r["kind"] for r in asset["references"]])
        self.assertNotIn("reachable", asset)

    def test_dynamic_code_is_not_executed(self):
        marker = self.repo / "should-not-exist"
        script = self.repo / "game/demo.rpy"
        script.write_text(script.read_text(encoding="utf-8") + '\ninit python:\n    EVIL = __import__("pathlib").Path(' + repr(str(marker)) + ').touch()\n', encoding="utf-8")
        catalog.build_data(self.repo)
        self.assertFalse(marker.exists())

    def test_text_source_hash_ignores_checkout_newlines_but_media_hash_does_not(self):
        source = self.repo / "game/demo.rpy"
        source.write_bytes(source.read_text(encoding="utf-8").encode("utf-8"))
        before = catalog.serialize(catalog.build_data(self.repo))
        source.write_bytes(source.read_text(encoding="utf-8").replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(before, catalog.serialize(catalog.build_data(self.repo)))
        for suffix in ("rpy", "json", "md", "txt"):
            text = self.repo / ("source." + suffix)
            text.write_bytes("linha com acento: ação\nsegunda linha\n".encode("utf-8"))
            expected = catalog.source_file_digest(text)
            text.write_bytes(text.read_bytes().replace(b"\n", b"\r\n"))
            self.assertEqual(expected, catalog.source_file_digest(text))
            text.write_bytes(text.read_bytes() + b"mudou")
            self.assertNotEqual(expected, catalog.source_file_digest(text))
        media = self.repo / "game/images/a.png"
        before = catalog.source_file_digest(media)
        media.write_bytes(media.read_bytes().replace(b"\r\n", b"\n"))
        self.assertNotEqual(before, catalog.source_file_digest(media))

    def test_unrelated_local_document_edits_do_not_invalidate_game_inventory(self):
        document = self.repo / "docs/README.md"
        document.write_text("Documento versionado.", encoding="utf-8")
        self.command("add", "docs/README.md")
        self.command("-c", "user.name=Catalog tests", "-c", "user.email=catalog@example.invalid", "commit", "-qm", "Document")
        before = catalog.serialize(catalog.build_data(self.repo))
        document.write_text("Alteração local de outra sessão, sem relação com o jogo.", encoding="utf-8")
        self.assertEqual(before, catalog.serialize(catalog.build_data(self.repo)))
        document.unlink()
        self.assertEqual(before, catalog.serialize(catalog.build_data(self.repo)))


if __name__ == "__main__":
    unittest.main()
