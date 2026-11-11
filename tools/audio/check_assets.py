"""Confere arquivos e monta o índice local de audição, sem aprová-los."""
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from voice_bank import build_voice_jobs
from produce import job_is_complete

REPO = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser()
parser.add_argument('--require-complete', action='store_true')
parser.add_argument('--plan', type=Path, default=REPO / 'docs/design/audio-producao-jobs.json')
args = parser.parse_args()
plan = json.loads(args.plan.read_text(encoding="utf-8"))
choices = {'selections': {}, 'reference_sha256': {}}
if plan.get('voices'):
    choices = json.loads((REPO / "docs/design/audio-casting-escolhas.json").read_text(encoding="utf-8"))
    plan["jobs"] += build_voice_jobs(plan, choices)
root = Path(plan["output"])
expected_by_id = {job['id']: job for job in plan['jobs']}
records = []
errors = []
review_notes = []
for p in sorted((root / "metadata").glob("*.json")):
    m = json.loads(p.read_text(encoding="utf-8"))
    expected_job = expected_by_id.get(m['job']['id'])
    if expected_job and not job_is_complete(root, expected_job):
        errors.append(f"Entrega desatualizada: {m['job']['id']}")
    path = Path(m["file"])
    y, sr = sf.read(path)
    info = sf.info(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != m["sha256"]:
        errors.append(f"Hash mudou: {path}")
    if not y.size or not np.isfinite(y).all() or float(np.sqrt(np.mean(y * y))) < 1e-6:
        errors.append(f"Sinal inválido/silencioso: {path}")
    if np.max(np.abs(y)) >= 0.999:
        errors.append(f"Pico sem margem: {path}")
    if path.suffix == ".wav" and info.subtype != "PCM_16":
        errors.append(f"WAV de entrega não PCM16: {path}")
    if m["job"].get("loop") and m["audio"].get("seam_wav_delta", 1) > 1e-6:
        errors.append(f"Emenda do master: {path}")
    if m['job']['kind'] in {'voice_base', 'vocalization'}:
        selected_hash = choices['reference_sha256'].get(m['job']['character'])
        if m.get('reference_sha256') != selected_hash:
            errors.append(f"Referência diferente da escolha fixada: {path}")
        limit = 1.5 if m['job']['kind'] == 'voice_base' else m['job'].get('max_seconds', 2.0)
        if len(y) / sr > limit:
            review_notes.append(f"Reação acima da duração proposta ({limit} s): {path}")
    if m['job']['kind'] in {'music', 'ambience', 'sfx'} and 'mastering' not in m:
        review_notes.append(f"Ajuste inicial de loudness pendente: {path}")
    if m.get('mastering', {}).get('true_peak_4x_dbtp', -2) >= -1:
        errors.append(f"True peak da entrega: {path}")
    records.append(m)
counts = Counter(m["job"]["kind"] for m in records)
expected = Counter(j["kind"] for j in plan["jobs"])
expected_ids = {j['id'] for j in plan['jobs']}
actual_ids = {m['job']['id'] for m in records}
missing = sorted(expected_ids - actual_ids)
unexpected = sorted(actual_ids - expected_ids)
if unexpected:
    errors.append(f'Tarefas fora do planejamento: {unexpected}')
if args.require_complete and missing:
    errors.append(f'Produção incompleta: {len(missing)} tarefas pendentes')
report = {"generated": dict(counts), "expected": dict(expected), "errors": errors,
          "review_notes": review_notes,
          'missing_jobs': missing, 'unexpected_jobs': unexpected,
          "human_review": "pending", "files": [m["file"] for m in records]}
(root / "verificacao.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
by_id = {m["job"]["id"]: m for m in records}
lines = ["# Audição da produção", "", "Arquivos gerados e tecnicamente conferidos não são aprovação artística nem integração no jogo.", ""]
for title, target in [("Pares de timbre para comparar", "CONTRASTE-VOZES.md"),
                      ("Conferência final e origem", "provenance/conferencia-final.json")]:
    if (root / target).exists():
        lines += [f"[{title}]({target})", ""]
if plan.get('voices'):
    lines += ["## Candidatos de voz", "", "Compare A e B da mesma pessoa; depois compare pessoas diferentes. Uma referência é mantida por personagem.", "",
              "| Pessoa | A | B |", "| --- | --- | --- |"]
for voice in plan.get("voices", []):
    links = []
    for candidate in ("a", "b"):
        m = by_id.get(f"casting__{voice['id']}__{candidate}")
        links.append(f"[Ouvir {candidate.upper()}]({Path(m['file']).relative_to(root).as_posix()})" if m else "Em produção")
    if any(x != "Em produção" for x in links):
        lines.append(f"| {voice['name']} (`{voice['id']}`) | {links[0]} | {links[1]} |")
if choices["selections"]:
    lines += ["", "## Referências definidas", "", "A escolha fixa a identidade; a direção delegada e as escolhas diretas estão registradas no casting.", ""]
for person, source in choices["selections"].items():
    m = by_id.get(source)
    if m:
        authority = choices.get('selection_details', {}).get(person, {}).get('authority', 'author')
        origin = 'autor' if authority == 'author' else 'direção delegada'
        lines.append(f"- {person}: [{source}]({Path(m['file']).relative_to(root).as_posix()}) — {origin}")
for kind, title in [("voice_base", "Palavras e interjeições"), ("vocalization", "Vocalizações não verbais"), ("ui", "UI, quests e eventos"), ("music", "Trilhas"), ("ambience", "Ambientes"), ("sfx", "Objetos, deslocamentos e animais")]:
    lines += ["", f"## {title}", ""]
    for m in records:
        if m["job"]["kind"] == kind:
            rel = Path(m["file"]).relative_to(root).as_posix()
            lines.append(f"- [{m['job']['id']}]({rel}) — {m['audio']['seconds']:.2f} s")
lines += ["", "## Estado técnico", "", *[f"- {kind}: {counts[kind]}/{expected[kind]}" for kind in expected],
          f"- Falhas técnicas nesta conferência: {len(errors)}.", "", "Modelos, prompts, seeds e processamento: pasta `metadata`. Originais: `raw`. Só marcar aprovado após escuta e integrado após conferir no motor."]
if review_notes:
    lines += ["", "## Pontos para revisão", "", *[f"- {note}" for note in review_notes]]
(root / "AUDICAO.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(json.dumps({"generated": dict(counts), "errors": errors}, ensure_ascii=False))
raise SystemExit(bool(errors))
