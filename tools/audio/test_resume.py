import json
from pathlib import Path
import tempfile
import unittest

import numpy as np
import soundfile as sf

from produce import digest, job_is_complete


class ResumeTests(unittest.TestCase):
    def test_laugh_style_change_requires_a_new_delivery_even_with_the_same_voice(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'metadata').mkdir()
            path=root/'laugh.wav'
            sf.write(path, np.ones(1000)*.1, 24000)
            job={'id':'laugh', 'kind':'vocalization', 'path':'laugh.wav',
                 'reference_sha256':'fixed', 'text':'[laugh]', 'max_seconds':1.2}
            (root/'metadata/laugh.json').write_text(json.dumps({'job':job, 'sha256':digest(path),
                'reference_sha256':'fixed'}))
            self.assertTrue(job_is_complete(root, job))
            self.assertFalse(job_is_complete(root, dict(job,max_seconds=3.2)))

    def test_bank_is_pending_when_selected_reference_changes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'metadata').mkdir()
            path = root / 'voice.wav'
            sf.write(path, np.ones(1000) * .1, 24000)
            job = {'id': 'word', 'kind': 'voice_base', 'path': 'voice.wav',
                   'reference_sha256': 'new-reference'}
            meta = root / 'metadata/word.json'
            meta.write_text(json.dumps({'sha256': digest(path),
                                       'reference_sha256': 'old-reference'}))
            self.assertFalse(job_is_complete(root, job))
            meta.write_text(json.dumps({'sha256': digest(path),
                                       'reference_sha256': 'new-reference'}))
            self.assertTrue(job_is_complete(root, job))


if __name__ == '__main__':
    unittest.main()
