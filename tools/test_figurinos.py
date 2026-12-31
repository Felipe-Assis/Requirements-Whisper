"""Cobertura, continuidade e integridade dos figurinos consumidos pelas cenas."""
from pathlib import Path
import ast
import json
import re
import unittest
from types import SimpleNamespace
from tools.test_world_routine import load_init
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "game/tests/figurinos.rpy").read_text(encoding="utf-8")
MATCH = re.search(r"RW_FIGURINOS_CASOS = (\[.*?\n    \])", TEXT, re.S)
CASES = ast.literal_eval(MATCH.group(1))
DECLARATIONS = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/data").glob("*.rpy"))
REGISTERED = {(cid, attr): path for cid, attr, path in re.findall(
    r'^image (\w+) (\w+) = "([^"]+)"', DECLARATIONS, re.M)}
SPRITE_NS = {"renpy": SimpleNamespace(loadable=lambda path: True,
    image=lambda name, path: REGISTERED.__setitem__(name, path))}
load_init("game/data/characters.rpy", SPRITE_NS)
load_init("game/data/figurinos_integracao.rpy", SPRITE_NS)
NEW_IDS = set(SPRITE_NS["NPC_SPRITES_NOVOS"])
# Colegas dos favores com sprite produzido (images/characters/<pasta>/): conjunto esperado, não um número.
FAVOR_PASTAS = ("helena", "nara", "sergio", "malu", "aline", "bento")
FAVOR_NPCS = {"favor_" + pasta: pasta for pasta in FAVOR_PASTAS}
# Corpos inteiros dos sete colegas (duas roupas, três gestos) e as três pessoas da Copa (duas roupas, três gestos).
CORPOS_PASTAS = ("dora", "iara", "lia", "guto", "nair", "ademar", "nina")
CORPOS_ATRIBUTOS = ("neutral", "explicando", "reacao", "alternativo_neutral", "alternativo_explicando", "alternativo_reacao")
COPA_POSES = ast.literal_eval(re.search(r"COPA_POSES = (\{.*?\n    \})", (ROOT / "game/data/campeonato.rpy").read_text(encoding="utf-8-sig"), re.S).group(1))



def scene_block(content, label):
    # Sublabels locais e totalmente qualificados pertencem ao mesmo encontro.
    family = re.escape(label) + r"\."
    pattern = r"^label " + re.escape(label) + r":\n(.*?)(?=^label (?!\." + r"|" + family + r")|\Z)"
    return re.search(pattern, content, re.M | re.S).group(1)


def scene(case):
    content = (ROOT / case["path"]).read_text(encoding="utf-8-sig")
    return scene_block(content, case["label"])


LADEIRA_CENAS = [(ROOT / "game/story" / p).read_text(encoding="utf-8-sig") for p in ("favores/23_robo.rpy", "interiores/ladeira.rpy")]
LADEIRA_POSES = {tag: re.findall(r"(?m)^image " + tag + r" (\w+) =", (ROOT / "game/data/ladeira.rpy").read_text(encoding="utf-8-sig"))
                 for tag in ("yasmin", "samuel")}


