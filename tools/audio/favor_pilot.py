"""Prepara seis candidatas revisáveis; não instala nem escolhe música."""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf

from audio_edit import prepare_loop
from produce import digest, write_json

REPO = Path(__file__).resolve().parents[2]
BASE = Path('X:/audio-local/producao/requirements-whisper-20261111')
OUTPUT = BASE / 'favores-piloto-20261114'
PLAN = REPO / 'docs/design/audio-favores-piloto-jobs.json'
NEGATIVE = (' Instrumental only, no vocals, no singing, no humming, no choir, '
            'no spoken words, no syllables, no whistles, no applause, no dramatic climax. '
            'Sparse seamless visual novel underscore with long rests and room for dialogue.')


def candidate_jobs():
    briefs = [
        ('joice_cover', 'joice', 82, 'cover',
         'Rearrange the supplied source motif, preserve its acoustic nylon guitar and warm electric piano identity. '
         'A short ascending three note question with last note held, answered occasionally by low register viola pizzicato and short bows. '
         'Friendly companionship while making a garment, walking around campus and choosing a private photograph. '
         'Viola is a second voice, never a lyrical solo; no romantic swell, no award crescendo.'),
        ('joice_novo', 'joice', 82, 'text2music',
         'A single recurring three note ascending motif, last note held, on sparse nylon guitar answered by warm electric piano. '
         'Low viola short bow replies and pizzicato in the gaps, not a lyrical solo. '
         'Ordinary friendly companionship, curiosity and agency, no romantic swell, no melancholy imposed on a refused photo, no award crescendo.'),
        ('feira', 'feira', 94, 'text2music',
         'Small Brazilian instrumental choro samba in two four meter. Cavaquinho carries short syncopated questions, '
         'seven string guitar answers, gentle pandeiro and quiet bass. Browsing repaired objects and sharing a recipe at a neighbourhood fair. '
         'No samba choir, no whistle, no brass, no radio effect, no festival fanfare.'),
        ('nara', 'portfolio', 76, 'text2music',
         'Solo foreground nylon guitar tremolo alternating with a descending arpeggio, warm low register, '
         'light Phrygian colour and gentle uneven breathing between phrases. Comparing printed pages and discussing attribution in a gallery. '
         'No rasgueado, no castanets, no handclaps, no jaleo, no flamenco singing, no romantic serenade.'),
        ('sergio_sintetico', 'catalogo', 86, 'text2music',
         'Warm dry analogue synthesizer short regular cells, a pattern that gradually leaves notes out, '
         'quiet steady electronic pulse, sparse low notes and ample silence. Repairing objects and checking a smaller printed catalogue on a workbench. '
         'No arpeggiator rush, no beeps, no thriller drone, no startup pitch climax.'),
        ('sergio_acustico', 'catalogo', 86, 'text2music',
         'A small low kalimba plays a regular short pattern that gradually leaves notes out, '
         'muted felt piano answers with isolated low chords, restrained wooden taps, no guitar lead. '
         'An ordinary repair workbench and a printed catalogue becoming smaller and clearer. '
         'No nursery lullaby, no cute toy sounds, no sentimental music box flourish.'),
    ]
    return [dict(id='music__favor_piloto_' + name, kind='music', comparison=group,
                 prompt=prompt + NEGATIVE, seed=2026111400 + i, bpm=bpm, seconds=88,
                 loop=True, task_type=task, target_lufs=-20,
                 path='entrega/music/favor_piloto_' + name + '.ogg')
            for i, (name, group, bpm, task, prompt) in enumerate(briefs)]


def create_plan():
    jobs = candidate_jobs()
    meta = json.loads((BASE / 'metadata/music__joice.json').read_text(encoding='utf-8'))
    raw = Path(meta['raw'])
    reference = OUTPUT / 'referencias/joice_88s.wav'
    preparation = dict(original=str(raw), original_sha256=digest(raw),
                       recipe='prepare_loop; repeat; trim to 88 seconds; FLOAT WAV')
    recipe_path = reference.with_suffix('.json')
    if reference.exists():
        recorded = json.loads(recipe_path.read_text(encoding='utf-8'))
        if any(recorded.get(k) != v for k, v in preparation.items()) or recorded['sha256'] != digest(reference):
            raise ValueError('Referência existente diverge; preservar e usar outro ID.')
    else:
        if recipe_path.exists():
            raise ValueError('Receita sem referência; investigar antes de reconstruir.')
        audio, sr = sf.read(raw)
        loop = prepare_loop(audio, sr)
        repeats = int(np.ceil(88 * sr / len(loop)))
        reference.parent.mkdir(parents=True, exist_ok=True)
        sf.write(reference, np.concatenate([loop] * repeats)[:88 * sr], sr, subtype='FLOAT')
        write_json(recipe_path, dict(preparation, sha256=digest(reference)))
    jobs[0].update(src_audio=str(reference), src_audio_sha256=digest(reference),
                   original_reference=str(raw), original_reference_sha256=digest(raw),
                   audio_cover_strength=.46, reference_preparation=preparation['recipe'])
    plan = dict(plan='docs/superpowers/plans/2026-11-14-evolucao-trilha-favores.md',
                output=str(OUTPUT), voices=[], jobs=jobs)
    if PLAN.exists() and json.loads(PLAN.read_text(encoding='utf-8')) != plan:
        raise ValueError('Plano existente diverge; usar uma revisão com IDs novos.')
    write_json(PLAN, plan)
    print(PLAN)


if __name__ == '__main__':
    argparse.ArgumentParser(description=__doc__).parse_args()
    create_plan()
