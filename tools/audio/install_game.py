"""Instala somente arquivos escolhidos; modelos e alternativas não entram no jogo."""
import hashlib
import json
from pathlib import Path
import re
import shutil

REPO=Path(__file__).resolve().parents[2]
ROOT=Path('X:/audio-local/producao/requirements-whisper-20261111')


def select_assets(records):
    result={kind:{} for kind in ('music','ambience','sfx','ui')}
    for m in sorted(records,key=lambda m:m['job']['id']):
        job=m['job'];kind=job['kind'];jid=job['id']
        if kind not in result:continue
        normalized=jid.removeprefix('eq__')
        parts=normalized.split('__');name=parts[1]
        if kind=='sfx' and parts[-1]!='01':continue
        previous=result[kind].get(name)
        if previous is None or job.get('runtime_preferred') or (not previous['job'].get('runtime_preferred') and jid.startswith(('eq__','ui_excerpt__'))):
            result[kind][name]=m
    return result


def load_delivery_records(plan_path, kind='music'):
    """Só aceita o lote completo e a direção que produziu cada arquivo."""
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    root = Path(plan['output'])
    records = []
    seen = set()
    for job in plan['jobs']:
        if job['kind'] != kind or job['id'] in seen:
            raise ValueError(f"Job musical inválido ou duplicado: {job['id']}")
        seen.add(job['id'])
        meta = json.loads((root/'metadata'/(job['id']+'.json')).read_text(encoding='utf-8'))
        if meta['job'] != job or Path(meta['file']).resolve() != (root/job['path']).resolve():
            raise ValueError(f"Direção/entrega musical desatualizada: {job['id']}")
        checks = [(Path(meta['file']), meta['sha256'])]
        if job.get('src_audio'):
            if meta.get('conditioning_reference_sha256') != job['src_audio_sha256']:
                raise ValueError(f"Referência musical desatualizada: {job['id']}")
            checks.append((Path(job['src_audio']), job['src_audio_sha256']))
        if job.get('original_reference'):
            checks.append((Path(job['original_reference']), job['original_reference_sha256']))
        for path, expected in checks:
            if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                raise ValueError(f"Áudio musical alterado: {path}")
        records.append(meta)
    return records


def load_music_records(plan_path):
    return load_delivery_records(plan_path, kind='music')


def remap_bindings(bindings, paths):
    def installed(kind, source):
        return paths[kind][Path(source).stem]

    return {
        alias: {
            **binding,
            'music': installed('music', binding['music']) if binding['music'] else None,
            'ambience': installed('ambience', binding['ambience']),
            'route_music': {route: installed('music', path) for route, path in binding['route_music'].items()},
            'layers': [{**layer, 'path': installed('ambience', layer['path'])} for layer in binding['layers']],
        }
        for alias, binding in bindings.items()
    }


