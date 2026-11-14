"""Publica material de audição e medidas; nenhuma medida aprova uma composição."""
import importlib.metadata
import html
import json
from pathlib import Path
import shutil

import numpy as np
import pyloudnorm as pyln
import soundfile as sf

from audio_edit import inspect_audio, write_delivery
from favor_pilot import OUTPUT, PLAN, REPO
from mastering import true_peak_db
from produce import digest, write_json

DEST = REPO / 'docs/catalogo/amostras-audio/favores-piloto-20261114'
REPORT = REPO / 'docs/design/audio-favores-piloto-evidencias.json'


def copy_checked(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and digest(target) != digest(source):
        # O encoder OGG pode mudar o serial do contêiner entre execuções.
        # Preservar a primeira cópia somente se o PCM decodificado for idêntico.
        old, old_sr = sf.read(target)
        new, new_sr = sf.read(source)
        if old_sr != new_sr or not np.array_equal(old, new):
            raise ValueError('Amostra existente diverge: ' + str(target))
    if not target.exists():
        shutil.copyfile(source, target)


def render():
    data = json.loads((REPO / 'game/data/audio_local.json').read_text(encoding='utf-8'))
    jobs = json.loads(PLAN.read_text(encoding='utf-8'))['jobs']
    rows = []
    for job in jobs:
        meta = json.loads((OUTPUT / 'metadata' / (job['id'] + '.json')).read_text(encoding='utf-8'))
        source = Path(meta['file'])
        if meta['job'] != job or digest(source) != meta['sha256']:
            raise ValueError('Receita ou entrega diverge: ' + job['id'])
        y, sr = sf.read(source, always_2d=True)
        info = inspect_audio(y, sr)
        info.update(lufs=float(pyln.Meter(sr).integrated_loudness(y)),
                    true_peak_dbtp=true_peak_db(y),
                    seam_encoded_delta=float(np.max(np.abs(y[0] - y[-1]))),
                    clipped_samples=int(np.count_nonzero(np.abs(y) >= 1)))
        if info['true_peak_dbtp'] > -1 or info['clipped_samples']:
            raise ValueError('Falha técnica: ' + job['id'])
        filename = source.name
        copy_checked(source, DEST / filename)
        meta.update(raw_sha256=digest(meta['raw']),
                    source_code_revision='ca1e85fe9430179831e6bc6be790c332190a3866',
                    human_review=meta.get('human_review', 'pending; no subjective listening claimed'))
        write_json(OUTPUT / 'metadata' / (job['id'] + '.json'), meta)
        baseline = {'joice': 'joice', 'feira': 'feira', 'portfolio': 'galeria', 'catalogo': 'galeria'}[job['comparison']]
        group = job['comparison']
        ambience_key = 'bg favor_praca_feira' if group == 'feira' else 'bg favor_galeria_corredor' if group in ('portfolio', 'catalogo') else 'bg campus_sala_dia'
        binding = data['bindings'][ambience_key]
        voice_id = {'joice': 'st_mentora', 'feira': 'favor_nair', 'portfolio': 'favor_nara', 'catalogo': 'favor_sergio'}[group]
        reactions = data['voices'][voice_id]
        voice = reactions.get('percepcao') or next(iter(reactions.values()))
        previews = []
        for tag, track in (('candidata', source), ('atual', REPO / 'game' / data['assets']['music'][baseline])):
            music, msr = sf.read(track, always_2d=True)
            bed, bsr = sf.read(REPO / 'game' / binding['ambience'], always_2d=True)
            spoken, vsr = sf.read(REPO / 'game' / voice, always_2d=True)
            if any(rate != sr for rate in (msr, bsr, vsr)):
                from scipy.signal import resample_poly
                from math import gcd
                def convert(audio, rate):
                    common = gcd(rate, sr)
                    return resample_poly(audio, sr // common, rate // common, axis=0)
                music, bed, spoken = convert(music, msr), convert(bed, bsr), convert(spoken, vsr)
            def stereo(audio):
                return np.repeat(audio, 2, axis=1) if audio.shape[1] == 1 else audio[:, :2]
            n = 18 * sr
            music = stereo(music)[15 * sr:33 * sr].copy()
            bed = np.tile(stereo(bed), (int(np.ceil(n / len(bed))), 1))[:n]
            spoken = stereo(spoken)
            t = np.arange(n) / sr
            voice_start, voice_end = 7., 7. + len(spoken) / sr
            envelope = np.interp(t, [0, voice_start - .18, voice_start, voice_end, voice_end + .6, 18], [1, 1, .44, .44, 1, 1])
            bed_gain = np.interp(t, [0, voice_start - .18, voice_start, voice_end, voice_end + .6, 18], [.55, .55, .30, .30, .55, .55])
            preview = music * (.45 * envelope[:, None]) + bed * bed_gain[:, None]
            offset = round(voice_start * sr)
            preview[offset:offset + len(spoken)] += spoken
            if np.max(np.abs(preview)) >= 1:
                raise ValueError('Prévia clipa; revisar mix, sem normalizar a comparação.')
            preview_path = OUTPUT / 'audicao' / (job['id'] + '_' + tag + '.ogg')
            preview_path.parent.mkdir(parents=True, exist_ok=True)
            write_delivery(preview_path, preview, sr)
            copy_checked(preview_path, DEST / preview_path.name)
            previews.append(dict(kind=tag, path=(DEST / preview_path.name).relative_to(REPO).as_posix(),
                                 sha256=digest(DEST / preview_path.name), music_sha256=digest(track),
                                 ambience=binding['ambience'], ambience_sha256=digest(REPO / 'game' / binding['ambience']),
                                 voice=voice, voice_sha256=digest(REPO / 'game' / voice),
                                 music_gain=.45, voice_music_multiplier=.44, ambience_gain=[.55, .30]))
        rows.append(dict(id=job['id'], comparison=group, sha256=meta['sha256'],
                         raw_sha256=meta['raw_sha256'], master_sha256=meta['master_sha256'],
                         model=meta['model'], model_revision=meta['model_revision'],
                         job=job, audio=info, loop_file=(DEST / filename).relative_to(REPO).as_posix(), previews=previews,
                         artistic_decision='pending', instrumental_listening='pending',
                         motif_recognition='pending', three_loop_fatigue='pending'))
        print(job['id'], round(info['seconds'], 2), round(info['lufs'], 2), round(info['true_peak_dbtp'], 2), flush=True)
    report = dict(purpose='Revisão artística pendente. Medidas de sinal não escolhem candidatas nem excluem vocalizações.',
                  production=str(OUTPUT), packages={k: importlib.metadata.version(k) for k in ('numpy', 'soundfile', 'pyloudnorm')},
                  comparisons_note='Prévia CPU de 18s com ganho 0,45 e redução 0,44 durante reação real; não é gravação de percurso nem escuta humana.',
                  duration_note='88s solicitados; editor existente alinha compassos e sobrepõe uma barra: loops resultantes 82–85s. Conferir fadiga em três voltas.',
                  files=rows)
    write_json(REPORT, report)
    pages = ['<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
             '<title>Favores · piloto para audição</title><link rel="stylesheet" href="audio.css">',
             '<style>body{max-width:1100px;margin:auto;padding:24px;background:#101820;color:#f4eee3;font:18px/1.6 system-ui}audio{width:100%}article{padding:20px;border:1px solid #617483;margin:16px 0}button{padding:12px;margin:8px 0;font:inherit}a{color:#9bcdff}summary{cursor:pointer}h1,h2{line-height:1.2}</style>',
             '<main><a href="audio.html">Voltar à audioteca</a><h1>Favores · piloto para audição</h1>',
             '<p>Seis candidatas, sem instalação no jogo. Nenhuma está aprovada artisticamente. Os arquivos atuais continuam preservados.</p>',
             '<p>Primeiro compare sem abrir as identidades. Use fones ou o dispositivo habitual e o mesmo volume. Confira vozes ou sílabas, repetição cansativa, espaço para fala e diferença percebida. Depois confira o nome e a receita.</p>',
             '<p>As prévias de 18 segundos usam ganho musical 0,45, ambiência da sala e uma reação real com redução da música para 44% durante a voz. São montagens CPU, não gravações do jogo. Os loops completos abaixo usam o volume isolado do arquivo; a mixagem em cena será menor.</p>',
             '<p><a href="../design/audio-favores-piloto-evidencias.json">Hashes, receitas, fontes e medidas</a> · <a href="../design/audio-favores-execucao-20261114.md">Execução e limites</a></p>']
    titles = {'joice': 'Joice · mesmo master entre ateliê, campus e orla', 'feira': 'Feira · passeio e atividade',
              'portfolio': 'Nara · páginas e autoria', 'catalogo': 'Sérgio · catálogo e bancada'}
    for group, title in titles.items():
        candidates = [row for row in rows if row['comparison'] == group]
        pages.append('<section><h2>' + html.escape(title) + '</h2>')
        options = [(candidates[0]['previews'][1]['path'], 'Acervo atual', None)]
        options += [(row['previews'][0]['path'], row['id'], row) for row in candidates]
        # Identidades não ficam nos rótulos da primeira escuta.
        options = options[1:] + options[:1]
        for index, (preview, identity, row) in enumerate(options):
            url = '../' + preview.removeprefix('docs/')
            pages.append('<article><h3>Opção ' + chr(65 + index) + '</h3><p>Comparação no mesmo ganho, com ambiência e reação.</p><audio controls preload="none" src="' + html.escape(url) + '"></audio>')
            pages.append('<details><summary>Revelar identidade e loop completo</summary><p>' + html.escape(identity) + '</p>')
            if row:
                loop = '../' + row['loop_file'].removeprefix('docs/')
            else:
                baseline = {'joice': 'joice', 'feira': 'feira', 'portfolio': 'galeria', 'catalogo': 'galeria'}[group]
                loop = '../../game/' + data['assets']['music'][baseline]
            pages.append('<audio controls preload="none" src="' + html.escape(loop) + '"></audio><button type="button" data-three>Ouvir três voltas completas</button><span aria-live="polite"></span></details></article>')
        pages.append('</section>')
    pages.append('<section><h2>Critérios da decisão</h2><p>Joice: reconhecer o mesmo motivo entre lugares sem depender de violino nem leitura romântica; comparar também com Varal e Nara. Feira: contrastar com o baixo da futura Copa. Nara × Sérgio: distinguir pulso, registro e frase; comparar a opção sintética com Trocado. Nenhuma candidata deve conter voz, coro, sílabas, palmas ou apito.</p>')
    for label, key in (('Varal atual', 'varal'), ('Trocado atual', 'startup'), ('Pátio Animal já instalado', 'patio_animal')):
        pages.append('<p>' + label + '</p><audio controls preload="none" src="../../game/' + data['assets']['music'][key] + '"></audio>')
    pages.append('<p>Para cada comparação, registrar: manter atual, escolher candidata, revisar ou rejeitar; motivo, dispositivo, volume e quem ouviu. A escuta de três voltas e o teste cego de reconhecimento continuam pendentes até esse registro.</p></section></main>')
    pages.append('<script>document.querySelectorAll("audio").forEach(a=>a.addEventListener("play",()=>document.querySelectorAll("audio").forEach(b=>{if(a!==b)b.pause()})));document.querySelectorAll("[data-three]").forEach(b=>b.addEventListener("click",()=>{const a=b.previousElementSibling,s=b.nextElementSibling;let count=0;a.currentTime=0;a.loop=false;s.textContent="Volta 1 de 3";a.onended=()=>{count++;if(count<3){a.currentTime=0;a.play();s.textContent=`Volta ${count+1} de 3`}else{s.textContent="Três voltas encerradas";a.onended=null}};a.play()}));</script></html>')
    document = '\n'.join(pages)
    if all('favor_' + name in data['assets']['music'] for name in ('joice', 'feira', 'nara', 'sergio')):
        document = document.replace('<main>', '<main><p><strong>Registro histórico do piloto.</strong> O autor escolheu Joice B, Feira A, Nara A e Sérgio A. Veja a <a href="audio-favores.html">audioteca instalada</a>. As pendências abaixo retratam a preparação anterior à escolha.</p>', 1)
    (REPO / 'docs/catalogo/audio-favores-piloto.html').write_text(document, encoding='utf-8')


if __name__ == '__main__':
    render()
