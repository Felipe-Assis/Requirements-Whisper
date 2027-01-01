"""Confere sentinelas estáticas do catálogo, sem importar ou executar Ren'Py.

Não substitui lint, testes do motor, disponibilidade da API ou playtest. O
contrato registra a referência histórica, mas não impede novos commits.
"""

import argparse
import ast
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tokenize


CONTRACT = "docs/catalogo/preservation-contract.json"


def _path(repo, relative):
    target = (repo / relative).resolve()
    if not target.is_relative_to(repo.resolve()):
        raise ValueError("Caminho fora do repositório.")
    return target


def _sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _active(text):
    # Comentários de linha inteira não podem satisfazer uma sentinela. Esta
    # filtragem não pretende interpretar o fluxo de execução do Ren'Py.
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))


def _scope(text, header):
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(header)), None)
    if start is None:
        return ""
    end = start + 1
    indent = len(lines[start]) - len(lines[start].lstrip())
    while end < len(lines):
        line = lines[end]
        if line.strip() and not line.lstrip().startswith("#") and len(line) - len(line.lstrip()) <= indent:
            break
        end += 1
    return "\n".join(lines[start:end])


def _python_assignments(text):
    """Lê apenas AST dos blocos init python; nunca usa eval/exec/import."""
    lines = text.splitlines()
    assignments = {}
    for i, line in enumerate(lines):
        if not re.fullmatch(r"init(?: -?\d+)? python:\s*", line):
            continue
        block = []
        for child in lines[i + 1:]:
            if child.strip() and not child.startswith((" ", "\t", "#")):
                break
            block.append(child[4:] if child.startswith("    ") else child)
        for node in ast.parse("\n".join(block)).body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    assignments[_target(target)] = node.value
    return assignments


def _target(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Subscript):
        return _target(node.value) + "/" + str(ast.literal_eval(node.slice))
    return ""


def _literal_members(node):
    if isinstance(node, ast.Dict):
        return [str(ast.literal_eval(k)) for k in node.keys]
    if isinstance(node, (ast.List, ast.Tuple)):
        values = []
        for value in node.elts:
            if isinstance(value, ast.Dict):
                fields = {ast.literal_eval(k): v for k, v in zip(value.keys, value.values)}
                values.append(str(ast.literal_eval(fields["id"])))
            else:
                values.append(str(ast.literal_eval(value)))
        return values
    raise ValueError("A declaração precisa continuar sendo uma lista ou dicionário literal.")


def _manifest_references(value):
    if isinstance(value, dict):
        if isinstance(value.get("path"), str) and value.get("sha256"):
            yield value["path"], value["sha256"]
        for child in value.values():
            yield from _manifest_references(child)
    elif isinstance(value, list):
        for child in value:
            yield from _manifest_references(child)


def _file_references(value):
    if isinstance(value, str):
        if value.startswith(("images/", "audio/", "game/")) and Path(value).suffix.lower() in {".png", ".ogg", ".mp3", ".rpy"}:
            yield value if value.startswith("game/") else "game/" + value
    elif isinstance(value, dict):
        for child in value.values():
            yield from _file_references(child)
    elif isinstance(value, list):
        for child in value:
            yield from _file_references(child)


def _line_code(line):
    """Remove comentário inline; a segunda visão também oculta strings."""
    masked = list(line)
    end = len(line)
    try:
        for token in tokenize.generate_tokens(io.StringIO(line).readline):
            if token.type == tokenize.COMMENT:
                end = token.start[1]
                break
            if token.type == tokenize.STRING:
                masked[token.start[1]:token.end[1]] = " " * (token.end[1] - token.start[1])
    except (tokenize.TokenError, IndentationError):
        # Linhas Ren'Py podem deixar parênteses abertos; não as executamos.
        pass
    return line[:end].rstrip(), "".join(masked[:end]).rstrip()