class FigurinosTests(unittest.TestCase):
    def test_scene_scope_includes_its_sublabels_but_not_other_labels(self):
        source = ("label encontro:\n    jump .chegou\n"
                  "label .chegou:\n    show npc_roommate retorno\n"
                  "label encontro.outro:\n    show npc_roommate retorno_thinking\n"
                  "label vizinho:\n    show npc_roommate roupa_errada\n")
        block = scene_block(source, "encontro")
        self.assertIn("show npc_roommate retorno", block)
        self.assertIn("show npc_roommate retorno_thinking", block)
        self.assertNotIn("roupa_errada", block)

    def test_roommate_encounter_remains_reachable_from_dispatcher(self):
        case = next(c for c in CASES if c["id"] == "npc_roommate")
        source = (ROOT / case["path"]).read_text(encoding="utf-8-sig")
        entry = re.search(r"^label st_03_casa_sem1:\n(.*?)(?=^label )", source, re.M | re.S).group(1)
        saturday = re.search(r"^label st_03_casa_sem1\.sabado:\n(.*?)(?=^label |\Z)", source, re.M | re.S).group(1)
        skipped = re.search(r"^label st_03_casa_sem1\.volta_pulada_legada:\n(.*?)(?=^label |\Z)", source, re.M | re.S).group(1)
        arrival = re.search(r"^label \.chegou:\n(.*?)(?=^label |\Z)", source, re.M | re.S).group(1)
        self.assertIn("jump .sabado", entry)
        self.assertIn("jump .volta_pulada_legada", entry)
        self.assertRegex(saturday, r"(?m)^    jump st_03_casa_sem1\.chegou$")
        self.assertIn("jump st_03_casa_sem1.sabado", skipped)
        self.assertIn("show npc_roommate retorno", arrival)
        self.assertNotRegex(arrival.split("show npc_roommate retorno", 1)[0], r"(?m)^    (?:jump|return)\b")

    def test_all_visual_identities_have_a_real_playable_outfit(self):
        identities = set(re.findall(r'^define (\w+) = Character\(.*image=', DECLARATIONS, re.M))
        # favor_colega é figurante de uma pose só (cenarios_g1.rpy).
        # Joice tem rotina e cinco figurinos conferidos em test_joice_arte. Os seis
        # colegas dos favores falam pelo tag favor_pessoa e têm sprites próprios, conferidos abaixo.
        self.assertEqual(identities, {c["id"] for c in CASES} | {"joice", "favor_colega"} | set(FAVOR_NPCS)
                         | {"favor_" + pasta for pasta in CORPOS_PASTAS} | set(COPA_POSES) | set(LADEIRA_POSES))
        for pasta in CORPOS_PASTAS:
            for atributo in CORPOS_ATRIBUTOS:
                self.assertIn(("favor_" + pasta, atributo), REGISTERED)
                self.assertTrue((ROOT / "game/images/characters" / ("favor_" + pasta) / (atributo + ".png")).is_file(), (pasta, atributo))
        # Yasmin e Samuel têm uma roupa só: toda pose usada em cena existe, no mesmo quadro das outras pessoas.
        for tag, poses in LADEIRA_POSES.items():
            usadas = {p for arquivo in LADEIRA_CENAS for p in re.findall(r"(?m)^\s*show " + tag + r" (\w+)", arquivo)}
            self.assertTrue(usadas and usadas <= set(poses), (tag, usadas - set(poses)))
            for pose in poses:
                with Image.open(ROOT / "game/images/characters" / tag / (pose + ".png")) as im:
                    self.assertEqual(("RGBA", (1024, 1536)), (im.mode, im.size), (tag, pose))
        for tag, poses in COPA_POSES.items():
            self.assertEqual(6, len(poses), tag)
            for pose in poses:
                self.assertTrue((ROOT / "game/images/characters" / tag / (pose + ".png")).is_file(), (tag, pose))
        self.assertEqual({"favor_" + pasta for pasta in FAVOR_PASTAS} , set(FAVOR_NPCS))
        for pasta in FAVOR_PASTAS:
            for atributo in ("neutral", "positive", "thinking", "retorno_neutral", "retorno_positive", "retorno_thinking"):
                self.assertTrue((ROOT / "game/images/characters" / pasta / (atributo + ".png")).is_file(), (pasta, atributo))
        for c in CASES:
            with self.subTest(identity=c["id"]):
                if c.get("dynamic"):
                    state = c["attr"].replace("retorno_", "")
                    self.assertIn('npc_sprite("' + c["id"] + '", "' + state + '")', scene(c))
                else:
                    self.assertIn("show " + c["id"] + " " + c["attr"], scene(c))
                self.assertIn((c["id"], c["attr"]), REGISTERED)

    def test_clothing_stays_consistent_inside_each_selected_encounter(self):
        for c in CASES:
            with self.subTest(identity=c["id"]):
                attrs = re.findall(r"(?m)^\s*show " + c["id"] + r" (\w+)", scene(c))
                expected = {c["attr"], c["attr"] + "_thinking", c["attr"] + "_positive"}
                if c["id"] in {"developer_requirements", "st_qualidade", "co_legado"}:
                    expected.add(c["attr"].replace("neutral", "thinking"))
                    expected.add(c["attr"].replace("neutral", "positive"))
                if c["attr"] == "neutral":
                    # Semana 4: no mesmo dia da cena principal, a pessoa fica com a roupa do trabalho.
                    expected |= {"thinking", "positive", "serious", "confident"}
                if c["id"] in NEW_IDS:
                    expected = {"retorno_neutral", "retorno_thinking", "retorno_positive"}
                if c.get("dynamic"):
                    states = re.findall(r'npc_sprite\("' + c["id"] + r'", "(\w+)"\)', scene(c))
                    attrs += ["retorno_" + state for state in states]
                self.assertTrue(set(attrs) <= expected, attrs)
                self.assertTrue(attrs)

    def test_new_art_is_distinct_and_alpha_is_usable(self):
        data = json.loads((ROOT / "docs/arte/figurinos-proveniencia.json").read_text(encoding="utf-8"))
        self.assertEqual(20, len(data["assets"]))
        sources = set()
        for row in data["assets"]:
            with self.subTest(identity=row["id"]):
                asset = ROOT / row["asset"]
                self.assertNotEqual(asset.read_bytes(), (ROOT / row["reference"]).read_bytes())
                with Image.open(asset) as im:
                    self.assertEqual("RGBA", im.mode)
                    self.assertEqual((1024, 1536), im.size)
                    alpha = im.getchannel("A").histogram()
                    self.assertGreater(alpha[0], im.width * im.height * .40)
                    self.assertGreater(sum(alpha[240:]), im.width * im.height * .15)
                self.assertNotIn(row["generated_source"], sources)
                sources.add(row["generated_source"])
                current = ("images/evolucao/harmonizacao/bia_retorno_neutral.png" if row["id"] == "st_estudante"
                           else "images/evolucao/figurinos/" + row["id"] + "_retorno.png")
                # O retorno do colega usa o bocejo com os olhos abertos, para ter rosto vivo.
                if row["id"] == "npc_roommate":
                    current = current.replace("_retorno.png", "_retorno_desperto.png")
                self.assertEqual(current, REGISTERED[row["id"], "retorno"])

    def test_original_poses_are_still_declared_and_used_elsewhere(self):
        story = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/story").rglob("*.rpy"))
        for c in CASES:
            with self.subTest(identity=c["id"]):
                self.assertTrue(any((c["id"], state) in REGISTERED for state in ("neutral", "positive", "thinking")))
                if c["id"] in NEW_IDS:
                    self.assertIn('npc_sprite("' + c["id"] + '", ', story)
                else:
                    self.assertTrue(re.search(r"\bshow " + c["id"] + r" (neutral|positive|serious|confident|thinking)\b", story), c["id"])


    def test_six_new_characters_are_centralized_once(self):
        all_source = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game").rglob("*.rpy") if "tl" not in p.parts)
        for cid in NEW_IDS:
            self.assertEqual(1, len(re.findall(r"^define " + cid + r" = Character\(", all_source, re.M)), cid)

    def test_all_new_expressions_use_real_art_in_each_outfit(self):
        for cid in NEW_IDS:
            hashes = set()
            for attr in ("neutral", "thinking", "positive", "retorno_neutral", "retorno_thinking", "retorno_positive"):
                with self.subTest(identity=cid, expression=attr):
                    path = ROOT / "game" / REGISTERED[cid, attr]
                    self.assertTrue(path.is_file(), str(path))
                    with Image.open(path) as im:
                        self.assertEqual("RGBA", im.mode)
                        self.assertEqual((1024, 1536), im.size)
                        alpha = im.getchannel("A").histogram()
                        self.assertGreater(alpha[0], im.width * im.height * .25)
                        self.assertGreater(sum(alpha[240:]), im.width * im.height * .12)
                    import hashlib
                    digest = hashlib.sha256(path.read_bytes()).hexdigest()
                    self.assertNotIn(digest, hashes, (cid, attr))
                    hashes.add(digest)

    def test_new_expression_names_are_consumed_by_actual_encounters(self):
        story = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/story/intermissoes").rglob("*.rpy"))
        for cid in NEW_IDS:
            states = set(re.findall(r'npc_sprite\("' + cid + r'", "(\w+)"\)', story))
            self.assertEqual({"neutral", "thinking", "positive"}, states, cid)

    def test_club_staging_never_adds_a_fourth_body(self):
        source = (ROOT / "game/story/intermissoes/startup/mentoria.rpy").read_text(encoding="utf-8")
        visible = set()
        for line in source.splitlines():
            if line.startswith("label "):
                self.assertFalse(visible, visible)
            text = line.strip()
            if text.startswith("hide "):
                visible.discard(text.split()[1])
            elif text.startswith("show expression npc_sprite("):
                visible.add(text.split(" as ")[1].split()[0])
            elif re.match(r"show (st_\w+) ", text):
                visible.add(text.split()[1])
            self.assertLessEqual(len(visible), 3, line)
        self.assertFalse(visible)


if __name__ == "__main__":
    unittest.main()
