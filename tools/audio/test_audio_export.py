import tempfile
from pathlib import Path
import unittest

import numpy as np
import soundfile as sf

from audio_edit import write_delivery


class ExportTests(unittest.TestCase):
    def test_long_stereo_ogg_round_trip(self):
        sr = 48000
        t = np.arange(sr * 64) / sr
        y = np.column_stack((0.1 * np.sin(2 * np.pi * 220 * t),
                             0.1 * np.sin(2 * np.pi * 330 * t)))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'loop.ogg'
            write_delivery(path, y, sr)
            out, rate = sf.read(path)
            self.assertEqual(rate, sr)
            self.assertEqual(out.shape, y.shape)
            self.assertLess(float(np.sqrt(np.mean((out - y) ** 2))), 0.005)


if __name__ == '__main__':
    unittest.main()
