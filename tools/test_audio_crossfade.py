"""Contrato do helper; o teste real do mixer requer o SDK e saída de áudio."""
import pathlib
import textwrap
import types
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class Music:
    def __init__(self):
        self.calls = []
        self.playing = {"music": "old.ogg"}
        self.loops = {"music": ["old.ogg"]}
        self.pending = {}
        self.position = 12.0
        self.duration = 90.0
        self.paused = False

    def register_channel(self, *args, **kwargs):
        self.calls.append(("register", args, kwargs))

    def get_playing(self, channel="music"):
        return self.playing.get(channel)

    def get_loop(self, channel="music"):
        return self.loops.get(channel)

    def get_pos(self, **kwargs):
        return self.position

    def get_duration(self, **kwargs):
        return self.duration

    def get_pause(self, **kwargs):
        return self.paused

    def play(self, filename, channel="music", **kwargs):
        self.calls.append(("play", filename, channel, kwargs))
        self.pending[channel] = filename
        self.loops[channel] = [filename] if kwargs.get("loop", True) else None

    def stop(self, channel="music", fadeout=0):
        self.calls.append(("stop", channel, fadeout))
        self.pending.pop(channel, None)  # SDK cancela play ainda não aplicado.
        self.loops[channel] = None
        if fadeout == 0:
            self.playing.pop(channel, None)

    def set_volume(self, volume, delay=0, channel="music"):
        self.calls.append(("volume", channel, volume, delay))

    def pump(self):
        self.calls.append(("pump",))
        self.playing.update(self.pending)
        self.pending.clear()


class CrossfadeTests(unittest.TestCase):
    def setUp(self):
        self.music = Music()
        self.skipping = self.rollback = False
        self.now = 100.0
        self.store = types.SimpleNamespace(main_menu=False)
        config = types.SimpleNamespace(interact_callbacks=[], periodic_callbacks=[], after_load_callbacks=[])
        renpy = types.SimpleNamespace(music=self.music, is_skipping=lambda: self.skipping,
                                      in_rollback=lambda: self.rollback)
        self.ns = {"renpy": renpy, "store": self.store, "config": config}
        source = (ROOT / "game/logic/audio_crossfade.rpy").read_text(encoding="utf-8")
        exec(compile(textwrap.dedent(source.split("init 19 python:\n", 1)[1]), str(ROOT), "exec"), self.ns)
        self.ns["_rw_crossfade_time"] = types.SimpleNamespace(monotonic=lambda: self.now)
        self.music.calls.clear()

    def test_two_audible_channels_and_native_fade(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.assertEqual(self.music.playing["music"], "new.ogg")
        self.assertEqual(self.music.playing["rw_music_tail"], "<from 12.000000 to 13.500000>old.ogg")
        pump = self.music.calls.index(("pump",))
        stop = self.music.calls.index(("stop", "rw_music_tail", 1.5))
        self.assertLess(pump, stop)
        self.assertIsNone(self.music.get_loop("rw_music_tail"))
        plays = [c for c in self.music.calls if c[0] == "play"]
        self.assertTrue(all(c[3]["synchro_start"] is False for c in plays))

    def test_same_track_is_untouched(self):
        self.ns["rw_audio_music_play"]("old.ogg", 1.5)
        self.assertEqual(self.music.calls, [])

    def test_same_track_during_fade_preserves_existing_tail(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.music.calls.clear()
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.assertEqual(self.music.calls, [])
        self.assertIn("rw_music_tail", self.music.playing)

    def test_duck_applies_to_both_and_does_not_replace_native_fade(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.music.calls.clear()
        self.ns["rw_audio_music_volume"](.242, delay=.18)
        self.assertEqual(self.music.calls, [("volume", "music", .242, .18),
                                           ("volume", "rw_music_tail", .242, .18)])

    def test_muted_unknown_position_uses_native_fallback(self):
        self.music.position = None
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.assertNotIn("rw_music_tail", self.music.pending)
        self.assertEqual(self.music.pending["music"], "new.ogg")

    def test_loop_boundary_shortens_both_fades(self):
        self.music.position = 89.7
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        call = next(c for c in self.music.calls if c[0] == "play" and c[2] == "music")
        self.assertAlmostEqual(call[3]["fadein"], .25)

    def test_last_milliseconds_use_fallback(self):
        self.music.position = 89.98
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.assertNotIn("rw_music_tail", self.music.pending)
        self.assertNotIn("rw_music_tail", self.music.playing)

    def test_partial_source_uses_fallback(self):
        self.music.playing["music"] = "<from 4 loop 7>old.ogg"
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.assertNotIn("rw_music_tail", self.music.playing)

    def test_unknown_duration_and_pause_use_fallback(self):
        for reason in ("duration", "pause"):
            with self.subTest(reason=reason):
                self.setUp()
                self.music.duration = 0 if reason == "duration" else 90
                self.music.paused = reason == "pause"
                self.ns["rw_audio_music_play"]("new.ogg", 1.5)
                self.assertNotIn("rw_music_tail", self.music.playing)

    def test_expired_tail_is_cleaned_without_stopping_canonical(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.now += 2
        self.ns["rw_audio_crossfade_tick"]()
        self.assertNotIn("rw_music_tail", self.music.playing)
        self.assertEqual(self.music.playing["music"], "new.ogg")

    def test_fast_changes_do_not_copy_a_half_faded_in_track(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.music.calls.clear()
        self.ns["rw_audio_music_play"]("third.ogg", 1.5)
        self.assertNotIn("rw_music_tail", self.music.playing)
        self.assertFalse(any(c[0] == "play" and c[2] == "rw_music_tail" for c in self.music.calls))

    def test_legacy_stop_cleans_tail_on_observer(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.music.stop()
        self.ns["rw_audio_crossfade_tick"]()
        self.assertNotIn("rw_music_tail", self.music.playing)

    def test_menu_rollback_and_load_clean_tail(self):
        for reason in ("menu", "rollback", "load"):
            with self.subTest(reason=reason):
                self.setUp()
                self.ns["rw_audio_music_play"]("new.ogg", 1.5)
                self.store.main_menu = reason == "menu"
                self.rollback = reason == "rollback"
                self.ns["rw_audio_crossfade_reset" if reason == "load" else "rw_audio_crossfade_tick"]()
                self.assertNotIn("rw_music_tail", self.music.playing)

    def test_skip_does_not_create_tail(self):
        self.skipping = True
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.assertNotIn("rw_music_tail", self.music.pending)

    def test_helper_stop_stops_both(self):
        self.ns["rw_audio_music_play"]("new.ogg", 1.5)
        self.music.calls.clear()
        self.ns["rw_audio_music_stop"](.6)
        self.assertIn(("stop", "music", .6), self.music.calls)
        self.assertIn(("stop", "rw_music_tail", .6), self.music.calls)


if __name__ == "__main__":
    unittest.main()
