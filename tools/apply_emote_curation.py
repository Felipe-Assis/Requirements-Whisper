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


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tools/curadoria_emotes_20261114.json"
    catalog = json.loads((ROOT / "game/data/emotes.json").read_text(encoding="utf-8"))["emotes"]
    moments = []
    for relative, number, character, emote, reason in json.loads(source.read_text(encoding="utf-8"))["items"]:
        raw = (ROOT / relative).read_text(encoding="utf-8").splitlines()[number - 1]
        match = SAY.match(raw)
        if match is None:
            raise SystemExit(f"Não é fala/narração literal: {relative}:{number}")
        if emote not in catalog:
            raise SystemExit(f"Emote fora do catálogo: {emote}")
        if character not in visible_at(relative, number):
            raise SystemExit(f"{character} não está em cena em {relative}:{number}")
        text = re.sub(r"\{[^}]*\}", "", ast.literal_eval(match[2])).strip()
        moments.append({"source": f"{relative}:{number}", "speaker": match[1], "character": character,
                        "emote": emote, "text": text, "reason": reason})
    out = ROOT / "game/data/emotes_cenas.json"
    data = json.loads(out.read_text(encoding="utf-8"))
    data["momentos"] = moments
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"momentos": len(moments)}))


if __name__ == "__main__":
    main()
