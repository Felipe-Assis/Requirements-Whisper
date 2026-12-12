"""Âncoras editoriais de voz/SFX; roda em CPU, sem iniciar Ren'Py ou modelos."""
import json
from pathlib import Path
import re
import sys
import unittest

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.renpy_text import AUDIO_SAY, cue_text, parse_text_literal

ROOT = Path(__file__).resolve().parents[1]


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def parse_say(line):
    match = AUDIO_SAY.fullmatch(line)
    if match is None:
        return None
    speaker = match[1]
    if match[2] is not None:
        # Fala com nome literal ("Neusa" "..."): o dono vem do manifesto.
        literal = load("game/data/audio_local.json")["literal_speakers"]
        speaker = literal.get(parse_text_literal(match[2]), "?")
    return speaker, cue_text(match[3])


def dialogue_at(source, text=None, owner=None):
    """Fala na linha indicada. Se outra frente deslocou a linha, aceita o mesmo
    literal único no mesmo arquivo: o runtime compara só arquivo e texto."""
    filename, number = source.rsplit(":", 1)
    lines = (ROOT / filename).read_text(encoding="utf-8").splitlines()
    index = int(number) - 1
    parsed = parse_say(lines[index]) if index < len(lines) else None
    if parsed is not None and (text is None or parsed[1] == text):
        return parsed
    if text is not None:
        hits = [p for p in map(parse_say, lines) if p and p[1] == text and p[0] in (owner, None)]
        if len(hits) == 1:
            return hits[0]
    raise AssertionError(f"Âncora não é fala/narração literal: {source}")


class NpcDirectionTests(unittest.TestCase):
    def test_cues_use_the_displayed_line_with_or_without_translation_id(self):
        from tools.audio.apply_voice_curation import say_line
        for line in (r'npc "{i}Ajuste de 2,7\%.{/i}"', 'npc "Ajuste de 2,7%%." id ajuste_01 with (fade if anima() else None)'):
            with self.subTest(line=line):
                self.assertEqual(say_line(line, {}), ("npc", "Ajuste de 2,7%."))
                self.assertEqual(parse_say(line), ("npc", "Ajuste de 2,7%."))

    def test_every_anchor_keeps_the_complete_literal_and_owner(self):
        for relative in ("game/data/audio_voice_cues.json", "game/data/audio_sfx_cues.json"):
            seen = set()
            for cue in load(relative):
                with self.subTest(source=cue["source"], kind=relative):
                    speaker, text = dialogue_at(cue["source"], cue["text"], cue["character"])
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


class VoiceRulesTests(unittest.TestCase):
    """Gestos inferidos (E7): sentido da abertura, silêncio dirigido e variantes."""

    def test_rules_compile_and_only_name_reactions_of_the_bank(self):
        rules = load("game/data/audio_voice_rules.json")
        bank = {cell["reaction"] for cell in load("docs/design/audio-vozes-banco.json")["cells"]}
        for rule in rules["rules"]:
            with self.subTest(rule=rule["id"]):
                re.compile(rule["pattern"])
                self.assertTrue(rule["reason"].strip())
                self.assertTrue(set(rule["reactions"]) <= bank)
                # Palavras ditas (sim/não/certo) só valem quando escritas; a
                # inferência usa apenas gestos não lexicais.
                self.assertFalse(set(rule["reactions"]) & {"sim", "nao", "certo"})
        self.assertIn("foco", rules["silent_moments"])
        self.assertIn("vn_folha", rules["silent_screens"])

    def test_inference_matches_meaning_not_punctuation_and_skips_messages(self):
        import sys
        sys.path.insert(0, str(ROOT / "tools/audio"))
        import voice_density
        rules = load("game/data/audio_voice_rules.json")
        rotation = {}
        self.assertEqual(voice_density.inferred_for("Exato. Vamos ao próximo.", rules, rotation, "x")[0], "concordancia")
        self.assertEqual(voice_density.inferred_for("Exato! De novo.", rules, rotation, "x")[0], "concordancia_aham")
        self.assertEqual(voice_density.inferred_for("Entendi o fluxo.", rules, rotation, "x")[0], "percepcao")
        self.assertIsNone(voice_density.inferred_for("Você entendeu?", rules, rotation, "x")[0])
        self.assertIsNone(voice_density.inferred_for("Que dia!", rules, rotation, "x")[0])
        self.assertIsNone(voice_density.inferred_for("(mensagem) Exato! (risos)", rules, rotation, "x")[0])
        # Aberturas terminadas em pontuação também casam (revisão M1).
        self.assertEqual(voice_density.inferred_for("Sério? Essa parte dura quinze segundos!", rules, rotation, "x")[0], "surpresa")
        self.assertEqual(voice_density.inferred_for("Ai, esqueci o crachá.", rules, rotation, "x")[0], "suspiro")
        self.assertEqual(voice_density.inferred_for("Xi, caiu de novo.", rules, rotation, "x")[0], "suspiro")
        self.assertIsNone(voice_density.inferred_for("Aiko chegou.", rules, rotation, "x")[0])

    def test_saude_s1_s4_density_stays_in_the_rehearsal_band(self):
        import sys
        sys.path.insert(0, str(ROOT / "tools/audio"))
        import voice_density
        groups, totals = voice_density.group(voice_density.analyse())
        saude = totals["saude_s1_s4"]
        # Hipótese de ensaio da direção: 1 reação a cada 4–8 falas elegíveis.
        self.assertGreaterEqual(saude["lines_per_reaction"], 4)
        self.assertLessEqual(saude["lines_per_reaction"], 8)
        for name in ("startup", "corporativo", "joice_favores", "saude_s5_s8"):
            self.assertLess(totals[name]["lines_per_reaction"], 16, name)

    def test_variants_are_real_bank_takes_and_start_with_the_preferred(self):
        manifest = load("game/data/audio_local.json")
        # Segundos takes sem escuta: instalados para A/B, desligados no jogo.
        self.assertIs(manifest["voice_variants_ativas"], False)
        bank = {(c["character"], c["reaction"]): c for c in load("docs/design/audio-vozes-banco.json")["cells"]}
        files = {f["path"]: f for f in manifest["files"]}
        self.assertTrue(manifest["voice_variants"])
        for cid, reactions in manifest["voice_variants"].items():
            for reaction, options in reactions.items():
                with self.subTest(cid=cid, reaction=reaction):
                    self.assertEqual(options[0], manifest["voices"][cid][reaction])
                    self.assertEqual(len(set(options)), len(options))
                    for path in options:
                        self.assertTrue((ROOT / "game" / path).is_file(), path)
                    alt = files[options[1]]
                    self.assertEqual(alt["source_id"], bank[(cid, reaction)]["alternatives"][0]["id"])
                    self.assertNotEqual(alt["sha256"], files[options[0]]["sha256"])


if __name__ == "__main__":
    unittest.main()
