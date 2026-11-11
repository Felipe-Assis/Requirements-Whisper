import unittest
import numpy as np

from audio_edit import prepare_one_shot, prepare_loop, prepare_music_loop, tone, inspect_audio


class AudioEditTests(unittest.TestCase):
    def test_three_bar_music_is_rejected_instead_of_returning_partial_bars(self):
        sr, bpm = 8000, 80
        y = tone(sr, 3 * 240 / bpm, [220], .2)
        with self.assertRaises(ValueError):
            prepare_music_loop(y, sr, bpm)

    def test_quiet_valid_take_can_be_trimmed_without_losing_its_signal(self):
        sr = 8000
        y = np.r_[np.zeros(sr), tone(sr, .5, [220], .00005), np.zeros(sr)]
        out = prepare_one_shot(y, sr)
        self.assertGreater(inspect_audio(out, sr)['rms'], 1e-6)
        self.assertLess(len(out), len(y))

    def test_silent_take_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "silencioso"):
            prepare_one_shot(np.zeros(8000), 8000)

    def test_one_shot_trims_silence_and_removes_edge_clicks(self):
        sr = 8000
        y = np.r_[np.zeros(1600), np.ones(1600) * 0.3, np.zeros(1600)]
        out = prepare_one_shot(y, sr)
        self.assertLess(len(out), len(y))
        self.assertAlmostEqual(float(out[0]), 0, places=6)
        self.assertAlmostEqual(float(out[-1]), 0, places=6)

    def test_loop_wrap_is_continuous_even_for_unrelated_edges(self):
        sr = 8000
        rng = np.random.default_rng(42)
        y = rng.normal(0, 0.1, (sr * 4, 2))
        out = prepare_loop(y, sr, crossfade_seconds=0.5)
        self.assertEqual(out.shape[1], 2)
        self.assertLess(float(np.max(np.abs(out[0] - out[-1]))), 1e-6)
        self.assertGreater(len(out), sr * 2)

    def test_tone_has_expected_duration_and_safe_peak(self):
        y = tone(48000, 0.15, [440, 660], 0.3)
        info = inspect_audio(y, 48000)
        self.assertAlmostEqual(info["seconds"], 0.15, places=4)
        self.assertLessEqual(info["peak"], 0.31)
        self.assertGreater(info["rms"], 0.01)

    def test_music_loop_keeps_a_whole_number_of_four_beat_bars(self):
        sr, bpm = 8000, 88
        y = tone(sr, 16, [220, 330], 0.2)
        out = prepare_music_loop(y, sr, bpm)
        bars = len(out) / sr / (240 / bpm)
        self.assertLess(abs(bars - round(bars)), 2 / sr)
        self.assertAlmostEqual(float(out[0] - out[-1]), 0, places=6)


if __name__ == "__main__":
    unittest.main()
