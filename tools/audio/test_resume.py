import json
from pathlib import Path
import tempfile
import unittest

import numpy as np
import soundfile as sf

from produce import digest, job_is_complete


class ResumeTests(unittest.TestCase):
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
