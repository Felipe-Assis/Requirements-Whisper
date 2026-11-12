"""Âncoras editoriais de voz/SFX; roda em CPU, sem iniciar Ren'Py ou modelos."""
import ast
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def dialogue_at(source):
    filename, number = source.rsplit(":", 1)
    path = ROOT / filename
    line = path.read_text(encoding="utf-8").splitlines()[int(number) - 1]
    match = re.fullmatch(r'\s*(?:(\w+)\s+)?("(?:[^"\\]|\\.)*")\s*', line)
    if match is None:
        raise AssertionError(f"Âncora não é fala/narração literal: {source}")
    return match[1], re.sub(r"\{[^}]*\}", "", ast.literal_eval(match[2])).strip()


class NpcDirectionTests(unittest.TestCase):
    def test_every_anchor_keeps_the_complete_literal_and_owner(self):
        for relative in ("game/data/audio_voice_cues.json", "game/data/audio_sfx_cues.json"):
            seen = set()
            for cue in load(relative):
                with self.subTest(source=cue["source"], kind=relative):
                    speaker, text = dialogue_at(cue["source"])
                    self.assertEqual(text, cue["text"])
                    self.assertNotRegex(text, r"\{[^}]*\}")
                    if speaker is not None:
                        self.assertEqual(speaker, cue["character"])
                    elif "sfx" in cue:
                        self.assertIsNone(cue["character"])
                        self.assertTrue(cue["actor"])
                    self.assertTrue(cue["reason"].strip())
                    # O runtime compara arquivo e texto; mesma frase não pode
                    # escolher duas deixas diferentes dentro do mesmo arquivo.
                    key = (cue["source"].rsplit(":", 1)[0], text)
                    self.assertNotIn(key, seen)
                    seen.add(key)

    def test_every_voice_has_an_installed_take_and_a_bank_cell(self):
        manifest = load("game/data/audio_local.json")
        bank = load("docs/design/audio-vozes-banco.json")
        cells = {(cell["character"], cell["reaction"]): cell for cell in bank["cells"]}
        for cue in load("game/data/audio_voice_cues.json"):
            with self.subTest(source=cue["source"]):
                cell = cells[(cue["character"], cue["reaction"])]
                self.assertTrue(cell["preferred"]["id"])
                path = manifest["voices"][cue["character"]][cue["reaction"]]
                self.assertTrue((ROOT / "game" / path).is_file(), path)

    def test_every_sfx_is_installed_and_has_a_discreet_explicit_gain(self):
        sounds = load("game/data/audio_local.json")["assets"]["sfx"]
        for cue in load("game/data/audio_sfx_cues.json"):
            with self.subTest(source=cue["source"]):
                self.assertTrue((ROOT / "game" / sounds[cue["sfx"]]).is_file())
                self.assertGreater(cue["volume"], 0)
                self.assertLessEqual(cue["volume"], 0.65)

    def test_understanding_is_not_the_spoken_word_certo(self):
        for cue in load("game/data/audio_voice_cues.json"):
            if cue["text"].startswith("Entendi"):
                self.assertNotEqual(cue["reaction"], "certo")

    def test_present_actions_do_not_add_a_bark_or_a_key_turn(self):
        cues = load("game/data/audio_sfx_cues.json")
        pingo = next(c for c in cues if c["text"].startswith("Pingo levanta ao ver"))
        self.assertEqual(pingo["sfx"], "paws")
        key = next(c for c in cues if c["text"].startswith("Você recolhe as aparas"))
        self.assertEqual(key["sfx"], "object_place")
        # Inspirar para subir ao palco não é o suspiro de frustração que
        # Joice tem depois do resultado; o texto não autoriza esse atalho.
        for cue in load("game/data/audio_voice_cues.json"):
            self.assertFalse(cue["reaction"] == "suspiro" and
                             "respira quando chamam seu nome" in cue["text"])


if __name__ == "__main__":
    unittest.main()
