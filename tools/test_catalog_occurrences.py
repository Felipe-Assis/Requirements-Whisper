import hashlib
import tempfile
import unittest
from pathlib import Path
from tools.catalog_occurrences import verified_evidence, enrich_occurrences
from tools.build_locality_catalog import avatar_dialogue_refs


class OccurrenceEvidenceTests(unittest.TestCase):
    def setUp(self):
        base = Path("X:/dev-tmp/requirements-whisper/ocorrencias-2026-11-13")
        base.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=base)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.asset = {"sha256": "asset-hash"}
        self.record = {"asset_sha256": "asset-hash", "sources": [], "captures": []}
        for kind, name in (("sources", "scene.rpy"), ("captures", "capture.png"), ("test", "test.txt")):
            (self.root / name).write_bytes(b"verified snapshot")
            entry = {"path": name, "sha256": hashlib.sha256(b"verified snapshot").hexdigest()}
            if kind == "test":
                self.record[kind] = entry
            else:
                self.record[kind].append(entry)

    def test_complete_evidence_matches(self):
        self.assertTrue(verified_evidence(self.root, self.asset, self.record))

    def test_image_change_invalidates_execution(self):
        self.assertFalse(verified_evidence(self.root, {"sha256": "new-art"}, self.record))

    def test_changed_source_or_capture_or_log_invalidates_execution(self):
        for name in ("scene.rpy", "capture.png", "test.txt"):
            with self.subTest(name=name):
                (self.root / name).write_bytes(b"new revision")
                self.assertFalse(verified_evidence(self.root, self.asset, self.record))
                (self.root / name).write_bytes(b"verified snapshot")

    def test_missing_capture_is_not_execution(self):
        self.record["captures"] = []
        self.assertFalse(verified_evidence(self.root, self.asset, self.record))

    def test_static_reference_never_gets_checkmark(self):
        row = {"path": "game/example.png", "sha256": "x", "archived": False,
               "references": [{"declaration": False, "path": "game/story/example.rpy", "line": 3,
                               "scope": "label example"}], "dynamic": []}
        enrich_occurrences(self.root, [row], {"game/story/example.rpy": ["label example:", "    if flag:", "        show example"]})
        self.assertEqual(row["occurrence_status"], "referencia_estatica")
        self.assertEqual(row["occurrences"][0]["condition"], "if flag:")
        self.assertEqual(row["occurrences"][0]["evidence"], [])

    def test_avatar_requires_hook_character_and_exact_speech(self):
        lines = [("game/ui/styles/sprite_transforms.rpy", 1, 'if falante in ("favor_guto",):', "def retrato"),
                 ("game/data/favores_historias.rpy", 2, 'define favor_guto = Character(NOME, image="favor_guto")', ""),
                 ("game/story/favores/05_jantar.rpy", 6, '    favor_guto "Pequena com sete pessoas."', "label jantar"),
                 ("game/story/favores/05_jantar.rpy", 7, '    npc_roommate "Outra pessoa."', "label jantar")]
        refs = avatar_dialogue_refs("favor_guto", lines)
        self.assertEqual([r["line"] for r in refs], [6])
        self.assertFalse(avatar_dialogue_refs("favor_guto", lines[1:]))
        self.assertFalse(avatar_dialogue_refs("favor_guto", lines[:1] + lines[2:]))


if __name__ == "__main__":
    unittest.main()
