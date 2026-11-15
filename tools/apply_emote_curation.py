"""Gera game/data/emotes_cenas.json a partir da curadoria editorial de emotes.

Cada item (arquivo, linha, personagem, emote, motivo) é conferido: a linha é
fala ou narração literal, o emote existe no catálogo e o personagem está em cena
pela leitura estática (tools/emotes_visibilidade.py). O texto vem do arquivo
atual. Reexecutar substitui o registro inteiro pela curadoria.

Uso: py -3 tools/apply_emote_curation.py [curadoria.json]
"""
import ast
import json
from pathlib import Path
import re
import sys
import warnings

warnings.filterwarnings("ignore", category=SyntaxWarning)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from emotes_visibilidade import visible_at  # noqa: E402

SAY = re.compile(r'^\s*(?:(\w+)\s+)?("(?:[^"\\]|\\.)*")\s*$')


def refresh(source):
    """Reancora linhas deslocadas: o mesmo texto, único no arquivo."""
    data = json.loads(source.read_text(encoding="utf-8"))
    moved = 0
    for item in data["items"]:
        if isinstance(item, dict):
            continue  # Estes itens já são localizados pelo texto.
        lines = (ROOT / item[0]).read_text(encoding="utf-8").splitlines()
        current = lines[item[1] - 1] if item[1] <= len(lines) else ""
        original = None
        out = ROOT / "game/data/emotes_cenas.json"
        for m in json.loads(out.read_text(encoding="utf-8"))["momentos"]:
            if m["source"] == f"{item[0]}:{item[1]}":
                original = m["text"]
        if original is None:
            continue
        def texto(raw):
            match = SAY.match(raw)
            return re.sub(r"\{[^}]*\}", "", ast.literal_eval(match[2])).strip() if match else None
        if texto(current) == original:
            continue
        hits = [n for n, raw in enumerate(lines, 1) if texto(raw) == original]
        if len(hits) != 1:
            raise SystemExit(f"Texto não encontrado ou ambíguo: {item[0]}:{item[1]}")
        item[1] = hits[0]
        moved += 1
    source.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return moved


def main():
    if "--refresh" in sys.argv:
        sys.argv.remove("--refresh")
        moved = refresh(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tools/curadoria_emotes_20261114.json")
        print(json.dumps({"reanchored": moved}))
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tools/curadoria_emotes_20261114.json"
    catalog = json.loads((ROOT / "game/data/emotes.json").read_text(encoding="utf-8"))["emotes"]
    moments = []
    for item in json.loads(source.read_text(encoding="utf-8"))["items"]:
        if isinstance(item, dict):
            relative, character, emote, reason = (item[k] for k in ("source", "character", "emote", "reason"))
            matches = []
            for number, line in enumerate((ROOT / relative).read_text(encoding="utf-8").splitlines(), 1):
                match = SAY.match(line)
                if match and re.sub(r"\{[^}]*\}", "", ast.literal_eval(match[2])).strip() == item["text"]:
                    matches.append(number)
            if len(matches) != 1:
                raise SystemExit(f"Texto ausente ou ambíguo: {relative}: {item['text']}")
            number = matches[0]
            mostrado_por = item.get("mostrado_por")
        else:
            relative, number, character, emote, reason = item[:5]
            mostrado_por = item[5] if len(item) > 5 else None
        raw = (ROOT / relative).read_text(encoding="utf-8").splitlines()[number - 1]
        match = SAY.match(raw)
        if match is None:
            raise SystemExit(f"Não é fala/narração literal: {relative}:{number}")
        if emote not in catalog:
            raise SystemExit(f"Emote fora do catálogo: {emote}")
        if mostrado_por == "convivencia_encontro":
            # A pessoa é mostrada pelo chamador; exige que seja ela quem fala.
            if not relative.endswith("intermissoes/convivencia.rpy") or match[1] != character:
                raise SystemExit(f"convivência inválida em {relative}:{number}")
        elif character not in visible_at(relative, number):
            raise SystemExit(f"{character} não está em cena em {relative}:{number}")
        text = re.sub(r"\{[^}]*\}", "", ast.literal_eval(match[2])).strip()
        moment = {"source": f"{relative}:{number}", "speaker": match[1], "character": character,
                  "emote": emote, "text": text, "reason": reason}
        if mostrado_por:
            moment["mostrado_por"] = mostrado_por
        moments.append(moment)
    out = ROOT / "game/data/emotes_cenas.json"
    data = json.loads(out.read_text(encoding="utf-8"))
    data["momentos"] = moments
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"momentos": len(moments)}))


if __name__ == "__main__":
    main()
