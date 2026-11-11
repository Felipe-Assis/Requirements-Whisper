"""Prévia técnica de 38 s: escritório, ônibus e abrigo depois da chuva."""
import json
from math import gcd
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

from audio_edit import inspect_audio, write_delivery
from mastering import normalize_loudness, true_peak_db
from produce import digest, write_json

PACK = Path('X:/audio-local/producao/requirements-whisper-20261111')
ROOT = PACK / 'revisao-fluxo-20261111'
SR = 48000


def render():
    mix = np.zeros((38 * SR, 2), dtype=np.float64)
    stems = []

    def add(root, job_id, start, end, target=None, peak=None, fadein=1.5, fadeout=1.5, duck=False):
        m = json.loads((root / 'metadata' / (job_id + '.json')).read_text(encoding='utf-8'))
        if digest(m['file']) != m['sha256']:
            raise ValueError(f'Fonte modificada: {job_id}')
        y, sr = sf.read(m['file'], always_2d=True)
        if y.shape[1] == 1:
            y = np.repeat(y, 2, axis=1)
        common = gcd(sr, SR)
        y = resample_poly(y, SR // common, sr // common, axis=0)
        y = y[:round((end-start) * SR)].copy()
        if target is not None:
            y, _ = normalize_loudness(y, SR, target)
        if peak is not None:
            y *= peak / max(float(np.max(np.abs(y))), 1e-12)
        for length, beginning in ((fadein, True), (fadeout, False)):
            n = min(round(length * SR), len(y)//2)
            if n:
                ramp = np.sin(np.linspace(0, np.pi/2, n))
                if beginning:y[:n] *= ramp[:, None]
                else:y[-n:] *= ramp[::-1, None]
        if duck:
            # A queda começa antes da reação de Emily e volta sem salto depois dela.
            t = np.arange(len(y))/SR + start
            depth = 6 if m['job']['kind']=='music' else 3
            reduction = np.interp(t, [0,5.8,6,7.1,7.7,38], [0,0,depth,depth,0,0])
            y *= (10**(-reduction/20))[:,None]
        offset = round(start*SR)
        mix[offset:offset+len(y)] += y
        stems.append({'job':job_id,'source':m['file'],'sha256':m['sha256'],
                      'start':start,'end':end,'target_lufs':target,'peak_limit':peak,
                      'fadein':fadein,'fadeout':fadeout,'duck_for_voice':duck})

    add(ROOT,'music__saude_escuta',0,12,-24,fadein=.4,duck=True)
    add(ROOT,'eq__ambience__saude_escritorio',0,12,-30,fadein=.4,duck=True)
    add(PACK,'music__onibus',10.5,22,-24)
    add(ROOT,'eq__ambience__onibus',10.5,22,-28)
    add(PACK,'music__varal',20.5,38,-24,fadeout=2)
    add(ROOT,'ambience__after_rain_shelter',20.5,38,-28,fadeout=2)
    add(PACK,'voice_base__developer_requirements__percepcao__01',6,8,-18,fadein=.008,fadeout=.008)
    add(PACK,'ui__travel_accept',10.65,11.3,peak=.09,fadein=.003,fadeout=.003)
    add(ROOT,'eq__sfx__bus_brake__01',20,21.2,peak=.12,fadein=.015,fadeout=.08)
    peak = true_peak_db(mix)
    gain_db = min(0, -1.5-peak)
    mix *= 10**(gain_db/20)
    path = ROOT / 'audicao' / 'previa_transicoes.wav'
    path.parent.mkdir(parents=True, exist_ok=True)
    write_delivery(path,mix,SR)
    decoded, sr = sf.read(path)
    report={'purpose':'Demonstração técnica; não é uma cena integrada nem aprovação artística.',
            'file':str(path),'sha256':digest(path),'audio':inspect_audio(decoded,sr),
            'true_peak_4x_dbtp':true_peak_db(decoded),'final_gain_db':gain_db,
            'music_duck_db':6,'ambience_duck_db':3,'stems':stems}
    write_json(ROOT/'previa-transicoes.json',report)
    print(json.dumps({'preview':str(path),'seconds':report['audio']['seconds'],
                      'peak':report['true_peak_4x_dbtp']}))


if __name__ == '__main__':
    render()
