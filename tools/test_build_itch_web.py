"""A amostra de áudio do build web deve manter os caminhos e os arquivos de controle."""
import importlib.util
import os
from pathlib import Path
import shutil
import tempfile
import unittest
import wave


spec = importlib.util.spec_from_file_location('build_itch_web', Path(__file__).with_name('build-itch-web.py'))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)
FFMPEG = os.environ.get('FFMPEG') or shutil.which('ffmpeg')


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
