"""Deriva alternativas de EQ e gestos curtos sem modificar o pacote original."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf

from audio_edit import highpass, extract_ui_cue, inspect_audio, prepare_loop, prepare_one_shot, write_delivery
from mastering import normalize_loudness, true_peak_db
from master_assets import finish_pending
from produce import digest, write_json

REPO = Path(__file__).resolve().parents[2]


def run(plan_path):
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    root = Path(plan['output'])
    for journal in sorted((root / '.mastering').glob('*.json')):
        finish_pending(journal)
    for job in plan['jobs']:
        source = json.loads(Path(job['source_metadata']).read_text(encoding='utf-8'))
        if digest(source['file']) != job['source_sha256'] or digest(source['raw']) != job['source_raw_sha256']:
            raise ValueError(f"Fonte modificada: {job['id']}")
        recipe_hash = hashlib.sha256(json.dumps({'job': job, 'processing_version': 2}, sort_keys=True).encode()).hexdigest()
        dest = root / job['path']
        meta_path = root / 'metadata' / (job['id'] + '.json')
        if meta_path.exists():
            old = json.loads(meta_path.read_text(encoding='utf-8'))
            if not dest.exists() or digest(dest) != old['sha256']:
                raise ValueError(f'Entrega modificada fora da produção: {dest}')
            if old.get('recipe_sha256') == recipe_hash:
                continue
        original, sr = sf.read(source['raw'])
        y = highpass(original, sr, job['highpass_hz'])
        if job['kind'] == 'ui':
            raw_audio = extract_ui_cue(y, sr, job['max_seconds'])
            edited = raw_audio.copy()
            stats = None
        else:
            raw_audio = original
            edited = prepare_loop(y, sr) if job['loop'] else prepare_one_shot(y, sr)
            edited, stats = normalize_loudness(edited, sr, job['target_lufs'])
        raw = root / 'raw' / (job['id'] + '.wav')
        master = root / 'masters' / (job['id'] + '.wav')
        for p in (raw, master, dest):
            p.parent.mkdir(parents=True, exist_ok=True)
        stages = {p: p.with_stem(p.stem + '.staging') for p in (raw, master, dest)}
        journal = root / '.mastering' / (job['id'] + '.json')
        try:
            sf.write(stages[raw], raw_audio, sr, subtype='FLOAT')
            sf.write(stages[master], edited, sr, subtype='FLOAT')
            write_delivery(stages[dest], edited, sr)
            decoded, _ = sf.read(stages[dest])
            peak = true_peak_db(decoded)
            if peak >= -1:
                raise ValueError(f'Pico acima do limite: {dest}')
            audio_info = inspect_audio(decoded, sr)
            if job['loop']:
                audio_info.update({'seam_wav_delta': float(np.max(np.abs(edited[0] - edited[-1]))),
                                   'seam_encoded_delta': float(np.max(np.abs(decoded[0] - decoded[-1])))})
            m = {'job': job, 'file': str(dest), 'raw': str(raw), 'master': str(master),
                 'sha256': digest(stages[dest]), 'raw_sha256': digest(stages[raw]),
                 'master_sha256': digest(stages[master]), 'audio': audio_info,
                 'model': source['model'], 'model_revision': source.get('model_revision'),
                 'model_card_and_license': source.get('model_card_and_license'),
                 'source_job': source['job'], 'recipe_sha256': recipe_hash,
                 'processor_sha256': digest(Path(__file__)), 'quality_true_peak_4x_dbtp': peak,
                 'editing': 'highpass + isolated short excerpt' if job['kind'] == 'ui' else 'highpass + fades/crossfade + loudness',
                 'human_review': 'pending', 'runtime_integrated': False}
            if stats is not None:
                stats.update({'version': 'lufs-v1', 'true_peak_4x_dbtp': peak, 'highpass_hz': job['highpass_hz'],
                              'lufs': float(pyln.Meter(sr).integrated_loudness(decoded)) if len(decoded) >= .4 * sr else None})
                m['mastering'] = stats
            files = [{'dest': str(p), 'staged': str(staged),
                      'old_sha256': digest(p) if p.exists() else None,
                      'new_sha256': digest(staged)} for p, staged in stages.items()]
            write_json(journal, {'files': files, 'metadata_path': str(meta_path), 'metadata': m})
            finish_pending(journal)
        finally:
            if not journal.exists():
                for staged in stages.values():
                    staged.unlink(missing_ok=True)
        print('DERIVED', job['id'], audio_info['seconds'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--plan', type=Path, default=REPO / 'docs/design/audio-ajustes-mix.json')
    run(parser.parse_args().plan)
