"""Densidade estática das reações vocais por cena (sem Ren'Py, sem áudio).

Simula as regras de `rw_audio_character` sobre o texto das cenas, em ordem
textual (ramos de menu achatados): prefixos, deixas editoriais por arquivo e
espaçamento por pessoa. Serve para achar trechos longos sem nenhuma reação e
oportunidades silenciosas; não mede volume, ritmo real nem qualidade de voz.

Uso: py -3 tools/audio/voice_density.py [--json saida.json] [--md saida.md]
"""
import argparse
import ast
import json
from pathlib import Path
import re
import warnings

# literal_eval de falas com "\%" avisa no Python 3.12; o texto continua correto.
warnings.filterwarnings("ignore", category=SyntaxWarning)

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "game"

SAY = re.compile(r'^(\s*)(?:(\w+)\s+|("(?:[^"\\]|\\.)*")\s+)?("(?:[^"\\]|\\.)*")(?:\s+with\s+\w+)?\s*(?:#.*)?$')
TAG = re.compile(r"\{[^}]*\}")
# Mesmas regras de rw_audio_reaction (game/logic/audio_local.rpy).
PREFIXES = (
    (r"^Uhum\b", "concordancia"), (r"^Aham\b", "concordancia_aham"),
    (r"^Hum\b", "duvida"), (r"^Ah!", "surpresa"),
    (r"^Ah(?:[, .]|$)", "percepcao"), (r"^Sim[,.!]", "sim"),
    (r"^Não[,.!]", "nao"), (r"^Certo[,.!]", "certo"))
DIRECT = re.compile(r'^\s*\$\s*rw_audio_direct\("(\w+)"\)')
SCREEN = re.compile(r'^\s*(show|hide)\s+screen\s+(\w+)')
# Indícios de reação ainda não vocalizada; só orientam a curadoria.
OPPORTUNITY = (
    ("riso", re.compile(r"\(risos?\)|\bhaha|\bkkk|\b(?:ri|riem|rindo|risada|gargalha)\b", re.I)),
    ("suspiro", re.compile(r"\bsuspir|\bbufa\b|\bsolta o ar\b", re.I)),
    ("duvida", re.compile(r"^(?:Hmm+|Hm+|Humm+|Ué|Uai)\b", re.I)),
    ("surpresa", re.compile(r"^(?:Opa|Eita|Nossa|Uau|Caramba|Puxa|Oxe|Oh)\b", re.I)),
    ("percepcao", re.compile(r"^(?:Ahh+|Aah+|Ahn|Hã)\b", re.I)),
)

SAUDE_S1_S4 = (
    "scene_3_reuniao_inicial", "scene_4_retorno_casa", "s01",
    "scene_5_preparacao_entrevista", "scene_6_entrevista_stakeholders",
    "scene_7_avaliacao_requisitos", "scene_8_cafe_informal", "scene_9_retorno_casa_sem2", "s02",
    "scene_10_criacao_casos_uso", "scene_11_almoco_equipe", "scene_12_especificacao_requisitos",
    "scene_13_retorno_casa_sem3", "s03",
    "scene_14_discussao_arquitetura", "scene_15_aniversario_surpresa", "s04")


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def reaction_for(text):
    for pattern, reaction in PREFIXES:
        if re.search(pattern, text, re.I):
            return reaction
    return None


def parse(path, literal):
    lines = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        direct = DIRECT.match(raw)
        if direct:
            lines.append({"line": number, "moment": direct[1]})
            continue
        screen = SCREEN.match(raw)
        if screen:
            lines.append({"line": number, "screen": screen[2], "shown": screen[1] == "show"})
            continue
        match = SAY.match(raw)
        if not match or raw.rstrip().endswith(":"):
            continue
        tag, name, body = match[2], match[3], match[4]
        if tag in ("define", "default", "return", "jump", "call", "show", "hide", "scene",
                   "play", "stop", "queue", "voice", "image", "style", "text", "label", "action",
                   "textbutton", "tooltip", "add", "use", "screen", "transform", "at", "if",
                   "elif", "while", "for", "python", "translate", "old", "new", "parameter",
                   "assert", "advance", "pause", "run", "click", "type", "testcase", "id"):
            continue
        try:
            text = TAG.sub("", ast.literal_eval(body)).strip()
        except (ValueError, SyntaxError):
            continue
        cid = tag
        if name is not None:
            cid = literal.get(ast.literal_eval(name))
            if cid is None:
                cid = "_literal"
        lines.append({"line": number, "cid": cid, "text": text})
    return lines


