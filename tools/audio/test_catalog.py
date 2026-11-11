from pathlib import Path
import tempfile
import unittest
import numpy as np
import soundfile as sf
from produce import digest, write_json
from catalog import load_records, make_sample


class AudioCatalogTests(unittest.TestCase):
    def test_old_laugh_recipe_is_not_listed_as_the_current_delivery(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            source=root/'laugh.wav'
            sf.write(source, np.ones(1000)*.1, 24000)
            job={'id':'laugh','kind':'vocalization','path':'laugh.wav',
                 'reference_sha256':'fixed','text':'[laugh]','max_seconds':1.2}
            write_json(root/'metadata/laugh.json', {'job':job,'file':str(source),
                       'sha256':digest(source),'reference_sha256':'fixed'})
            self.assertEqual(len(load_records(root,[job])),1)
            with self.assertRaises(ValueError):
                load_records(root,[dict(job,max_seconds=3.2)])

    def test_sample_is_bounded_and_preserves_the_source(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'source.wav'
            sf.write(source, np.sin(np.arange(16000 * 3) * .2) * .1, 16000)
            before = digest(source)
            seconds = make_sample(source, root / 'sample.ogg', 1)
            self.assertAlmostEqual(seconds, 1, places=2)
            self.assertEqual(digest(source), before)

    def test_missing_job_and_changed_delivery_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            jobs = [{'id': 'test', 'kind': 'ui', 'path': 'source.wav'}]
            with self.assertRaises(ValueError):
                load_records(root, jobs)
            source = root / 'source.wav'
            source.write_bytes(b'original')
            write_json(root / 'metadata/test.json', {'job': jobs[0], 'file': str(source), 'sha256': digest(source)})
            self.assertEqual(len(load_records(root, jobs)), 1)
            source.write_bytes(b'changed')
            with self.assertRaises(ValueError):
                load_records(root, jobs)
