"""Prepara masters editados e volume de música, ambientes e efeitos físicos."""
import json
from pathlib import Path
import numpy as np
import pyloudnorm as pyln
import soundfile as sf

from audio_edit import inspect_audio, prepare_loop, prepare_music_loop, prepare_one_shot, write_delivery
from mastering import normalize_loudness, true_peak_db
from produce import digest, write_json

ROOT = Path('X:/audio-local/producao/requirements-whisper-20261111')
TARGETS = {'music': -20, 'ambience': -26, 'sfx': -20}
VERSION = 'lufs-v1'


def run():
    for path in sorted((ROOT / 'metadata').glob('*.json')):
        m = json.loads(path.read_text(encoding='utf-8'))
        job = m['job']
        if job['kind'] not in TARGETS:
            continue
        dest = Path(m['file'])
        if digest(dest) != m['sha256']:
            raise ValueError(f'Arquivo modificado fora da produção: {dest}')
        if m.get('mastering', {}).get('version') == VERSION:
            continue
        y, sr = sf.read(m['raw'])
        if job['kind'] == 'music':
            y = prepare_music_loop(y, sr, job['bpm'])
        elif job.get('loop'):
            y = prepare_loop(y, sr)
        else:
            y = prepare_one_shot(y, sr)
        y, stats = normalize_loudness(y, sr, TARGETS[job['kind']])
        master = ROOT / 'masters' / (job['id'] + '.wav')
        master.parent.mkdir(parents=True, exist_ok=True)
        sf.write(master, y, sr, subtype='FLOAT')
        write_delivery(dest, y, sr)
        decoded, _ = sf.read(dest)
        peak = true_peak_db(decoded)
        if peak >= -1:
            raise ValueError(f'Pico da entrega acima do limite: {dest}: {peak}')
        stats.update({'version': VERSION, 'true_peak_4x_dbtp': peak,
                      'method': 'pyloudnorm BS.1770; true peak aproximado com oversampling 4x',
                      'lufs': float(pyln.Meter(sr).integrated_loudness(decoded)) if len(decoded) >= .4 * sr else None})
        m.update({'master': str(master), 'master_sha256': digest(master),
                  'sha256': digest(dest), 'audio': inspect_audio(decoded, sr),
                  'mastering': stats, 'mastering_sha256': digest(Path(__file__))})
        if job.get('loop'):
            m['audio'].update({'seam_wav_delta': float(np.max(np.abs(y[0] - y[-1]))),
                               'seam_encoded_delta': float(np.max(np.abs(decoded[0] - decoded[-1])))})
        write_json(path, m)
        print('MASTER', job['id'], round(stats['lufs'], 2) if stats['lufs'] is not None else 'short', flush=True)


if __name__ == '__main__':
    run()
