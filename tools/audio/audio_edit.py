"""Edição reproduzível dos arquivos de produção, sem dependência do motor."""
import numpy as np
import soundfile as sf


def write_delivery(path, audio, sample_rate):
    fmt, subtype = ("OGG", "VORBIS") if path.suffix == ".ogg" else ("WAV", "PCM_16")
    tmp = path.with_suffix(".tmp")
    channels = 1 if audio.ndim == 1 else audio.shape[1]
    # libsndfile no Windows estoura a pilha ao codificar um OGG longo de uma vez.
    with sf.SoundFile(tmp, mode="w", samplerate=sample_rate, channels=channels,
                      format=fmt, subtype=subtype) as stream:
        for start in range(0, len(audio), 8192):
            stream.write(audio[start:start + 8192])
    tmp.replace(path)


def inspect_audio(audio, sample_rate):
    y = np.asarray(audio, dtype=np.float64)
    if not y.size or not np.isfinite(y).all():
        raise ValueError("Áudio vazio ou com valores inválidos")
    rms = float(np.sqrt(np.mean(y * y)))
    if rms < 1e-6:
        raise ValueError("Áudio silencioso")
    return {"seconds": round(len(y) / sample_rate, 6),
            "sample_rate": sample_rate, "channels": 1 if y.ndim == 1 else y.shape[1],
            "peak": float(np.max(np.abs(y))), "rms": rms}


def _limit(y, peak=0.79):
    current = float(np.max(np.abs(y)))
    return y * min(1.0, peak / max(current, 1e-12))


def prepare_one_shot(audio, sample_rate, fade_seconds=0.008):
    inspect_audio(audio, sample_rate)
    y = np.asarray(audio, dtype=np.float64).copy()
    level = np.abs(y) if y.ndim == 1 else np.max(np.abs(y), axis=1)
    active = np.flatnonzero(level > max(1e-7, float(np.max(level)) * 0.005))
    pad = round(sample_rate * 0.015)
    y = y[max(0, active[0] - pad): min(len(y), active[-1] + pad + 1)]
    count = max(2, min(round(sample_rate * fade_seconds), len(y) // 4))
    ramp = np.linspace(0, 1, count)
    if y.ndim == 2:
        ramp = ramp[:, None]
    y[:count] *= ramp
    y[-count:] *= ramp[::-1]
    return _limit(y)


def extract_ui_cue(audio, sample_rate, seconds):
    inspect_audio(audio, sample_rate)
    y = np.asarray(audio, dtype=np.float64)
    level = np.abs(y) if y.ndim == 1 else np.max(np.abs(y), axis=1)
    count = min(round(seconds * sample_rate), len(y))
    start = max(0, min(int(np.argmax(level)) - round(sample_rate * .025), len(y) - count))
    out = prepare_one_shot(y[start:start + count], sample_rate, fade_seconds=.008)
    return out * (.18 / max(float(np.max(np.abs(out))), 1e-12))


def highpass(audio, sample_rate, cutoff_hz):
    from scipy.signal import butter, sosfiltfilt
    inspect_audio(audio, sample_rate)
    sections = butter(4, cutoff_hz, fs=sample_rate, btype='highpass', output='sos')
    return sosfiltfilt(sections, np.asarray(audio, dtype=np.float64), axis=0)


def prepare_vocalization(audio, sample_rate, max_seconds, target_rms, target_peak):
    y = prepare_one_shot(audio, sample_rate).copy()
    count = round(sample_rate * max_seconds)
    if len(y) > count:
        y = y[:count].copy()
        fade = min(round(sample_rate * .06), len(y))
        ramp = np.linspace(1, 0, fade)
        y[-fade:] *= ramp if y.ndim == 1 else ramp[:, None]
    rms = float(np.sqrt(np.mean(y*y)))
    y *= min(target_rms / max(rms, 1e-12), target_peak / max(float(np.max(np.abs(y))), 1e-12))
    return y


def prepare_loop(audio, sample_rate, crossfade_seconds=1.0):
    inspect_audio(audio, sample_rate)
    y = np.asarray(audio, dtype=np.float64).copy()
    y -= np.mean(y, axis=0)
    count = max(2, min(round(sample_rate * crossfade_seconds), len(y) // 4))
    ramp = np.linspace(0, 1, count)
    if y.ndim == 2:
        ramp = ramp[:, None]
    overlap = y[-count:] * (1 - ramp) + y[:count] * ramp
    out = np.concatenate((y[count:-count], overlap))
    # Pequena correção local da emenda; o restante do loop mantém sua dinâmica.
    seam = (out[0] + out[-1]) / 2
    edge = max(2, min(round(sample_rate * 0.01), len(out) // 4))
    weight = np.linspace(0, 1, edge)
    if out.ndim == 2:
        weight = weight[:, None]
    first_delta, last_delta = out[0] - seam, out[-1] - seam
    out[:edge] -= first_delta * (1 - weight)
    out[-edge:] -= last_delta * weight
    return _limit(out)


def prepare_music_loop(audio, sample_rate, bpm, beats_per_bar=4):
    bar_samples = round(sample_rate * 60 * beats_per_bar / bpm)
    bars = len(audio) // bar_samples
    if bars < 4:
        raise ValueError("Música curta demais para a emenda em compassos")
    return prepare_loop(audio[:bars * bar_samples], sample_rate,
                        crossfade_seconds=bar_samples / sample_rate)


def tone(sample_rate, seconds, frequencies, peak=0.2):
    t = np.arange(round(seconds * sample_rate)) / sample_rate
    y = sum(np.sin(2 * np.pi * f * t) / (i + 1)
            for i, f in enumerate(frequencies))
    y *= np.sin(np.linspace(0, np.pi, len(y))) ** 2
    return y * peak / max(float(np.max(np.abs(y))), 1e-12)
