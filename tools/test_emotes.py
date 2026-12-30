"""Registro editorial, catálogo e âncoras dos emotes (E7); CPU, sem Ren'Py."""
import collections
import json
from pathlib import Path
import re
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from emotes_visibilidade import visible_at  # noqa: E402
from renpy_text import EMOTE_SAY, cue_text  # noqa: E402


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def locate(moment):
    """Linha atual do momento: a indicada ou o mesmo literal único no arquivo."""
    relative, number = moment["source"].rsplit(":", 1)
    lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()
    hits = []
    for index, raw in enumerate(lines, 1):
        match = EMOTE_SAY.match(raw)
        if match and cue_text(match[2]) == moment["text"]:
            hits.append(index)
    if int(number) in hits:
        return relative, int(number)
    return (relative, hits[0]) if len(hits) == 1 else (relative, None)


class EmoteRegistryTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load("game/data/emotes.json")
        self.moments = load("game/data/emotes_cenas.json")["momentos"]

    def test_every_moment_matches_current_text_with_visible_owner(self):
        for moment in self.moments:
            with self.subTest(source=moment["source"]):
                relative, line = locate(moment)
                self.assertIsNotNone(line, "texto não encontrado ou ambíguo")
                self.assertIn(moment["emote"], self.catalog["emotes"])
                if moment.get("mostrado_por") == "convivencia_encontro":
                    # Mostrada pelo chamador; o teste de motor confere a cena.
                    self.assertEqual(moment["speaker"], moment["character"])
                else:
                    self.assertIn(moment["character"], visible_at(relative, line))
                self.assertTrue(moment["reason"].strip())

    def test_nome_alegre_nao_mostra_cara_pensativa_ou_seria(self):
        errados = []
        for arquivo in (ROOT / "game").rglob("*.rpy"):
            for nome, imagem in re.findall(r'^\s*image ([\w ]+?) *= [^"\n]*"(images/[^"]+)"', arquivo.read_text(encoding="utf-8"), re.M):
                if re.search(r"(positive|enthusiastic)$", nome) and re.search(r"thinking|serious", Path(imagem).stem):
                    errados.append("%s -> %s" % (nome, imagem))
        self.assertEqual(errados, [])

    def test_distribution_covers_routes_and_joice_without_flooding(self):
        groups = collections.Counter()
        per_file = collections.Counter()
        for moment in self.moments:
            path = moment["source"]
            relative, line = locate(moment)
            labels = [raw for raw in (ROOT / relative).read_text(encoding="utf-8").splitlines()[:line]
                      if raw.startswith("label ")]
            per_file[(relative, labels[-1] if labels else "")] += 1
            if "rota_startup" in path or "/startup/" in path or "st_" in moment["character"]:
                groups["startup"] += 1
            elif "rota_corporativo" in path or "/corporativo/" in path or "co_" in moment["character"]:
                groups["corporativo"] += 1
            elif "joice" in path or moment["character"] == "joice":
                groups["joice"] += 1
            elif "/favores/" in path or "convivencia" in path:
                groups["favores_convivencia"] += 1
            else:
                groups["saude"] += 1
        for name in ("saude", "startup", "corporativo", "joice", "favores_convivencia"):
            self.assertGreaterEqual(groups[name], 4, name)
        # Emote é pontual: no máximo 3 por cena (label).
        self.assertLessEqual(max(per_file.values()), 3)
        # Variedade: nenhum tipo responde por mais de um quarto dos momentos.
        kinds = collections.Counter(m["emote"] for m in self.moments)
        self.assertLessEqual(max(kinds.values()), len(self.moments) / 4)
        self.assertLessEqual(set(kinds), set(self.catalog["emotes"]))

    def test_no_moment_is_triggered_by_punctuation_alone(self):
        # O registro é por fala e pessoa; o runtime não varre ! ? ... do texto.
        source = (ROOT / "game/scripts/mechanics/reacoes_visuais.rpy").read_text(encoding="utf-8")
        self.assertNotRegex(source, r"endswith\(\s*['\"][!?]")
        self.assertNotIn('"!" in texto', source)

    def test_catalog_has_reviewed_art_with_alpha_and_anchor_canvas(self):
        from PIL import Image
        for kind in self.catalog["emotes"]:
            with self.subTest(kind=kind):
                path = ROOT / "game/images/evolucao/jogabilidade/emotes" / f"{kind}.png"
                self.assertTrue(path.is_file())
                image = Image.open(path)
                self.assertEqual(image.size, (512, 512))
                self.assertEqual(image.mode, "RGBA")
                box = image.getchannel("A").point(lambda a: 255 if a > 50 else 0).getbbox()
                # A geometria usa a tinta visível, sem a margem do PNG.
                visible = self.catalog["emotes"][kind]["visivel"]
                for edge, actual in zip(visible, box):
                    self.assertEqual(abs(edge - actual), 6 if kind == "tensao" else 0)

    def test_head_anchors_match_current_sprites(self):
        import emotes_cabecas
        expected = json.dumps(emotes_cabecas.build(), ensure_ascii=False, indent=1) + "\n"
        self.assertEqual((ROOT / "game/data/emotes_cabecas.json").read_text(encoding="utf-8"), expected)


if __name__ == "__main__":
    unittest.main()
