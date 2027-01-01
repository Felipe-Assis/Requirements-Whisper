"""Gera o inventário offline do checkout atual, sem importar código do jogo.

As referências são evidências estáticas, nunca uma prova de acesso em runtime.
Entram os arquivos rastreados pelo Git e, do checkout ainda não commitado, só
os .rpy de produção em game/ (fora de game/tests/) e as mídias cujo caminho
exato o runtime declara (CHECKOUT_DECLARACOES). Cada item diz o seu estado.
"""

import argparse
import ast
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from urllib.parse import quote


OUTPUT = "docs/catalogo/integral-data.js"
MEDIA_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif", ".ico",
                    ".ogg", ".mp3", ".wav", ".opus", ".flac", ".mp4", ".webm", ".ogv", ".avi"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif", ".ico"}
HISTORICAL = ("docs/catalogo/visual-manifest.json", "docs/catalogo/map-manifest.json")
CHARACTER_NOTES = {
    "joice": ("amiga do campus", "Joice estuda moda e design e compartilha conversas, criação e pausas nas três rotas. Sua casa é um cenário ficcional, visitado por convite."),
    "saude_npc_recepcao": ("recepção do ambulatório", "Sônia conhece a rotina da recepção e participa da conversa sobre acesso e recuperação do atendimento."),
    "saude_npc_ivo": ("participante do atendimento", "Seu Ivo traz a experiência de quem responde às perguntas no ambulatório e volta para conferir o atendimento."),
    "saude_npc_celia": ("participante da revisão clínica", "Dona Célia experimenta o preenchimento e ajuda a equipe a perceber dúvidas e barreiras de uso."),
    "st_npc_joana": ("participante do Clube das Testers", "Joana usa leitor de tela e ajuda a equipe a observar acessibilidade no app GranaGo."),
    "st_npc_rayane": ("participante do Clube das Testers", "Rayane traz o primeiro uso do app no celular e as condições reais da rotina de estudante."),
    "st_npc_italo": ("participante do Clube das Testers", "Ítalo participa das tarefas do beta e volta com um relato de bug que a equipe pode reproduzir."),
}


# Caminhos montados no runtime a partir de um dicionário declarado. O padrão
# precisa aparecer literalmente na fonte; se o runtime mudar, nada é incluído.
CHECKOUT_DECLARACOES = (
    ("COPA_POSES", "images/characters/%s/%s.png", "game/data/campeonato.rpy"),
    ("CGS", "images/cgs/%s.png", "game/data/cgs.rpy"),
    ("JOICE_LOOKS_NOVOS", "images/evolucao/figurinos/joice_%s_%s.png", "game/data/joice.rpy"),
)
FAVOR_ROLE = "pessoa das histórias de favor"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args]).decode("utf-8").strip()


def tracked_files(repo):
    raw = subprocess.check_output(["git", "-C", str(repo), "ls-files", "-z"])
    return sorted(p for p in set(raw.decode("utf-8").strip("\0").split("\0")) if p and (Path(repo) / p).is_file())


def git_list(repo, *args):
    raw = subprocess.check_output(["git", "-C", str(repo), *args])
    return sorted(set(p for p in raw.decode("utf-8").strip("\0").split("\0") if p))


def untracked_files(repo):
    return git_list(repo, "ls-files", "-z", "--others", "--exclude-standard")


def modified_files(repo):
    return set(git_list(repo, "diff", "--name-only", "-z", "HEAD"))


def checkout_sources(untracked):
    return [p for p in untracked if p.startswith("game/") and p.endswith(".rpy") and not p.startswith("game/tests/")]


