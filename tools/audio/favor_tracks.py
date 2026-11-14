"""Produção e instalação localizada dos temas de história, preservando lugares."""
import argparse
import copy
import json
from pathlib import Path
import shutil

from install_game import load_music_records
from produce import digest, write_json

REPO = Path(__file__).resolve().parents[2]
PLAN = REPO / 'docs/design/audio-favores-complemento-jobs.json'
SELECTION = REPO / 'docs/design/audio-favores-selecao.json'
OUTPUT = Path('X:/audio-local/producao/requirements-whisper-20261111/favores-trilhas-20261114')
NEGATIVE = (' Instrumental only, no vocals, no singing, no humming, no choir, no spoken words, '
            'no syllables, no whistles, no applause, no sound effects. Sparse visual novel underscore, '
            'restrained dynamics, no dramatic climax, no abrupt fill, seamless repeated listening with dialogue.')


def additional_jobs():
    briefs = [
        ('helena', 78, '3', 3,
         'Three four meter, light acoustic piano in the middle register asks three brief unequal questions, '
         'dry pizzicato cello answers in the gaps. The third phrase ends open without resolution. '
         'Patient curiosity while arranging three cardboard presentation cards and reviewing an exam afterward. '
         'One repeated small motif, not a timer, not examination suspense, no triumphant cadence.'),
        ('jantar', 66, '3', 3,
         'Brazilian instrumental seresta waltz in three four meter. Low seven string nylon guitar walks a round bass line, '
         'soft piano replies with a tiny descending two note answer above long rests. '
         'Sharing kitchen work and a modest dinner at a student house, warm ordinary companionship. '
         'No cavaquinho, no samba two beat groove, no romantic serenade, no clinking cutlery effects.'),
        ('cineclube', 68, '4', 4,
         'Intimate chamber cinema foyer music, low chalumeau clarinet carries a short breathy four note question, '
         'widely spaced acoustic piano single notes answer after silence. Slow four four, almost no percussion, '
         'gentle curiosity before a screening and while arranging chairs. '
         'No reference to a known film theme, no projector effects, no mystery suspense, no romantic swell.'),
        ('varal', 72, '6', 3,
         'Airy six eight fingerpicked steel string guitar harmonics, a five note descending zigzag then a long rest, '
         'soft low wood resonance under two gently swaying groups of three. Almost no keyboard, no bowed strings. '
         'Ordinary hands hanging damp fabric after the rain, giving space to another persons decisions. '
         'Not a storm, no rain sound effects, no wistful romance, no garden lullaby, no flamenco.'),
        ('academia', 96, '4', 4,
         'A dry upright bass leads a compact five note staccato cell in the low register, open electric piano chords '
         'answer on the following bar, very sparse soft brush taps. Relaxed steady four four, modest syncopation. '
         'Listening to a community group at an accessible gym, participation is optional. '
         'No exercise countdown, no workout dance beat, no sports anthem, no pressure to keep up.'),
        ('voluntariado', 84, '4', 4,
         'Mid low wooden marimba leads two alternating three note questions with generous gaps, '
         'muted nylon guitar gives short offbeat answers and a soft bass holds the space. Light four four sway, '
         'no repeated piano lead. Sharing a realistic plan for a small notebook workshop at a community centre. '
         'Human and patient, no institutional happiness anthem, no compulsory optimism, no celebration for an unconfirmed plan.'),
        ('animais', 62, '4', 4,
         'Spacious low middle register acoustic fingerstyle guitar, four descending notes with the third delayed, '
         'open strings sustain between irregular long pauses, barely audible low dulcimer resonance. '
         'Loose slow four four without an obligatory percussion pulse, observing a dogs own pace and discussing care. '
         'No animal sound effects, no nursery tune, no adoption fanfare, no sentimental reward swell.'),
        ('campeonato', 104, '2', 2,
         'Small instrumental samba rock in two four meter driven by a rounded low electric bass syncopated riff, '
         'clean guitar short offbeat chords answer in a higher register, sparse quiet tamborim, very few elements. '
         'A neighbourhood football group checking a schedule, a single field and clear notices, not a match in progress. '
         'No cavaquinho lead, no brass, no crowd, no chant, no whistle, no stadium anthem, no victory fanfare.'),
    ]
    return [dict(id='music__favor_' + name, kind='music', seed=2026111420 + i,
                 bpm=bpm, timesignature=meter, beats_per_bar=beats, seconds=92,
                 prompt=brief + NEGATIVE, task_type='text2music', loop=True, target_lufs=-20,
                 path='entrega/music/favor_' + name + '.ogg',
                 selection_authority='delegated_production', individual_human_audition=False)
            for i, (name, bpm, meter, beats, brief) in enumerate(briefs)]


