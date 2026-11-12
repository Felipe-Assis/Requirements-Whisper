"""Plano e verificação do lote de situações, sem alterar a produção anterior."""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import welch

from audio_edit import inspect_audio, prepare_loop, write_delivery
from produce import digest, write_json

REPO = Path(__file__).resolve().parents[2]
BASE = Path('X:/audio-local/producao/requirements-whisper-20261111')
ROOT = BASE / 'trilhas-situacoes-20261111'
PLAN = REPO / 'docs/design/audio-trilhas-situacoes-jobs.json'
VARIANTS = [
    ('saude_foco', 'saude_escritorio', 86, .48, -20,
     'Focused dry sparse arrangement of the ByeByeFumo source motif. Muted electric piano, short acoustic guitar notes, quiet steady brushed tick, long gaps between phrases. Technical database modelling, implementation and code review with colleagues in a healthcare software office. Clear concentration rather than intimate consultation, no lyrical solo.'),
    ('saude_celebracao', 'saude_escritorio', 96, .46, -20,
     'Warm light small office birthday arrangement of the ByeByeFumo source motif. Soft acoustic guitar, smiling electric piano chords, gentle shaker and rounded bass, slightly lilting pulse. Friends sharing cake and handmade cards for a colleague, friendly collaborative warmth, modest scale, no crowd or party samples, no anthem.'),
    ('startup_foco', 'startup', 96, .46, -20,
     'Minimal concentration arrangement of the GranaGo source motif. Retain soft synthesizer plucks and rounded bass, strip back chord layers, short repeating two note figures and a dry half time rim pulse. Quiet classification of requirements, architecture, inspection and load testing at desks, deliberate and spacious rather than social.'),
    ('startup_tensao', 'startup', 104, .42, -20,
     'Restrained uncertain arrangement of the GranaGo source motif. Low soft synth plucks, muted rounded bass ostinato, suspended harmonies, thin dry ticking percussion with small pauses. A student app launch encounters store review and rollout pressure, colleagues solve a practical problem calmly. Small human stakes and contained urgency, no physical danger, no alarm or horror suspense.'),
    ('startup_celebracao', 'startup', 108, .46, -20,
     'Airy warm relaxed celebration arrangement of the GranaGo source motif. Open synth plucks, soft syncopated rounded bass, gentle shakers and understated acoustic guitar accents. Seven colleagues sharing pizza and guarana on a Botafogo rooftop after reaching one thousand beta students, glad but aware retention still needs work. No demo day pitch music, no stadium drop or triumphant fanfare.'),
    ('corporativo_foco', 'corporativo', 88, .48, -20,
     'Sparse precise concentration arrangement of the Compasso source motif. Dry muted plucks and soft low electric piano, steady unobtrusive bass, very light rim taps with space between phrases. Reading legacy system code and documenting dependencies during a regular office day, patient analytical attention, no boardroom drama and no night shift drone.'),
    ('corporativo_tensao', 'corporativo', 92, .42, -20,
     'Contained tension arrangement of the Compasso source motif. Low precise soft pluck ostinato, restrained dry pulse, suspended electric piano intervals, few instruments and long breaths. At 2 AM a historical data load fails the zero corruption criterion; colleagues calmly choose partial rollback before the approved change window ends. Uncertain and humane, no emergency siren, no thriller rise, no catastrophe.'),
    ('corporativo_celebracao', 'corporativo', 96, .46, -20,
     'Warm understated recognition arrangement of the Compasso source motif. Familiar precise plucks softened by electric piano, rounded bass and gentle brushed percussion, open restful harmonies. Colleagues honour twenty five years of service with cake, signed card and a new mug, appreciative and lightly joyful with room for reflective dialogue. No corporate promotional anthem, no victory fanfare, no claim that unfinished work is complete.'),
]


def create_plan():
    jobs = []
    for index, (family, source, bpm, strength, lufs, prompt) in enumerate(VARIANTS):
        meta = json.loads((BASE / 'metadata' / ('music__' + source + '.json')).read_text(encoding='utf-8'))
        raw = Path(meta['raw'])
        y, sr = sf.read(raw)
        # Cover usa a duração do áudio condicionado, ignorando duration.
        # Estender só esta cópia permite entregar loops longos e preservar o raw.
        reference = ROOT / 'referencias' / (source + '_88s.wav')
        reference.parent.mkdir(parents=True, exist_ok=True)
        if not reference.exists():
            tiled = np.tile(prepare_loop(y, sr), (2, 1))[:88 * sr]
            sf.write(reference, tiled, sr, subtype='FLOAT')
        jobs.append(dict(id='music__' + family, kind='music', prompt=prompt +
                         f' {bpm} BPM, seamless repeating instrumental visual novel underscore, sparse arrangement, no vocals, no choir, no spoken words, no dramatic climax.',
                         seed=202611110 + index, bpm=bpm, seconds=88, loop=True,
                         path='entrega/music/' + family + '.ogg', task_type='cover',
                         src_audio=str(reference), src_audio_sha256=digest(reference),
                         original_reference=str(raw), original_reference_sha256=digest(raw),
                         reference_preparation='repeat edited source loop, trim to 88 seconds; original unchanged',
                         audio_cover_strength=strength, target_lufs=lufs))
    write_json(PLAN, dict(plan='docs/design/audio-trilhas-lugares-situacoes.md', output=str(ROOT), voices=[], jobs=jobs))
    print(PLAN, flush=True)


