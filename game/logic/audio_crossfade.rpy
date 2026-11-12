# A música nova continua no canal padrão; só a cauda usa um segundo canal.
init 19 python:
    import math as _rw_crossfade_math
    import time as _rw_crossfade_time

    _rw_crossfade_target = None
    _rw_crossfade_until = 0.0
    _rw_crossfade_gain = .55

    def rw_audio_crossfade_reset():
        global _rw_crossfade_target, _rw_crossfade_until
        renpy.music.stop(channel="rw_music_tail", fadeout=0)
        _rw_crossfade_target = None
        _rw_crossfade_until = 0.0

    def rw_audio_music_volume(volume, delay=0):
        global _rw_crossfade_gain
        _rw_crossfade_gain = volume
        for channel in ("music", "rw_music_tail"):
            renpy.music.set_volume(volume, delay=delay, channel=channel)

    def rw_audio_music_stop(fadeout=.6):
        global _rw_crossfade_target, _rw_crossfade_until
        for channel in ("music", "rw_music_tail"):
            renpy.music.stop(channel=channel, fadeout=fadeout)
        _rw_crossfade_target = None
        _rw_crossfade_until = 0.0

    def rw_audio_music_play(filename, transition=1.0):
        global _rw_crossfade_target, _rw_crossfade_until
        if not filename:
            rw_audio_music_stop(transition)
            return
        if renpy.music.get_loop(channel="music") == [filename]:
            return

        now = _rw_crossfade_time.monotonic()
        interrupted = now < _rw_crossfade_until
        old = renpy.music.get_playing(channel="music")
        position = renpy.music.get_pos(channel="music")
        duration = renpy.music.get_duration(channel="music")
        paused = renpy.music.get_pause(channel="music")
        rw_audio_crossfade_reset()

        # Não reconstruir especificadores parciais nem copiar uma entrada ainda
        # em fade-in. Nesses casos o próprio canal faz a transição sequencial.
        overlap = max(0.0, float(transition))
        safe = (isinstance(old, str) and not old.startswith("<")
                and position is not None and duration is not None
                and _rw_crossfade_math.isfinite(position)
                and _rw_crossfade_math.isfinite(duration)
                and position >= 0 and duration > position and not paused
                and not interrupted and not renpy.is_skipping()
                and not renpy.in_rollback())
        if safe:
            # Evita atravessar o fim/loop com uma cópia de trecho não-looping.
            overlap = min(overlap, max(0.0, duration - position - .05))
        if not safe or overlap < .06:
            renpy.music.play(filename, channel="music", loop=True,
                             fadeout=transition, fadein=transition, if_changed=True)
            _rw_crossfade_until = now + max(0.0, transition) * 2
            return

        tail = "<from %.6f to %.6f>%s" % (position, position + overlap, old)
        renpy.music.set_volume(_rw_crossfade_gain, channel="rw_music_tail")
        # A barreira synchro_start inclui outros canais em fadeout. Se a
        # cauda ainda estiver esperando, stop a remove mesmo após pump.
        renpy.music.play(tail, channel="rw_music_tail", loop=False,
                         fadeout=0, synchro_start=False)
        renpy.music.play(filename, channel="music", loop=True, fadeout=0,
                         fadein=overlap, synchro_start=False)
        # API pública: sem pump, stop cancelaria o play ainda na fila Python.
        renpy.music.pump()
        renpy.music.stop(channel="rw_music_tail", fadeout=overlap)
        _rw_crossfade_target = filename
        _rw_crossfade_until = now + overlap

    def rw_audio_crossfade_tick():
        if _rw_crossfade_target is None:
            return
        if (getattr(store, "main_menu", False) or renpy.in_rollback()
                or renpy.is_skipping()
                or renpy.music.get_loop(channel="music") != [_rw_crossfade_target]
                or _rw_crossfade_time.monotonic() >= _rw_crossfade_until):
            rw_audio_crossfade_reset()

    renpy.music.register_channel("rw_music_tail", mixer="music", loop=False)
    config.interact_callbacks.append(rw_audio_crossfade_tick)
    config.periodic_callbacks.append(rw_audio_crossfade_tick)
    config.after_load_callbacks.append(rw_audio_crossfade_reset)
