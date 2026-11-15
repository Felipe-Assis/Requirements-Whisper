"""Confere sentinelas estáticas do catálogo, sem importar ou executar Ren'Py.

Não substitui lint, testes do motor, disponibilidade da API ou playtest. O
contrato registra a referência histórica, mas não impede novos commits.
"""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import sys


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
    while end < len(lines):
        line = lines[end]
        if line.strip() and not line.startswith((" ", "\t", "#")):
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


def _source_file_references(text):
    # Só caminhos literais de mídia. Nomes montados em runtime continuam
    # dependendo do lint e dos testes do motor.
    paths = re.findall(r'''["']((?:images|audio)/[^"'\n]+\.(?:png|ogg|mp3))["']''', _active(text))
    template = r"\{[^{}]*\}|%(?:\([^)]+\))?[-+#0 ]*(?:\d+|\*)?(?:\.\d+)?[diouxXeEfFgGcrsa]"
    return {"game/" + path for path in paths if not re.search(template, path)}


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
            actual = _sha(_path(repo, relative))
            if actual not in (review["original_sha256"], review["reviewed_sha256"]):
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
        text = texts.get(rule["path"], "")
        if rule.get("scope"):
            text = _scope(text, rule["scope"])
        valid = all(re.search(pattern, text, re.M) for pattern in rule.get("patterns", []))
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
        for tag, path in re.findall(r'^image\s+(.+?)\s*=\s*(?:Transform\()?"([^"]+)"', texts.get(relative, ""), re.M):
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
            finding("image.alias", "game/data/characters.rpy", "Alias histórico mudou: revise e documente a arte e seus atributos.")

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


def main():
    parser = argparse.ArgumentParser(description="Confere o catálogo offline. Verificação estática não é playtest.")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--report", type=str, help="Grava relatório JSON no caminho indicado; '-' imprime JSON no stdout.")
    args = parser.parse_args()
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
