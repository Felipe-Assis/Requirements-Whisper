"""Verifica o cache, os limites e os recursos do pacote web."""
import subprocess
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import warnings
import zipfile
from unittest.mock import patch

import numpy as np
from PIL import Image


# build-itch-web.py importa o web_retoma.py, que fica ao lado dele.
sys.path.insert(0, str(Path(__file__).parent))
spec = importlib.util.spec_from_file_location('build_itch_web', Path(__file__).with_name('build-itch-web.py'))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class WebPackageTest(unittest.TestCase):
    def test_prepare_images_preserves_shoreline_data(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            folder = Path('game/images/mar')
            (project / folder).mkdir(parents=True)
            maps = [folder / name for name in ('beira_praia.png', 'beira_orla.png')]
            originals = Path(build.__file__).parents[1]
            for path in maps:
                shutil.copyfile(originals / path, project / path)
            sources = build.prepare_images(project, [project / path for path in maps], None)
            for path in maps:
                with self.subTest(path=path):
                    self.assertEqual((project / path).read_bytes(), (originals / path).read_bytes())
                    self.assertNotIn(path.as_posix(), sources)

    def test_rebuilds_if_original_hashes_are_missing_or_for_another_zip(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory) / 'project'
            project.mkdir()
            image = project / 'new.png'
            image.write_bytes(b'current')
            cached = project.parent / 'old.zip'
            with zipfile.ZipFile(cached, 'w') as archive:
                archive.writestr('new.png', b'old')
            cached.with_suffix('.zip.sha256').write_text(build.digest(cached))
            for manifest in (None, {'zip': 'other', 'sources': {'new.png': build.digest(image)}}):
                if manifest:
                    cached.with_suffix('.zip.media.json').write_text(json.dumps(manifest))
                with self.subTest(manifest=manifest), patch.object(build, 'compact_image') as compact:
                    build.prepare_images(project, [image], cached)
                    compact.assert_called_once_with(image)

    def test_reuse_checks_source_even_when_filename_is_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory) / 'project'
            (project / 'game').mkdir(parents=True)
            changed = project / 'game/rosto.png'
            same = project / 'game/fundo.webp'
            changed.write_bytes(b'original 1')
            same.write_bytes(b'original 2')
            left_out = project / 'game/antiga.png'
            left_out.write_bytes(b'original 4')
            sources = {'game/rosto.png': build.digest(changed), 'game/fundo.webp': build.digest(same),
                'game/antiga.png': build.digest(left_out)}
            cached = project.parent / 'old.zip'
            inner = io.BytesIO()
            with zipfile.ZipFile(inner, 'w') as game:
                game.writestr('game/fundo.webp', b'cached background')
            with zipfile.ZipFile(cached, 'w') as archive:
                archive.writestr('game.zip', inner.getvalue())
                archive.writestr('game/rosto.png', b'old portrait')
            sha = build.digest(cached)
            cached.with_suffix('.zip.sha256').write_text(sha)
            cached.with_suffix('.zip.media.json').write_text(json.dumps({'zip': sha, 'sources': sources}))

            changed.write_bytes(b'original 3')
            with patch.object(build, 'compact_image') as compact, patch('sys.stdout', new_callable=io.StringIO) as log:
                hashes = build.prepare_images(project, [changed, same, left_out], cached)
            self.assertEqual(changed.read_bytes(), b'original 3')
            self.assertCountEqual([call.args[0] for call in compact.call_args_list], [changed, left_out])
            self.assertIn('game/rosto.png', log.getvalue())
            self.assertEqual(same.read_bytes(), b'cached background')
            self.assertEqual(hashes['game/rosto.png'], build.digest(changed))
            self.assertEqual(hashes['game/fundo.webp'], sources['game/fundo.webp'])

    def test_limits_warn_at_ninety_percent_and_block_only_above_limit(self):
        limits = [1000, 500_000_000, 200_000_000]
        with warnings.catch_warnings(record=True) as messages:
            warnings.simplefilter('always')
            build.check_limits(899, 449_999_999, 179_999_999)
            self.assertFalse(messages)
            build.check_limits(900, 450_000_000, 180_000_000)
            self.assertEqual(len(messages), 3)
            build.check_limits(*limits)
        for index, limit in enumerate(limits):
            sizes = [1, 1, 1]
            sizes[index] = limit + 1
            with self.subTest(index=index), self.assertRaises(RuntimeError):
                build.check_limits(*sizes)

    def test_largest_images_share_one_budget_and_masks_stay_local(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            rules = project / 'progressive_download.txt'
            shutil.copyfile(Path(build.__file__).parents[1] / rules.name, rules)
            images = project / 'game/images'
            images.mkdir(parents=True)
            paths = [images / f'{i}.webp' for i in range(500)] + [images / 'fundo.png']
            for i, path in enumerate(paths):
                path.write_bytes(bytes(i + 1))
            build.progressive_rules(project, paths)
            lines = rules.read_text(encoding='utf-8').splitlines()
            self.assertEqual(sum(line.startswith('+ image ') for line in lines), 500)
            self.assertIn('+ image game/images/fundo.png', lines)
            self.assertIn('+ image game/images/499.webp', lines)
            self.assertNotIn('+ image game/images/0.webp', lines)
            for folder in ('movimento', 'evolucao/portfolio/atelie'):
                self.assertLess(lines.index('- image game/images/' + folder + '/**'),
                                lines.index('+ image game/images/fundo.png'))
            self.assertIn('+ voice game/voice/**', lines)
            self.assertNotIn('- voice **.wav', lines)

    def test_browser_keeps_only_the_full_voiced_scenes(self):
        root = Path(build.__file__).parents[1]
        rules = (root / 'progressive_download.txt').read_text(encoding='utf-8').splitlines()
        self.assertLess(rules.index('- music game/audio/voz/**'), rules.index('+ music game/audio/**'))
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            lines = {g: {'arquivo': f'audio/voz/ana/{g}.ogg', 'grupo': g} for g in ('cena', 'presenca', 'fora-do-higgs')}
            lines['abertura_manha_ba2ccc03'] = {'arquivo': 'audio/voz/ana/vo.ogg', 'grupo': 'presenca'}
            (project / 'game/data').mkdir(parents=True)
            (project / 'game/audio/voz/ana').mkdir(parents=True)
            (project / 'game/data/voz_cena.json').write_text(json.dumps(lines), encoding='utf-8')
            for line in lines.values():
                (project / 'game' / line['arquivo']).write_bytes(b'ogg')
            # O Papo cita o arquivo no roteiro, fora do voz_cena.json.
            (project / 'game/audio/voz/ana/papo_ana_s2.ogg').write_bytes(b'ogg')
            build.keep_web_voices(project)
            self.assertEqual({p.stem for p in (project / 'game/audio/voz').rglob('*.ogg')}, {'cena', 'fora-do-higgs', 'vo', 'papo_ana_s2'})

    def test_mask_pixels_are_not_reencoded(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'atelie/obra_areas.png'
            path.parent.mkdir()
            Image.effect_noise((128, 128), 60).save(path)
            before = path.read_bytes()
            build.compact_image(path)
            self.assertEqual(path.read_bytes(), before)

    def test_page_script_keeps_the_resume_and_adds_the_phone_view(self):
        from web_retoma import CARREGADOR, FIM, INICIO
        with tempfile.TemporaryDirectory() as directory:
            old, new = Path(directory) / 'web.zip', Path(directory) / 'novo.zip'
            with zipfile.ZipFile(old, 'w') as archive:
                archive.writestr('renpy-pre.js', 'antes();\n' + INICIO + '    velho\n    }\n\n' + FIM + '    }\n')
                archive.writestr('game.zip', b'jogo')
            build.corrige_pacote(old, new)
            with zipfile.ZipFile(new) as archive:
                page = archive.read('renpy-pre.js').decode('utf-8')
                self.assertEqual(archive.read('game.zip'), b'jogo')
            self.assertNotIn('velho', page)
            self.assertEqual(page.count(CARREGADOR), 1)
            self.assertEqual(page.count('window.celularPe = function'), 1)
            # O jogo procura a função pelo nome.
            game = (Path(build.__file__).parents[1] / 'game/logic/celular_pe.rpy').read_text(encoding='utf-8')
            self.assertIn('window.celularPe && celularPe(', game)


class SoundTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'o carregador roda em JavaScript')
    def test_resumed_download_never_joins_different_files(self):
        from web_retoma import CARREGADOR
        # Cada resposta: [status, versão, início, fim]. Fim menor que o arquivo é conexão que caiu.
        casos = {
            'retoma de onde parou': ([[200, 'A', 0, 4], [206, 'A', 4, 10]], 'AAAAAAAAAA', [None, 4]),
            'arquivo trocado no meio': ([[200, 'A', 0, 4], [206, 'B', 4, 8], [200, 'B', 0, 8]], 'BBBBBBBB', [None, 4, None]),
            'trecho mais longe que o arquivo novo': ([[200, 'A', 0, 9], [416, 'B', 0, 0], [200, 'B', 0, 8]], 'BBBBBBBB', [None, 9, None]),
            'servidor sem retomada e arquivo menor': ([[200, 'A', 0, 9], [200, 'B', 0, 8]], 'BBBBBBBB', [None, 9]),
            'trecho que começa no lugar errado': ([[200, 'A', 0, 4], [206, 'A', 2, 10], [200, 'A', 0, 10]], 'AAAAAAAAAA', [None, 4, None]),
            'arquivo sem identidade': ([[200, '', 0, 4], [200, '', 0, 10]], '----------', [None, None]),
            'queda sempre no mesmo ponto': ([[200, '', 0, 4]] * 30, None, [None] * 8),
        }
        codigo = """
            const [respostas] = JSON.parse(process.argv[1]); const tamanho = { A: 10, B: 8, '': 10 };
            const window = { gameZipURL: 'game.zip' }, pedidos = []; let disco = [], erro = null;
            let gameZipSize = 0, gameZipDownloaded = 0;
            const FS = { open() { disco = []; return 1; }, close() {}, write(f, v, i, n, onde) { for (let k = 0; k < n; k++) disco[onde + k] = v[k]; } };
            const updateDownloadProgress = () => {}, printMessage = () => {}, reportError = m => { erro = m; };
            console.warn = () => {};
            const relogio = setTimeout; setTimeout = (f, ms) => relogio(f, ms >= 30000 ? ms : 0);
            async function fetch(url, { headers }) {
                pedidos.push(headers ? parseInt(headers.Range.slice(6)) : null);
                const [status, versao, de, ate] = respostas.shift(), total = tamanho[versao];
                const cabecalho = { ETag: versao || null, 'Content-Length': total - de, 'Content-Range': status == 206 ? `bytes ${de}-${total - 1}/${total}` : null };
                let parte = 0;
                return { status, ok: status < 300, statusText: '', headers: { get: n => cabecalho[n] ?? null }, body: { getReader: () => ({ async read() {
                    if (!parte++) return { done: false, value: Array(ate - de).fill(versao || '-') };
                    if (ate < total) throw new Error('caiu');
                    return { done: true };
                } }) } };
            }
        """ + CARREGADOR + "loadGameZip().then(() => { console.log(JSON.stringify([erro ? null : disco.join(''), pedidos])); process.exit(0); });"
        for nome, (respostas, arquivo, pedidos) in casos.items():
            with self.subTest(nome):
                saida = subprocess.run(['node', '-e', codigo, json.dumps([respostas])], capture_output=True, text=True, encoding='utf-8', timeout=30)
                self.assertEqual('', saida.stderr)
                self.assertEqual([arquivo, pedidos], json.loads(saida.stdout))

    @unittest.skipUnless(importlib.util.find_spec('soundfile'), 'Precisa do soundfile; veja docs/itch-release.md.')
    def test_sounds_keep_name_rate_channels_and_length(self):
        import soundfile
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            original = {}
            for name, rate, channels, frames in (('local/sfx/porta', 44100, 2, 88200), ('local/voice/ana/riso', 24000, 1, 24000),
                                                 ('joguinhos/toc', 22050, 1, 3000)):
                path = project / 'game/audio' / (name + '.wav')
                path.parent.mkdir(parents=True, exist_ok=True)
                tone = (np.sin(np.arange(frames) * 0.06) * 0.4)[:, None].repeat(channels, 1)
                soundfile.write(path, tone, rate, subtype='PCM_16')
                original[path] = (rate, channels, frames, path.stat().st_size, tone)
            music = project / 'game/audio/local/music/tema.ogg'
            music.parent.mkdir(parents=True)
            music.write_bytes(b'intacta')

            with patch('sys.stdout', new_callable=io.StringIO):
                build.compact_sounds(project)

            self.assertEqual(music.read_bytes(), b'intacta')
            for path, (rate, channels, frames, size, tone) in original.items():
                with self.subTest(path=path.name):
                    self.assertEqual(path.read_bytes()[:4], b'OggS')
                    self.assertLess(path.stat().st_size, size)
                    data, got = soundfile.read(path, always_2d=True)
                    self.assertEqual((got, data.shape), (rate, (frames, channels)))
                    self.assertLess(np.abs(data - tone).max(), 0.1)


if __name__ == '__main__':
    unittest.main()
