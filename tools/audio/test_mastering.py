import unittest
import numpy as np
from mastering import normalize_loudness, true_peak_db


class MasteringTests(unittest.TestCase):
    def test_long_tone_reaches_target_without_exceeding_peak(self):
        sr = 24000
        t = np.arange(sr * 2) / sr
        y = 0.4 * np.sin(2 * np.pi * 440 * t)
        out, stats = normalize_loudness(y, sr, -20)
        self.assertAlmostEqual(stats['lufs'], -20, delta=0.1)
        self.assertLess(true_peak_db(out), -1)
        self.assertEqual(out.shape, y.shape)

    def test_tiny_ui_click_is_not_lufs_normalized(self):
        y = np.ones(1000) * .01
        out, stats = normalize_loudness(y, 24000, -20)
        np.testing.assert_array_equal(out, y)
        self.assertIsNone(stats['lufs'])


if __name__ == '__main__':
    unittest.main()