def declared_checkout_media(repo, tracked, names, sources):
    """Mídias não commitadas cujo caminho exato vem de um dicionário do runtime."""
    found = {}
    tracked = set(tracked)
    for name, pattern, source in CHECKOUT_DECLARACOES:
        if pattern not in sources.get(source, "") or not isinstance(names.get(name), dict):
            continue
        for key, value in names[name].items():
            if pattern.count("%s") == 1:
                candidates = [pattern % key]
            else:
                items = value if isinstance(value, (list, tuple)) else []
                candidates = [pattern % (key, item) for item in items]
            for literal in candidates:
                path = "game/" + literal
                if path not in tracked and (repo / path).is_file():
                    found[path] = {"source": source, "declaration": name}
    # Novos fundos do checkout já declarados por image também pertencem ao inventário.
    # Só caminhos literais existentes: não inferir nomes por prefixo ou por semelhança.
    for source, text in sources.items():
        for line in text.splitlines():
            match = re.match(r"^\s*image\s+.+?=\s*.*?[\"'](images/[^\"']+)[\"']", line)
            if match:
                path = "game/" + match[1]
                if path not in tracked and (repo / path).is_file():
                    found[path] = {"source": source, "declaration": "image (caminho literal)"}
    return found


def media_paths(paths):
    return [p for p in paths if (p.startswith("game/") or p == "icon.ico") and Path(p).suffix.lower() in MEDIA_EXTENSIONS
            and not any(part in {"cache", "saves", "_deprecated"} for part in Path(p).parts)]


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
        raw = path.read_bytes()
        encoding = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        text = raw.decode(encoding).replace("\r\n", "\n").replace("\r", "\n")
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


def resolve_media_literal(literal, assets):
    candidate = literal if literal.startswith("game/") else "game/" + literal
    if candidate in assets:
        return candidate
    # Image.load usa loader.load(..., directory="images"): prefixo vazio
    # vem antes de images/. Só há associação por caminho exato, sem busca.
    if not literal.startswith("game/") and Path(literal).suffix.lower() in IMAGE_EXTENSIONS:
        candidate = "game/images/" + literal
        if candidate in assets:
            return candidate
    return None


def title(value):
    return re.sub(r"[_-]+", " ", Path(value).stem).strip()


def category(path):
    ext = Path(path).suffix.lower()
    if ext in {".ogg", ".mp3", ".wav", ".opus", ".flac"}:
        return "audio"
    if ext in {".mp4", ".webm", ".ogv", ".avi"}:
        return "video"
    if "/characters/" in path or "/figurinos/" in path or "/harmonizacao/" in path or "/favores/personagens/" in path or "/planos_g2/pessoas/" in path:
        return "sprite"
    # Ali, PNG é pessoa recortada; WEBP é cena, figurante ou objeto.
    if "/evolucao/gente/" in path and ext == ".png":
        return "sprite"
    if "/mapa/" in path:
        return "map"
    if ("/bg/" in path or "/interiores/" in path or "/cidade/" in path or re.search(r"/quarto/.*_base\.", path)
            or re.search(r"/evolucao/joice/casa_(dia|tarde|noite|chuva)\.", path)):
        return "background"
    if ("/items/" in path or "/objetos/" in path or "/artefatos/" in path or "/convivencia/" in path or "/artifacts/" in path or "/quarto/" in path
            or path.endswith(("/joice/caderno_colecao.png", "/joice/amostras_tecido.png"))):
        return "object"
    if "/gui/" in path or "/ui/" in path or "/produtos/" in path or path == "icon.ico":
        return "ui"
    return "other"


def outfit_file_info(path):
    if "/figurinos/" in path:
        for prefix, owner, group in (("emily_campo_", "developer_requirements", "campo"),
                ("lorena_pesquisa_", "st_qualidade", "pesquisa"), ("jorge_arquivo_", "co_legado", "arquivo")):
            if Path(path).stem.startswith(prefix):
                return owner, group
    if "/harmonizacao/" not in path:
        return None
    match = re.fullmatch(r"(lorena|bia)_(portrait|(?:original|base|pesquisa|retorno)_(?:neutral|thinking|serious|positive))", Path(path).stem)
    if not match:
        return None
    owner = {"lorena": "st_qualidade", "bia": "st_estudante"}[match[1]]
    group = match[2].split("_", 1)[0]
    return owner, ("original" if group in ("original", "base") else group)


def is_additional_outfit(path):
    stem = Path(path).stem
    harmonized = outfit_file_info(path)
    if harmonized:
        return harmonized[1] not in ("original", "portrait")
    if "/characters/joice/" in path:
        return stem.split("_", 1)[0] in {"casa", "passeio", "chuva", "celebracao"}
    if "/figurinos/" in path:
        return not re.search(r"_base_(neutral|thinking|positive)$", stem)
    return "/characters/" in path and (stem == "retorno" or stem.startswith("retorno_"))