def inferred_for(text, rules, rotation, cid):
    if text.startswith(tuple(rules["skip_prefixes"])):
        return None, None
    for rule in rules["rules"]:
        if re.search(rule["pattern"], text, re.I):
            options = rule["reactions"]
            index = rotation.get((cid, rule["id"]), 0)
            rotation[(cid, rule["id"])] = index + 1
            return options[index % len(options)], rule["id"]
    return None, None


def simulate(relative, lines, voices, cues, rules=None):
    file_cues = {(c["text"], c["character"]): c["reaction"] for c in cues
                 if c["source"].rsplit(":", 1)[0] == relative}
    narr_cues = {c["text"]: (c["character"], c["reaction"]) for c in cues
                 if c["source"].rsplit(":", 1)[0] == relative}
    counter = 0
    last = {}
    last_inferred = -10
    events = []
    eligible = 0
    moment = None
    screens = set()
    rotation = {}
    spacing = rules["person_spacing_lines"] if rules else 3
    for item in lines:
        if "moment" in item:
            moment = item["moment"]
            continue
        if "screen" in item:
            (screens.add if item["shown"] else screens.discard)(item["screen"])
            continue
        cid, text = item["cid"], item["text"]
        counter += 1
        speaker_voiced = cid in voices
        if speaker_voiced:
            eligible += 1
        reaction = None
        who = cid
        if speaker_voiced:
            reaction = reaction_for(text)
            if (text, cid) in file_cues:
                reaction = file_cues[(text, cid)]
        elif cid is None and text in narr_cues:
            who, reaction = narr_cues[text]
        rule = None
        silent = rules is not None and (moment in rules["silent_moments"]
                                        or bool(screens & set(rules["silent_screens"])))
        if not reaction and speaker_voiced and rules is not None and not silent:
            reaction, rule = inferred_for(text, rules, rotation, cid)
        status = None
        if reaction:
            status = "suppressed" if counter - last.get(who, -10) < spacing else "played"
            if rule and counter - last_inferred < rules["inferred_global_spacing_lines"]:
                status = "suppressed"
            if status == "played":
                last[who] = counter
                if rule:
                    last_inferred = counter
        opportunities = [kind for kind, rx in OPPORTUNITY if rx.search(text)] if not reaction else []
        events.append({**item, "voiced_speaker": speaker_voiced, "reaction": reaction, "rule": rule,
                       "who": who if reaction else None, "status": status,
                       "opportunities": opportunities})
    return events, eligible


def summarize(relative, events, eligible):
    played = [e for e in events if e["status"] == "played"]
    gap = 0
    run = 0
    for e in events:
        if e["voiced_speaker"]:
            run += 1
        if e["status"] == "played":
            gap = max(gap, run)
            run = 0
    gap = max(gap, run)
    return {
        "file": relative,
        "say_lines": len(events),
        "eligible_lines": eligible,
        "played": len(played),
        "suppressed": sum(e["status"] == "suppressed" for e in events),
        "inferred": sum(e["status"] == "played" and bool(e["rule"]) for e in events),
        "reactions": sorted({(e["who"], e["reaction"]) for e in events if e["status"] == "played"}),
        "lines_per_reaction": round(eligible / len(played), 1) if played else None,
        "max_eligible_gap": gap,
        "silent_opportunities": [
            {"line": e["line"], "cid": e["cid"], "kinds": e["opportunities"], "text": e["text"][:90]}
            for e in events if e["opportunities"] and (e["voiced_speaker"] or e["cid"] is None)],
    }


