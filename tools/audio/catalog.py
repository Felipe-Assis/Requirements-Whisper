"""Gera amostras portáveis e uma conferência de cobertura sem alterar os masters."""
import csv
import ast
from difflib import SequenceMatcher
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re

import numpy as np
import soundfile as sf
from audio_edit import write_delivery
from produce import digest, write_json, job_is_complete
from voice_bank import build_voice_jobs
from install_game import load_music_records, load_delivery_records

REPO = Path(__file__).resolve().parents[2]
SITE = REPO / 'docs/catalogo'


def load_records(root, jobs):
    records = []
    for job in jobs:
        meta = root / 'metadata' / (job['id'] + '.json')
        if not meta.exists():
            raise ValueError(f"Tarefa ausente: {job['id']}")
        m = json.loads(meta.read_text(encoding='utf-8'))
        if m['job']['id'] != job['id'] or digest(m['file']) != m['sha256']:
            raise ValueError(f"Entrega alterada: {job['id']}")
        if not job_is_complete(root, job):
            raise ValueError(f"Entrega desatualizada: {job['id']}")
        records.append(m)
    return records


def make_sample(source, dest, limit):
    info = sf.info(source)
    y, sr = sf.read(source, frames=min(info.frames, round(limit * info.samplerate)))
    # O recorte de audição termina suavemente; o master e seu ganho não mudam.
    if len(y) < info.frames:
        n = min(round(sr * .04), len(y))
        fade = np.linspace(1, 0, n)
        y[-n:] *= fade if y.ndim == 1 else fade[:, None]
    dest.parent.mkdir(parents=True, exist_ok=True)
    write_delivery(dest, y, sr)
    return len(y) / sr