def character_coverage(character, assets, captures, looks=None):
    # looks: JOICE_LOOKS_NOVOS do runtime, {look: (estado, ...)}; o arquivo
    # joice_<look>_<estado>.png pertence ao look declarado, com aquele estado.
    looks = looks or {}
    groups = {}
    ident = character["id"]
    known_groups = {}
    for asset in assets:
        attrs = [a[len(ident) + 1:] for a in asset["aliases"] if a.startswith(ident + " ")]
        if asset["id"] in character["outfitAssetIds"] and attrs:
            known_groups[re.sub(r"_(neutral|thinking|positive)$", "", asset["path"].rsplit(".", 1)[0])] = re.sub(r"_(neutral|thinking|positive)$", "", sorted(attrs)[0])
    for asset in assets:
        if asset["id"] not in character["assetIds"] or Path(asset["path"]).stem.endswith("portrait"):
            continue
        additional = is_additional_outfit(asset["path"])
        expression = Path(asset["path"]).stem.split("_")[-1]
        wardrobe = "original"
        harmonized = outfit_file_info(asset["path"])
        declared_look = next(((look, state) for look, states in looks.items() for state in states
                              if Path(asset["path"]).stem == "joice_%s_%s" % (look, state)), None) if ident == "joice" else None
        if harmonized:
            wardrobe = harmonized[1]
        elif declared_look:
            wardrobe, expression = declared_look
        elif ident == "joice" and Path(asset["path"]).stem.split("_", 1)[0] in {"campus", "casa", "passeio", "chuva", "celebracao"}:
            wardrobe = Path(asset["path"]).stem.split("_", 1)[0]
        elif additional:
            attrs = [a[len(ident) + 1:] for a in asset["aliases"] if a.startswith(ident + " ")]
            fallback = Path(asset["path"]).stem
            if fallback.startswith(ident + "_"):
                fallback = fallback[len(ident) + 1:]
            prefix = re.sub(r"_(neutral|thinking|positive)$", "", asset["path"].rsplit(".", 1)[0])
            attr = sorted(attrs)[0] if attrs else known_groups.get(prefix, fallback)
            wardrobe = re.sub(r"_(neutral|thinking|positive)$", "", attr)
            if expression not in {"neutral", "thinking", "positive"}:
                expression = "neutral"
        group = groups.setdefault(wardrobe, {"id": wardrobe, "additional": additional,
            "assetIds": [], "expressions": set(), "hashes": set(), "scenePaths": set(), "captureIds": [], "captureTokens": set()})
        group["assetIds"].append(asset["id"])
        group["expressions"].add(expression)
        group["hashes"].add(asset["sha256"])
        group["captureTokens"].update(a.replace(" ", "_") for a in asset["aliases"] if a.startswith(ident + " "))
        group["scenePaths"].update(ref["path"] for ref in asset["references"]
            if ref["path"].startswith("game/story/") and ref["context"].startswith("show "))
    for group in groups.values():
        group["drawingCount"] = len(group.pop("hashes"))
        for field in ("assetIds", "expressions", "scenePaths"):
            group[field] = sorted(group[field])
        tokens = group.pop("captureTokens")
        group["captureIds"] = [c["id"] for c in captures if any(
            re.search(r"(?:^|_)" + re.escape(token) + r"(?:_|$)", Path(c["path"]).stem) for token in tokens)]
    character["wardrobes"] = sorted(groups.values(), key=lambda g: (g["additional"], g["id"]))
    character["captureIds"] = [c["id"] for c in captures
        if re.search(r"(?:^|_)" + re.escape(ident) + r"(?:_|$)", Path(c["path"]).stem)]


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
    updates = []
    for path, text in sources.items():
        lines = text.splitlines()
        for index, line in enumerate(lines):
            define = re.match(r"^define\s+(\w+)\s*=\s*(.*)", line)
            if define:
                try:
                    pending.append(([define[1]], ast.parse(define[2], mode="eval").body, path, index + 1, 0))
                except SyntaxError:
                    pass
            init = re.match(r"^init(?:\s+(-?\d+))?\s+python(?:\s+in\s+\w+)?:\s*$", line)
            if not init:
                continue
            priority = int(init[1] or 0)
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
                if (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
                        and isinstance(node.value.func, ast.Attribute) and node.value.func.attr == "update"
                        and isinstance(node.value.func.value, ast.Name)
                        and len(node.value.args) == 1 and not node.value.keywords):
                    updates.append((node.value.func.value.id, node.value.args[0], path, index + 1 + node.lineno, priority))
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        try:
                            pending.append((target_parts(target), node.value, path, index + 1 + node.lineno, priority))
                        except ValueError:
                            pass
    names, evidence = {}, {}
    # Ren'Py roda init por prioridade e, empatando, por arquivo e linha; a
    # última atribuição nessa ordem vence (ex.: um {} de reserva em
    # logic/intermissao.rpy é substituído por data/favores_mundo.rpy).
    order = lambda item: (item[4], item[2], item[3])
    pending.sort(key=order)
    updates.sort(key=order)

    def assign(parts, value):
        if len(parts) == 1:
            names[parts[0]] = value
        else:
            parent = names[parts[0]]
            for key in parts[1:-1]:
                parent = parent[key]
            parent[parts[-1]] = value

    # Resolve referências a listas declaradas em outros arquivos sem eval/exec.
    remaining = pending
    for _ in range(4):
        unresolved = []
        for parts, node, path, line, _priority in remaining:
            try:
                assign(parts, safe_value(node, names))
            except (ValueError, KeyError, TypeError):
                unresolved.append((parts, node, path, line, _priority))
        if len(unresolved) == len(remaining):
            break
        remaining = unresolved
    # Com os nomes disponíveis, reaplica tudo na ordem de init para que o
    # vencedor seja o mesmo do motor, não o último resolvido.
    for parts, node, path, line, _priority in pending:
        try:
            assign(parts, safe_value(node, names))
            evidence["/".join(map(str, parts))] = {"path": path, "line": line}
        except (ValueError, KeyError, TypeError):
            pass
    for ident, node, path, line, _priority in updates:
        try:
            value = safe_value(node, names)
            if isinstance(names.get(ident), dict) and isinstance(value, dict):
                names[ident].update(value)
                evidence[ident] = {"path": path, "line": line}
        except (ValueError, KeyError, TypeError):
            pass
    return names, evidence


