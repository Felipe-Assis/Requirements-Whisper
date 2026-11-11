import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from produce import digest, job_is_complete, write_json


class RevisionJobsTests(unittest.TestCase):
    def test_completed_cover_requires_the_same_generation_recipe(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            dest = root / 'cover.ogg'
            dest.write_bytes(b'delivery')
            job = {'id': 'cover', 'kind': 'music', 'path': 'cover.ogg',
                   'task_type': 'cover', 'src_audio': 'original.wav',
                   'src_audio_sha256': 'source-hash', 'audio_cover_strength': .65}
            write_json(root / 'metadata/cover.json', {'job': job, 'sha256': digest(dest),
                       'conditioning_reference_sha256': 'source-hash'})
            self.assertTrue(job_is_complete(root, job))
            for key, value in [('src_audio', 'other.wav'), ('src_audio_sha256', 'other-hash'),
                               ('audio_cover_strength', .8)]:
                with self.subTest(key=key):
                    self.assertFalse(job_is_complete(root, dict(job, **{key: value})))

    def test_changed_music_reference_is_rejected_before_loading_the_model(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'reference.wav'
            source.write_bytes(b'changed source')
            plan = root / 'plan.json'
            plan.write_text(json.dumps({'output': str(root / 'out'), 'voices': [], 'jobs': [
                {'id': 'cover', 'kind': 'music', 'src_audio': str(source),
                 'src_audio_sha256': 'wrong', 'path': 'cover.ogg'}]}))
            result = subprocess.run([sys.executable, str(Path(__file__).with_name('produce.py')),
                                     '--plan', str(plan), '--kind', 'music'], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('musical', result.stderr)

    def test_separate_plan_generates_and_checks_its_own_output(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            output = root / 'revision'
            plan = root / 'plan.json'
            plan.write_text(json.dumps({'output': str(output), 'voices': [], 'jobs': [
                {'id': 'ui_revision', 'kind': 'ui', 'seconds': .12, 'frequencies': [440],
                 'peak': .1, 'seed': 1, 'path': 'entrega/ui/test.wav', 'loop': False}]}))
            tool = Path(__file__).with_name('produce.py')
            generated = subprocess.run([sys.executable, str(tool), '--plan', str(plan), '--kind', 'ui'], capture_output=True, text=True)
            self.assertEqual(generated.returncode, 0, generated.stderr)
            self.assertTrue((output / 'entrega/ui/test.wav').exists())
            checked = subprocess.run([sys.executable, str(tool.with_name('check_assets.py')), '--plan', str(plan), '--require-complete'], capture_output=True, text=True)
            self.assertEqual(checked.returncode, 0, checked.stderr)
            report = json.loads((output / 'verificacao.json').read_text())
            self.assertEqual(report['generated'], {'ui': 1})
            self.assertEqual(report['missing_jobs'], [])
            index = (output / 'AUDICAO.md').read_text(encoding='utf-8')
            self.assertNotIn('CONTRASTE-VOZES.md', index)
            self.assertNotIn('provenance/conferencia-final.json', index)
