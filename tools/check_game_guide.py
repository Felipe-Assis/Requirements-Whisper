"""Confere links locais e codificação do guia atual, sem alterar documentos.

O arquivo histórico de produção fica fora desse escopo. O verificador não
interpreta a história nem certifica que um recurso seja alcançável no jogo.
"""

import argparse
import csv
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = []
        self.base = ""

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "base":
            self.base = attrs.get("href", "")
        if tag in ("a", "link", "script", "img", "source"):
            target = attrs.get("href", attrs.get("src", ""))
            if target:
                self.links.append(target)


def guide_files():
    paths = [ROOT / name for name in (
        "README.md", "BASE-DO-PROJETO.md", "game/README.md", "docs/README.md",
        "docs/jogo-atual.md", "docs/rotas/startup.md", "docs/rotas/corporativo.md",
        "docs/validacao/revisao-integral-2026-11-14.md", "docs/validacao/nomes-ficcionais.md",
        "docs/catalogo/LEIA-ME.md", "docs/catalogo/INTEGRAL-LEIA-ME.md",
    )]
    paths += sorted((ROOT / "docs/guia").glob("*.md"))
    paths += sorted((ROOT / "docs/roteiros").rglob("*.md"))
    paths += [ROOT / "docs/catalogo" / name for name in (
        "integral.html", "navegacao.html", "sidequests.html", "audio.html",
    )]
    return paths


def check():
    errors = []
    count = 0
    files = guide_files()
    for path in files:
        text = path.read_text(encoding="utf-8-sig")
        relative = path.relative_to(ROOT)
        if "\ufffd" in text:
            errors.append(f"Caractere de substituição: {relative}")
        parser = Links()
        parser.feed(text)
        base = path.parent / parser.base
        links = parser.links
        if path.suffix == ".md":
            # Referências exibidas em blocos de código são exemplos, não links.
            prose = re.sub(r"```.*?```", "", text, flags=re.S)
            links += [m[0] or m[1] for m in re.findall(
                r"!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)", prose
            )]
        if len(parser.ids) != len(set(parser.ids)):
            errors.append(f"ID repetido: {relative}")
        # As oito semanas são criadas por timeline.js. Sua existência final
        # também é conferida no navegador, com as três rotas selecionadas.
        dynamic_ids = {f"timeline-week-{week}" for week in range(1, 9)} if (
            "timeline-weeks" in parser.ids and "timeline.js" in parser.links
        ) else set()
        for link in links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            count += 1
            target = (base / unquote(url.path)).resolve() if url.path else path
            if not target.exists():
                errors.append(f"Destino ausente: {relative} → {link}")
            elif path.suffix == ".html" and not url.path and url.fragment not in set(parser.ids) | dynamic_ids:
                errors.append(f"Âncora ausente: {relative} → {link}")
    # Os cartões são editoriais, mas suas contagens precisam concordar com
    # a matriz gerada. Não regenerar dados para encobrir uma divergência.
    csv_path = ROOT / "docs/guia/falas-por-falante.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        characters = {row["falante"]: row for row in csv.DictReader(stream, delimiter=";")
                      if row["tipo"] == "Character"}
    atlas = (ROOT / "docs/catalogo/integral.html").read_text(encoding="utf-8")
    marker_ids = re.findall(r"<!-- npc-counts:(\w+):begin -->", atlas)
    card_ids = [ident for ident in marker_ids if ident != "episodic"]
    if len(card_ids) != len(set(card_ids)) or set(card_ids) != set(characters):
        errors.append("Cartões do elenco divergem dos IDs Character em falas-por-falante.csv")
    for ident, row in characters.items():
        start, end = f"<!-- npc-counts:{ident}:begin -->", f"<!-- npc-counts:{ident}:end -->"
        match = re.search(re.escape(start) + r"(.*?)" + re.escape(end), atlas, re.S)
        file_count = row["arquivos_com_fala"]
        file_label = "arquivo com fala" if file_count == "1" else "arquivos com fala"
        expected = f'<strong>{row["blocos_say_estaticos"]} falas estáticas</strong> · {file_count} {file_label}.'
        if not match or expected not in match[1]:
            errors.append(f"Contagem do cartão diverge do CSV: {ident}")
    for error in sorted(set(errors)):
        print(error)
    print(f"{len(files)} documentos; {count} links locais; {len(set(errors))} erros.")
    return 1 if errors else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Confere sem alterar arquivos (comportamento padrão).")
    parser.parse_args()
    raise SystemExit(check())