def run():
    design = REPO / 'docs/design'
    plan = json.loads((design/'audio-producao-jobs.json').read_text(encoding='utf-8'))
    choices = json.loads((design/'audio-casting-escolhas.json').read_text(encoding='utf-8'))
    revision = json.loads((design/'audio-revisao-entrega.json').read_text(encoding='utf-8'))
    plan['jobs'] += build_voice_jobs(plan, choices)
    records = load_records(Path(plan['output']), plan['jobs'])
    original_count = len(records)
    records += load_records(Path(revision['output']), revision['jobs'])
    music_plan_path = design/'audio-trilhas-situacoes-jobs.json'
    music_records = load_music_records(music_plan_path) if music_plan_path.exists() else []
    records += music_records
    scene_plan_path = design/'audio-transicoes-jobs.json'
    scene_records = load_delivery_records(scene_plan_path, kind='ui') if scene_plan_path.exists() else []
    records += scene_records
    runtime_path = REPO/'game/data/audio_local.json'
    installed = json.loads(runtime_path.read_text(encoding='utf-8'))['files'] if runtime_path.exists() else []
    installed_ids = {f['source_id'] for f in installed}
    voices = {v['id']: v for v in plan['voices']}
    bank_path = design/'audio-vozes-banco.json'
    recommended = {cell['preferred']['id'] for cell in json.loads(bank_path.read_text(encoding='utf-8'))['cells']} if bank_path.exists() else set()
    samples = []
    revision_ids = {j['id'] for j in revision['jobs']}
    revision_ids.update(m['job']['id'] for m in music_records)
    revision_ids.update(m['job']['id'] for m in scene_records)
    for m in records:
        job = m['job']; jid = job['id']; kind = job['kind']
        limit = 30 if kind == 'voice_design' else 12 if kind == 'music' else 8
        dest = SITE/'amostras-audio'/(jid + '.ogg')
        proof = dest.with_suffix('.json')
        recipe = {'source_sha256': m['sha256'], 'limit_seconds': limit, 'version': 1}
        cached = json.loads(proof.read_text(encoding='utf-8')) if proof.exists() else {}
        if cached.get('recipe') != recipe or not dest.exists() or digest(dest) != cached.get('sha256'):
            seconds = make_sample(m['file'], dest, limit)
            write_json(proof, {'recipe': recipe, 'sha256': digest(dest), 'seconds': seconds})
        else:
            seconds = cached['seconds']
        selected_by = [voices[p]['name'] for p, source in choices['selections'].items() if source == jid]
        samples.append({'id': jid, 'kind': kind, 'character': job.get('character'),
                        'name': voices.get(job.get('character'), {}).get('name'),
                        'candidate': job.get('candidate'), 'reaction': job.get('reaction'),
                        'text': job.get('text'), 'selectedBy': selected_by,
                        'revision': jid in revision_ids, 'seconds': seconds,
                        'recommended': jid in recommended,
                        'fullSeconds': m['audio']['seconds'], 'src': dest.relative_to(SITE).as_posix(),
                        'source': m['file'], 'sha256': m['sha256'],
                        'description': job.get('prompt') or voices.get(job.get('character'), {}).get('brief', ''),
                        'model': m['model'], 'integrated': jid in installed_ids})
    preview_path = Path(revision['output'])/'previa-transicoes.json'
    preview = json.loads(preview_path.read_text(encoding='utf-8'))
    if digest(preview['file']) != preview['sha256']:
        raise ValueError('Prévia alterada')
    make_sample(preview['file'], SITE/'amostras-audio/previa_transicoes.ogg', 60)

    bindings = json.loads((design/'audio-ligacoes-cenarios.json').read_text(encoding='utf-8'))
    declarations = '\n'.join(p.read_text(encoding='utf-8') for p in (REPO/'game/data').glob('*.rpy'))
    aliases = set(re.findall(r'^image (bg [\w ]+?)\s*=', declarations, re.M))
    characters = set(re.findall(r'^\s*define (\w+)\s*=\s*(?:Dynamic)?Character\(', declarations, re.M))
    rows = list(csv.DictReader((design/'audio-insercoes-fluxo.csv').open(encoding='utf-8-sig', newline='')))
    missing_anchors = []; shifted = 0
    snapshot = Path(revision['output'])/'provenance/revisao/snapshot'
    for row in rows:
        lines = (REPO/row['arquivo']).read_text(encoding='utf-8').splitlines()
        index = int(row['linha_snapshot']) - 1
        if index >= len(lines) or row['ancora_textual'] not in lines[index]:
            matches = [l for l in lines if row['ancora_textual'] in l]
            original = (snapshot/row['arquivo']).read_text(encoding='utf-8').splitlines()
            relocated = None
            for block in SequenceMatcher(None, original, lines, autojunk=False).get_matching_blocks():
                if block.a <= index < block.a + block.size:
                    relocated = block.b + index - block.a
                    break
            if relocated is not None and row['ancora_textual'] in lines[relocated]: shifted += 1
            elif len(matches) == 1: shifted += 1
            else: missing_anchors.append({'file': row['arquivo'], 'anchor': row['ancora_textual'], 'matches': len(matches)})
    missing_paths = [r['fonte_audio'] for r in rows if r['fonte_audio'] and not Path(r['fonte_audio']).exists()]
    missing_bindings = sorted(aliases - {b['alias'] for b in bindings})
    missing_characters = sorted(characters - voices.keys())
    binding_paths = [Path(plan['output'])/b[k] for b in bindings for k in ('music', 'ambience') if b[k]]
    binding_paths += [Path(plan['output'])/layer['path'] for b in bindings for layer in b['conditional_layers']]
    missing_paths += [str(p) for p in binding_paths if not p.exists()]
    favors_source = (REPO/'game/data/favores_mundo.rpy').read_text(encoding='utf-8')
    favor_stages = ast.literal_eval(re.search(r'FAVORES_ETAPA_POI\s*=\s*(\{.*?\n    \})', favors_source, re.S)[1])
    coverage = {'checkedUtc': datetime.now(timezone.utc).isoformat(),
                'files': len(samples), 'originalFiles': original_count, 'revisionFiles': len(revision['jobs']) + len(music_records) + len(scene_records),
                'newMusicVariants': len(music_records),
                'newSceneSignals': len(scene_records),
                'counts': dict(Counter(s['kind'] for s in samples)),
                'charactersDeclared': len(characters), 'charactersPlanned': len(voices),
                'selectedVoices': len(choices['selections']), 'pendingVoices': len(voices)-len(choices['selections']),
                'directAuthorSelections': sum(d.get('authority')=='author' for d in choices.get('selection_details', {}).values()),
                'delegatedSelections': sum(d.get('authority')=='delegated_direction' for d in choices.get('selection_details', {}).values()),
                'retakesSelected': sum(d.get('candidate') not in {'a','b'} for d in choices.get('selection_details', {}).values()),
                'scenariosDeclared': len(aliases), 'scenariosMapped': len(bindings),
                'missingCharacters': missing_characters, 'missingScenarios': missing_bindings,
                'missingPaths': missing_paths, 'insertionRows': len(rows), 'shiftedAnchors': shifted,
                'unresolvedAnchors': missing_anchors, 'favors': len(favor_stages),
                'favorStages': sum(len(stages) for stages in favor_stages.values()),
                'runtimeIntegrated': bool(installed), 'runtimeFiles': len(installed),
                'artisticReview': 'pending'}
    data = {'samples': samples, 'voices': list(voices.values()), 'selections': choices['selections'],
            'selectionDetails': choices.get('selection_details', {}),
            'coverage': coverage, 'preview': 'amostras-audio/previa_transicoes.ogg',
            'bindings': bindings}
    (SITE/'audio-data.js').write_text('window.RW_AUDIO = '+json.dumps(data, ensure_ascii=False)+';\n', encoding='utf-8')
    write_json(design/'audio-html-verificacao.json', coverage)
    print(json.dumps(coverage, ensure_ascii=False))
    if missing_paths or missing_bindings or missing_characters or missing_anchors:
        raise SystemExit(1)


if __name__ == '__main__':
    run()