def install():
    manifest_path = REPO/'game/data/audio_local.json'
    if not manifest_path.is_file():
        raise FileNotFoundError(f'Recupere {manifest_path} do Git antes de instalar o áudio.')
    previous = json.loads(manifest_path.read_text(encoding='utf-8'))
    scenario_bindings = previous['bindings']
    records=[json.loads(p.read_text(encoding='utf-8')) for root in (ROOT,ROOT/'revisao-fluxo-20261111') for p in (root/'metadata').glob('*.json')]
    music_plan = REPO/'docs/design/audio-trilhas-situacoes-jobs.json'
    if music_plan.exists():
        records += load_music_records(music_plan)
    scene_plan = REPO/'docs/design/audio-transicoes-jobs.json'
    if scene_plan.exists():
        records += load_delivery_records(scene_plan, kind='ui')
    assets=select_assets(records);files=[]
    paths = {
        kind: {name: f'audio/local/{kind}/{name}{Path(record["file"]).suffix}' for name, record in items.items()}
        for kind, items in assets.items()
    }
    bindings = remap_bindings(scenario_bindings, paths)
    def copy(source,relative,jid,reference=None):
        source=Path(source);dest=REPO/'game'/relative
        digest=hashlib.sha256(source.read_bytes()).hexdigest()
        dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists() or hashlib.sha256(dest.read_bytes()).hexdigest()!=digest:shutil.copy2(source,dest)
        files.append({'path':relative,'sha256':digest,'source_id':jid,'reference_sha256':reference})
        return relative
    for kind,items in assets.items():
        for name,m in items.items():
            if kind == 'sfx' and name == 'alarm_clock':
                # O bip é do próprio projeto (tools/audio/despertador.py); a geração ficou concentrada em 8 kHz.
                paths[kind][name]=copy(REPO/'game/audio/local/sfx/alarm_clock.ogg',
                    'audio/local/sfx/alarm_clock.ogg','projeto__despertador')
                continue
            assert hashlib.sha256(Path(m['file']).read_bytes()).hexdigest()==m['sha256']
            copy(m['file'], paths[kind][name], m['job']['id'])
    # A versão curta do epílogo viaja com o jogo. As tomadas brutas ficam fora dele.
    interruptor = 'audio/local/ui/epilogo_interruptor.wav'
    paths['ui']['epilogo_interruptor'] = copy(REPO/'game'/interruptor, interruptor, 'stable_audio3__epilogo_interruptor__a')
    bank=json.loads((REPO/'docs/design/audio-vozes-banco.json').read_text(encoding='utf-8'))
    assert not bank['errors'] and not bank['missing'] and not bank['needs_retry']
    voices={}
    for cell in bank['cells']:
        cid=cell['character'];reaction=cell['reaction'];take=cell['preferred']
        voices.setdefault(cid,{})[reaction]=copy(take['file'],f'audio/local/voice/{cid}/{reaction}.wav',take['id'],take['reference_sha256'])
    old_map={'alarm_clock':'alarm_clock','computer_typing':'typing_short','teclado':'typing_short','notebook_open':'laptop_open',
             'cell_vibration':'cell_vibration','abrindo_porta':'door_enter','xicara_cafe':'cup_place','phone_rining':'phone_ring_soft',
             'aplausos':'applause_small','passos':'walk_sidewalk','steps':'walk_tile','bus':'bus_door'}
    legacy={f'audio/effects/{old}.ogg':paths['sfx'][new] for old,new in old_map.items()}
    legacy.update({'audio/effects/feedback_positive.ogg':paths['ui']['minigame_check'],
                   'audio/effects/recompensa.ogg':paths['ui']['reward_object'],
                   'audio/effects/ambiente_reuniao.ogg':paths['ambience']['cab'],
                   # Dois nomes para a mesma gravação. O pacote leva só a primeira (options.rpy).
                   'audio/music/office_focused_2 - Evgeny Bardyuzha - Stay Focused.mp3':
                       'audio/music/office_focused - Evgeny Bardyuzha - Stay Focused.mp3'})
    legacy_music=re.findall(r'=\s*"([^"]+)"',(REPO/'game/data/audio_library.rpy').read_text(encoding='utf-8'))
    plan=json.loads((REPO/'docs/design/audio-producao-jobs.json').read_text(encoding='utf-8'))
    literal_speakers={v['name']:v['id'] for v in plan['voices']}
    manifest={'assets':paths,'voices':voices,'bindings':bindings,'legacy_sfx':legacy,'legacy_music':legacy_music,'literal_speakers':literal_speakers,'files':files}
    # Os temas aprovados ficam no Git, fora dos lotes de produção originais.
    manifest['secondary_music'] = previous['secondary_music']
    manifest['music_trim'] = previous['music_trim']
    delivered = {f['path']: f for f in previous['files']}
    for key, path in previous['assets']['music'].items():
        if key.endswith(('_calma', '_media', '_agitada')):
            record = delivered[path]
            if hashlib.sha256((REPO / 'game' / path).read_bytes()).hexdigest() != record['sha256']:
                raise ValueError(f'Tema alterado fora do manifesto: {path}')
            paths['music'][key] = path
            files.append(record)
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'installed':len(files),'bytes':sum((REPO/'game'/f['path']).stat().st_size for f in files),
                      'families':{k:len(v) for k,v in paths.items()},'voices':len(voices),'scenarios':len(bindings)}))
    if (REPO / 'docs/design/audio-favores-selecao.json').exists():
        from favor_tracks import install as install_story_tracks
        install_story_tracks()
    if (REPO / 'docs/design/audio-vozes-variantes-20261114.json').exists():
        # Feedback fb_* e variantes de voz (E7) são reaplicados sobre o manifesto.
        import sys
        sys.argv = sys.argv[:1]
        from install_reacoes import main as install_reactions
        install_reactions()


if __name__=='__main__':install()
