"""Prepara masters editados e volume de música, ambientes e efeitos físicos."""
import argparse
import json
from pathlib import Path
import numpy as np
import pyloudnorm as pyln
import soundfile as sf

from audio_edit import highpass, inspect_audio, prepare_loop, prepare_music_loop, prepare_one_shot, write_delivery
from mastering import normalize_loudness, true_peak_db
from produce import digest, write_json

ROOT = Path('X:/audio-local/producao/requirements-whisper-20261111')
TARGETS = {'music': -20, 'ambience': -26, 'sfx': -20}
VERSION = 'lufs-v1'


def finish_pending(journal):
    transaction = json.loads(journal.read_text(encoding='utf-8'))
    # Antes de trocar qualquer arquivo, conferir todos os destinos e stagings.
    for entry in transaction['files']:
        dest, staged = Path(entry['dest']), Path(entry['staged'])
        current = digest(dest) if dest.exists() else None
        if current not in {entry['old_sha256'], entry['new_sha256']}:
            raise ValueError(f'Arquivo modificado fora da produção: {dest}')
        if current != entry['new_sha256'] and (not staged.exists() or digest(staged) != entry['new_sha256']):
            raise ValueError(f'Staging incompleto: {staged}')
    for entry in transaction['files']:
        dest, staged = Path(entry['dest']), Path(entry['staged'])
        if not dest.exists() or digest(dest) != entry['new_sha256']:
            staged.replace(dest)
    write_json(Path(transaction['metadata_path']), transaction['metadata'])
    for entry in transaction['files']:
        Path(entry['staged']).unlink(missing_ok=True)
    journal.unlink()


def run():
    for journal in sorted((ROOT / '.mastering').glob('*.json')):
        finish_pending(journal)
    for path in sorted((ROOT / 'metadata').glob('*.json')):
        m = json.loads(path.read_text(encoding='utf-8'))
        job = m['job']
        if job['kind'] not in TARGETS:
            continue
        dest = Path(m['file'])
        if digest(dest) != m['sha256']:
            raise ValueError(f'Arquivo modificado fora da produção: {dest}')
        target_lufs = job.get('target_lufs', TARGETS[job['kind']])
        cutoff = job.get('highpass_hz', 0)
        if (m.get('mastering', {}).get('version') == VERSION
                and m['mastering'].get('target_lufs') == target_lufs
                and m['mastering'].get('highpass_hz', 0) == cutoff):
            continue
        y, sr = sf.read(m['raw'])
        if cutoff:
            y = highpass(y, sr, cutoff)
        if job['kind'] == 'music':
            y = prepare_music_loop(y, sr, job['bpm'], beats_per_bar=job.get('beats_per_bar', 4))
        elif job.get('loop'):
            y = prepare_loop(y, sr)
        else:
            y = prepare_one_shot(y, sr)
        y, stats = normalize_loudness(y, sr, target_lufs)
        master = ROOT / 'masters' / (job['id'] + '.wav')
        master.parent.mkdir(parents=True, exist_ok=True)
        master_stage = master.with_stem(master.stem + '.mastering')
        dest_stage = dest.with_stem(dest.stem + '.mastering')
        journal = ROOT / '.mastering' / (job['id'] + '.json')
        try:
            sf.write(master_stage, y, sr, subtype='FLOAT')
            write_delivery(dest_stage, y, sr)
            decoded, _ = sf.read(dest_stage)
            peak = true_peak_db(decoded)
            if peak >= -1:
                raise ValueError(f'Pico da entrega acima do limite: {dest}: {peak}')
            stats.update({'version': VERSION, 'true_peak_4x_dbtp': peak, 'highpass_hz': cutoff,
                          'method': 'pyloudnorm BS.1770; true peak aproximado com oversampling 4x',
                          'lufs': float(pyln.Meter(sr).integrated_loudness(decoded)) if len(decoded) >= .4 * sr else None})
            entries = [{'dest': str(target), 'staged': str(staged),
                        'old_sha256': digest(target) if target.exists() else None,
                        'new_sha256': digest(staged)}
                       for target, staged in [(master, master_stage), (dest, dest_stage)]]
            m.update({'master': str(master), 'master_sha256': digest(master_stage),
                      'sha256': digest(dest_stage), 'audio': inspect_audio(decoded, sr),
                      'mastering': stats, 'mastering_sha256': digest(Path(__file__))})
            if job.get('loop'):
                m['audio'].update({'seam_wav_delta': float(np.max(np.abs(y[0] - y[-1]))),
                                   'seam_encoded_delta': float(np.max(np.abs(decoded[0] - decoded[-1])))})
            write_json(journal, {'files': entries, 'metadata_path': str(path), 'metadata': m})
            finish_pending(journal)
        finally:
            # Um journal pendente guarda os stagings necessários à recuperação.
            if not journal.exists():
                master_stage.unlink(missing_ok=True)
                dest_stage.unlink(missing_ok=True)
        print('MASTER', job['id'], round(stats['lufs'], 2) if stats['lufs'] is not None else 'short', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=ROOT)
    ROOT = parser.parse_args().root
    run()
