"""Regressões do verificador estático; não executa o jogo nem o backend."""

import importlib.util
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


REPO = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("catalog_check", REPO / "tools/check_catalog_preservation.py")
CHECKER = importlib.util.module_from_spec(SPEC)


class CatalogPreservationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        SPEC.loader.exec_module(CHECKER)
        cls.product_contract = json.loads((REPO / "docs/catalogo/preservation-contract.json").read_text(encoding="utf-8"))
        cls.temp_root = Path(os.environ.get(
            "RW_CATALOG_TEST_DIR", "X:/dev-tmp/Requirements-Whisper/atlas-original/preservation-tests"))
        if not Path("X:/").is_dir():
            raise RuntimeError("O X: precisa estar disponível para os temporários dos testes.")
        cls.created_temp_root = not cls.temp_root.exists()
        cls.temp_root.mkdir(parents=True, exist_ok=True)
        cls.addClassCleanup(cls.cleanup_temp_root)

    @classmethod
    def cleanup_temp_root(cls):
        if cls.created_temp_root and cls.temp_root.is_dir() and not any(cls.temp_root.iterdir()):
            cls.temp_root.rmdir()

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="case-", dir=self.temp_root)
        self.addCleanup(self.temporary.cleanup)
        self.repo = Path(self.temporary.name)
        self.create_canonical_fixture()

    def write_fixture(self, relative, data):
        path = self.repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))

    def create_canonical_fixture(self):
        # Estes bytes são sintéticos. Nenhum hash do checkout é aprovado para
        # fazer o teste passar; a checagem real continua sendo um comando à parte.
        sha = lambda data: hashlib.sha256(data).hexdigest()
        original_source = b'image bg quarto = "images/bg/quarto_manha.png"\n'
        current_source = b'image bg quarto = "images/evolucao/quarto/quarto_manha_base.png"\n'
        original_asset, current_asset = b"original sintetico", b"revisado sintetico"
        background = "game/data/backgrounds.rpy"
        active_asset = "game/images/evolucao/quarto/quarto_manha_base.png"
        original_path = "docs/arte/original-fixture.png"
        archived_path = "game/images/bg/quarto_manha.png"
        review_doc = "docs/validacao/revisao-fixture.md"
        evidence_path = "docs/validacao/evidencia-fixture.json"
        archive_manifest = "docs/arte/arquivamento-fixture.json"
        sources = {
            background: current_source,
            "game/data/characters.rpy": b"",
            "game/data/items.rpy": b"",
            "game/script.rpy": b"label start:\n    call scene_1_quarto from _scene_1_quarto\n    return\n",
            "game/story/act1_descoberta/scene_1_quarto.rpy": '''label scene_1_quarto:
    if abertura_direto:
        call abertura_atalho from _abertura_atalho
    else:
        call abertura_manha from _abertura_manha
    show screen inventory_button
    call curriculo_preencher from _scene_1_curriculo
    call portal_vagas_candidatura from _scene_1_portal_vagas
    call convite_candidatura from _scene_1_convite
    $ add_to_inventory("mochila")
    $ add_to_inventory("garrafinha")
    jump scene_2_escritorio

label abertura_atalho:
    $ add_to_inventory("notebook")
    $ add_to_inventory("celular")
    $ add_to_inventory("bloco_de_notas")
    $ add_to_inventory("caneta")
    return

label abertura_manha:
    $ add_to_inventory("celular")
    $ add_to_inventory("notebook")
    $ add_to_inventory("bloco_de_notas")
    $ add_to_inventory("caneta")
    return
''',
            "game/scripts/mechanics/portal_vagas.rpy": '''label curriculo_preencher:
    call screen curriculo_inicial
    $ renpy.dynamic("curriculo_dados")
    $ curriculo_dados = _return
    if isinstance(curriculo_dados, dict) and curriculo_dados.get("genero") in CURRICULO_GENEROS + ("",):
        $ player_name = curriculo_dados["nome"]
        $ player_gender = curriculo_dados["genero"]
    else:
        call scene_1_quarto_curriculo_legado from _scene_1_curriculo_legado
    return

label portal_vagas_candidatura:
    call screen portal_vagas
    $ renpy.dynamic("portal_vaga_escolhida")
    $ portal_vaga_escolhida = _return
    $ portal_rascunho = ""
    if portal_vaga_escolhida in ("saude", "startup", "corporativo"):
        $ chosen_job = portal_vaga_escolhida
        $ inventario_feedback("confirmacao", "ui_confirm", 1)
        return portal_vaga_escolhida
    return None

screen portal_vagas():
    if vista == "detalhe":
        textbutton _("Enviar candidatura"):
            id "portal_candidatar"
            action Show("portal_confirmacao", rota=vaga["id"])

screen portal_confirmacao(rota):
    vpgrid:
        for m in MOTIVOS_ESTAGIO:
            textbutton __(m[1]):
                id ("portal_motivo_" + m[0])
                selected (motivo_estagio == m[0])
                action SetVariable("motivo_estagio", m[0])
    textbutton _("Enviar"):
        id "portal_confirmar"
        sensitive bool(motivo_estagio)
        action [Hide("portal_confirmacao"), Return(rota)]
''',
            "game/logic/inventory.rpy": '''init python:
    def mochila_hover_imagem():
        if mochila_estado() == "completa":
            return "item mochila_aberta_completa_idle"
        return "item mochila_aberta_vazia_idle"
''',
            "game/scripts/mechanics/inventory_screen.rpy": '''screen inventory_button():
    if inventory_enabled:
        imagebutton:
            idle "item mochila_idle"
            hover mochila_hover_imagem()
            action [Function(hud_dica_mochila, False), ShowMenu("inventory_screen")]
            focus_mask "item mochila_idle"
            id "hud_mochila"
            at hud_mochila_escala
            xpos 22
            ypos (HUD_TOPO + 6)

screen inventory_tile(item_id):
    if getattr(store, "item_" + item_id):
        button:
            if item_id == "celular":
                action [Hide("inventory_screen"), Call("celular_abrir")]
            elif item_id == "notebook":
                action [Hide("inventory_screen"), Show("notebook_registros")]
''',
            "game/scripts/mechanics/celular_home.rpy": '''label celular_abrir(cel_app=None):
    while True:
        if cel_app is None:
            call screen celular_inicio
        else:
            $ _return = renpy.call_screen(cel_app_screen(cel_app), aparelho="celular")
        if isinstance(_return, tuple) and _return[0] == "conversa":
            call chat_no_aparelho(_return[1]) from celular_conversa

label chat_no_aparelho(cid):
    $ chat_abrir(cid)
    call screen chat_with_backend(char_name=papo_nome(cid))
    $ chat_fechar()
    return
''',
            "game/scripts/mechanics/contacts_screen.rpy": '''screen contact_tile(cid, conversar=None):
    $ _contato = getattr(store, "contato_" + cid)
    if _contato:
        $ _disponivel = chat_contato_disponivel(cid)
        $ _reler = not _disponivel and bool(chat_historicos.get(cid))
        button:
            if _disponivel or _reler:
                action (conversar(cid) if conversar else [SetVariable("amigo_selecionado", cid), Hide("contacts_screen"), Call("chat_amigo")])
            else:
                action None

screen contatos_lista(altura, conversar=None):
    use contact_tile(cid, conversar)

screen contacts_screen():
    use contatos_lista(858)

init python:
    def cel_conversar(cid):
        return Return(("conversa", cid))

screen app_contatos(aparelho="celular"):
    use contatos_lista(782, cel_conversar)
''',
            "game/logic/chat_contexto.rpy": '''init python:
    def chat_fechar():
        store.chat_despediu = False
        store.user_input = ""
        store.is_waiting = False
        store.pending_response = None
        store.chat_request_token = ""
''',
            "game/python/chat_backend.rpy": '''init python:
    def __reset_chat_transient():
        chat_fechar()
        chat_restaurar_historico()
    config.after_load_callbacks = config.after_load_callbacks + [__reset_chat_transient]
''',
            "game/data/intermissoes_saude.rpy": '''init python:
    ROUTES["saude"]["intermissoes"] = {
        1: {}, 2: {}, 3: {}, 4: {}, 5: {}, 6: {}, 7: {}, 8: {
        },
    }
''',
        }
        for relative, data in sources.items():
            self.write_fixture(relative, data)
        self.write_fixture(active_asset, current_asset)
        self.write_fixture(original_path, original_asset)
        metro = "game/images/bg/transicao_metro.png"
        self.write_fixture(metro, b"metro sintetico")
        self.write_fixture(review_doc, "Revisão exclusivamente sintética do teste.")
        self.write_fixture(evidence_path, json.dumps({"reviewed_sha256": sha(current_source)}))
        self.write_fixture(archive_manifest, json.dumps({"moves": [
            {"from": archived_path, "to": original_path, "sha256": sha(original_asset)}]}))
        manifests = {
            "docs/catalogo/visual-manifest.json": {"sources": [
                {"path": "data/backgrounds.rpy", "sha256": sha(original_source)},
                {"path": "images/bg/quarto_manha.png", "sha256": sha(original_asset)}]},
            "docs/catalogo/map-manifest.json": {"map": {"base": "images/bg/transicao_metro.png"}},
        }
        for relative, data in manifests.items():
            self.write_fixture(relative, json.dumps(data))
        self.original_background_sha = sha(original_source)
        rules = {"entry.intro", "intro.inventory", "inventory.hover", "inventory.phone",
                 "phone.home", "phone.chat", "contacts.flags", "contacts.paths",
                 "chat.after_load", "chat.transient_cleanup"}
        self.contract = {
            "schema_version": 1, "baseline_commit": "fixture-canonica-sem-aceite-do-produto",
            "source_files": list(sources),
            "documents": {p: sha((self.repo / p).read_bytes()) for p in manifests},
            "assets": {active_asset: sha(original_asset), metro: sha(b"metro sintetico")},
            "text_rules": [r for r in self.product_contract["text_rules"] if r["id"] in rules],
            "literal_rules": [r for r in self.product_contract["literal_rules"] if r["id"] == "intermissions.saude"],
            "alias_groups": [],
            "reviewed_source_changes": {background: {
                "original_sha256": sha(original_source), "reviewed_sha256": sha(current_source),
                "justification": "Evolução sintética.", "review_document": review_doc,
                "evidence": [{"path": evidence_path, "sha256": sha((self.repo / evidence_path).read_bytes())}]}},
            "reviewed_asset_changes": {active_asset: {
                "original_sha256": sha(original_asset), "reviewed_sha256": sha(current_asset),
                "justification": "Arte sintética.", "review_document": review_doc,
                "preserved_original": {"path": original_path, "sha256": sha(original_asset)}}},
            "archived_references": {archived_path: {
                "path": original_path, "sha256": sha(original_asset), "manifest": archive_manifest,
                "manifest_sha256": sha((self.repo / archive_manifest).read_bytes())}},
        }
        self.write_fixture("docs/catalogo/preservation-contract.json", json.dumps(self.contract))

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
            "original_sha256": original or self.original_background_sha,
            "reviewed_sha256": hashlib.sha256((self.repo / relative).read_bytes()).hexdigest(),
            "justification": "Cenários revistos com a geometria e os lugares originais.",
            "review_document": doc,
        }
        path.write_text(json.dumps(contract, ensure_ascii=False), encoding="utf-8")
        return contract["reviewed_source_changes"][relative]

    def test_reviewed_source_pair_passes_without_rewriting_history(self):
        original = (self.repo / "docs/catalogo/visual-manifest.json").read_bytes()
        path = self.repo / "game/data/backgrounds.rpy"
        path.write_bytes(path.read_bytes() + b"\n# Intentional synthetic revision.\n")
        self.assertEqual("REVIEW", CHECKER.check_repository(self.repo)["status"])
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

    def test_unresolved_templates_do_not_hide_neighboring_missing_literals(self):
        path = self.repo / "game/data/backgrounds.rpy"
        path.write_bytes(path.read_bytes() + b'''
define emote = "images/emotes/{}.png".format(tipo)
define named = "images/emotes/{tipo}.png".format(tipo=tipo)
define percent = "images/emotes/%s.png" % tipo
define numbered = "images/emotes/%02d.png" % numero
define missing = "images/vizinho-ausente.png"
define literal_percent = "images/100%.png"
define literal_word = "images/100%completo.png"  # % tipo
define unresolved = "images/sem-consumidor/%s.png"
define literal_braces = "images/{literal}.png"  # .format(tipo)
''')
        missing = {row["path"] for row in self.findings() if row["code"] == "source.reference_missing"}
        self.assertEqual({
            "game/images/vizinho-ausente.png", "game/images/100%.png",
            "game/images/100%completo.png", "game/images/sem-consumidor/%s.png",
            "game/images/{literal}.png",
        }, missing)

    def test_bound_emote_template_requires_its_real_format_consumer(self):
        path = self.repo / "game/data/backgrounds.rpy"
        original = path.read_bytes()
        template = b'\nVN_EMOTE_ARTE = "images/evolucao/jogabilidade/emotes/{}.png"\n'
        path.write_bytes(original + template + b'caminho = VN_EMOTE_ARTE.format(tipo)\n')
        self.assertNotIn("source.reference_missing", {row["code"] for row in self.findings()})
        path.write_bytes(original + template + b'text "VN_EMOTE_ARTE.format(tipo)"\n')
        self.assertIn("source.reference_missing", {row["code"] for row in self.findings()})
        path.write_bytes(original + template + b'caminho = VN_EMOTE_ARTE.format(tipo)\nbruto = VN_EMOTE_ARTE\n')
        self.assertIn("source.reference_missing", {row["code"] for row in self.findings()})

    def test_image_uses_first_argument_even_with_nested_transform(self):
        path = "game/data/items.rpy"
        self.write_fixture(path, 'image item novo = Transform(Image("items/novo.png", optimize_bounds=False), fit="contain")\n')
        self.assertEqual(["game/images/items/novo.png"], [f["path"] for f in self.findings()])
        self.write_fixture("game/images/items/novo.png", b"png")
        self.assertEqual([], self.findings())

    def test_changes_include_only_contract_paths_with_last_commit_or_local_edit(self):
        source = "game/data/items.rpy"
        asset = "game/images/bg/transicao_metro.png"
        self.contract["reviewed_commit"] = "a" * 40
        self.write_fixture(CHECKER.CONTRACT, json.dumps(self.contract))
        with patch.object(CHECKER, "_git", side_effect=[
            f"{asset}\0{source}\0outra.txt\0", f"{asset}\0", "bbbbbbbb Ajuste os itens\n",
        ]) as git:
            self.assertEqual([(source, "bbbbbbbb Ajuste os itens"), (asset, "sem commit")],
                             CHECKER.catalog_changes(self.repo))
            self.assertIn("a" * 40, git.call_args_list[0].args)
            self.assertEqual(source, git.call_args.args[-1])

    def test_contacts_reject_bypass_of_helper_or_known_contact(self):
        relative = "game/scripts/mechanics/contacts_screen.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        for old, new in (
            ('_disponivel = chat_contato_disponivel(cid)', '_disponivel = True'),
            ('_disponivel = chat_contato_disponivel(cid)',
             '_disponivel = chat_contato_disponivel(cid)\n        $ _disponivel = True'),
            ('_disponivel = chat_contato_disponivel(cid)',
             '_disponivel = chat_contato_disponivel(cid)\n        $ _disponivel, outro = True, None'),
            ('_disponivel = chat_contato_disponivel(cid)',
             '_disponivel = chat_contato_disponivel(cid)\n        $ outro = (_disponivel := True)'),
            ('_disponivel = chat_contato_disponivel(cid)',
             '_disponivel = chat_contato_disponivel(cid)\n        for\t_disponivel in [True]:\n            pass'),
            ('_disponivel = chat_contato_disponivel(cid)',
             '_disponivel = True\n        $ _ignorado = chat_contato_disponivel(cid)'),
            ('_contato = getattr(store, "contato_" + cid)', '_contato = True'),
            ('_contato = getattr(store, "contato_" + cid)',
             '_contato = getattr(store, "contato_" + cid)\n    $ _contato = True'),
            ('_contato = getattr(store, "contato_" + cid)',
             '_contato = True\n    $ _ignorado = getattr(store, "contato_" + cid)'),
            ('if _contato:', 'if True:'),
            ('if _contato:', 'if True:  # if _contato:'),
            ('if _contato:', 'if _contato:\n        pass\n    if True:'),
            ('if _disponivel or _reler:', 'if True:'),
            ('if _disponivel or _reler:', 'if True:  # if _disponivel or _reler:'),
            ('if _disponivel or _reler:', 'if _disponivel or _reler:\n                pass\n            if True:'),
            ('if _disponivel or _reler:', 'if _disponivel:'),
            ('action (conversar', 'sensitive _disponivel\n                action (conversar'),
            ('conversar(cid)', 'conversar("outro")'),
            ('if conversar else', 'if True else'),
            ('not _disponivel and bool(chat_historicos.get(cid))', 'not _disponivel'),
            ('not _disponivel and bool(chat_historicos.get(cid))',
             'not _disponivel and bool(chat_historicos.get(cid))\n        $ _reler = True'),
            ('Call("chat_amigo")', 'Jump("chat_amigo")'),
            ('Call("chat_amigo")', 'Jump("chat_amigo")  # Call("chat_amigo")'),
            ('Call("chat_amigo")', """Text('Call("chat_amigo")')"""),
            ('Call("chat_amigo")', 'If(False, Call("chat_amigo"), None)'),
            ('Call("chat_amigo")])', 'Call("chat_amigo")])\n                action\tJump("chat_amigo")'),
            ('action (conversar', 'if\tFalse:\n                    action (conversar'),
            ('SetVariable("amigo_selecionado", cid), ', ''),
        ):
            with self.subTest(bypass=new):
                self.write_fixture(relative, original.replace(old, new, 1))
                self.assertIn("contacts.flags", {row["code"] for row in self.findings()})

    def test_contacts_accept_inline_comment_and_hash_inside_string(self):
        relative = "game/scripts/mechanics/contacts_screen.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        self.write_fixture(relative, original.replace(
            'Call("chat_amigo")])', 'Call("chat_amigo")])  # retorno real'
        ).replace('        button:', '        $ _legenda = "# exemplo"\n        button:'))
        self.assertEqual([], self.findings())

    def test_reviewed_asset_future_change_requires_review(self):
        relative = next(iter(self.contract["reviewed_asset_changes"]))
        target = self.repo / relative
        original = target.read_bytes()
        target.unlink()
        target.write_bytes(original + b"unreviewed")
        report = CHECKER.check_repository(self.repo)
        self.assertIn("source.review_drift", {row["code"] for row in report["findings"]})

    def test_reviewed_source_accepts_lf_checkout_of_crlf_review(self):
        relative = "game/data/backgrounds.rpy"
        target = self.repo / relative
        original = target.read_bytes()
        reviewed = original.replace(b"\n", b"\r\n")
        review = self.contract["reviewed_source_changes"][relative]
        review["reviewed_sha256"] = hashlib.sha256(reviewed).hexdigest()
        evidence = review["evidence"][0]
        evidence_bytes = json.dumps({"reviewed_sha256": review["reviewed_sha256"]}).encode()
        evidence["sha256"] = hashlib.sha256(evidence_bytes).hexdigest()
        self.write_fixture(evidence["path"], evidence_bytes)
        self.write_fixture("docs/catalogo/preservation-contract.json", json.dumps(self.contract))

        self.assertNotEqual(original, reviewed)
        self.assertEqual([], self.findings())
        target.write_bytes(original + b"# Conteudo novo.\n")
        self.assertIn("source.review_drift", {row["code"] for row in self.findings()})

    def test_asset_review_preserves_original_contract_hash(self):
        contract = json.loads((self.repo / "docs/catalogo/preservation-contract.json").read_text(encoding="utf-8"))
        relative = next(iter(contract["reviewed_asset_changes"]))
        contract["reviewed_asset_changes"][relative]["original_sha256"] = "0" * 64
        (self.repo / "docs/catalogo/preservation-contract.json").write_text(json.dumps(contract), encoding="utf-8")
        report = CHECKER.check_repository(self.repo)
        self.assertIn("contract.review_invalid", {row["code"] for row in report["findings"]})

    def test_baseline_passes(self):
        report = CHECKER.check_repository(self.repo)
        self.assertEqual("PASS", report["status"])
        self.assertEqual([], report["findings"])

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
        target.unlink()  # Só troca o original sintético desta fixture.
        target.write_bytes(original + b"changed")
        self.assertIn("contract.review_invalid", {f["code"] for f in self.findings()})

    def test_redirected_intro_fails(self):
        self.change("game/script.rpy", "call scene_1_quarto from _scene_1_quarto", "jump scene_3_reuniao_inicial")
        self.assertIn("entry.intro", {f["code"] for f in self.findings()})

    def test_chat_cleanup_clears_legacy_fields_and_preserves_scripted_state(self):
        relative = "game/logic/chat_contexto.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        for old, new in (
            ("store.chat_despediu = False", "pass"),
            ("store.is_waiting = False", "store.is_waiting = True # store.is_waiting = False"),
            ("store.pending_response = None", "# store.pending_response = None"),
            ('store.chat_request_token = ""', 'store.chat_request_token = ""\n        store.chat_historicos.clear()'),
            ('store.chat_request_token = ""', 'store.chat_request_token = ""\n        store.chat_roteiro_progresso.clear()'),
        ):
            with self.subTest(mutation=new):
                self.write_fixture(relative, original.replace(old, new))
                self.assertIn("chat.transient_cleanup", {f["code"] for f in self.findings()})

    def test_phone_preserves_scene_and_app_paths(self):
        for screen, old, new, rule in (
            ("inventory_screen", 'focus_mask "item mochila_idle"', "focus_mask True", "inventory.hover"),
            ("inventory_screen", 'Call("celular_abrir")', 'Jump("celular_abrir")', "inventory.phone"),
            ("inventory_screen", 'Show("notebook_registros")', 'NullAction()', "inventory.phone"),
            ("contacts_screen", "use contatos_lista(858)", "pass", "contacts.paths"),
            ("contacts_screen", "contact_tile(cid, conversar)", "contact_tile(cid)", "contacts.paths"),
            ("contacts_screen", "782, cel_conversar", "782, None", "contacts.paths"),
            ("contacts_screen", 'Return(("conversa", cid))', "NullAction()", "contacts.paths"),
            ("celular_home", "call screen celular_inicio", "return", "phone.home"),
            ("celular_home", "call chat_no_aparelho", "jump chat_no_aparelho", "phone.home"),
            ("celular_home", "call screen chat_with_backend", "pass # call screen chat_with_backend", "phone.chat"),
        ):
            with self.subTest(old=old):
                relative = f"game/scripts/mechanics/{screen}.rpy"
                original = (self.repo / relative).read_text(encoding="utf-8")
                self.change(relative, old, new)
                self.assertIn(rule, {item["code"] for item in self.findings()})
                self.write_fixture(relative, original)

    def test_removed_backpack_hover_fails(self):
        self.change("game/scripts/mechanics/inventory_screen.rpy", 'hover mochila_hover_imagem()', 'hover "item mochila_idle"')
        self.assertIn("inventory.hover", {f["code"] for f in self.findings()})

    def test_intro_requires_collection_and_effective_portal_calls(self):
        self.assertEqual([], self.findings())
        relative = "game/story/act1_descoberta/scene_1_quarto.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        mutations = [(f'$ add_to_inventory("{item}")', f'# $ add_to_inventory("{item}")')
                     for item in ("notebook", "celular", "bloco_de_notas", "caneta", "mochila", "garrafinha")]
        mutations += [
            ('call curriculo_preencher from _scene_1_curriculo', '# call curriculo_preencher from _scene_1_curriculo'),
            ('call portal_vagas_candidatura from _scene_1_portal_vagas', '$ chosen_job = "saude" # call portal_vagas_candidatura from _scene_1_portal_vagas'),
            ('call portal_vagas_candidatura from _scene_1_portal_vagas', 'if False:\n        call portal_vagas_candidatura from _scene_1_portal_vagas'),
            ('call convite_candidatura from _scene_1_convite', '$ chosen_job = "startup"\n    call convite_candidatura from _scene_1_convite'),
        ]
        for old, new in mutations:
            with self.subTest(mutation=new):
                self.write_fixture(relative, original.replace(old, new))
                self.assertIn("intro.inventory", {f["code"] for f in self.findings()})

    def test_intro_checks_each_path_and_common_order(self):
        self.assertEqual([], self.findings())
        relative = "game/story/act1_descoberta/scene_1_quarto.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        common, shortcut, morning = original.split("\nlabel ")
        for path in (shortcut, morning):
            others = [part for part in (common, shortcut, morning) if part is not path]
            for item in ("notebook", "celular", "bloco_de_notas", "caneta"):
                line = f'    $ add_to_inventory("{item}")\n'
                for new in ("", "    if False:\n    " + line, "    return\n" + line):
                    with self.subTest(path=path.split(":")[0], item=item, mutation=new):
                        self.write_fixture(relative, "\nlabel ".join(others + [path.replace(line, new)]))
                        self.assertIn("intro.inventory", {f["code"] for f in self.findings()})
            with self.subTest(path=path.split(":")[0], mutation="sem o caminho"):
                self.write_fixture(relative, "\nlabel ".join(others))
                self.assertIn("intro.inventory", {f["code"] for f in self.findings()})
        backpack, bottle = ('    $ add_to_inventory("%s")\n' % item for item in ("mochila", "garrafinha"))
        invite = "    call convite_candidatura from _scene_1_convite\n"
        button = "    show screen inventory_button\n"
        for old, new in (
            ("        call abertura_atalho from _abertura_atalho", "        call abertura_manha from _abertura_atalho"),
            ("        call abertura_manha from _abertura_manha", "        pass"),
            (backpack + bottle, bottle + backpack),
            (invite + backpack, backpack + invite),
            ("    if abertura_direto:", button + "    if abertura_direto:"),
            (button, "    jump scene_2_escritorio\n" + button),
        ):
            with self.subTest(mutation=new):
                self.assertIn(old, original)
                self.write_fixture(relative, original.replace(old, new))
                self.assertIn("intro.inventory", {f["code"] for f in self.findings()})

    def test_send_requires_the_reason_answered(self):
        self.assertEqual([], self.findings())
        relative = "game/scripts/mechanics/portal_vagas.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        sensitive = "        sensitive bool(motivo_estagio)\n"
        choice = 'action SetVariable("motivo_estagio", m[0])'
        for old, new in (
            (sensitive, ""),
            (sensitive, "        sensitive True\n"),
            (sensitive, "        sensitive False\n"),
            (sensitive, "        sensitive not motivo_estagio\n"),
            (sensitive, "        sensitive bool(motivo_estagio) or True\n"),
            (sensitive, sensitive + "        sensitive True\n"),
            (choice, "action NullAction()"),
            (choice, 'action SetVariable("motivo_estagio", "")'),
            (choice, choice + "\n                sensitive False"),
            ("for m in MOTIVOS_ESTAGIO:", "for m in []:"),
            ("    vpgrid:", "    if False:"),
            ("    vpgrid:", '    on "show" action SetVariable("motivo_estagio", "casa")\n    vpgrid:'),
            ("    vpgrid:", '    $ motivo_estagio = "casa"\n    vpgrid:'),
        ):
            with self.subTest(mutation=new):
                self.assertIn(old, original)
                self.write_fixture(relative, original.replace(old, new))
                self.assertIn("intro.inventory", {f["code"] for f in self.findings()})

    def test_intro_requires_backpack_activation_at_supported_level(self):
        self.assertEqual([], self.findings())
        relative = "game/story/act1_descoberta/scene_1_quarto.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        self.write_fixture(relative, original.replace(
            "    show screen inventory_button",
            "    if False:\n        show screen inventory_button"))
        self.assertFalse(CHECKER._intro_portal_valid(
            (self.repo / relative).read_text(encoding="utf-8"),
            (self.repo / "game/scripts/mechanics/portal_vagas.rpy").read_text(encoding="utf-8")))
        self.assertIn("intro.inventory", {f["code"] for f in self.findings()})

    def test_known_buttons_reject_disabled_interaction(self):
        self.assertEqual([], self.findings())
        for relative, widget_id, finding in (
            ("game/scripts/mechanics/inventory_screen.rpy", "hud_mochila", "inventory.hover"),
            ("game/scripts/mechanics/portal_vagas.rpy", "portal_candidatar", "intro.inventory"),
            ("game/scripts/mechanics/portal_vagas.rpy", "portal_confirmar", "intro.inventory"),
        ):
            original = (self.repo / relative).read_text(encoding="utf-8")
            line = next(line for line in original.splitlines() if line.strip() == f'id "{widget_id}"')
            indent = line[:len(line) - len(line.lstrip())]
            for property_line in ("sensitive False", "sensitive\tFalse # sensitive True"):
                with self.subTest(widget=widget_id, property=property_line):
                    self.write_fixture(relative, original.replace(line, line + "\n" + indent + property_line))
                    self.assertIn(finding, {f["code"] for f in self.findings()})
            self.write_fixture(relative, original)

    def test_known_buttons_accept_enabled_literal_and_comment(self):
        self.assertEqual([], self.findings())
        for relative, widget_id in (
            ("game/scripts/mechanics/inventory_screen.rpy", "hud_mochila"),
            ("game/scripts/mechanics/portal_vagas.rpy", "portal_candidatar"),
        ):
            original = (self.repo / relative).read_text(encoding="utf-8")
            line = next(line for line in original.splitlines() if line.strip() == f'id "{widget_id}"')
            indent = line[:len(line) - len(line.lstrip())]
            with self.subTest(widget=widget_id):
                self.write_fixture(relative, original.replace(line, line + "\n" + indent + "sensitive True # sensitive False"))
                self.assertEqual([], self.findings())
            self.write_fixture(relative, original)

    def test_portal_rejects_forced_route_and_confirmation_bypasses(self):
        self.assertEqual([], self.findings())
        relative = "game/scripts/mechanics/portal_vagas.rpy"
        original = (self.repo / relative).read_text(encoding="utf-8")
        for old, new in (
            ('$ portal_vaga_escolhida = _return', '$ portal_vaga_escolhida = "saude"'),
            ('$ chosen_job = portal_vaga_escolhida', '$ chosen_job = "startup"'),
            ('if portal_vaga_escolhida in ("saude", "startup", "corporativo"):', 'if True:'),
            ('call screen portal_vagas', '# call screen portal_vagas'),
            ('call screen curriculo_inicial', '# call screen curriculo_inicial'),
            ('in CURRICULO_GENEROS + ("",):', 'in CURRICULO_GENEROS:'),
            ('action Show("portal_confirmacao", rota=vaga["id"])', 'action Return("saude") # Show("portal_confirmacao", rota=vaga["id"])'),
            ('action [Hide("portal_confirmacao"), Return(rota)]', 'action NullAction() # [Hide("portal_confirmacao"), Return(rota)]'),
            ('action [Hide("portal_confirmacao"), Return(rota)]', 'action If(False, Return(rota), NullAction())'),
            ('id "portal_confirmar"', 'id "outro"'),
            ('id "portal_confirmar"', 'id "portal_confirmar"\n        id "outro"'),
            ('if vista == "detalhe":', 'if False: # if vista == "detalhe":'),
            ('action [Hide("portal_confirmacao"), Return(rota)]', 'action [Hide("portal_confirmacao"), Return(rota)]\n        action None'),
            ('action Show("portal_confirmacao", rota=vaga["id"])', 'action Show("portal_confirmacao", rota=vaga["id"])\n    textbutton "Bypass":\n        action Return("saude")'),
        ):
            with self.subTest(mutation=new):
                self.write_fixture(relative, original.replace(old, new))
                self.assertIn("intro.inventory", {f["code"] for f in self.findings()})

    def test_hover_requires_real_provider_and_action_list(self):
        self.assertEqual([], self.findings())
        paths = ("game/logic/inventory.rpy", "game/scripts/mechanics/inventory_screen.rpy")
        originals = {p: (self.repo / p).read_text(encoding="utf-8") for p in paths}
        for relative, old, new in (
            (paths[0], 'mochila_estado() == "completa"', 'False'),
            (paths[0], 'return "item mochila_aberta_completa_idle"', 'return "item mochila_idle"'),
            (paths[0], 'return "item mochila_aberta_vazia_idle"', '# return "item mochila_aberta_vazia_idle"'),
            (paths[1], 'hover mochila_hover_imagem()', 'hover "item mochila_idle" # mochila_hover_imagem()'),
            (paths[1], 'hover mochila_hover_imagem()', 'hover mochila_hover_imagem()\n            hover "item mochila_idle"'),
            (paths[1], 'action [Function(hud_dica_mochila, False), ShowMenu("inventory_screen")]', 'action NullAction() # ShowMenu("inventory_screen")'),
            (paths[1], 'ShowMenu("inventory_screen")', 'If(False, ShowMenu("inventory_screen"), None)'),
            (paths[1], 'ShowMenu("inventory_screen")]', 'ShowMenu("inventory_screen")]\n            action None'),
            (paths[1], 'if inventory_enabled:', 'if False: # if inventory_enabled:'),
            (paths[1], 'id "hud_mochila"', 'id "hud_mochila"\n            id "ignorado"'),
        ):
            with self.subTest(mutation=new):
                for path, text in originals.items():
                    self.write_fixture(path, text)
                self.write_fixture(relative, originals[relative].replace(old, new))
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