def features(y, sr):
    mono = y.mean(axis=1) if y.ndim == 2 else y
    freq, power = welch(mono, sr, nperseg=4096)
    bands = np.array([power[(freq >= lo) & (freq < hi)].sum()
                      for lo, hi in [(0, 120), (120, 400), (400, 1200), (1200, 4000), (4000, 24000)]])
    bands /= max(bands.sum(), 1e-12)
    return {'centroid_hz': float((freq * power).sum() / max(power.sum(), 1e-12)),
            'spectral_bands': bands.tolist()}


def verify():
    import pyloudnorm as pyln
    from mastering import normalize_loudness, true_peak_db
    plan = json.loads(PLAN.read_text(encoding='utf-8'))
    rows = []
    for job in plan['jobs']:
        path = ROOT / 'metadata' / (job['id'] + '.json')
        m = json.loads(path.read_text(encoding='utf-8'))
        dest = Path(m['file'])
        assert digest(dest) == m['sha256'], dest
        assert digest(job['original_reference']) == job['original_reference_sha256']
        assert digest(job['src_audio']) == job['src_audio_sha256']
        y, sr = sf.read(m['raw'])
        from audio_edit import prepare_music_loop
        edited = prepare_music_loop(y, sr, job['bpm'])
        edited, levels = normalize_loudness(edited, sr, job['target_lufs'])
        master = ROOT / 'masters' / (job['id'] + '.wav')
        master.parent.mkdir(parents=True, exist_ok=True)
        sf.write(master, edited, sr, subtype='PCM_24')
        write_delivery(dest, edited, sr)
        decoded, dsr = sf.read(dest)
        info = inspect_audio(decoded, dsr)
        info.update(seam_wav_delta=float(np.max(np.abs(edited[0] - edited[-1]))),
                    seam_encoded_delta=float(np.max(np.abs(decoded[0] - decoded[-1]))),
                    true_peak_4x_dbtp=true_peak_db(decoded),
                    integrated_lufs=float(pyln.Meter(dsr).integrated_loudness(decoded)),
                    clipped_samples=int(np.count_nonzero(np.abs(decoded) >= 1)))
        assert 75 <= info['seconds'] <= 90, info
        assert info['rms'] > .001 and info['peak'] < 1 and info['true_peak_4x_dbtp'] <= -2
        assert info['seam_encoded_delta'] < .025, info
        assert levels['peak_limited'] or abs(info['integrated_lufs'] - job['target_lufs']) < .5, info
        base, bsr = sf.read(job['original_reference'])
        original_features, variant_features = features(base, bsr), features(decoded, dsr)
        band_distance = float(np.sum(np.abs(np.array(original_features['spectral_bands']) - variant_features['spectral_bands'])))
        assert digest(m['raw']) != digest(job['original_reference'])
        m.setdefault('premaster_delivery_sha256', m['sha256'])
        m.update(job=job, conditioning_reference_sha256=job['src_audio_sha256'],
                 raw_sha256=digest(m['raw']), sha256=digest(dest), audio=info,
                 master=str(master), master_sha256=digest(master),
                 mastering=levels, human_review='pending; no subjective listening claimed')
        write_json(path, m)
        audition = ROOT / 'audicao'
        audition.mkdir(exist_ok=True)
        sf.write(audition / (job['id'] + '_trecho.wav'), decoded[15 * dsr:27 * dsr], dsr, subtype='PCM_16')
        sf.write(audition / (job['id'] + '_emenda.wav'), np.concatenate([decoded[-2 * dsr:], decoded[:2 * dsr]]), dsr, subtype='PCM_16')
        rows.append(dict(id=job['id'], sha256=m['sha256'], audio=info, mastering=levels,
                         source=original_features, variant=variant_features, spectral_band_l1_difference=band_distance))
        print(job['id'], info['seconds'], 'LUFS', round(levels['lufs'], 2), 'difference', round(band_distance, 3), flush=True)
    comparisons = []
    for index, left in enumerate(rows):
        for right in rows[index + 1:]:
            if left['id'].split('__')[1].split('_')[0] != right['id'].split('__')[1].split('_')[0]:
                continue
            distance = float(np.sum(np.abs(np.array(left['variant']['spectral_bands']) -
                                          right['variant']['spectral_bands'])))
            comparisons.append(dict(left=left['id'], right=right['id'],
                                    spectral_band_l1_difference=distance))
    write_json(ROOT / 'verificacao-situacoes.json', dict(
        technical_pass=True, subjective_review='pending', files=rows,
        within_route_comparisons=comparisons,
        contrast_note='Spectral distances describe signal differences; they do not establish musical suitability.'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['plan', 'verify'])
    args = parser.parse_args()
    create_plan() if args.command == 'plan' else verify()
