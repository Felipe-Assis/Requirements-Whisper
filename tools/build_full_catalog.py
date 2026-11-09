"""Gera o inventário offline do checkout atual, sem importar código do jogo.

As referências são evidências estáticas, nunca uma prova de acesso em runtime.
Somente arquivos rastreados pelo Git entram no escopo do inventário.
"""

import argparse
import ast
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from urllib.parse import quote


OUTPUT = "docs/catalogo/integral-data.js"
MEDIA_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif",
                    ".ogg", ".mp3", ".wav", ".opus", ".flac", ".mp4", ".webm", ".ogv", ".avi"}
HISTORICAL = ("docs/catalogo/visual-manifest.json", "docs/catalogo/map-manifest.json")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args]).decode("utf-8").strip()


def tracked_files(repo):
    raw = subprocess.check_output(["git", "-C", str(repo), "ls-files", "-z"])
    return sorted(set(raw.decode("utf-8").strip("\0").split("\0")))


def media_paths(paths):
    return [p for p in paths if p.startswith("game/") and Path(p).suffix.lower() in MEDIA_EXTENSIONS
            and not any(part in {"cache", "saves"} for part in Path(p).parts)]


def digest_file(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def source_file_digest(path):
    # O checkout do Git pode trocar LF por CRLF sem alterar o conteúdo lido.
    # O hash de fontes acompanha essa leitura; hashes das mídias usam os bytes.
    if path.suffix.lower() in {".rpy", ".json", ".md", ".txt"}:
        text = path.read_text(encoding="utf-8-sig")
        return hashlib.sha256(text.encode("utf-8")).hexdigest()
    return digest_file(path)


def dimensions(path):
    with path.open("rb") as stream:
        header = stream.read(32)
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return struct.unpack(">II", header[16:24])
    if header[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", header[6:10])
    # Outros formatos ficam sem dimensões, mas continuam presentes e verificáveis.
    return None, None


def local_url(path):
    return quote("../../" + path, safe="/")


def title(value):
    return re.sub(r"[_-]+", " ", Path(value).stem).strip()


def category(path):
    ext = Path(path).suffix.lower()
    if ext in {".ogg", ".mp3", ".wav", ".opus", ".flac"}:
        return "audio"
    if ext in {".mp4", ".webm", ".ogv", ".avi"}:
        return "video"
    if "/characters/" in path or "/figurinos/" in path:
        return "sprite"
    if "/mapa/" in path:
        return "map"
    if "/bg/" in path or "/interiores/" in path or re.search(r"/quarto/.*_base\.", path):
        return "background"
    if "/items/" in path or "/objetos/" in path or "/artefatos/" in path or "/artifacts/" in path or "/quarto/" in path:
        return "object"
    if "/gui/" in path or "/ui/" in path or "/produtos/" in path:
        return "ui"
    return "other"


def safe_value(node, names):
    """Subconjunto de literais e nomes; chamadas do jogo nunca são executadas."""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name) and node.id in names:
        return names[node.id]
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        values = [safe_value(item, names) for item in node.elts]
        return tuple(values) if isinstance(node, ast.Tuple) else values
    if isinstance(node, ast.Dict):
        return {safe_value(k, names): safe_value(v, names) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"_", "__"} and len(node.args) == 1:
        return safe_value(node.args[0], names)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -safe_value(node.operand, names)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return safe_value(node.left, names) + safe_value(node.right, names)
    raise ValueError("Expressão dinâmica")


def target_parts(node):
    if isinstance(node, ast.Name):
        return [node.id]
    if isinstance(node, ast.Subscript):
        return target_parts(node.value) + [ast.literal_eval(node.slice)]
    raise ValueError("Destino dinâmico")


def declarations(sources):
    pending = []
    for path, text in sources.items():
        lines = text.splitlines()
        for index, line in enumerate(lines):
            define = re.match(r"^define\s+(\w+)\s*=\s*(.*)", line)
            if define:
                try:
                    pending.append(([define[1]], ast.parse(define[2], mode="eval").body, path, index + 1))
                except SyntaxError:
                    pass
            if not re.match(r"^init(?:\s+-?\d+)?\s+python(?:\s+in\s+\w+)?:\s*$", line):
                continue
            block = []
            for child in lines[index + 1:]:
                if child.strip() and not child.startswith((" ", "\t", "#")):
                    break
                block.append(child[4:] if child.startswith("    ") else child)
            try:
                nodes = ast.parse("\n".join(block)).body
            except SyntaxError:
                continue
            for node in nodes:
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        try:
                            pending.append((target_parts(target), node.value, path, index + 1 + node.lineno))
                        except ValueError:
                            pass
    names, evidence = {}, {}
    # Resolve referências a listas declaradas em outros arquivos sem eval/exec.
    for _ in range(4):
        unresolved = []
        for parts, node, path, line in pending:
            try:
                value = safe_value(node, names)
                if len(parts) == 1:
                    names[parts[0]] = value
                else:
                    parent = names[parts[0]]
                    for key in parts[1:-1]:
                        parent = parent[key]
                    parent[parts[-1]] = value
                evidence["/".join(map(str, parts))] = {"path": path, "line": line}
            except (ValueError, KeyError, TypeError):
                unresolved.append((parts, node, path, line))
        if len(unresolved) == len(pending):
            break
        pending = unresolved
    return names, evidence


def json_safe(value):
    if isinstance(value, dict):
        # MAPA_TRAJETOS usa pares de bairros como chaves.
        return {" / ".join(k) if isinstance(k, tuple) else str(k): json_safe(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [json_safe(item) for item in value]
    return value


def route_for(path, ident=""):
    if path.endswith("/scene_1_quarto.rpy") or "/epilogue/" in path:
        return "compartilhada"
    if "startup" in path or ident.startswith("st_"):
        return "startup"
    if "corporativo" in path or ident.startswith("co_"):
        return "corporativo"
    if "/act" in path or "/saude/" in path or ident.startswith(("saude_", "developer_", "doutora_")):
        return "saude"
    return "compartilhada"


def build_data(repo):
    repo = Path(repo).resolve()
    paths = tracked_files(repo)
    rpy_paths = [p for p in paths if p.startswith("game/") and p.endswith(".rpy")]
    sources = {p: (repo / p).read_text(encoding="utf-8-sig") for p in rpy_paths}
    names, evidence = declarations(sources)
    historical = {p: json.loads((repo / p).read_text(encoding="utf-8")) for p in HISTORICAL}
    historical_characters = {c["id"]: c for c in historical[HISTORICAL[0]].get("characters", [])}
    assets = []
    asset_by_path = {}
    for path in media_paths(paths):
        file = repo / path
        width, height = dimensions(file)
        item = {"id": path, "path": path, "url": local_url(path), "category": category(path),
                "title": title(path), "bytes": file.stat().st_size, "sha256": digest_file(file),
                "width": width, "height": height, "aliases": [], "references": [],
                "characterIds": [], "variant": Path(path).stem,
                "variantType": "figurino" if "/figurinos/" in path else ("expressão ou pose" if category(path) == "sprite" else "arquivo"),
                "evidence": "arquivo rastreado; alcance em runtime não verificado"}
        assets.append(item)
        asset_by_path[path] = item

    aliases, characters, scenes, screens, transitions = [], [], [], [], []
    transition_uses = {}
    alias_by_name = {}
    for path, text in sources.items():
        for number, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            declaration = re.match(r"^(image|define|transform)\s+([\w ]+?)(?:\s*=\s*(.*)|\s*\([^)]*\)\s*:|\s*:)$", line)
            if declaration:
                kind, ident, expression = declaration.groups()
                ident = ident.strip()
                linked = []
                for literal in re.findall(r'''["']([^"']+)["']''', expression or ""):
                    candidate = literal if literal.startswith("game/") else "game/" + literal
                    if candidate in asset_by_path:
                        linked.append(candidate)
                if kind in {"image", "transform"} or linked:
                    declared_paths = [literal for literal in re.findall(r'''["']([^"']+)["']''', expression or "")
                                      if Path(literal).suffix.lower() in MEDIA_EXTENSIONS]
                    entry = {"id": ident, "kind": kind, "source": path, "line": number,
                             "assetIds": sorted(set(linked)), "description": stripped[:300],
                             "declaredPaths": declared_paths,
                             "unresolvedPaths": [p for p in declared_paths if (p if p.startswith("game/") else "game/" + p) not in asset_by_path]}
                    aliases.append(entry)
                    alias_by_name[ident] = entry
                    for linked_id in entry["assetIds"]:
                        asset_by_path[linked_id]["aliases"].append(ident)
            match = re.match(r"^define\s+(\w+)\s*=\s*Character\((.*)\)\s*(?:#.*)?$", line)
            if match:
                ident, expression = match.groups()
                try:
                    call = ast.parse("Character(" + expression + ")", mode="eval").body
                    name = safe_value(call.args[0], names) if call.args else ident
                except (ValueError, SyntaxError, IndexError):
                    name = ident
                old = historical_characters.get(ident, {})
                characters.append({"id": ident, "name": name, "role": "NPC", "route": route_for(path, ident),
                                   "assetIds": [], "source": {"path": path, "line": number},
                                   "historicalName": old.get("name"), "description": ""})
            screen = re.match(r"^screen\s+(\w+)\s*\(", line)
            if screen:
                screens.append({"id": screen[1], "source": path, "line": number})
            transition = re.match(r"^define\s+([\w.]+)\s*=\s*((?:Dissolve|Fade|CropMove|MoveTransition|ImageDissolve|Pixellate|PushMove|ComposeTransition|MultipleTransition)\(.*)", line)
            if transition:
                transitions.append({"id": transition[1], "source": path, "line": number, "description": transition[2], "kind": "definição"})
            setting = re.match(r"^define\s+(config\.[\w]*transition)\s*=\s*(.*)", line)
            if setting and not transition:
                transitions.append({"id": setting[1], "source": path, "line": number,
                                    "description": setting[2], "kind": "configuração"})
            use = re.match(r"with\s+(.+?)\s*$", stripped)
            if stripped.startswith(("scene ", "show ", "hide ")):
                use = re.search(r"\swith\s+(.+?)\s*$", stripped)
            if use and not use[1].endswith(":"):
                expression = use[1].split("#", 1)[0].strip()
                transition_uses.setdefault(expression, []).append({"path": path, "line": number, "context": stripped[:240]})

    # Literal e comando de alias são guardados separadamente como evidência.
    for path, text in sources.items():
        file_asset_ids = set()
        for number, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            linked = {}
            for literal in re.findall(r'''["']([^"']+)["']''', line):
                candidate = literal if literal.startswith("game/") else "game/" + literal
                if candidate in asset_by_path:
                    linked[candidate] = "literal"
                else:
                    alias = alias_by_name.get(literal) or alias_by_name.get("bg " + literal)
                    if alias:
                        for asset_id in alias["assetIds"]:
                            linked.setdefault(asset_id, "alias em dados")
            command = re.match(r"\s*(?:scene|show|hide|play\s+(?:music|sound|audio)|queue\s+(?:music|sound|audio))\s+(.+)", line)
            if command:
                rest = command[1]
                for ident, alias in alias_by_name.items():
                    if rest == ident or rest.startswith(ident + " ") or rest.startswith(ident + ":"):
                        for asset_id in alias["assetIds"]:
                            linked.setdefault(asset_id, "alias em comando")
            for ident in sorted(linked):
                asset_by_path[ident]["references"].append({"path": path, "line": number,
                    "context": stripped[:240], "kind": linked[ident],
                    "scope": "test" if "/tests/" in path else "source"})
            file_asset_ids.update(linked)
        if path.startswith("game/story/"):
            labels = re.findall(r"^label\s+([\w.]+)", text, re.M)
            if not labels:
                continue
            dialogue = []
            character_ids = set()
            choices = 0
            for line in text.splitlines():
                match = re.match(r'''\s*(?:(\w+)\s+)?"((?:[^"\\]|\\.)*)"\s*(.*)$''', line)
                if match:
                    speaker, words, suffix = match.groups()
                    if suffix.lstrip().startswith(":"):
                        choices += 1
                    elif not suffix.strip() or suffix.lstrip().startswith(("#", "with ")):
                        dialogue.append({"speaker": speaker or "narração", "text": words})
                        if speaker:
                            character_ids.add(speaker)
            scenes.append({"id": path, "title": title(path), "route": route_for(path), "source": path,
                           "labels": labels, "dialogueCount": len(dialogue), "choiceCount": choices,
                           "dialoguePreview": dialogue[:5], "characterIds": sorted(character_ids),
                           "assetIds": sorted(file_asset_ids)})

    routes = names.get("ROUTES", {})
    for character in characters:
        ident = character["id"]
        for route, data in routes.items():
            for field, role in (("team", "equipe"), ("stakeholders", "stakeholder")):
                if ident in data.get(field, []):
                    character["route"], character["role"] = route, role
        friend = names.get("AMIGOS_DATA", {}).get(ident, {})
        character["description"] = friend.get("desc", "")
        for asset in assets:
            if "/characters/" + ident + "/" in asset["path"] or any(a == ident or a.startswith(ident + " ") for a in asset["aliases"]):
                character["assetIds"].append(asset["id"])
                asset["characterIds"].append(ident)
        character["assetIds"].sort()
        character["outfitAssetIds"] = [a for a in character["assetIds"] if "/figurinos/" in a]

    maps = {"base": names.get("MAPA_CIDADE", {}), "neighborhoods": names.get("MAPA_BAIRROS", {}),
            "locations": [], "pois": [], "weeks": [], "journeys": [],
            "modes": names.get("MAPA_MEIOS", {}), "activityTypes": names.get("MAPA_ATIVIDADES", {}),
            "actionIcons": names.get("MAPA_ICONE_ACAO", {}), "source": "game/data/mapa_cidade.rpy",
            "transitionDurations": names.get("MAPA_TEMPO_TRANSICAO", []),
            "sameNeighborhoodMinutes": names.get("MAPA_MINUTOS_BAIRRO"),
            "placeJourneys": json_safe(names.get("MAPA_TRAJETOS_LUGAR", {}))}
    for ident, data in names.get("MAPA_LUGARES", {}).items():
        maps["locations"].append({"id": ident, **data})
    for pair, data in names.get("MAPA_TRAJETOS", {}).items():
        maps["journeys"].append({"from": pair[0], "to": pair[1], "minutes": data[0], "mode": data[1]})
    for route, data in routes.items():
        for poi in data.get("mapa", {}).get("pois", []):
            maps["pois"].append({**poi, "route": route, "source": evidence.get("ROUTES/" + route + "/mapa", {})})
        # O motor acrescenta a mesma sala às três rotas em init 4. Ler o
        # literal compartilhado mantém a fonte única, sem executar Ren'Py.
        campus = names.get("CAMPUS_POI")
        if campus and route in ("saude", "startup", "corporativo"):
            maps["pois"].append({**campus, "route": route,
                                  "source": evidence.get("CAMPUS_POI", {})})
        for week, schedule in data.get("intermissoes", {}).items():
            maps["weeks"].append({"route": route, "week": week, **schedule,
                                  "source": evidence.get("ROUTES/" + route + "/intermissoes", {})})

    for expression, uses in sorted(transition_uses.items()):
        transitions.append({"id": expression, "source": uses[0]["path"], "line": uses[0]["line"],
                            "description": "Efeito usado em comandos with; evidência estática.", "kind": "efeito",
                            "references": uses})
    for asset in assets:
        if "/interiores/" in asset["path"] and not any(a.startswith("bg ") for a in asset["aliases"]):
            asset["category"] = "object"
        if "transicao_" in asset["path"]:
            transitions.append({"id": Path(asset["path"]).stem, "source": asset["path"], "line": None,
                                "description": "Fundo de deslocamento; arquivo físico", "kind": "fundo de deslocamento", "assetIds": [asset["id"]]})
        asset["aliases"] = sorted(set(asset["aliases"]))
    documents = []
    for path in paths:
        if (path.startswith(("game/", "docs/arte/", "docs/design/", "docs/rotas/", "docs/pesquisa/", "docs/validacao/"))
                and Path(path).suffix.lower() in {".md", ".txt", ".json"} and (repo / path).is_file()):
            documents.append({"id": path, "title": title(path), "path": path, "url": local_url(path),
                              "kind": Path(path).suffix[1:], "bytes": (repo / path).stat().st_size})
    captures = [{"id": p, "title": title(p), "path": p, "url": local_url(p), "kind": "capture"}
                for p in paths if p.startswith("docs/catalogo/capturas") and Path(p).suffix.lower() in MEDIA_EXTENSIONS]
    inputs = sorted(set(rpy_paths + media_paths(paths) + list(HISTORICAL) + [d["path"] for d in documents] + [c["path"] for c in captures]))
    source_hash = hashlib.sha256()
    for path in inputs:
        source_hash.update((path + "\0" + source_file_digest(repo / path) + "\n").encode("utf-8"))
    stats = {"assets": len(assets), "bytes": sum(a["bytes"] for a in assets),
             "characters": len(characters), "charactersWithoutAssets": sum(not c["assetIds"] for c in characters),
             "assetsWithoutReferences": sum(not a["references"] for a in assets),
             "aliasesWithUnresolvedPaths": sum(bool(a["unresolvedPaths"]) for a in aliases),
             "outfitAssets": sum(a["variantType"] == "figurino" for a in assets),
             "transforms": sum(a["kind"] == "transform" for a in aliases),
             "scenes": len(scenes), "screens": len(screens), "aliases": len(aliases), "transitions": len(transitions),
             "documents": len(documents), "locations": len(maps["locations"]), "pois": len(maps["pois"]),
             "weeks": len(maps["weeks"]), "dialogueCount": sum(s["dialogueCount"] for s in scenes),
             "choiceCount": sum(s["choiceCount"] for s in scenes), "categories": dict(sorted(Counter(a["category"] for a in assets).items()))}
    return json_safe({"meta": {"schemaVersion": 1, "sourceRevision": git(repo, "log", "-1", "--format=%H", "--", "game"),
                     "scope": "Todos os arquivos de mídia rastreados em game/ e fontes atuais do checkout; análise estática.",
                     "documentsScope": "Documentos visuais e dados do jogo nos assets e rotas; links de apoio selecionados em game/, docs/arte, design, rotas, pesquisa e validacao. Não é um inventário de todo Markdown do repositório.",
                     "generatedFrom": inputs, "sourceDigest": source_hash.hexdigest(),
                     "method": "Git ls-files, AST de literais, referências estáticas, cabeçalhos PNG/GIF e SHA-256; sem executar Ren'Py.",
                     "limitations": ["Arquivo presente e referência estática não provam alcance em runtime.",
                         "Expressões dinâmicas e caminhos montados em runtime podem não ter referências individuais.",
                         "Caminhos literais sem correspondência exata ficam em unresolvedPaths; o inventário não substitui arquivos por nomes parecidos.",
                         "Pose e expressão não demonstram roupa nova; figurinos são identificados pela declaração e pasta específica.",
                         "Contagens de falas e escolhas são estimativas sintáticas; cenas são arquivos com labels em game/story/.",
                         "Metadados históricos enriquecem nomes; arquivos, aliases, mapa e agendas vêm do checkout atual."],
                     "historicalSources": [{"path": p, "sha256": digest_file(repo / p)} for p in HISTORICAL]},
            "stats": stats, "assets": assets, "characters": characters, "scenes": scenes, "screens": screens,
            "transitions": transitions, "aliases": aliases, "maps": maps, "routes": routes,
            "documents": documents, "captures": captures})


def serialize(data):
    return "// Gerado por tools/build_full_catalog.py. Não editar manualmente.\nwindow.RW_FULL_DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="falha se integral-data.js não corresponde às fontes atuais")
    args = parser.parse_args(argv)
    expected = serialize(build_data(args.repo))
    output = args.repo / OUTPUT
    if args.check:
        if not output.exists() or output.read_text(encoding="utf-8") != expected:
            print("Inventário desatualizado. Execute python tools/build_full_catalog.py", file=sys.stderr)
            return 1
        print("Inventário integral atualizado.")
    else:
        output.write_text(expected, encoding="utf-8", newline="\n")
        print("Inventário integral gerado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