def _source_file_references(text):
    lines = [_line_code(line) for line in _active(text).splitlines()]
    code = "\n".join(masked for _, masked in lines)
    # Único template nomeado contratado: sem seguir variáveis arbitrárias.
    emote_uses = [code[match.end():].split("\n", 1)[0].lstrip()
                  for match in re.finditer(r"\bVN_EMOTE_ARTE\b", code)]
    emote_consumer = (
        len(re.findall(r"(?m)^\s*VN_EMOTE_ARTE\s*=", code)) == 1
        and any(re.match(r"\.format\s*\(", use) for use in emote_uses)
        and all(re.match(r"\.format\s*\(|=(?!=)", use) for use in emote_uses)
    )
    references = set()
    for line, _ in lines:
        for match in re.finditer(r'''["']((?:images|audio)/[^"'\n]+\.(?:png|webp|ogg|mp3))["']''', line):
            path = match[1]
            suffix = line[match.end():].lstrip()
            if re.search(r"\{[^{}]*\}", path) and re.match(r"\.format\s*\(", suffix):
                continue
            if "%" in path and suffix.startswith("%"):
                continue
            if (path == "images/evolucao/jogabilidade/emotes/{}.png"
                    and re.fullmatch(r"\s*VN_EMOTE_ARTE\s*=\s*", line[:match.start()])
                    and emote_consumer):
                continue
            # Sem uso explícito de formatação, inclusive %c em "completo",
            # o caminho continua verificável. Ambiguidade não concede PASS.
            references.add("game/" + path)
    return references


def _contact_tile_valid(text):
    """Reconhece o tile conhecido: bindings únicos, guardas e ação simples."""
    expected = {
        "_contato": ast.dump(ast.parse('_contato = getattr(store, "contato_" + cid)')),
        "_disponivel": ast.dump(ast.parse("_disponivel = chat_contato_disponivel(cid)")),
        "_reler": ast.dump(ast.parse("_reler = not _disponivel and bool(chat_historicos.get(cid))")),
    }
    expected_action = ast.dump(ast.parse(
        'conversar(cid) if conversar else '
        '[SetVariable("amigo_selecionado", cid), Hide("contacts_screen"), Call("chat_amigo")]',
        mode="eval",
    ).body)
    writes = {name: [] for name in expected}
    parents, active_actions = [], []
    for number, raw in enumerate(text.splitlines()):
        line, _ = _line_code(raw)
        stripped = line.strip()
        if not stripped:
            continue
        indent = len(line) - len(line.lstrip())
        while parents and indent <= parents[-1][0]:
            parents.pop()
        conditions = [(header, n) for _, header, n in parents
                      if re.match(r"(?:if|elif|else)\b", header)]
        # Uma segunda trava no botão pode impedir a releitura de quem está indisponível.
        if re.match(r"sensitive\b", stripped) and not re.fullmatch(r"sensitive\s+True", stripped):
            return False
        # Esses blocos exigiriam interpretar outro fluxo, fora deste contrato.
        if re.match(r"(?:python|for)\b", stripped):
            return False
        if stripped.startswith("$"):
            try:
                tree = ast.parse(stripped[1:].strip())
            except SyntaxError:
                return False
            for node in ast.walk(tree):
                if (isinstance(node, ast.Name) and node.id in writes
                        and isinstance(node.ctx, (ast.Store, ast.Del))):
                    writes[node.id].append((number, ast.dump(tree), conditions))
        if action_line := re.match(r"action\s+(.*)", stripped):
            try:
                action = ast.parse(action_line[1], mode="eval").body
            except SyntaxError:
                return False
            if not (isinstance(action, ast.Constant) and action.value is None):
                if (ast.dump(action) != expected_action
                        or [header for header, _ in conditions] != ["if _contato:", "if _disponivel or _reler:"]):
                    return False
                active_actions.append((number, conditions))
        if stripped.endswith(":"):
            parents.append((indent, stripped, number))
    if len(active_actions) != 1 or any(len(bindings) != 1 for bindings in writes.values()):
        return False
    if any(writes[name][0][1] != assignment for name, assignment in expected.items()):
        return False
    contact, available, reread = (bindings[0] for bindings in writes.values())
    number, guards = active_actions[0]
    return (
        contact[0] < guards[0][1] < available[0] < reread[0] < guards[1][1] < number
        and not contact[2] and available[2] == reread[2] == [guards[0]]
    )


def _code_lines(text):
    return [code for line in text.splitlines() if (code := _line_code(line)[0]).strip()]


def _known_label(text, label, body):
    # Forma finita dos dois adaptadores atuais; outra estrutura exige revisão.
    return _code_lines(_scope(text, "label " + label + ":"))[1:] == body.splitlines()


