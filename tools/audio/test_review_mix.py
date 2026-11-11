import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import soundfile as sf

import master_assets
from produce import digest, write_json
from review_mix import run


class ReviewMixTests(unittest.TestCase):
    def test_alternative_preserves_source_and_does_not_filter_twice_on_master_resume(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            sr = 16000
            t = np.arange(sr * 4) / sr
            source = base / 'source.wav'
            sf.write(source, .4*np.sin(2*np.pi*12*t) + .05*np.sin(2*np.pi*440*t), sr, subtype='FLOAT')
            source_hash = digest(source)
            meta = base / 'source.json'
            write_json(meta, {'file': str(source), 'raw': str(source), 'model': 'test',
                              'job': {'id': 'source', 'kind': 'ambience'}})
            output = base / 'revision'
            plan = base / 'plan.json'
            write_json(plan, {'output': str(output), 'jobs': [
                {'id': 'eq_test', 'kind': 'ambience', 'source_metadata': str(meta),
                 'source_sha256': source_hash, 'source_raw_sha256': source_hash,
                 'highpass_hz': 45, 'loop': True, 'target_lufs': -28,
                 'path': 'entrega/room.ogg'}]})
            run(plan)
            delivered = output / 'entrega/room.ogg'
            before = digest(delivered)
            self.assertEqual(digest(source), source_hash)
            with patch.object(master_assets, 'ROOT', output):
                master_assets.run()
            self.assertEqual(digest(delivered), before)
            raw, _ = sf.read(output / 'raw/eq_test.wav')
            original, _ = sf.read(source)
            np.testing.assert_array_equal(raw, original)
            run(plan)
            self.assertEqual(digest(delivered), before)
