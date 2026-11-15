"""Aplica a curadoria de gestos vocais às deixas editoriais do jogo.

Lê `tools/audio/curadoria_vozes_*.json` (arquivo, linha, reação, motivo), confere
que a linha é fala literal de um personagem com banco de voz e acrescenta a
deixa em `game/data/audio_voice_cues.json` com o texto atual da cena. Não
duplica deixas existentes. `--refresh` reancora as linhas de deixas cujo texto
continua único no mesmo arquivo depois de edições de outras frentes.
"""
import argparse
import ast
import json
from pathlib import Path
import re
import warnings

warnings.filterwarnings("ignore", category=SyntaxWarning)
ROOT = Path(__file__).resolve().parents[2]
CUES = ROOT / "game/data/audio_voice_cues.json"
SAY = re.compile(r'^\s*(?:(\w+)\s+|("(?:[^"\\]|\\.)*")\s+)?("(?:[^"\\]|\\.)*")(?:\s+with\s+\w+)?\s*(?:#.*)?$')


def say_line(raw, literal):
    match = SAY.fullmatch(raw)
    if match is None:
        return None
    tag, name = match[1], match[2]
    text = re.sub(r"\{[^}]*\}", "", ast.literal_eval(match[3])).strip()
    if name is not None:
        tag = literal.get(ast.literal_eval(name))
    return tag, text


def locate(relative, text, character, literal):
    """Linhas do arquivo cuja fala tem o mesmo texto e dono (ou narração)."""
    hits = []
    lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()
    for number, raw in enumerate(lines, 1):
        parsed = say_line(raw, literal)
        if parsed and parsed[1] == text and parsed[0] in (character, None):
            hits.append(number)
    return hits


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("curadoria", nargs="?", default=str(ROOT / "tools/audio/curadoria_vozes_20261114.json"))
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "game/data/audio_local.json").read_text(encoding="utf-8"))
    literal = manifest["literal_speakers"]
    voices = manifest["voices"]
    cues = json.loads(CUES.read_text(encoding="utf-8"))
    if args.refresh:
        moved = 0
        for cue in cues:
            relative, number = cue["source"].rsplit(":", 1)
            hits = locate(relative, cue["text"], cue["character"], literal)
            if len(hits) == 1 and hits[0] != int(number):
                cue["source"] = f"{relative}:{hits[0]}"
                moved += 1
        CUES.write_text(json.dumps(cues, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"reanchored": moved}))
        return
    known = {(c["source"].rsplit(":", 1)[0], c["text"]) for c in cues}
    added, skipped = 0, []
    for relative, number, reaction, reason in json.loads(Path(args.curadoria).read_text(encoding="utf-8"))["items"]:
        raw = (ROOT / relative).read_text(encoding="utf-8").splitlines()[number - 1]
        parsed = say_line(raw, literal)
        if parsed is None or parsed[0] is None:
            raise SystemExit(f"Não é fala de personagem: {relative}:{number}")
        character, text = parsed
        if reaction not in voices.get(character, {}):
            raise SystemExit(f"Sem banco de voz para {character}/{reaction}: {relative}:{number}")
        if (relative, text) in known:
            skipped.append(f"{relative}:{number}")
            continue
        cues.append({"character": character, "text": text, "reaction": reaction,
                     "reason": reason, "source": f"{relative}:{number}", "curation": "e7-20261114"})
        known.add((relative, text))
        added += 1
    CUES.write_text(json.dumps(cues, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"added": added, "skipped": skipped, "total": len(cues)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