def _ui_action(text, widget_id, expected, guards, sensivel=None):
    """Associa ID e action ao mesmo botão, sob as guardas conhecidas.
    widget_id é o nome do botão ou, entre parênteses, a expressão que o monta."""
    ident = "id " + (widget_id if widget_id.startswith("(") else '"' + widget_id + '"')
    parents, matches = [], []
    expected = ast.dump(ast.parse(expected, mode="eval").body)
    for line in _code_lines(text):
        indent, code = len(line) - len(line.lstrip()), line.strip()
        while parents and parents[-1][0] >= indent:
            parents.pop()
        if code == ident:
            if not parents or not parents[-1][1].startswith(("textbutton ", "imagebutton:")):
                return False
            header = parents[-1]
            block = _scope(text, " " * header[0] + header[1])
            actions = [s for s in _code_lines(block) if s.strip().startswith("action ")]
            ids = [s for s in _code_lines(block) if s.strip().startswith("id ")]
            sensitive = [s.strip() for s in _code_lines(block) if re.match(r"\s*sensitive\b", s)]
            # Sem condição própria, vale a ausência ou um True literal. Com ela, só a condição exata.
            sensitive = [re.sub(r"^sensitive\s+", "", s) for s in sensitive]
            if sensitive != [sensivel] and (sensivel or sensitive not in ([], ["True"])):
                return False
            conditions = [s for _, s in parents if re.match(r"(?:if|elif|else)\b", s)]
            if len(actions) != 1 or len(ids) != 1 or conditions not in guards:
                return False
            action = actions[0]
            if len(action) - len(action.lstrip()) != indent:
                return False
            try:
                matches.append(ast.dump(ast.parse(action.strip()[7:], mode="eval").body) == expected)
            except SyntaxError:
                return False
        if code.endswith(":"):
            parents.append((indent, code))
    return matches == [True]


INTRO_CENA = "label scene_1_quarto:"
INTRO_CAMINHOS = ("label abertura_atalho:", "label abertura_manha:")


def _intro_text(source):
    """A introdução inteira: o trecho comum e os dois caminhos que ele chama."""
    return "\n".join(_scope(source, header) for header in (INTRO_CENA,) + INTRO_CAMINHOS)


def _item(name):
    return '    $ add_to_inventory("' + name + '")'


def _intro_path_valid(lines):
    """Cada caminho entrega os quatro itens uma vez, sem condição, e só sai no fim."""
    exits = [line for line in lines if re.match(r"\s*(?:return|jump)\b", line)]
    return (exits == ["    return"] and lines[-1] == "    return"
            and all(lines.count(_item(name)) == 1 for name in ("notebook", "celular", "bloco_de_notas", "caneta")))