def create_plan():
    plan = dict(plan='docs/superpowers/plans/2026-11-14-evolucao-trilha-favores.md',
                output=str(OUTPUT), voices=[], jobs=additional_jobs())
    if PLAN.exists() and json.loads(PLAN.read_text(encoding='utf-8')) != plan:
        raise ValueError('Plano existente diverge; preservar e usar IDs novos.')
    write_json(PLAN, plan)
    entries = [dict(family='favor_' + family, source_plan='docs/design/audio-favores-piloto-jobs.json',
                    job_id='music__favor_piloto_' + candidate, selection_authority='author',
                    decision_message='msg_821fdf40c99d')
               for family, candidate in (('joice', 'joice_novo'), ('feira', 'feira'), ('nara', 'nara'), ('sergio', 'sergio_sintetico'))]
    entries += [dict(family=job['id'].removeprefix('music__'), source_plan=PLAN.relative_to(REPO).as_posix(),
                     job_id=job['id'], selection_authority='delegated_production',
                     decision_message='msg_821fdf40c99d') for job in plan['jobs']]
    selection = dict(author_choices='Joice B; Feira A; Nara A; Sérgio A',
                     production_authorization='Oito famílias adicionais, sem gate individual; não implica audição humana.',
                     entries=entries)
    if SELECTION.exists() and json.loads(SELECTION.read_text(encoding='utf-8')) != selection:
        raise ValueError('Seleção existente diverge; preservar as decisões do autor.')
    write_json(SELECTION, selection)
    print(PLAN)


def merge_music_manifest(manifest, additions):
    result = copy.deepcopy(manifest)
    files = {row['path']: row for row in result['files']}
    for family, row in additions:
        path = row['path']
        old_path = result['assets']['music'].get(family)
        if old_path is not None and old_path != path:
            raise ValueError('Família já ligada a outro arquivo: ' + family)
        if path in files and files[path] != row:
            raise ValueError('Entrega já registrada com outra receita: ' + path)
        result['assets']['music'][family] = path
        files[path] = row
    result['files'] = list(files.values())
    return result


def install():
    selections = json.loads(SELECTION.read_text(encoding='utf-8'))['entries']
    records = {}
    for source in {entry['source_plan'] for entry in selections}:
        records[source] = {m['job']['id']: m for m in load_music_records(REPO / source)}
    additions, copies = [], []
    for entry in selections:
        meta = records[entry['source_plan']][entry['job_id']]
        if digest(meta['master']) != meta['master_sha256']:
            raise ValueError('Master alterado: ' + entry['job_id'])
        if meta.get('raw_sha256') and digest(meta['raw']) != meta['raw_sha256']:
            raise ValueError('Raw alterado: ' + entry['job_id'])
        path = 'audio/local/music/' + entry['family'] + '.ogg'
        dest = REPO / 'game' / path
        if dest.exists() and digest(dest) != meta['sha256']:
            raise ValueError('Preservar entrega existente: ' + str(dest))
        additions.append((entry['family'], dict(path=path, sha256=meta['sha256'],
                          source_id=entry['job_id'], reference_sha256=meta.get('conditioning_reference_sha256'),
                          selection_authority=entry['selection_authority'])))
        copies.append((Path(meta['file']), dest))
    path = REPO / 'game/data/audio_local.json'
    old = json.loads(path.read_text(encoding='utf-8'))
    new = merge_music_manifest(old, additions)
    for source, dest in copies:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            shutil.copy2(source, dest)
    write_json(path, new)
    for entry in selections:
        meta = records[entry['source_plan']][entry['job_id']]
        meta.update(runtime_integrated=True, runtime_family=entry['family'],
                    raw_sha256=digest(meta['raw']),
                    selection_authority=entry['selection_authority'],
                    decision_message=entry['decision_message'],
                    human_review=('selected by author; no separate criterion-by-criterion listening claim'
                                  if entry['selection_authority'] == 'author' else
                                  'delegated production; no individual human audition claimed'))
        root = Path(json.loads((REPO / entry['source_plan']).read_text(encoding='utf-8'))['output'])
        write_json(root / 'metadata' / (entry['job_id'] + '.json'), meta)
    print('Installed', len(additions), 'story families; all place bindings preserved')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('plan', 'install'))
    args = parser.parse_args()
    create_plan() if args.command == 'plan' else install()
