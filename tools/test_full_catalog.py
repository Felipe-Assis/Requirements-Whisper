"""Regressões do inventário: fontes reais e fixture isolada, sem Ren'Py."""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("full_catalog", ROOT / "tools/build_full_catalog.py")
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)


class LiteralCheckoutDeclarationTests(unittest.TestCase):
    def test_source_digest_accepts_utf16_log_without_changing_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sdk.txt"
            original = "Verifica??o aprovada\r\n".encode("utf-16")
            path.write_bytes(original)
            utf16_hash = catalog.source_file_digest(path)
            self.assertEqual(original, path.read_bytes())
            path.write_text("Verifica??o aprovada\n", encoding="utf-8")
            self.assertEqual(utf16_hash, catalog.source_file_digest(path))

    def test_literal_image_includes_only_existing_declared_file(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder)
            target = repo / "game/images/bg/new.png"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"fixture")
            (target.parent / "unreferenced.png").write_bytes(b"fixture")
            sources = {"game/data/new.rpy": 'image bg new = bg_cobrir("images/bg/new.png")\nimage bg absent = "images/bg/absent.png"'}
            found = catalog.declared_checkout_media(repo, [], {}, sources)
            self.assertEqual({"game/images/bg/new.png"}, set(found))
            self.assertEqual("game/data/new.rpy", found["game/images/bg/new.png"]["source"])


class CurrentCheckoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = catalog.build_data(ROOT)

    def test_all_tracked_media_have_one_entry_and_valid_local_urls(self):
        uncommitted = set(self.data["meta"]["checkout"]["uncommittedMedia"])
        expected = set(catalog.media_paths(catalog.tracked_files(ROOT))) | uncommitted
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
        for path in catalog.tracked_files(ROOT) + catalog.checkout_sources(catalog.untracked_files(ROOT)):
            if path.startswith("game/") and path.endswith(".rpy"):
                ids.update(re.findall(r"^define\s+(\w+)\s*=\s*Character\(", (ROOT / path).read_text(encoding="utf-8-sig"), re.M))
        self.assertEqual(ids, {c["id"] for c in self.data["characters"]})
        sprites = {a["id"] for a in self.data["assets"] if a["category"] == "sprite"}
        scope = set(catalog.media_paths(catalog.tracked_files(ROOT))) | set(self.data["meta"]["checkout"]["uncommittedMedia"])
        expected = {p for p in scope if "/characters/" in p or "/figurinos/" in p or "/harmonizacao/" in p or "/favores/personagens/" in p
                    or "/planos_g2/pessoas/" in p or ("/evolucao/gente/" in p and p.endswith(".png"))}
        self.assertEqual(expected, sprites)
        outfits = {a["id"] for a in self.data["assets"] if a["variantType"] == "figurino"}
        expected_outfits = {p for p in scope if catalog.is_additional_outfit(p)}
        self.assertEqual(expected_outfits, outfits)
        self.assertEqual(outfits, {a for c in self.data["characters"] for a in c["outfitAssetIds"]})
        self.assertTrue(all(not a.endswith("/thinking.png") for a in outfits))

    def test_map_and_schedules_come_from_current_source(self):
        # Conta pela própria declaração em vez de um número fixo, que envelhece
        # a cada lugar novo da cidade.
        source = "game/data/mapa_cidade.rpy"
        alone, _ = catalog.declarations({source: (ROOT / source).read_text(encoding="utf-8-sig")})
        ids = {l["id"] for l in self.data["maps"]["locations"]}
        self.assertTrue(set(alone["MAPA_LUGARES"]) <= ids)
        # Lugares acrescentados por outros arquivos (favores) precisam existir como chave literal.
        texts = "\n".join((ROOT / p).read_text(encoding="utf-8-sig") for p in catalog.tracked_files(ROOT)
                          if p.startswith("game/") and p.endswith(".rpy"))
        self.assertTrue(all('"%s"' % ident in texts for ident in ids))
        self.assertGreaterEqual(len(ids), 13)
        self.assertEqual({"saude", "startup", "corporativo"}, {p["route"] for p in self.data["maps"]["pois"]})
        for route in ("saude", "startup", "corporativo"):
            self.assertEqual(set(range(1, 9)), {w["week"] for w in self.data["maps"]["weeks"] if w["route"] == route})
            self.assertEqual(1, sum(p["id"] == "campus_sala" and p["route"] == route
                                    for p in self.data["maps"]["pois"]))
        self.assertEqual(8, len(self.data["routes"]["saude"]["team"]))

    def test_favor_people_get_the_sprite_folder_declared_by_runtime(self):
        # Fontes próprias dos favores e dos nomes usados pelo mapa de presença.
        files = ("game/data/favores_historias.rpy", "game/data/favores_mundo.rpy", "game/data/campeonato.rpy",
                 "game/data/character_names.rpy")
        alone, _ = catalog.declarations({f: (ROOT / f).read_text(encoding="utf-8-sig") for f in files})
        people = alone["FAVORES_PESSOAS"]
        self.assertTrue(people)
        by_id = {c["id"]: c for c in self.data["characters"]}
        assets = {a["id"]: a for a in self.data["assets"]}
        favor_ids = [c for c in by_id if by_id[c]["source"]["path"] in (files[0], files[2])]
        self.assertTrue(set(people) <= set(by_id))
        # Rafa participa do jantar, mas usa Character/tag próprios e figurinos
        # fora da pasta-base; não pertence ao contrato de pasta única abaixo.
        self.assertTrue(set(people) - {"npc_roommate"} <= set(favor_ids))
        self.assertEqual(("jantar",), people["npc_roommate"]["favores"])
        roommate_sprite = "game/" + people["npc_roommate"]["arquivo"]
        self.assertIn(roommate_sprite, by_id["npc_roommate"]["assetIds"])
        self.assertTrue((ROOT / roommate_sprite).is_file())
        for ident in favor_ids:
            character = by_id[ident]
            self.assertTrue(character["favorIds"], ident)
            self.assertNotEqual("NPC", character["role"])
            if ident in people:
                declared = "game/" + people[ident]["arquivo"]
                folder = declared.rsplit("/", 1)[0] + "/"
                self.assertIn(declared, character["assetIds"])
                # As poses dos planos externos e dos passeios ficam juntas, fora da pasta de cada pessoa.
                folders = (folder, "game/images/planos_g2/pessoas/", "game/images/evolucao/gente/")
                self.assertTrue(all(a.startswith(folders) for a in character["assetIds"]), ident)
                self.assertTrue(all(assets[a]["category"] == "sprite" for a in character["assetIds"]), ident)
                self.assertEqual("sprite produzido", character["spriteDecision"])
                self.assertTrue((ROOT / declared).is_file())
            elif ident in {"favor_nina", "favor_nair", "favor_lia", "favor_guto", "favor_ademar", "favor_dora", "favor_iara"}:
                self.assertEqual(7, len(character["assetIds"]))
                self.assertTrue(all(a.startswith("game/images/characters/" + ident + "/") for a in character["assetIds"]))
                self.assertEqual("corpo local e retrato condicionado", character["spriteDecision"])
            else:
                self.assertEqual([], character["assetIds"], ident)
                self.assertEqual("fala sem sprite", character["spriteDecision"])

    def test_uncommitted_media_are_only_runtime_declared_files(self):
        checkout = self.data["meta"]["checkout"]
        tracked = set(catalog.tracked_files(ROOT))
        assets = {a["id"]: a for a in self.data["assets"]}
        for path in checkout["uncommittedMedia"]:
            self.assertNotIn(path, tracked)
            self.assertTrue((ROOT / path).is_file())
            self.assertEqual("não commitado", assets[path]["checkoutState"])
        # Os CGs do checkout batem com os manifestos de produção, fonte independente.
        manifest_paths = set()
        for name in ("saude.json", "startup-corporativo.json", "joice.json"):
            manifest = ROOT / "docs/arte/cgs-gerados" / name
            if manifest.is_file():
                manifest_paths.update("game/" + a["path"].split("game/", 1)[-1]
                                      for a in json.loads(manifest.read_text(encoding="utf-8-sig"))["assets"])
        newer = ROOT / "docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json"
        if newer.is_file():
            manifest_paths.update(a["file"] for a in json.loads(newer.read_text(encoding="utf-8-sig"))["outputs"])
        outfits = ROOT / "docs/arte/producao-cenarios-2026-11-12/joice-cgs-figurinos.json"
        if outfits.is_file():
            manifest_paths.update(a["path"] for a in json.loads(outfits.read_text(encoding="utf-8-sig"))["new_assets"])
        night = ROOT / "docs/arte/producao-cenarios-2026-11-12/j9-casa-noite.json"
        if night.is_file():
            manifest_paths.add(json.loads(night.read_text(encoding="utf-8-sig"))["file"])
        in_data = {a for a in assets if a.startswith("game/images/cgs/")}
        if manifest_paths:
            self.assertTrue(manifest_paths <= in_data)
        # Novas entregas têm manifestos próprios e não reescrevem os lotes históricos.
        copa = ROOT / "docs/arte/campeonato-2026-11-13/arte/manifesto-final.json"
        if copa.exists():
            self.assertTrue({a["file"] for a in json.loads(copa.read_text(encoding="utf-8"))["assets"] if "/cgs/" in a["file"]} <= in_data)
        self.assertTrue(all(not p.startswith("game/tests/") for p in checkout["uncommittedSources"]))
        self.assertIn("sourceRevisionMeaning", checkout)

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
    def test_literal_dictionary_updates_preserve_base_without_executing_calls(self):
        names, evidence = catalog.declarations({'game/data/publico.rpy': '''init python:
    IM_ACOES = {"descansar": {"min": 20}}
    IM_ACOES.update({"oficina": {"min": 45, "energia": -1}})
    IM_ACOES.update(__import__("not_a_real_module"))
'''})
        self.assertEqual({'descansar', 'oficina'}, set(names['IM_ACOES']))
        self.assertEqual(45, names['IM_ACOES']['oficina']['min'])
        self.assertEqual('game/data/publico.rpy', evidence['IM_ACOES']['path'])

    def test_public_city_points_keep_shared_source_and_costs_without_execution(self):
        source = self.repo / 'game/data/cidade_aberta.rpy'
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text('''init 4 python:
    CIDADE_POIS_PUBLICOS = [{"id": "cidade_oficina", "nome": "Oficina", "lugar": "aceleradora", "abre": 2, "acoes": ["oficina"]}]
    IM_ACOES = {"oficina": {"min": 45, "energia": -1, "nome": "Oficina aberta"}}
    ROUTES = {"saude": {"mapa": {"pois": []}}, "startup": {"mapa": {"pois": []}}, "corporativo": {"mapa": {"pois": []}}}
    for rota in ROUTES:
        raise RuntimeError("O gerador não executa este init")
''', encoding='utf-8')
        self.command('add', 'game')
        maps = catalog.build_data(self.repo)['maps']
        self.assertEqual(3, len(maps['pois']))
        self.assertEqual({'saude', 'startup', 'corporativo'}, {p['route'] for p in maps['pois']})
        self.assertTrue(all(p['public'] and p['source']['path'] == 'game/data/cidade_aberta.rpy' for p in maps['pois']))
        self.assertEqual(45, maps['actions']['oficina']['min'])
        self.assertEqual(-1, maps['actions']['oficina']['energia'])

    def test_art_comparisons_pair_exact_tracked_files_and_keep_references_outside_assets(self):
        for rel in ('docs/arte/referencias-2026-11-10/joice/sprites/campus_neutral.png',
                    'docs/arte/referencias-2026-11-10/joice/sprites/portrait.png',
                    'docs/arte/referencias-2026-11-10/rayane-estudo/neutral.png',
                    'game/images/characters/joice/campus_neutral.png',
                    'game/images/characters/joice/portrait.png'):
            path = self.repo / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        (self.repo / 'game/images/characters/joice/campus_neutral.png').write_bytes((self.repo / 'game/images/a.png').read_bytes() + b'revised')
        self.command('add', 'game', 'docs/arte')
        data = catalog.build_data(self.repo)
        revisions = data['artRevisions']
        self.assertEqual(['joice'], [r['id'] for r in revisions])
        poses = revisions[0]['poses']
        self.assertEqual(['campus_neutral', 'portrait'], [p['id'] for p in poses])
        self.assertTrue(poses[0]['changed'])
        self.assertFalse(poses[1]['changed'])
        self.assertEqual('game/images/characters/joice/campus_neutral.png', poses[0]['afterAssetId'])
        self.assertNotIn(poses[0]['before']['id'], {a['id'] for a in data['assets']})
        self.assertTrue(all(not a['path'].startswith('docs/') for a in data['assets']))
        self.assertIn(poses[0]['before']['path'], data['meta']['generatedFrom'])
        self.assertEqual((self.repo / poses[0]['before']['path']).resolve(),
            (self.repo / 'docs/catalogo' / unquote(poses[0]['before']['url'])).resolve())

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

    def test_init_priority_decides_which_assignment_wins(self):
        sources = {
            "game/data/a.rpy": "init 5 python:\n    PESSOAS = {'helena': 1}\n",
            "game/logic/z.rpy": "init python:\n    PESSOAS = {}\n    MESMA = 1\n",
            "game/logic/zz.rpy": "init python:\n    MESMA = 2\n",
        }
        names, evidence = catalog.declarations(sources)
        self.assertEqual({"helena": 1}, names["PESSOAS"])
        self.assertEqual("game/data/a.rpy", evidence["PESSOAS"]["path"])
        self.assertEqual(2, names["MESMA"])

    def test_uncommitted_media_enter_only_with_exact_runtime_declaration(self):
        image = (self.repo / "game/images/a.png").read_bytes()
        (self.repo / "game/images/cgs").mkdir(parents=True)
        for name in ("t1", "solto"):
            (self.repo / "game/images/cgs" / (name + ".png")).write_bytes(image)
        (self.repo / "game/data").mkdir(parents=True)
        (self.repo / "game/data/cgs.rpy").write_text(
            'init python:\n    CGS = {"t1": {}}\n    for _c in CGS:\n        CGS[_c]["arquivo"] = "images/cgs/%s.png" % _c\n',
            encoding="utf-8")
        (self.repo / "game/tests").mkdir(parents=True)
        (self.repo / "game/tests/teste.rpy").write_text('init python:\n    CGS = {"solto": {}}\n', encoding="utf-8")
        data = catalog.build_data(self.repo)
        paths = {a["path"]: a for a in data["assets"]}
        self.assertIn("game/images/cgs/t1.png", paths)
        self.assertNotIn("game/images/cgs/solto.png", paths)
        self.assertEqual("não commitado", paths["game/images/cgs/t1.png"]["checkoutState"])
        self.assertEqual("commitado", paths["game/images/a.png"]["checkoutState"])
        self.assertEqual(["game/data/cgs.rpy"], data["meta"]["checkout"]["uncommittedSources"])
        # Sem o padrão literal na fonte, nada do checkout entra por adivinhação.
        (self.repo / "game/data/cgs.rpy").write_text('init python:\n    CGS = {"t1": {}}\n', encoding="utf-8")
        self.assertNotIn("game/images/cgs/t1.png", {a["path"] for a in catalog.build_data(self.repo)["assets"]})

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

    def test_document_checkout_line_endings_do_not_change_serialized_inventory(self):
        doc = self.repo / 'docs/validacao/a.md'
        doc.parent.mkdir(parents=True)
        doc.write_bytes(b'# Documento\n\nUma linha.\n')
        self.command('add', 'docs/validacao/a.md')
        before = catalog.serialize(catalog.build_data(self.repo))
        doc.write_bytes(doc.read_bytes().replace(b'\n', b'\r\n'))
        self.assertEqual(before, catalog.serialize(catalog.build_data(self.repo)))

    def test_shared_schedule_is_identical_across_process_hash_seeds(self):
        script = self.repo / 'game/demo.rpy'
        script.write_text(script.read_text(encoding='utf-8') + '''
define joice = Character("Joice", image="joice")
init python:
    ROUTES = {"saude": {"intermissoes": {1: {"agenda": {}}}}}
    JOICE_POIS = [{"id": "joice_campus"}, {"id": "joice_cafe"}]
    JOICE_ROTINA = {1: {"poi": "joice_cafe", "roupa": "campus", "tema": "Pausa"}}
''', encoding='utf-8')
        agenda = catalog.build_data(self.repo)['maps']['weeks'][0]['agenda']
        self.assertEqual({'joice_campus', 'joice_cafe'}, set(agenda))
        code = ('import importlib.util,sys;from pathlib import Path;'
            's=importlib.util.spec_from_file_location("catalog",sys.argv[1]);'
            'm=importlib.util.module_from_spec(s);s.loader.exec_module(m);'
            'print(m.serialize(m.build_data(Path(sys.argv[2]))))')
        outputs = [subprocess.check_output([sys.executable, '-B', '-c', code,
            str(ROOT / 'tools/build_full_catalog.py'), str(self.repo)],
            env=dict(os.environ, PYTHONHASHSEED=str(seed))) for seed in (1, 2, 3)]
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0], outputs[2])

    def test_image_loader_prefers_exact_game_path_then_images_directory(self):
        paths = ['game/items/mochila.png', 'game/images/items/mochila.png']
        for path in paths:
            target = self.repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        script = self.repo / 'game/demo.rpy'
        script.write_text('image mochila = "items/mochila.png"\nlabel start:\n    show mochila\n', encoding='utf-8')
        self.command('add', 'game')
        data = catalog.build_data(self.repo)
        alias = next(a for a in data['aliases'] if a['id'] == 'mochila')
        self.assertEqual(['game/items/mochila.png'], alias['assetIds'])
        self.assertEqual([], alias['unresolvedPaths'])
        fallback = next(a for a in data['assets'] if a['id'] == 'game/images/items/mochila.png')
        self.assertEqual([], fallback['aliases'])
        self.assertEqual([], fallback['references'])
        (self.repo / 'game/items/mochila.png').unlink()
        self.command('add', '-u', '--', 'game/items/mochila.png')
        data = catalog.build_data(self.repo)
        alias = next(a for a in data['aliases'] if a['id'] == 'mochila')
        self.assertEqual(['game/images/items/mochila.png'], alias['assetIds'])
        self.assertEqual([], alias['unresolvedPaths'])
        fallback = next(a for a in data['assets'] if a['id'] == 'game/images/items/mochila.png')
        self.assertEqual(['literal', 'alias em comando'], [r['kind'] for r in fallback['references']])

    def test_image_directory_fallback_does_not_guess_names_or_audio_paths(self):
        for path in ['game/images/items/mochila_alternativa.png', 'game/images/sound/demo.ogg']:
            target = self.repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        (self.repo / 'game/demo.rpy').write_text('image ausente = "items/mochila.png"\nlabel start:\n    play music "sound/demo.ogg"\n', encoding='utf-8')
        self.command('add', 'game')
        data = catalog.build_data(self.repo)
        alias = next(a for a in data['aliases'] if a['id'] == 'ausente')
        self.assertEqual([], alias['assetIds'])
        self.assertEqual(['items/mochila.png'], alias['unresolvedPaths'])
        self.assertTrue(all(not a['references'] for a in data['assets']))

    def test_capture_fixture_evidence_requires_matching_manifest_hash(self):
        capture_path = 'docs/validacao/capturas/continuidade/joice_previa_saude_maior.png'
        capture = self.repo / capture_path
        capture.parent.mkdir(parents=True)
        capture.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        manifest = self.repo / 'docs/validacao/capturas-continuidade.json'
        manifest.write_text(json.dumps({'capturas': [{'arquivo': capture_path,
            'ciclo': 'ciclo12', 'sha256': hashlib.sha256(capture.read_bytes()).hexdigest()}]}), encoding='utf-8')
        self.command('add', 'docs/validacao')
        entry = catalog.build_data(self.repo)['captures'][0]
        self.assertEqual('fixture', entry['evidenceType'])
        self.assertEqual('ciclo12', entry['validationCycle'])
        capture.write_bytes(capture.read_bytes() + b'alterado')
        entry = catalog.build_data(self.repo)['captures'][0]
        self.assertNotIn('evidenceType', entry)
        self.assertNotIn('validationCycle', entry)

    def test_character_folder_outfits_group_physical_expressions_without_alias_inflation(self):
        folder = self.repo / 'game/images/characters/st_npc_joana'
        folder.mkdir(parents=True)
        for expression in ('neutral', 'thinking', 'retorno_neutral', 'retorno_thinking', 'retorno_positive'):
            (folder / (expression + '.png')).write_bytes((self.repo / 'game/images/a.png').read_bytes())
        source = self.repo / 'game/demo.rpy'
        source.write_text(source.read_text(encoding='utf-8') + '''
define NOME_ST_NPC_JOANA = _("Joana")
define st_npc_joana = Character(NOME_ST_NPC_JOANA, image="st_npc_joana")
image st_npc_joana neutral = "images/characters/st_npc_joana/neutral.png"
image st_npc_joana enthusiastic = "images/characters/st_npc_joana/neutral.png"
image st_npc_joana thinking = "images/characters/st_npc_joana/thinking.png"
image st_npc_joana retorno_neutral = "images/characters/st_npc_joana/retorno_neutral.png"
image st_npc_joana retorno_thinking = "images/characters/st_npc_joana/retorno_thinking.png"
image st_npc_joana retorno_positive = "images/characters/st_npc_joana/retorno_positive.png"
''', encoding='utf-8')
        story = self.repo / 'game/story/rota_startup/encontro.rpy'
        story.parent.mkdir(parents=True)
        story.write_text('label encontro:\n    show st_npc_joana retorno_thinking\n    st_npc_joana "Vamos conferir."\n    return\n', encoding='utf-8')
        self.command('add', 'game')
        data = catalog.build_data(self.repo)
        character = next(c for c in data['characters'] if c['id'] == 'st_npc_joana')
        self.assertEqual('Joana', character['name'])
        self.assertNotEqual('NPC', character['role'])
        self.assertIn('leitor de tela', character['description'])
        self.assertEqual(3, len(character['outfitAssetIds']))
        original, additional = sorted(character['wardrobes'], key=lambda w: w['additional'])
        self.assertEqual(['neutral', 'thinking'], original['expressions'])
        self.assertEqual(['neutral', 'positive', 'thinking'], additional['expressions'])
        self.assertEqual(3, len(additional['assetIds']))
        self.assertEqual(1, additional['drawingCount'])
        self.assertEqual('retorno', additional['id'])
        self.assertEqual(['game/story/rota_startup/encontro.rpy'], additional['scenePaths'])
        self.assertEqual([], additional['captureIds'])
        capture_path = 'docs/validacao/capturas/continuidade/npc_st_npc_joana_retorno_thinking_dia.png'
        capture = self.repo / capture_path
        capture.parent.mkdir(parents=True)
        capture.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        self.command('add', capture_path)
        character = next(c for c in catalog.build_data(self.repo)['characters'] if c['id'] == 'st_npc_joana')
        original, additional = sorted(character['wardrobes'], key=lambda w: w['additional'])
        self.assertEqual([], original['captureIds'])
        self.assertEqual([capture_path], additional['captureIds'])

    def test_archived_file_and_reused_art_keep_origin_visible(self):
        original = self.repo / 'game/images/a.png'
        archived = self.repo / 'game/images/backups/painel_old.png'
        archived.parent.mkdir()
        archived.write_bytes(original.read_bytes())
        self.command('add', 'game/images/backups/painel_old.png')
        data = catalog.build_data(self.repo)
        backup = next(a for a in data['assets'] if a['path'].endswith('painel_old.png'))
        self.assertTrue(backup['archive'])
        self.assertEqual(['game/images/a.png'], backup['sameContentAssetIds'])
        self.assertEqual('Arquivo preservado de versão anterior', backup['origin'])

    def test_outfit_file_keeps_character_owner_before_alias_is_added(self):
        folder = self.repo / 'game/images/evolucao/figurinos'
        folder.mkdir(parents=True)
        image = folder / 'st_npc_joana_retorno_thinking.png'
        image.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        source = self.repo / 'game/demo.rpy'
        source.write_text(source.read_text(encoding='utf-8') + '\ndefine st_npc_joana = Character("Joana")\n', encoding='utf-8')
        self.command('add', 'game')
        character = catalog.build_data(self.repo)['characters'][0]
        self.assertEqual(['game/images/evolucao/figurinos/st_npc_joana_retorno_thinking.png'], character['outfitAssetIds'])
        self.assertEqual('retorno', character['wardrobes'][0]['id'])
        self.assertEqual([], character['wardrobes'][0]['scenePaths'])
        base = folder / 'st_npc_joana_base_positive.png'
        base.write_bytes(image.read_bytes())
        self.command('add', 'game')
        character = catalog.build_data(self.repo)['characters'][0]
        self.assertEqual(1, len(character['outfitAssetIds']))
        self.assertEqual({'original', 'retorno'}, {w['id'] for w in character['wardrobes']})

    def test_joice_shared_routine_and_wardrobes_are_read_without_execution(self):
        source = self.repo / 'game/data/joice.rpy'
        source.parent.mkdir(parents=True)
        source.write_text('''define NOME_JOICE = _("Joice")
define joice = Character(NOME_JOICE, image="joice")
init 4 python:
    MAPA_LUGARES = {}
    MAPA_LUGARES["casa_joice"] = {"nome": "Casa da Joice", "bairro": "laranjeiras", "ancora": (420, 1030), "largura": 190}
    ROUTES = {"saude": {"contacts_order": [], "intermissoes": {1: {"agenda": {}, "atividade": {}}}}, "startup": {"contacts_order": [], "intermissoes": {1: {"agenda": {}, "atividade": {}}}}, "corporativo": {"contacts_order": [], "intermissoes": {1: {"agenda": {}, "atividade": {}}}}}
    JOICE_ROTINA = {1: {"poi": "joice_campus", "roupa": "campus", "tema": "rascunhos"}}
    JOICE_POIS = [{"id": "joice_campus", "nome": "Mesa", "lugar": "predio_projeto"}, {"id": "joice_casa", "nome": "Casa", "lugar": "casa_joice"}]
init 5 python:
    JOICE_ATRIBUTOS = tuple(roupa + "_" + estado
        for roupa in ("campus", "casa", "passeio", "chuva", "celebracao")
        for estado in ("neutral", "thinking", "positive")) + ("campus_caring", "campus_laugh", "portrait")
    for _joice_attr in JOICE_ATRIBUTOS:
        _joice_path = "images/characters/joice/%s.png" % _joice_attr
        renpy.image(("joice", _joice_attr), _joice_path)
    for _joice_luz in ("dia", "tarde", "noite", "chuva"):
        _joice_path = "images/evolucao/joice/casa_%s.png" % _joice_luz
        renpy.image(("bg", "joice_casa_" + _joice_luz), _joice_path)
''', encoding='utf-8')
        folder = self.repo / 'game/images/characters/joice'
        folder.mkdir(parents=True)
        attrs = [roupa + '_' + state for roupa in ('campus', 'casa', 'passeio', 'chuva', 'celebracao') for state in ('neutral', 'thinking', 'positive')]
        for attr in attrs + ['campus_caring', 'campus_laugh', 'portrait']:
            (folder / (attr + '.png')).write_bytes((self.repo / 'game/images/a.png').read_bytes())
        home = self.repo / 'game/images/evolucao/joice'
        home.mkdir(parents=True)
        (home / 'amostras_tecido.png').write_bytes((self.repo / 'game/images/a.png').read_bytes())
        for light in ('dia', 'tarde', 'noite', 'chuva'):
            (home / ('casa_' + light + '.png')).write_bytes((self.repo / 'game/images/a.png').read_bytes())
        with source.open('a', encoding='utf-8') as stream:
            for attr in attrs + ['campus_caring', 'campus_laugh', 'portrait']:
                stream.write('\nimage joice ' + attr + ' = "images/characters/joice/' + attr + '.png"\n')
            for light in ('dia', 'tarde', 'noite', 'chuva'):
                stream.write('\nimage bg joice_casa_' + light + ' = "images/evolucao/joice/casa_' + light + '.png"\n')
        (self.repo / 'game/data/universidade.rpy').write_text('''init 5 python:
    UNIVERSIDADE_TEMAS = {"hierarquia": {"titulo": "Hierarquia", "nota": "Observar a tarefa"}, "criterio": {"titulo": "Critério", "nota": "Comparar"}, "capacidade": {"titulo": "Capacidade", "nota": "Cabe?"}}
    UNIVERSIDADE_APOIO = {"saude": "Ficha", "startup": "Total", "corporativo": "Chamado"}
''', encoding='utf-8')
        self.command('add', 'game')
        data = catalog.build_data(self.repo)
        joice = next(c for c in data['characters'] if c['id'] == 'joice')
        self.assertEqual(['saude', 'startup', 'corporativo'], joice['route'])
        self.assertEqual(18, len(joice['assetIds']))
        self.assertEqual(5, len(joice['wardrobes']))
        self.assertEqual(12, len(joice['outfitAssetIds']))
        campus = next(w for w in joice['wardrobes'] if w['id'] == 'campus')
        self.assertEqual(['caring', 'laugh', 'neutral', 'positive', 'thinking'], campus['expressions'])
        self.assertFalse(campus['additional'])
        self.assertEqual(4, sum(a['category'] == 'background' for a in data['assets']))
        swatches = next(a for a in data['assets'] if a['path'].endswith('/joice/amostras_tecido.png'))
        self.assertEqual('object', swatches['category'])
        self.assertEqual([], swatches['characterIds'])
        self.assertIn('joice casa_thinking', {a['id'] for a in data['aliases']})
        for route in ('saude', 'startup', 'corporativo'):
            self.assertIn('joice', data['routes'][route]['contacts_order'])
            self.assertEqual(2, len([p for p in data['maps']['pois'] if p['route'] == route]))
            week = next(w for w in data['maps']['weeks'] if w['route'] == route)
            self.assertEqual(['joice'], week['agenda']['joice_campus'])
        self.assertEqual(1, len(data['companion']['routine']))
        self.assertEqual(3, len(data['education']['themes']))
        self.assertEqual('Ficha', data['education']['applications']['saude'])

    def test_dynamic_code_is_not_executed(self):
        marker = self.repo / "should-not-exist"
        script = self.repo / "game/demo.rpy"
        script.write_text(script.read_text(encoding="utf-8") + '\ninit python:\n    EVIL = __import__("pathlib").Path(' + repr(str(marker)) + ').touch()\n', encoding="utf-8")
        catalog.build_data(self.repo)
        self.assertFalse(marker.exists())

    def test_contact_media_reference_does_not_publish_service_fields(self):
        source = self.repo / 'game/demo.rpy'
        source.write_text(source.read_text(encoding='utf-8') + '\ninit python:\n    FRIEND = {"portrait": "images/a.png", "assistant_id": "asst_private_fixture"}\n', encoding='utf-8')
        serialized = catalog.serialize(catalog.build_data(self.repo))
        self.assertNotIn('assistant_id', serialized)
        self.assertNotIn('asst_private_fixture', serialized)

    def test_harmonization_keeps_outfit_and_portrait_separate_without_inventing_use(self):
        paths = ['game/images/characters/st_qualidade/neutral.png',
                 'game/images/evolucao/figurinos/lorena_pesquisa_neutral.png',
                 'game/images/evolucao/harmonizacao/lorena_original_neutral.png',
                 'game/images/evolucao/harmonizacao/lorena_pesquisa_positive.png',
                 'game/images/evolucao/harmonizacao/lorena_portrait.png',
                 'game/images/evolucao/harmonizacao/bia_base_positive.png',
                 'game/images/evolucao/harmonizacao/bia_retorno_neutral.png']
        for path in paths:
            p = self.repo / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes((self.repo / 'game/images/a.png').read_bytes())
        source = self.repo / 'game/demo.rpy'
        source.write_text(source.read_text(encoding='utf-8') + '''
define st_qualidade = Character("Lorena")
define st_estudante = Character("Bia")
image st_qualidade neutral = "images/characters/st_qualidade/neutral.png"
image st_qualidade pesquisa_positive = "images/evolucao/harmonizacao/lorena_pesquisa_positive.png"
init python:
    AMIGOS_DATA = {"st_qualidade": {"portrait": "images/evolucao/harmonizacao/lorena_portrait.png"}}
''', encoding='utf-8')
        self.command('add', 'game')
        data = catalog.build_data(self.repo)
        characters = {c['id']: c for c in data['characters']}
        lorena = characters['st_qualidade']
        self.assertEqual({'original', 'pesquisa'}, {w['id'] for w in lorena['wardrobes']})
        self.assertEqual(5, len(lorena['assetIds']))
        self.assertEqual('game/images/evolucao/harmonizacao/lorena_portrait.png', lorena['portraitAssetId'])
        self.assertFalse(any('portrait' in p for w in lorena['wardrobes'] for p in w['assetIds']))
        pesquisa = next(w for w in lorena['wardrobes'] if w['id'] == 'pesquisa')
        self.assertEqual(['neutral', 'positive'], pesquisa['expressions'])
        self.assertEqual([], pesquisa['scenePaths'])
        bia = characters['st_estudante']
        self.assertEqual({'original', 'retorno'}, {w['id'] for w in bia['wardrobes']})
        self.assertEqual(1, len(bia['outfitAssetIds']))
        self.assertTrue(all(a['category'] == 'sprite' for a in data['assets'] if '/harmonizacao/' in a['path']))

    def test_named_legacy_costumes_remain_additional_after_alias_changes(self):
        for path in ('game/images/evolucao/figurinos/emily_campo_neutral.png',
                     'game/images/evolucao/figurinos/jorge_arquivo_thinking.png'):
            self.assertTrue(catalog.is_additional_outfit(path))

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