def _intro_portal_valid(source, portal):
    lines = _code_lines(_scope(source, INTRO_CENA))
    if not all(_intro_path_valid(_code_lines(_scope(source, header))) for header in INTRO_CAMINHOS):
        return False
    # O trecho comum, na ordem: escolha do caminho, mochila na tela, currículo, portal, convite, itens e saída.
    steps = [
        "    if abertura_direto:",
        "        call abertura_atalho from _abertura_atalho",
        "    else:",
        "        call abertura_manha from _abertura_manha",
        "    show screen inventory_button",
        "    call curriculo_preencher from _scene_1_curriculo",
        "    call portal_vagas_candidatura from _scene_1_portal_vagas",
        "    call convite_candidatura from _scene_1_convite",
        _item("mochila"),
        _item("garrafinha"),
        "    jump scene_2_escritorio",
    ]
    if any(step not in lines for step in steps):
        return False
    # "else:" também fecha a escolha da vaga; os outros passos só aparecem uma vez.
    if any(lines.count(step) != 1 for step in steps if step != "    else:"):
        return False
    start = lines.index(steps[0])
    order = [lines.index(step) for step in steps[4:]]
    if lines[start:start + 4] != steps[:4] or order != sorted(order) or order[0] < start + 4:
        return False
    if [line for line in lines if re.match(r"\s*(?:return|jump)\b", line)] != [steps[-1]]:
        return False
    if re.search(r"\bchosen_job\s*=", "\n".join(_line_code(line)[1] for line in _code_lines(_intro_text(source)))):
        return False
    if not _known_label(portal, "curriculo_preencher", '''    call screen curriculo_inicial
    $ renpy.dynamic("curriculo_dados")
    $ curriculo_dados = _return
    if isinstance(curriculo_dados, dict) and curriculo_dados.get("genero") in CURRICULO_GENEROS + ("",):
        $ player_name = curriculo_dados["nome"]
        $ player_gender = curriculo_dados["genero"]
    else:
        call scene_1_quarto_curriculo_legado from _scene_1_curriculo_legado
    return''') or not _known_label(portal, "portal_vagas_candidatura", '''    call screen portal_vagas
    $ renpy.dynamic("portal_vaga_escolhida")
    $ portal_vaga_escolhida = _return
    $ portal_rascunho = ""
    if portal_vaga_escolhida in ("saude", "startup", "corporativo"):
        $ chosen_job = portal_vaga_escolhida
        $ inventario_feedback("confirmacao", "ui_confirm", 1)
        return portal_vaga_escolhida
    return None'''):
        return False
    screen = _scope(portal, "screen portal_vagas():")
    confirm = _scope(portal, "screen portal_confirmacao(rota):")
    # Não há Return em atalhos, botões vizinhos ou chamadas embrulhadas no portal.
    masked = "\n".join(_line_code(line)[1] for line in _code_lines(screen))
    if re.search(r"\b(?:Return|SetVariable|Function)\s*\(|\bchosen_job\s*=", masked):
        return False
    masked = "\n".join(_line_code(line)[1] for line in _code_lines(confirm))
    # O motivo só muda pelas seis respostas: uma escrita a mais ligaria o Enviar sem pergunta.
    choices = next((line for line in _code_lines(confirm) if line.strip() == "for m in MOTIVOS_ESTAGIO:"), None)
    # A resposta pode levar junto o som da digitação, e mais nada.
    choice = [('("portal_motivo_" + m[0])', action, [[]]) for action in (
        'SetVariable("motivo_estagio", m[0])',
        '[SetVariable("motivo_estagio", m[0]), Function(rw_audio_sfx, "typing_application", 1.0)]')]
    if (choices is None or not any(_ui_action(confirm, *c) and _ui_action(_scope(confirm, choices), *c) for c in choice)
            or len(re.findall(r"\bSetVariable\s*\(", masked)) != 1 or re.search(r"\bmotivo_estagio\s*=(?!=)", masked)):
        return False
    return (len(re.findall(r"\bReturn\s*\(", masked)) == 1
            and _ui_action(screen, "portal_candidatar", 'Show("portal_confirmacao", rota=vaga["id"])', [["else:"], ['if vista == "detalhe":']])
            and _ui_action(confirm, "portal_confirmar", '[Hide("portal_confirmacao"), Return(rota)]', [[]],
                           # O formulário só vai depois da pergunta do motivo respondida.
                           sensivel="bool(motivo_estagio)"))


def _inventory_hover_valid(screen, provider):
    body = _scope(provider, "    def mochila_hover_imagem():")
    try:
        actual = ast.parse("\n".join(line[4:] for line in body.splitlines()))
        expected = ast.parse('''def mochila_hover_imagem():
    if mochila_estado() == "completa":
        return "item mochila_aberta_completa_idle"
    return "item mochila_aberta_vazia_idle"''')
    except (SyntaxError, IndentationError):
        return False
    buttons = [line for line in _code_lines(screen) if line.strip() == "imagebutton:"]
    button = _scope(screen, "        imagebutton:")
    hovers = [line.strip() for line in _code_lines(button) if line.strip().startswith("hover ")]
    return (ast.dump(actual) == ast.dump(expected) and len(buttons) == 1
            and hovers == ["hover mochila_hover_imagem()"]
            and _ui_action(screen, "hud_mochila", '[Function(hud_dica_mochila, False), ShowMenu("inventory_screen")]', [["if inventory_enabled:"]]))