def art_revisions(repo, paths, asset_by_path):
    """Pares exatos; referências editoriais não entram nas mídias de game/."""
    revisions = []
    for ident, name, folder in (("joice", "Joice", "joice/sprites"),
            ("st_npc_rayane", "Rayane", "st_npc_rayane"), ("st_npc_italo", "Ítalo", "st_npc_italo")):
        prefix = "docs/arte/referencias-2026-11-10/" + folder + "/"
        poses = []
        for before in sorted(p for p in paths if p.startswith(prefix) and Path(p).suffix == ".png"):
            # Só arquivos diretamente na pasta acordada; estudos e subpastas
            # não podem aparecer como arte anterior/final por coincidência.
            if "/" in before[len(prefix):]:
                continue
            after = "game/images/characters/" + ident + "/" + Path(before).name
            if after not in asset_by_path:
                continue
            digest = digest_file(repo / before)
            poses.append({"id": Path(before).stem,
                "before": {"id": before, "path": before, "url": local_url(before), "sha256": digest},
                "afterAssetId": after, "changed": digest != asset_by_path[after]["sha256"]})
        if poses:
            revisions.append({"id": ident, "name": name, "date": "2026-11-10", "poses": poses})
    return revisions


def favor_info(character, pessoa, names, scenes):
    """Função e descrição das pessoas dos favores a partir das cenas onde falam."""
    catalog = names.get("FAVORES", {})
    favors = set(pessoa.get("favores", ())) if pessoa else set()
    for scene in scenes:
        if character["id"] in scene["characterIds"]:
            for label in scene["labels"]:
                fid = label[len("favor_historia_"):] if label.startswith("favor_historia_") else None
                if fid in catalog:
                    favors.add(fid)
    character["favorIds"] = sorted(favors)
    character["role"] = FAVOR_ROLE
    titles = [catalog[f]["titulo"] for f in sorted(favors) if isinstance(catalog.get(f), dict)]
    where = ("Aparece em " + ", ".join("“%s”" % t for t in titles) + ". ") if titles else ""
    if pessoa:
        character["spriteDecision"] = "sprite produzido"
        character["description"] = where + "Tem sprite no jogo, mostrado na história do favor e no balão do mapa."
    elif any(not p.endswith("/portrait.png") for p in character["assetIds"]):
        character["spriteDecision"] = "corpo local e retrato condicionado"
        character["description"] = where + "Corpo mostrado nos encontros presenciais; retrato na moldura quando não há corpo local, suprimido durante CG."
    else:
        character["spriteDecision"] = "fala sem sprite"
        character["description"] = where + "Fala sem aparecer: FAVORES_PESSOAS só lista as pessoas com sprite produzido."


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
    untracked = untracked_files(repo)
    modified = modified_files(repo)
    extra_rpy = checkout_sources(untracked)
    rpy_paths = sorted([p for p in paths if p.startswith("game/") and p.endswith(".rpy")] + extra_rpy)
    sources = {p: (repo / p).read_text(encoding="utf-8-sig") for p in rpy_paths}
    names, evidence = declarations(sources)
    checkout_media = declared_checkout_media(repo, paths, names, sources)
    historical = {p: json.loads((repo / p).read_text(encoding="utf-8")) for p in HISTORICAL}
    historical_characters = {c["id"]: c for c in historical[HISTORICAL[0]].get("characters", [])}
    assets = []
    asset_by_path = {}
    for path in sorted(media_paths(paths) + list(checkout_media)):
        file = repo / path
        width, height = dimensions(file)
        item = {"id": path, "path": path, "url": local_url(path), "category": category(path),
                "title": title(path), "bytes": file.stat().st_size, "sha256": digest_file(file),
                "width": width, "height": height, "aliases": [], "references": [],
                "characterIds": [], "variant": Path(path).stem,
                "variantType": "figurino" if is_additional_outfit(path) else ("expressão ou pose" if category(path) == "sprite" else "arquivo"),
                "archive": any(p.lower() in {"backup", "backups"} for p in Path(path).parts) or bool(re.search(r"(?:^|_)old$", Path(path).stem)),
                "evidence": "arquivo rastreado; alcance em runtime não verificado",
                "checkoutState": "modificado no checkout" if path in modified else "commitado"}
        item["origin"] = "Arquivo preservado de versão anterior" if item["archive"] else "Arquivo do acervo atual"
        if path in checkout_media:
            declared = checkout_media[path]
            item["checkoutState"] = "não commitado"
            item["evidence"] = ("arquivo do checkout, ainda não commitado; caminho declarado por %s em %s; "
                                "alcance em runtime não verificado" % (declared["declaration"], declared["source"]))
            item["origin"] = "Arquivo em produção no checkout, ainda não commitado"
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
                    candidate = resolve_media_literal(literal, asset_by_path)
                    if candidate is not None:
                        linked.append(candidate)
                if kind in {"image", "transform"} or linked:
                    declared_paths = [literal for literal in re.findall(r'''["']([^"']+)["']''', expression or "")
                                      if Path(literal).suffix.lower() in MEDIA_EXTENSIONS]
                    entry = {"id": ident, "kind": kind, "source": path, "line": number,
                             "assetIds": sorted(set(linked)), "description": stripped[:300],
                             "declaredPaths": declared_paths,
                             "unresolvedPaths": [p for p in declared_paths if resolve_media_literal(p, asset_by_path) is None]}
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
                candidate = resolve_media_literal(literal, asset_by_path)
                if candidate is not None:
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
                    "context": ("Referência de mídia nos dados do contato; configuração do serviço omitida."
                                if "assistant_id" in stripped or "asst_" in stripped else stripped[:240]), "kind": linked[ident],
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

    routes = deepcopy(names.get("ROUTES", {}))
    shared_joice = bool(names.get("JOICE_POIS") and any(c["id"] == "joice" for c in characters))
    for route, data in routes.items():
        if route in ("saude", "startup", "corporativo"):
            pois = data.setdefault("mapa", {}).setdefault("pois", [])
            ids = {p["id"] for p in pois}
            pois.extend(deepcopy(p) for p in names.get("CIDADE_POIS_PUBLICOS", []) if p["id"] not in ids)
        if shared_joice and route in ("saude", "startup", "corporativo"):
            for field in ("contacts_order", "contatos_comuns"):
                if "joice" not in data.setdefault(field, []):
                    data[field].append("joice")
            pois = data.setdefault("mapa", {}).setdefault("pois", [])
            ids = {p["id"] for p in pois}
            pois.extend(deepcopy(p) for p in names["JOICE_POIS"] if p["id"] not in ids)
            # Lê a injeção declarada em data/joice sem executar o init.
            # A agenda é potencial: convite e migração continuam no motor.
            for week, routine in names.get("JOICE_ROTINA", {}).items():
                if week not in data.get("intermissoes", {}):
                    continue
                day = data["intermissoes"][week]
                for pid in sorted({"joice_campus", routine["poi"]}):
                    day.setdefault("agenda", {})[pid] = ["joice"]
                day.setdefault("atividade", {})["joice"] = ("conversando", routine["tema"])
        for ident, theme in names.get("UNIVERSIDADE_TEMAS", {}).items():
            extra_id = "universidade_%s_%s" % (route, ident)
            extras = data.setdefault("extras", [])
            if extra_id not in {e["id"] for e in extras}:
                extras.append({"id": extra_id, "title": theme["titulo"], "text": theme["nota"]})
    for character in characters:
        ident = character["id"]
        for route, data in routes.items():
            for field, role in (("team", "equipe"), ("stakeholders", "stakeholder")):
                if ident in data.get(field, []):
                    character["route"], character["role"] = route, role
        friend = names.get("AMIGOS_DATA", {}).get(ident, {})
        portrait = "game/" + friend.get("portrait", "")
        character["portraitAssetId"] = portrait if portrait in asset_by_path else None
        note = CHARACTER_NOTES.get(ident)
        if note:
            character["role"] = note[0]
        common_routes = [r for r in ("saude", "startup", "corporativo") if ident in routes.get(r, {}).get("contatos_comuns", [])]
        if common_routes:
            character["route"] = common_routes
        character["description"] = friend.get("desc", "") or (note[1] if note else "")
        for asset in assets:
            harmonized = outfit_file_info(asset["path"])
            if ("/characters/" + ident + "/" in asset["path"]
                    or ("/figurinos/" in asset["path"] and Path(asset["path"]).stem.startswith(ident + "_"))
                    or (harmonized and harmonized[0] == ident)
                    or any(a == ident or a.startswith(ident + " ") for a in asset["aliases"])):
                character["assetIds"].append(asset["id"])
                asset["characterIds"].append(ident)
        # Uma expressão sem alias ainda pertence ao conjunto físico já
        # identificado. Isso não acrescenta referência de uso no roteiro.
        prefixes = {re.sub(r"_(neutral|thinking|positive)$", "", a.rsplit(".", 1)[0])
                    for a in character["assetIds"] if is_additional_outfit(a)}
        for asset in assets:
            if (asset["id"] not in character["assetIds"] and is_additional_outfit(asset["path"])
                    and re.sub(r"_(neutral|thinking|positive)$", "", asset["path"].rsplit(".", 1)[0]) in prefixes):
                character["assetIds"].append(asset["id"])
                asset["characterIds"].append(ident)
        # Pessoas dos favores usam a tag genérica favor_pessoa; a pasta do
        # sprite vem do caminho exato em FAVORES_PESSOAS, não do id.
        pessoa = names.get("FAVORES_PESSOAS", {}).get(ident)
        if pessoa and isinstance(pessoa.get("arquivo"), str) and "/" in pessoa["arquivo"]:
            folder = "game/" + pessoa["arquivo"].rsplit("/", 1)[0] + "/"
            for asset in assets:
                if asset["path"].startswith(folder) and asset["id"] not in character["assetIds"]:
                    character["assetIds"].append(asset["id"])
                    asset["characterIds"].append(ident)
        if character["source"]["path"] in ("game/data/favores_historias.rpy", "game/data/campeonato.rpy"):
            favor_info(character, pessoa, names, scenes)
        character["assetIds"].sort()
        character["outfitAssetIds"] = [a for a in character["assetIds"] if is_additional_outfit(a)]

    maps = {"base": names.get("MAPA_CIDADE", {}), "neighborhoods": names.get("MAPA_BAIRROS", {}),
            "locations": [], "pois": [], "weeks": [], "journeys": [],
            "modes": names.get("MAPA_MEIOS", {}), "activityTypes": names.get("MAPA_ATIVIDADES", {}),
            "actionIcons": names.get("MAPA_ICONE_ACAO", {}), "actions": names.get("IM_ACOES", {}), "source": "game/data/mapa_cidade.rpy",
            "transitionDurations": names.get("MAPA_TEMPO_TRANSICAO", []),
            "sameNeighborhoodMinutes": names.get("MAPA_MINUTOS_BAIRRO"),
            "placeJourneys": json_safe(names.get("MAPA_TRAJETOS_LUGAR", {}))}
    for ident, data in names.get("MAPA_LUGARES", {}).items():
        maps["locations"].append({"id": ident, **data})
    for pair, data in names.get("MAPA_TRAJETOS", {}).items():
        maps["journeys"].append({"from": pair[0], "to": pair[1], "minutes": data[0], "mode": data[1]})
    for route, data in routes.items():
        for poi in data.get("mapa", {}).get("pois", []):
            public = poi["id"] in {p["id"] for p in names.get("CIDADE_POIS_PUBLICOS", [])}
            key = "CIDADE_POIS_PUBLICOS" if public else "JOICE_POIS" if poi["id"].startswith("joice_") else "ROUTES/" + route + "/mapa"
            maps["pois"].append({**poi, "route": route, "public": public, "source": evidence.get(key, {})})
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
                              "kind": Path(path).suffix[1:]})
    captures = [{"id": p, "title": title(p), "path": p, "url": local_url(p), "kind": "capture"}
                for p in paths if p.startswith(("docs/catalogo/capturas", "docs/validacao/capturas/")) and Path(p).suffix.lower() in MEDIA_EXTENSIONS]
    capture_manifest = "docs/validacao/capturas-continuidade.json"
    if capture_manifest in paths:
        manifest = json.loads((repo / capture_manifest).read_text(encoding="utf-8-sig"))
        approved_captures = {c["arquivo"]: c for c in manifest.get("capturas", [])}
        for capture in captures:
            record = approved_captures.get(capture["path"])
            # O manifesto só atesta o arquivo efetivamente inspecionado.
            if record and record.get("sha256") == digest_file(repo / capture["path"]):
                capture.update(evidenceType="fixture", validationCycle=record.get("ciclo"),
                               sha256=record["sha256"], evidenceSource=capture_manifest)
    same_content = {}
    for asset in assets:
        same_content.setdefault(asset["sha256"], []).append(asset["id"])
    for asset in assets:
        asset["sameContentAssetIds"] = sorted(p for p in same_content[asset["sha256"]] if p != asset["id"])
    for character in characters:
        character_coverage(character, assets, captures, names.get("JOICE_LOOKS_NOVOS"))
    revisions = art_revisions(repo, paths, asset_by_path)
    reference_paths = [p["before"]["path"] for r in revisions for p in r["poses"]]
    inputs = sorted(set(rpy_paths + media_paths(paths) + list(checkout_media) + list(HISTORICAL) + [d["path"] for d in documents] + [c["path"] for c in captures] + reference_paths))
    source_hash = hashlib.sha256()
    for path in inputs:
        source_hash.update((path + "\0" + source_file_digest(repo / path) + "\n").encode("utf-8"))
    stats = {"assets": len(assets), "bytes": sum(a["bytes"] for a in assets),
             "characters": len(characters), "charactersWithoutAssets": sum(not c["assetIds"] for c in characters),
             "assetsWithoutReferences": sum(not a["references"] for a in assets),
             "aliasesWithUnresolvedPaths": sum(bool(a["unresolvedPaths"]) for a in aliases),
             "outfitAssets": sum(a["variantType"] == "figurino" for a in assets),
             "wardrobes": sum(len(c["wardrobes"]) for c in characters),
             "charactersWithAdditionalOutfit": sum(bool(c["outfitAssetIds"]) for c in characters),
             "transforms": sum(a["kind"] == "transform" for a in aliases),
             "scenes": len(scenes), "screens": len(screens), "aliases": len(aliases), "transitions": len(transitions),
             "documents": len(documents), "locations": len(maps["locations"]), "pois": len(maps["pois"]),
             "weeks": len(maps["weeks"]), "dialogueCount": sum(s["dialogueCount"] for s in scenes),
             "choiceCount": sum(s["choiceCount"] for s in scenes), "categories": dict(sorted(Counter(a["category"] for a in assets).items()))}
    return json_safe({"meta": {"schemaVersion": 2, "sourceRevision": git(repo, "log", "-1", "--format=%H", "--", "game"),
                     "scope": "Mídias rastreadas em game/, icon.ico da raiz e fontes atuais do checkout; análise estática.",
                     "checkout": {"sourceRevisionMeaning": "último commit que tocou game/; não inclui o que ainda não foi commitado",
                                  "uncommittedSources": extra_rpy,
                                  "uncommittedMedia": sorted(checkout_media),
                                  "modifiedTrackedGameFiles": len([p for p in modified if p.startswith("game/")]),
                                  "rule": "Do que não foi commitado entram só .rpy de produção em game/ (fora de game/tests/) e mídias com caminho exato declarado pelo runtime."},
                     "documentsScope": "Documentos visuais e dados do jogo nos assets e rotas; links de apoio selecionados em game/, docs/arte, design, rotas, pesquisa e validacao. Não é um inventário de todo Markdown do repositório.",
                     "generatedFrom": inputs, "sourceDigest": source_hash.hexdigest(),
                     "method": "Git ls-files, AST de literais, referências estáticas, cabeçalhos PNG/GIF e SHA-256; sem executar Ren'Py.",
                     "limitations": ["Arquivo presente e referência estática não provam alcance em runtime.",
                         "Expressões dinâmicas e caminhos montados em runtime podem não ter referências individuais.",
                         "Imagens usam caminho exato em game/ antes do fallback game/images/, conforme o loader padrão. Sem correspondência, ficam em unresolvedPaths; não há busca por nomes parecidos.",
                         "Prefixos personalizados, seleção de idioma, arquivos de common/ e arquivos empacotados fora do checkout rastreado não são simulados.",
                         "Pose e expressão não demonstram roupa nova; figurinos são identificados pela declaração e pasta específica.",
                         "Contagens de falas e escolhas são estimativas sintáticas; cenas são arquivos com labels em game/story/.",
                         "Metadados históricos enriquecem nomes; arquivos, aliases, mapa e agendas vêm do checkout atual."],
                     "historicalSources": [{"path": p, "sha256": digest_file(repo / p)} for p in HISTORICAL]},
            "stats": stats, "assets": assets, "characters": characters, "scenes": scenes, "screens": screens,
            "transitions": transitions, "aliases": aliases, "maps": maps, "routes": routes,
            "documents": documents, "captures": captures, "artRevisions": revisions,
            "companion": {"id": "joice", "routine": [{"week": week, **routine} for week, routine in sorted(names.get("JOICE_ROTINA", {}).items())],
                "source": evidence.get("JOICE_ROTINA", {}), "homeFictional": True} if shared_joice else None,
            "education": {"themes": names.get("UNIVERSIDADE_TEMAS", {}), "modes": names.get("UNIVERSIDADE_MODOS", []),
                "applications": names.get("UNIVERSIDADE_APOIO", {}), "source": evidence.get("UNIVERSIDADE_TEMAS", {})},
            "brandAssetIds": [a["id"] for a in assets if a["path"] in {"game/gui/window_icon.png", "icon.ico"}]})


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
