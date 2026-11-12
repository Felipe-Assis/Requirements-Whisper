"""Confere arquivos, vínculos e regressões de classificação do atlas atual."""
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "docs/arte/localidades-final-2026-11-12/matriz-uso.json").read_text(encoding="utf-8"))
assets = {a["path"]: a for a in data["assets"]}
errors = []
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

old = assets["game/images/artifacts/main_screen_old.png"]
if old["archived"] or not any("scene_18_2_codificacao_final.rpy" in r["path"] and not r["declaration"] for r in old["references"]):
    errors.append("Regressão: artefato old com uso narrativo foi arquivado/omitido")
frames = [a for a in assets.values() if "/favores/cinema/" in a["path"]]
if len(frames) != 9 or any(a["localities"] != ["cineclube"] or a["archived"] for a in frames):
    errors.append("Regressão: nove quadros não pertencem ao cineclube atual")
copa = assets["game/images/bg/copa_casarao_tarde.png"]
if copa["dynamic"] or copa["use_status"] != "alias apenas declarado" or copa["archived"]:
    errors.append("Regressão: copa vazia sem consumidor promovida a cena ou arquivada")
if len(assets) != data["counts"]["files"]:
    errors.append("Contagem de arquivos não corresponde a caminhos únicos")

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.base = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "base":
            self.base = attrs.get("href")
        elif tag in ("a", "link", "script", "img", "source"):
            self.links.append(attrs.get("href", attrs.get("src", "")))

checked_links = 0
for relative in ("integral.html", "sidequests.html", "navegacao.html", "cenarios-direcao-arte.html", "fundos-conteudo-auditoria.html", "_deprecated/integral-antes-localidades-2026-11-12.html"):
    file = ROOT / "docs/catalogo" / relative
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
print(f"{len(assets)} arquivos/hashes e fontes, {checked_links} links HTML, {len(archive['moves'])} movimentos com integridade; 3 regressões de classificação passaram.")
