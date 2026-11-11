"""Volume inicial de entrega; sons curtos preservam o ajuste por pico."""
import numpy as np
import pyloudnorm as pyln
from scipy.signal import resample_poly


def true_peak_db(audio):
    peak = float(np.max(np.abs(resample_poly(audio, 4, 1, axis=0))))
    return float(20 * np.log10(max(peak, 1e-12)))


def normalize_loudness(audio, sample_rate, target):
    y = np.asarray(audio, dtype=np.float64)
    if len(y) < sample_rate * .4:
        return y.copy(), {"target_lufs": target, "lufs": None,
                          "true_peak_4x_dbtp": true_peak_db(y), "gain_db": 0}
    meter = pyln.Meter(sample_rate)
    before = float(meter.integrated_loudness(y))
    if not np.isfinite(before):
        raise ValueError("Sinal sem loudness mensurável")
    # Margem extra para a recodificação Vorbis; não comprimir a dinâmica.
    gain_db = min(target - before, -2.0 - true_peak_db(y))
    out = y * 10 ** (gain_db / 20)
    return out, {"target_lufs": target, "lufs": float(meter.integrated_loudness(out)),
                 "true_peak_4x_dbtp": true_peak_db(out), "gain_db": gain_db,
                 "peak_limited": gain_db < target - before - .01}
