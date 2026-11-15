from pathlib import Path
import os, sys, subprocess, hashlib, json, shutil

ROOT = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
WORK = Path('C:/Users/Felipe/orca/workspaces/Requirements-Whisper/jogabilidade-sol')
ASSETS = Path('C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/game')
SDK = Path('C:/Program Files (x86)/renpy-8.5.3-sdk')
PROJECT = ROOT / 'snapshot'

def git(*args):
    return subprocess.check_output(['git', '-C', str(WORK), *args])

mode = sys.argv[1]
if mode == 'setup':
    assert not PROJECT.exists(), PROJECT
    records = {}
    for rel in git('ls-tree', '-r', '--name-only', 'HEAD', '--', 'game').decode().splitlines():
        src = WORK / rel
        if src.suffix.lower() in {'.png', '.ogg', '.wav', '.mp3', '.webm', '.mp4'}:
            continue
        data = src.read_bytes()
        dst = PROJECT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        records[rel] = hashlib.sha256(data).hexdigest()
    (PROJECT / 'game/tests/zz_prova_searchpath.rpy').write_text('init -999 python:\n    config.searchpath.append(' + repr(str(ASSETS)) + ')\n', encoding='utf-8')
    report = {'head': git('rev-parse', 'HEAD').decode().strip(), 'branch': git('branch', '--show-current').decode().strip(), 'snapshot': str(PROJECT), 'assets_readonly': str(ASSETS), 'sources': records, 'sources_digest': hashlib.sha256(json.dumps(records, sort_keys=True).encode()).hexdigest(), 'retention': 'Exclusive snapshot retained for independent review; no deletion retry of previously blocked roots.'}
    (ROOT / 'baseline-sources.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(report['head'], len(records), report['sources_digest'])
elif mode == 'sync':
    for rel in ['game/story/favores/00_comum.rpy', 'game/story/favores/02_prova.rpy', 'game/tests/prova_confirmacao.rpy', 'game/tests/ajuda_desafios.rpy']:
        shutil.copyfile(WORK / rel, PROJECT / rel)
else:
    phase = sys.argv[2]
    selector = sys.argv[3] if len(sys.argv) > 3 else ''
    safe = selector.replace('::', '-') or 'all'
    log = ROOT / (phase + '-' + mode + '-' + safe + '.txt')
    env = dict(os.environ, RW_INSPECAO_DIR=str(ROOT / 'captures'), RW_INSPECAO_FASE=phase, TEMP=str(ROOT / 'temp'), TMP=str(ROOT / 'temp'))
    (ROOT / 'temp').mkdir(exist_ok=True)
    cmd = [str(SDK / 'lib/py3-windows-x86_64/python.exe'), str(SDK / 'renpy.py'), str(PROJECT), mode]
    if selector: cmd.append(selector)
    cmd += ['--savedir', str(ROOT / ('saves-' + phase + '-' + safe))]
    if mode == 'test': cmd += ['--hide-execution', 'all', '--overwrite-screenshots']
    # Preserve failure output and primary/secondary synthetic saves for review;
    # do not retry cleanup refused for other executions or touch their evidence.
    try:
        with log.open('wb') as stream:
            result = subprocess.run(cmd, stdout=stream, stderr=subprocess.STDOUT, env=env)
        print(log.read_text(encoding='utf-8', errors='replace')[-5500:])
        print('EXIT', result.returncode, 'LOG', log)
    finally:
        (ROOT / 'retention.txt').write_text('Owner Sol, task_6069fe3828d1: retain exclusive snapshot and synthetic saves until independent review; original Sonnet captures and all blocked cleanup roots untouched.\n', encoding='utf-8')
    sys.exit(result.returncode)