def check_repository(repo):
    repo = Path(repo).resolve()
    findings = []
    checked = 0

    def finding(code, path, message, severity="error"):
        findings.append({"code": code, "path": path, "severity": severity, "message": message})

    try:
        contract = json.loads(_path(repo, CONTRACT).read_text(encoding="utf-8-sig"))
        if contract.get("schema_version") != 1:
            raise ValueError("Versão de contrato não suportada.")
    except (OSError, ValueError) as error:
        return {"status": "FAIL", "scope": "static_only", "error_count": 1, "drift_count": 0, "checks": 0, "findings": [{"code": "contract.invalid", "path": CONTRACT, "severity": "error", "message": "Contrato ausente ou inválido: " + type(error).__name__}]}

    texts = {}
    for relative in contract["source_files"]:
        try:
            texts[relative] = _active(_path(repo, relative).read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            finding("source.missing", relative, "Fonte necessária ausente ou ilegível.")

    reviewed_sources = {}
    source_reviews = contract.get("reviewed_source_changes", {})
    asset_reviews = contract.get("reviewed_asset_changes", {})
    if not isinstance(asset_reviews, dict):
        finding("contract.review_invalid", CONTRACT, "As revisões de arte precisam ser um objeto por caminho.")
        asset_reviews = {}
    if not isinstance(source_reviews, dict):
        finding("contract.review_invalid", CONTRACT, "As revisões de fonte precisam ser um objeto por caminho.")
        source_reviews = {}
    for relative, review in {**source_reviews, **asset_reviews}.items():
        checked += 1
        try:
            allowed = contract["assets"] if relative in asset_reviews else contract["source_files"]
            if relative not in allowed or not isinstance(review, dict):
                raise ValueError("Fonte fora do contrato.")
            for field in ("original_sha256", "reviewed_sha256"):
                if not isinstance(review.get(field), str) or not re.fullmatch(r"[0-9a-f]{64}", review[field]):
                    raise ValueError("Hash inválido.")
            if review["original_sha256"] == review["reviewed_sha256"]:
                raise ValueError("A revisão precisa registrar uma mudança.")
            if relative in asset_reviews and review["original_sha256"] != contract["assets"][relative]:
                raise ValueError("O hash original da arte deve corresponder ao contrato histórico.")
            if not isinstance(review.get("justification"), str) or not review["justification"].strip():
                raise ValueError("Justificativa ausente.")
            document = review.get("review_document")
            if not isinstance(document, str) or not document.startswith("docs/") or not _path(repo, document).is_file():
                raise ValueError("Documento de revisão ausente.")
            reviewed_sources[relative] = review
            if review.get("evidence"):
                evidence_texts = []
                for evidence in review["evidence"]:
                    evidence_path = _path(repo, evidence["path"])
                    if _sha(evidence_path) != evidence["sha256"]:
                        raise ValueError("Evidência mudou desde a revisão.")
                    evidence_texts.append(evidence_path.read_text(encoding="utf-8-sig"))
                if not any(review["reviewed_sha256"] in text for text in evidence_texts):
                    raise ValueError("Hash revisado ausente das evidências.")
            if review.get("preserved_original"):
                original = review["preserved_original"]
                if original["sha256"] != review["original_sha256"] or _sha(_path(repo, original["path"])) != original["sha256"]:
                    raise ValueError("Original preservado não corresponde ao contrato.")
            target = _path(repo, relative)
            expected = {review["original_sha256"], review["reviewed_sha256"]}
            matches = _sha(target) in expected
            if not matches and relative not in asset_reviews and target.suffix == ".rpy":
                # O checkout do Git pode trocar LF por CRLF sem mudar o script.
                lf = target.read_bytes().replace(b"\r\n", b"\n")
                if b"\r" not in lf:
                    matches = any(hashlib.sha256(data).hexdigest() in expected
                                  for data in (lf, lf.replace(b"\n", b"\r\n")))
            if not matches:
                finding("source.review_drift", relative, "A fonte difere tanto do original quanto da revisão registrada. Nova revisão explícita necessária.", "review")
        except (OSError, ValueError, TypeError, KeyError):
            finding("contract.review_invalid", relative, "Revisão inválida: confira a fonte, os dois hashes, a justificativa e o documento.")

    media_references = set().union(*(_source_file_references(text) for text in texts.values()))
    for relative in sorted(media_references):
        checked += 1
        try:
            present = _path(repo, relative).is_file()
        except ValueError:
            present = False
        if not present:
            finding("source.reference_missing", relative, "Mídia citada literalmente por uma fonte não existe.")

    for rule in contract["text_rules"]:
        checked += 1
        source = text = texts.get(rule["path"], "")
        if rule["id"] == "intro.inventory" and rule.get("scope") == INTRO_CENA:
            # Os itens da manhã saíram da cena para os dois caminhos que ela chama.
            text = _intro_text(text)
        elif rule.get("scope"):
            text = _scope(text, rule["scope"])
        if rule["id"] in {"contacts.flags", "intro.inventory", "inventory.hover", "chat.transient_cleanup"}:
            text = "\n".join(_line_code(line)[0] for line in text.splitlines())
        valid = all(re.search(pattern, text, re.M) for pattern in rule.get("patterns", []))
        if rule["id"] == "contacts.flags":
            valid = valid and _contact_tile_valid(text)
        elif rule["id"] == "intro.inventory":
            valid = valid and _intro_portal_valid(source, texts.get("game/scripts/mechanics/portal_vagas.rpy", ""))
        elif rule["id"] == "inventory.hover":
            valid = valid and _inventory_hover_valid(text, texts.get("game/logic/inventory.rpy", ""))
        elif rule["id"] == "chat.transient_cleanup":
            valid = valid and _code_lines(text)[1:] == [
                "        store.chat_despediu = False",
                '        store.user_input = ""',
                "        store.is_waiting = False",
                "        store.pending_response = None",
                '        store.chat_request_token = ""',
            ]
        if rule.get("first_transfer"):
            first = re.search(r"^\s*(call|jump)\s+(\w+)", text, re.M)
            valid = valid and first is not None and list(first.groups()) == rule["first_transfer"]
        if not valid:
            finding(rule["id"], rule["path"], rule["description"])

    assignments = {}
    for rule in contract["literal_rules"]:
        checked += 1
        try:
            if rule["path"] not in assignments:
                assignments[rule["path"]] = _python_assignments(texts.get(rule["path"], ""))
            members = _literal_members(assignments[rule["path"]][rule["target"]])
            valid = set(rule.get("required_members", [])).issubset(members)
            valid = valid and len(set(members)) >= rule.get("minimum_unique", 0)
        except (KeyError, SyntaxError, ValueError, TypeError):
            valid = False
        if not valid:
            finding(rule["id"], rule["path"], rule["description"])

    image_mappings = {}
    for relative in ["game/data/characters.rpy", "game/data/items.rpy"]:
        # Só o primeiro "=" separa o nome da expressão. fit= e outros argumentos não são imagens.
        declaration = r'''^image[ \t]+([^=\n]+?)[ \t]*=[ \t]*(?:Transform\(\s*)?(?:Image\(\s*)?["']([^"'\n]+)["']'''
        for tag, path in re.findall(declaration, texts.get(relative, ""), re.M):
            resolved = "game/" + path if path.startswith("images/") else "game/images/" + path
            image_mappings[tag] = resolved
            try:
                present = _path(repo, resolved).is_file()
            except ValueError:
                present = False
            if not present:
                finding("image.missing", resolved, "Imagem declarada não existe; um alias não cria arte própria.")
    for group in contract["alias_groups"]:
        checked += 1
        if any(image_mappings.get(tag) != group["path"] for tag in group["tags"]):
            finding("image.alias", "game/data/characters.rpy", "Revise os atributos de " + group["path"] + ": " + ", ".join(group["tags"]))

    hashes = {}
    for relative, expected in contract["assets"].items():
        checked += 1
        try:
            hashes[relative] = _sha(_path(repo, relative))
        except (OSError, ValueError):
            finding("asset.missing", relative, "Asset do catálogo ausente ou ilegível.")
            continue
        if hashes[relative] != expected and relative not in reviewed_sources:
            finding("asset.drift", relative, "O conteúdo mudou. Revise a documentação e o contrato; nada foi atualizado automaticamente.", "review")

    # Redirecionamentos só valem para leitura histórica. Referências do código
    # acima continuam obrigadas a existir no caminho ativo.
    archived = {}
    for old, move in contract.get("archived_references", {}).items():
        checked += 1
        try:
            manifest = _path(repo, move["manifest"])
            if _sha(manifest) != move["manifest_sha256"]:
                raise ValueError("Manifesto de arquivamento alterado.")
            entries = json.loads(manifest.read_text(encoding="utf-8"))["moves"]
            if not any(e["from"] == old and e["to"] == move["path"] and e["sha256"] == move["sha256"] for e in entries):
                raise ValueError("Movimento não documentado.")
            if _sha(_path(repo, move["path"])) != move["sha256"]:
                raise ValueError("Arquivo histórico alterado.")
            archived[old] = move
        except (OSError, ValueError, KeyError, TypeError):
            finding("contract.archive_invalid", old, "Destino histórico ou proveniência inválidos.")

    for relative, expected in contract["documents"].items():
        checked += 1
        try:
            path = _path(repo, relative)
            if _sha(path) != expected:
                finding("document.drift", relative, "Manifesto mudou. Revise a documentação e o contrato; não há aprovação automática.", "review")
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            for ref in set(_file_references(data)):
                if not _path(repo, ref).is_file() and ref not in archived:
                    finding("manifest.reference_missing", ref, "Arquivo citado no manifesto não existe.")
            for ref, digest in _manifest_references(data):
                game_ref = "game/" + ref
                if game_ref in archived:
                    if archived[game_ref]["sha256"] != digest:
                        finding("manifest.archive_drift", game_ref, "Hash histórico difere do original arquivado.")
                    continue
                actual = hashes.get(game_ref)
                if actual is None:
                    actual = _sha(_path(repo, game_ref))
                review = reviewed_sources.get(game_ref)
                if review and review["original_sha256"] != digest:
                    finding("contract.review_original", game_ref, "O hash original da revisão não corresponde ao manifesto histórico.")
                if actual != digest:
                    # A fonte continua comparada com o hash histórico; só o
                    # par documentado pode explicar uma evolução do runtime.
                    if not review:
                        finding("manifest.reference_drift", game_ref, "Hash citado pelo manifesto não corresponde ao arquivo. Revise o catálogo.", "review")
        except (OSError, ValueError, TypeError):
            finding("document.invalid", relative, "Manifesto ou arquivo citado ausente, ilegível ou inválido.")

    errors = sum(item["severity"] == "error" for item in findings)
    drift = sum(item["severity"] == "review" for item in findings)
    return {"status": "FAIL" if errors else "REVIEW" if drift else "PASS", "scope": "static_only", "baseline_commit": contract["baseline_commit"], "error_count": errors, "drift_count": drift, "checks": checked, "limitations": ["Confere declarações, referências e hashes; não demonstra execução ou acessibilidade.", "Não testa save/load no motor, a resposta da API nem a experiência de jogo."], "findings": findings}


def _git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], encoding="utf-8")


