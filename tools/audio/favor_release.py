"""Audita a entrega instalada e monta a audioteca, sem julgar música por sinal."""
import html
import json
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy.signal import welch

from audio_edit import inspect_audio
from favor_tracks import REPO, SELECTION, OUTPUT
from install_game import load_music_records
from mastering import true_peak_db
from produce import digest, write_json

TITLES = {
    'joice': ('Recortes em movimento', 'Concurso, Campus pelo avesso e Uma foto só minha'),
    'feira': ('Trocas e achados', 'Feira'), 'nara': ('As casas acordadas', 'Portfólio'),
    'sergio': ('O catálogo que encolheu', 'Catálogo'), 'helena': ('Três cartões', 'Mostra e Prova fora do evento'),
    'jantar': ('Mesa compartilhada', 'Jantar'), 'cineclube': ('Cadeiras e histórias', 'Cineclube fora dos trechos silenciosos'),
    'varal': ('Entre fios de chuva', 'Varal depois da chuva'), 'academia': ('Cada um no seu passo', 'Academia'),
    'voluntariado': ('Um sábado possível', 'Voluntariado'), 'animais': ('Tempo de observar', 'Animais'),
    'campeonato': ('Um campo, quatro times', 'Campeonato'),
}


def render():
    selection = json.loads(SELECTION.read_text(encoding='utf-8'))
    manifest = json.loads((REPO / 'game/data/audio_local.json').read_text(encoding='utf-8'))
    records = {source: {m['job']['id']: m for m in load_music_records(REPO / source)}
               for source in {e['source_plan'] for e in selection['entries']}}
    rows = []
    for entry in selection['entries']:
        meta = records[entry['source_plan']][entry['job_id']]
        family = entry['family']
        file = REPO / 'game' / manifest['assets']['music'][family]
        if digest(file) != meta['sha256']:
            raise ValueError('Runtime diverge da entrega: ' + family)
        if digest(meta['master']) != meta['master_sha256'] or digest(meta['raw']) != meta['raw_sha256']:
            raise ValueError('Fonte ou master diverge do registro: ' + family)
        audio, sr = sf.read(file, always_2d=True)
        info = inspect_audio(audio, sr)
        mono = audio.mean(axis=1)
        freq, power = welch(mono, sr, nperseg=4096)
        bands = np.array([power[(freq >= lo) & (freq < hi)].sum()
                          for lo, hi in ((0, 120), (120, 400), (400, 1200), (1200, 4000), (4000, 24000))])
        bands /= max(bands.sum(), 1e-12)
        info.update(integrated_lufs=float(pyln.Meter(sr).integrated_loudness(audio)),
                    true_peak_dbtp=true_peak_db(audio),
                    seam_encoded_delta=float(np.max(np.abs(audio[0] - audio[-1]))),
                    clipped_samples=int(np.count_nonzero(np.abs(audio) >= 1)),
                    spectral_bands=bands.tolist())
        if not (80 < info['seconds'] < 96 and info['true_peak_dbtp'] <= -1 and info['clipped_samples'] == 0):
            raise ValueError('Falha técnica: ' + family)
        levels = meta.get('mastering', {})
        if not levels.get('peak_limited') and abs(info['integrated_lufs'] - meta['job']['target_lufs']) > .5:
            raise ValueError('Loudness fora da receita: ' + family)
        if info['seam_encoded_delta'] >= .025:
            raise ValueError('Descontinuidade de borda: ' + family)
        title, stories = TITLES[family.removeprefix('favor_')]
        rows.append(dict(**entry, title=title, stories=stories,
                         runtime_path=manifest['assets']['music'][family],
                         sha256=meta['sha256'], raw=meta['raw'], raw_sha256=digest(meta['raw']),
                         master=meta['master'], master_sha256=digest(meta['master']),
                         producer_sha256=meta['producer_sha256'], editor_sha256=meta['editor_sha256'],
                         model=meta['model'], model_revision=meta['model_revision'], job=meta['job'],
                         mastering=levels, audio=info,
                         individual_human_audition_claimed=False,
                         artistic_selection='explicit author choice' if entry['selection_authority'] == 'author' else 'delegated production, no individual artistic approval claimed'))
        print(family, round(info['seconds'], 2), round(info['integrated_lufs'], 2), round(info['true_peak_dbtp'], 2), flush=True)
    by_family = {row['family']: row for row in rows}
    comparisons = []
    for left, right in (('feira', 'campeonato'), ('jantar', 'feira'), ('nara', 'sergio'),
                        ('joice', 'varal'), ('academia', 'animais'), ('voluntariado', 'jantar')):
        a, b = by_family['favor_' + left], by_family['favor_' + right]
        comparisons.append(dict(left=a['family'], right=b['family'],
                                spectral_band_l1=float(np.sum(np.abs(np.array(a['audio']['spectral_bands']) - np.array(b['audio']['spectral_bands'])))),
                                note='Diferença de sinal; não comprova gênero, contraste percebido, conforto ou ausência de voz.'))
    assert len({row['sha256'] for row in rows}) == 12
    report = dict(selection=selection, installed_families=12, stories=15,
                  instrumental='All generation jobs request instrumental=True, empty lyrics and explicit vocal exclusions; no human certification of absence of vocalizations claimed.',
                  author_choices='Four explicit choices; additional eight integrated under delegated production authorization.',
                  original_place_tracks_preserved=True, technical_pass=True,
                  subjective_limits='No independent listening, blind recognition or three-loop fatigue approval claimed for the additional eight.',
                  files=rows, automatic_signal_comparisons=comparisons)
    environment = OUTPUT / 'provenance/environment-generation.json'
    if environment.exists():
        report['generation_environment'] = json.loads(environment.read_text(encoding='utf-8'))
        assert all(row['model_revision'] == report['generation_environment']['weights_revision'] for row in rows)
    write_json(REPO / 'docs/design/audio-favores-entrega-20261114.json', report)
    pages = ['<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
             '<title>Músicas dos favores · The Requirements Whisperer</title><link rel="stylesheet" href="audio.css">',
             '<style>body{max-width:1100px;margin:auto;padding:24px;background:#101820;color:#f4eee3;font:18px/1.6 system-ui}audio{width:100%}article{padding:20px;border:1px solid #617483;margin:20px 0}a{color:#9bcdff}h1,h2{line-height:1.2}small{color:#ccd6df}</style></head><body><main>',
             '<a href="audio.html">Voltar à audioteca</a><h1>Músicas das histórias opcionais</h1>',
             '<p>Doze temas instalados para quinze histórias. Joice compartilha o mesmo master em três histórias; Helena usa um tema na Mostra e na preparação/devolutiva da Prova. Visitas livres conservam as músicas dos lugares.</p>',
             '<p>Quatro faixas foram escolhidas pelo autor no piloto. As oito seguintes foram produzidas e integradas por autorização delegada, sem alegar aprovação artística individual. Todos os jobs pedem instrumentais; a conferência técnica não certifica ausência de vocalizações.</p>',
             '<p>Estes players usam os arquivos completos instalados. O ganho da cena e a redução durante voz são aplicados no jogo. Prova, projeção e pausas narrativas preservam seus silêncios. O tocador da mochila oferece só músicas encontradas na partida.</p>',
             '<p><a href="../design/audio-favores-entrega-20261114.json">Receitas, seeds, fontes, hashes e medidas</a> · <a href="../design/audio-favores-execucao-20261114.md">Execução e limites</a> · <a href="audio-favores-piloto.html">Piloto histórico</a></p>']
    for row in rows:
        authority = 'Escolhida pelo autor no piloto' if row['selection_authority'] == 'author' else 'Produção e integração delegadas'
        pages += ['<article><h2>' + html.escape(row['title']) + '</h2><p>' + html.escape(row['stories']) + '</p>',
                  '<p><small>' + authority + ' · ' + str(round(row['audio']['seconds'], 1)) + ' segundos</small></p>',
                  '<audio controls preload="none" aria-label="Ouvir ' + html.escape(row['title'], quote=True) + '" src="../../game/' + row['runtime_path'] + '"></audio>',
                  '<details><summary>Direção solicitada e receita</summary><p>' + html.escape(row['job']['prompt']) + '</p><p>Seed ' + str(row['job']['seed']) + '. SHA-256: <code>' + row['sha256'] + '</code></p></details></article>']
    pages.append('</main><script>document.querySelectorAll("audio").forEach(a=>a.addEventListener("play",()=>document.querySelectorAll("audio").forEach(b=>{if(a!==b)b.pause()})));</script></body></html>')
    (REPO / 'docs/catalogo/audio-favores.html').write_text('\n'.join(pages), encoding='utf-8')


if __name__ == '__main__':
    render()
