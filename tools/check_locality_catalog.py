"""Confere arquivos, vínculos e regressões de classificação do atlas atual."""
import hashlib
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
try:
    from .catalog_occurrences import verified_evidence
except ImportError:
    from catalog_occurrences import verified_evidence

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "docs/arte/catalogo-final-elenco-copa-2026-11-13/matriz-uso.json").read_text(encoding="utf-8"))
assets = {a["path"]: a for a in data["assets"]}
errors = []
proofs = json.loads((ROOT / "docs/arte/mainquests-progresso-2026-11-13/ocorrencias-evidencias.json").read_text(encoding="utf-8"))
for path, records in json.loads((ROOT / "docs/arte/catalogo-final-elenco-copa-2026-11-13/ocorrencias-evidencias.json").read_text(encoding="utf-8")).get("executions", {}).items():
    proofs.setdefault("executions", {}).setdefault(path, []).extend(records)
for path, records in json.loads((ROOT / "docs/arte/catalogo-final-elenco-copa-2026-11-13/ocorrencias-f1-f2-varal.json").read_text(encoding="utf-8")).get("executions", {}).items():
    proofs.setdefault("executions", {}).setdefault(path, []).extend(records)
for asset in assets.values():
    file = ROOT / asset["path"]
    if not file.is_file():
        errors.append("Arquivo ausente: " + asset["path"])
    elif hashlib.sha256(file.read_bytes()).hexdigest() != asset["sha256"]:
        errors.append("Hash mudou: " + asset["path"])
    for reference in asset["references"] + asset["dynamic"]:
        source = reference.get("path", reference.get("source"))
        if not (ROOT / source).is_file():
            errors.append("Fonte ausente: " + source)
    if asset.get("occurrence_status") == "execucao_confirmada" and not any(
            verified_evidence(ROOT, asset, proof) for proof in proofs.get("executions", {}).get(asset["path"], [])):
        errors.append("Check sem evidência atual: " + asset["path"])
    for occurrence in asset.get("occurrences", []):
        for evidence in occurrence.get("evidence", []):
            if not (ROOT / evidence["path"]).is_file():
                errors.append("Evidência ausente: " + evidence["path"])
if dict(Counter(a.get("occurrence_status") for a in assets.values())) != data.get("occurrence_counts"):
    errors.append("Contagem de estados de ocorrência diverge")

old = assets["game/images/artifacts/main_screen_old.png"]
if (old["archived"] or old["dynamic"] or any(not r["declaration"] for r in old["references"])
        or old["occurrence_status"] != "reserva"):
    errors.append("Regressão: main_screen_old deve ficar em reserva, sem uso no jogo")
cinema = [a for a in assets.values() if "/favores/cinema/" in a["path"]]
frames = [a for a in cinema if Path(a["path"]).parent.name == "cinema"]
effects = {a["path"] for a in cinema if "/cinema/fx/" in a["path"]}
if len(frames) != 9 or len(cinema) != 11 or effects != {
        "game/images/favores/cinema/fx/cinema_fx_borda.png", "game/images/favores/cinema/fx/cinema_fx_halo.png"}:
    errors.append("Regressão: o cineclube deve ter nove quadros e os efeitos de borda e halo")
if any(a["localities"] != ["cineclube"] or a["archived"] for a in cinema):
    errors.append("Regressão: quadro ou efeito fora do cineclube atual")
copa = assets["game/images/bg/copa_casarao_tarde.png"]
if copa["dynamic"] or copa["use_status"] != "alias apenas declarado" or copa["archived"]:
    errors.append("Regressão: copa vazia sem consumidor promovida a cena ou arquivada")
abrigo = assets["game/images/favores/bg/aterro_abrigo_noite.png"]
if abrigo["localities"] != ["aterro"] or abrigo["archived"]:
    errors.append("Regressão: abrigo noturno não aparece na localidade Aterro")
if len(assets) != data["counts"]["files"]:
    errors.append("Contagem de arquivos não corresponde a caminhos únicos")
current_proofs = json.loads((ROOT / "docs/arte/catalogo-final-elenco-copa-2026-11-13/ocorrencias-evidencias.json").read_text(encoding="utf-8"))["executions"]
if len(current_proofs) != 62:
    errors.append("Esperados 42 corpos, 18 esportivos e duas CGs na entrega atual")
for path in current_proofs:
    if not assets[path]["references"]:
        errors.append("Entrega perdeu consumidor: " + path)
# Mudanças de fonte invalidam os checks antigos; a regressão nova sem captura
# correspondente não autoriza trocar apenas o hash e reutilizar a prova antiga.
for asset in assets.values():
    if "/characters/copa_" in asset["path"] and asset["localities"] != ["aterro"]:
        errors.append("Sprite Copa fora do Aterro: " + asset["path"])
for path in ("game/images/bg/copa_casarao_tarde.png", "game/images/bg/copa_torre_tarde.png"):
    if "aterro" in assets[path]["localities"]:
        errors.append("Copa de cozinha confundida com campeonato: " + path)

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.base = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "base":
            self.base = attrs.get("href")
        elif tag in ("a", "link", "script", "img", "source", "audio", "video"):
            if attrs.get("poster"):
                self.links.append(attrs["poster"])
            self.links.append(attrs.get("href", attrs.get("src", "")))

checked_links = 0
for file in sorted((ROOT / "docs/catalogo").glob("*.html")):
    relative = file.name
    parser = Links()
    parser.feed(file.read_text(encoding="utf-8"))
    base = file.parent / (parser.base or "")
    for link in parser.links:
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        checked_links += 1
        if not (base / unquote(url.path)).resolve().exists():
            errors.append("Link ausente: " + relative + " → " + link)

archive = json.loads((ROOT / "docs/arte/localidades-final-2026-11-12/arquivamento.json").read_text(encoding="utf-8"))
for move in archive["moves"]:
    target = ROOT / move["to"]
    if not target.exists() or hashlib.sha256(target.read_bytes()).hexdigest() != move["sha256"]:
        errors.append("Arquivo movido perdeu integridade: " + move["to"])
if errors:
    raise SystemExit("\n".join(sorted(set(errors))))
print(f"{len(assets)} arquivos/hashes e fontes, {checked_links} links HTML, {len(archive['moves'])} movimentos com integridade; 4 regressões de classificação passaram.")
