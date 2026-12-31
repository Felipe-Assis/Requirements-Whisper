"""Verifica o cache, os limites e os recursos do pacote web."""
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
import warnings
import wave
import zipfile
from unittest.mock import patch

from PIL import Image


spec = importlib.util.spec_from_file_location('build_itch_web', Path(__file__).with_name('build-itch-web.py'))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)
FFMPEG = os.environ.get('FFMPEG') or shutil.which('ffmpeg')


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
            sources = {'game/rosto.png': build.digest(changed), 'game/fundo.webp': build.digest(same)}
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
                hashes = build.prepare_images(project, [changed, same], cached)
            self.assertEqual(changed.read_bytes(), b'original 3')
            compact.assert_called_once_with(changed)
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
            (project / 'game/data').mkdir(parents=True)
            (project / 'game/audio/voz/ana').mkdir(parents=True)
            (project / 'game/data/voz_cena.json').write_text(json.dumps(lines), encoding='utf-8')
            for line in lines.values():
                (project / 'game' / line['arquivo']).write_bytes(b'ogg')
            build.keep_web_voices(project)
            self.assertEqual({p.stem for p in (project / 'game/audio/voz').rglob('*.ogg')}, {'cena', 'fora-do-higgs'})

    def test_mask_pixels_are_not_reencoded(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'atelie/obra_areas.png'
            path.parent.mkdir()
            Image.effect_noise((128, 128), 60).save(path)
            before = path.read_bytes()
            build.compact_image(path)
            self.assertEqual(path.read_bytes(), before)


class AudioSampleTest(unittest.TestCase):
    @unittest.skipUnless(FFMPEG, 'Set FFMPEG to run the web audio encoder test.')
    def test_recode_only_every_third_voice_and_effect(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            local = project / 'game/audio/local'
            original = {}
            for group in ('sfx', 'voice/ana', 'ui', 'music'):
                (local / group).mkdir(parents=True)
                for name in ('b.wav', 'a.wav', 'd.wav', 'c.wav'):
                    path = local / group / name
                    with wave.open(str(path), 'wb') as wav:
                        wav.setparams((1, 2, 24000, 0, 'NONE', ''))
                        wav.writeframes(b'\x00\x01' * 2400)
                    original[path] = path.read_bytes()

            build.recode_audio_sample(project, FFMPEG)

            self.assertEqual(set(local.rglob('*.wav')), set(original))
            for path, before in original.items():
                with self.subTest(path=path.relative_to(local)):
                    if path.parent.name in ('ana', 'sfx') and path.name in ('a.wav', 'd.wav'):
                        after = path.read_bytes()
                        self.assertEqual(after[:4], b'RIFF')
                        self.assertEqual(after[8:12], b'WAVE')
                        self.assertEqual(after[20:22], b'\x11\x00')  # WAVE_FORMAT_DVI_ADPCM
                        self.assertEqual(after[22:28], before[22:28])  # canais e taxa
                    else:
                        self.assertEqual(path.read_bytes(), before)
