"""Matriz do resolvedor e resumo dos percursos SDK; não substitui audição."""
import ast
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import textwrap

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from tools.test_favores_integracao import FavoresNucleoTests
from tools.test_audio_music_direction import rules


def render(trace_dir=Path('X:/dev-tmp/Requirements-Whisper/favores-piloto-20261114')):
    fixture = FavoresNucleoTests()
    fixture.setUp()
    ns = fixture.ns
    current = rules()
    source = subprocess.check_output(['git', 'show', '8db3507:game/logic/audio_local.rpy'], cwd=REPO).decode('utf-8')
    tree = ast.parse(textwrap.dedent(source.split('init 20 python:\n', 1)[1]))
    baseline = dict(RW_AUDIO=current['RW_AUDIO'], RW_AUDIO_ASSETS=current['RW_AUDIO_ASSETS'])
    exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef)], type_ignores=[]), '<baseline 8db3507>', 'exec'), baseline)
    rows = []
    for favor, history in ns['FAVORES_HISTORIAS'].items():
        for stage in history['etapas']:
            for hour, period in ((15, 'tarde'), (21, 'noite')):
                fixture.periodo = period
                fixture.store.im_semana_atual = stage['semana_min']
                room = ns['FAVORES_ETAPA_POI'][favor][stage['id']]
                bg = ('bg campus_sala_' + ('noite' if hour == 21 else 'dia') if room == 'campus_sala'
                      else 'bg mostra_auditorio' if room == 'cidade_oficina'
                      else 'bg ' + ns['favor_sala_bg'](room, stage['semana_min']))
                for route in ('saude', 'startup', 'corporativo'):
                    for cinema in (('roda', 'curta') if favor == 'cineclube' and stage['id'] == 'evento' else (None,)):
                        before = baseline['rw_audio_resolve'](bg, route, history['label'], stage['id'], cinema)
                        after = current['rw_audio_resolve'](bg, route, history['label'], stage['id'], cinema)
                        direction = current['rw_audio_direction'](bg, route, history['label'])
                        rows.append(dict(favor=favor, etapa=stage['id'], rota=route, hora=hour,
                                         sala=room, fundo=bg, marcador=history['label'], formato=cinema or '',
                                         minutos_planejados=stage['minutos'],
                                         musica_base=before[0] if before else 'sem binding',
                                         musica_historia=after[0] if after else 'sem binding',
                                         ganho=direction[1],
                                         escopo='resolvedor puro; não é percurso nem escuta'))
    path = REPO / 'docs/guia/audio-favores-matriz.csv'
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    folder = trace_dir
    traces = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(folder.glob('percurso_*.json'))]
    report = dict(baseline='8db3507; pure resolver against current installed music manifest',
                  matrix_rows=len(rows), stories=15, traces=traces,
                  limits=['Percursos SDK cobrem primeira etapa nas três rotas, não campanha inteira.',
                          'Matriz inclui etapas e noite por cálculo; não prova que cada combinação foi percorrida.',
                          'Posição positiva é início do decodificador, não escuta humana.',
                          'Aceite, recusa, cancelamento, continuidade e todas as escolhas têm coberturas distintas.'])
    report['runtime_source_sha256'] = {
        name: hashlib.sha256((REPO / name).read_bytes()).hexdigest()
        for name in ('game/logic/audio_local.rpy', 'game/logic/music_player.rpy',
                     'game/scripts/mechanics/favores_interacao.rpy',
                     'game/scripts/mechanics/inventory_screen.rpy',
                     'game/scripts/mechanics/music_player.rpy', 'game/logic/state_time.rpy',
                     'game/logic/intermissao.rpy')}
    checks = []
    for suite in ('audio_favores_percursos', 'audio_favores_entrega', 'music_player', 'audio_direction', 'audio_cenarios', 'audio_favor_piloto'):
        path = folder / ('sdk-' + suite + '-final.log')
        if path.exists():
            raw = path.read_bytes()
            text = raw.decode('utf-16') if raw.startswith(b'\xff\xfe') else raw.decode('utf-8-sig')
            checks.append(dict(suite=suite, passed='Status: PASSED' in text,
                               summary=[line for line in text.splitlines() if any(s in line for s in ('Test cases :', 'Assertions :', 'Time:', 'Status:'))]))
    report['sdk_checks'] = checks
    (REPO / 'docs/design/audio-favores-percursos-evidencias.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(len(rows), 'matrix rows;', len(traces), 'SDK traces')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trace-dir', type=Path, default=Path('X:/dev-tmp/Requirements-Whisper/favores-piloto-20261114'))
    render(parser.parse_args().trace_dir)