def analyse(files=None, with_rules=True):
    manifest = load("game/data/audio_local.json")
    rules = load("game/data/audio_voice_rules.json") if with_rules else None
    voices = set(manifest["voices"])
    literal = manifest["literal_speakers"]
    cues = load("game/data/audio_voice_cues.json")
    paths = files or sorted((GAME / "story").rglob("*.rpy"))
    result = []
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        lines = parse(path, literal)
        if not lines:
            continue
        events, eligible = simulate(relative, lines, voices, cues, rules)
        row = summarize(relative, events, eligible)
        row["played_events"] = [(e["who"], e["reaction"]) for e in events if e["status"] == "played"]
        result.append(row)
    return result


def group(rows):
    groups = {"saude_s1_s4": [], "saude_s5_s8": [], "startup": [], "corporativo": [],
              "joice_favores": [], "comum": []}
    for row in rows:
        stem = Path(row["file"]).stem
        path = row["file"]
        other = "/intermissoes/startup/" in path or "/intermissoes/corporativo/" in path
        if stem in SAUDE_S1_S4 and not other:
            groups["saude_s1_s4"].append(row)
        elif "/act" in path or "/intermissoes/saude/" in path or "/epilogue/" in path:
            groups["saude_s5_s8"].append(row)
        elif "rota_startup" in path or "/intermissoes/startup/" in path:
            groups["startup"].append(row)
        elif "rota_corporativo" in path or "/intermissoes/corporativo/" in path:
            groups["corporativo"].append(row)
        elif "/favores/" in path or path.endswith("joice.rpy"):
            groups["joice_favores"].append(row)
        else:
            groups["comum"].append(row)
    totals = {}
    for name, items in groups.items():
        eligible = sum(r["eligible_lines"] for r in items)
        played = sum(r["played"] for r in items)
        totals[name] = {
            "files": len(items), "eligible_lines": eligible, "played": played,
            "suppressed": sum(r["suppressed"] for r in items),
            "inferred": sum(r["inferred"] for r in items),
            "lines_per_reaction": round(eligible / played, 1) if played else None,
            "max_eligible_gap": max((r["max_eligible_gap"] for r in items), default=0),
            "silent_opportunities": sum(len(r["silent_opportunities"]) for r in items),
        }
    return groups, totals


def markdown(groups, totals):
    out = ["# Densidade estática de reações vocais", "",
           "Gerado por `tools/audio/voice_density.py`. Ordem textual com ramos achatados; "
           "não substitui escuta nem percurso real.", "",
           "| Grupo | Arquivos | Falas elegíveis | Reações | Suprimidas | Falas por reação | Maior trecho sem reação | Oportunidades silenciosas |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name, t in totals.items():
        out.append(f"| {name} | {t['files']} | {t['eligible_lines']} | {t['played']} | {t['suppressed']} | "
                   f"{t['lines_per_reaction'] or '—'} | {t['max_eligible_gap']} | {t['silent_opportunities']} |")
    out += ["", "## Saúde S1–S4 por cena", "",
            "| Cena | Elegíveis | Reações | Falas por reação | Maior trecho |", "|---|---:|---:|---:|---:|"]
    order = {stem: i for i, stem in enumerate(SAUDE_S1_S4)}
    for row in sorted(groups["saude_s1_s4"], key=lambda r: order[Path(r["file"]).stem]):
        out.append(f"| {Path(row['file']).stem} | {row['eligible_lines']} | {row['played']} | "
                   f"{row['lines_per_reaction'] or '—'} | {row['max_eligible_gap']} |")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json")
    parser.add_argument("--md")
    parser.add_argument("--sem-regras", action="store_true", help="mede só prefixos e deixas (antes de E7)")
    args = parser.parse_args()
    rows = analyse(with_rules=not args.sem_regras)
    groups, totals = group(rows)
    if args.json:
        for row in rows:
            row.pop("played_events", None)
        Path(args.json).write_text(json.dumps({"totals": totals, "files": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    if args.md:
        Path(args.md).write_text(markdown(groups, totals), encoding="utf-8")
    print(json.dumps(totals, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
