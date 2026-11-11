import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import soundfile as sf

import master_assets
from produce import digest, write_json


class MasterResumeTests(unittest.TestCase):
    def test_context_highpass_removes_subsonic_energy_before_normalizing(self):
        from scipy.signal import welch
        with tempfile.TemporaryDirectory() as folder:
            root, dest, meta = self.fixture(folder)
            m = json.loads(meta.read_text())
            sr = 16000
            t = np.arange(sr * 2) / sr
            sf.write(m['raw'], .5 * np.sin(2*np.pi*12*t) + .05*np.sin(2*np.pi*440*t), sr, subtype='FLOAT')
            m['job']['highpass_hz'] = 45
            write_json(meta, m)
            master_assets.run()
            y, _ = sf.read(dest)
            f, p = welch(y, sr, nperseg=8192)
            self.assertLess(float(np.sum(p[f < 30]) / np.sum(p)), .01)

    def test_job_can_request_a_quieter_context_mix(self):
        with tempfile.TemporaryDirectory() as folder:
            root, dest, meta = self.fixture(folder)
            m = json.loads(meta.read_text())
            m['job']['target_lufs'] = -26
            write_json(meta, m)
            master_assets.run()
            result = json.loads(meta.read_text())
            self.assertEqual(result['mastering']['target_lufs'], -26)
            self.assertAlmostEqual(result['mastering']['lufs'], -26, delta=.2)

    def fixture(self, folder):
        root = Path(folder)
        replacement = patch.object(master_assets, 'ROOT', root)
        replacement.start()
        self.addCleanup(replacement.stop)
        (root / 'metadata').mkdir()
        sr = 16000
        t = np.arange(sr) / sr
        raw = root / 'raw.wav'
        dest = root / 'delivery.wav'
        sf.write(raw, .2 * np.sin(2 * np.pi * 440 * t), sr, subtype='FLOAT')
        sf.write(dest, .01 * np.sin(2 * np.pi * 440 * t), sr)
        meta = root / 'metadata/test.json'
        write_json(meta, {'job': {'id': 'test', 'kind': 'sfx'},
                         'raw': str(raw), 'file': str(dest), 'sha256': digest(dest)})
        return root, dest, meta

    def test_rejected_encode_does_not_replace_delivery(self):
        with tempfile.TemporaryDirectory() as folder:
            root, dest, meta = self.fixture(folder)
            before = digest(dest)
            with patch('master_assets.true_peak_db', return_value=0):
                with self.assertRaises(ValueError):
                    master_assets.run()
            self.assertEqual(digest(dest), before)
            self.assertEqual(json.loads(meta.read_text())['sha256'], before)
            master_assets.run()
            self.assertEqual(json.loads(meta.read_text())['sha256'], digest(dest))

    def interrupt_metadata(self, path, data):
        if path.name == 'test.json' and path.parent.name == 'metadata':
            raise RuntimeError('simulated interruption')
        return write_json(path, data)

    def test_interrupted_metadata_commit_is_recovered(self):
        with tempfile.TemporaryDirectory() as folder:
            root, dest, meta = self.fixture(folder)
            with patch('master_assets.write_json', side_effect=self.interrupt_metadata):
                with self.assertRaises(RuntimeError):
                    master_assets.run()
            self.assertNotEqual(json.loads(meta.read_text())['sha256'], digest(dest))
            master_assets.run()
            self.assertEqual(json.loads(meta.read_text())['sha256'], digest(dest))
            self.assertFalse(list((root / '.mastering').glob('*.json')))

    def test_recovery_preserves_foreign_edit(self):
        with tempfile.TemporaryDirectory() as folder:
            root, dest, meta = self.fixture(folder)
            with patch('master_assets.write_json', side_effect=self.interrupt_metadata):
                with self.assertRaises(RuntimeError):
                    master_assets.run()
            sf.write(dest, np.ones(16000) * .123, 16000)
            edited = digest(dest)
            with self.assertRaises(ValueError):
                master_assets.run()
            self.assertEqual(digest(dest), edited)


if __name__ == '__main__':
    unittest.main()