def catalog_changes(repo):
    """Mostra o saldo desde a revisão, mesmo nas fontes sem hash histórico."""
    contract = json.loads(_path(repo, CONTRACT).read_text(encoding="utf-8-sig"))
    base = contract.get("reviewed_commit") or _git(repo, "log", "-1", "--format=%H", "--", CONTRACT).strip()
    if not re.fullmatch("[0-9a-f]{40}", base):
        raise ValueError("Commit da revisão ausente ou inválido.")
    paths = set(contract["source_files"]) | set(contract["assets"]) | set(contract["documents"])
    paths.update(group["path"] for group in contract["alias_groups"])
    for source in contract["source_files"]:
        path = _path(repo, source)
        if path.is_file():
            paths.update(_source_file_references(path.read_text(encoding="utf-8-sig")))
    diff = ("diff", "--name-only", "--no-renames", "-z")
    changed = paths.intersection(_git(repo, *diff, base, "--").split("\0"))
    local = set(_git(repo, *diff, "HEAD", "--").split("\0"))
    rows = []
    for path in sorted(changed):
        commit = "sem commit" if path in local else _git(
            repo, "log", "-1", "--format=%h %s", base + "..HEAD", "--", path).strip()
        rows.append((path, commit))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Confere o catálogo offline. Verificação estática não é playtest.")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--report", type=str, help="Grava relatório JSON no caminho indicado; '-' imprime JSON no stdout.")
    mode.add_argument("--changes", action="store_true", help="Lista arquivos do catálogo alterados desde a revisão e o último commit de cada um.")
    args = parser.parse_args()
    if args.changes:
        try:
            for path, commit in catalog_changes(args.repo):
                print(f"{path}\t{commit}")
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
            parser.error(f"Não foi possível comparar com a revisão: {error}")
        return 0
    report = check_repository(args.repo)
    serialized = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report == "-":
        print(serialized, end="")
    else:
        if args.report:
            Path(args.report).write_text(serialized, encoding="utf-8")
        print(f"{report['status']}: {report['checks']} verificações estáticas; {report['error_count']} falhas; {report['drift_count']} alterações a revisar. Não é playtest.")
        for item in report["findings"]:
            print(f"{item['code']}: {item['path']}: {item['message']}")
    return 1 if report["error_count"] else 2 if report["drift_count"] else 0


if __name__ == "__main__":
    sys.exit(main())
