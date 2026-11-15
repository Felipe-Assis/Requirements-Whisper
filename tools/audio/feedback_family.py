"""Piloto original da família de sinais de feedback (síntese offline, CPU).

Gera WAVs determinísticos a partir de motivos próprios do jogo: timbre de
marimba/kalimba (senoide + parciais inarmônicos com decaimento), pequenas
texturas de papel/madeira por ruído filtrado com semente fixa e uma sala curta
por linhas de atraso. Nenhum sample, melodia ou timbre de terceiros; nada roda
durante a partida. Identidade comum: tonalidade de Ré maior, mesmo timbre,
intensidade crescente de confirmação → resultado → conclusão.

Uso:
  py -3 tools/audio/feedback_family.py --out game/audio/local/ui [--report r.json]
"""
import argparse
import hashlib
import json
from pathlib import Path
import wave

import numpy as np

SR = 48000
SEED = 20261114
# Ré maior; frequências por nome para os motivos ficarem legíveis.
NOTE = {
    "D4": 293.66, "F#4": 369.99, "A4": 440.00, "B4": 493.88,
    "C#5": 554.37, "D5": 587.33, "E5": 659.25, "F#5": 739.99, "G5": 783.99,
    "A5": 880.00, "B5": 987.77, "D6": 1174.66, "E6": 1318.51,
}


def mallet(freq, seconds, decay=6.0, bright=0.35, attack=0.004):
    t = np.arange(int(SR * seconds)) / SR
    env = np.exp(-decay * t) * np.clip(t / attack, 0, 1)
    # Parciais 1 : 2.76 : 5.4 aproximam uma lâmina de madeira (não um sample).
    tone = (np.sin(2 * np.pi * freq * t)
            + bright * np.exp(-decay * 2.2 * t) * np.sin(2 * np.pi * freq * 2.76 * t)
            + bright * .35 * np.exp(-decay * 4 * t) * np.sin(2 * np.pi * freq * 5.4 * t))
    return tone * env


def noise_burst(seconds, low, high, decay, rng):
    n = int(SR * seconds)
    spectrum = np.fft.rfft(rng.standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / SR)
    spectrum[(freqs < low) | (freqs > high)] = 0
    burst = np.fft.irfft(spectrum, n)
    t = np.arange(n) / SR
    return burst / (np.abs(burst).max() + 1e-9) * np.exp(-decay * t)


def place(track, sound, at, gain=1.0):
    start = int(SR * at)
    end = min(len(track), start + len(sound))
    track[start:end] += gain * sound[:end - start]


def room(signal, mix=.16):
    out = signal.copy()
    for delay, gain in ((0.031, .5), (0.047, .38), (0.071, .27), (0.113, .17)):
        d = int(SR * delay)
        out[d:] += gain * mix * signal[:-d]
    return out


def finish(signal, peak_db, fade=0.02):
    n = int(SR * fade)
    signal = signal.copy()
    signal[-n:] *= np.linspace(1, 0, n)
    peak = np.abs(signal).max()
    return signal / peak * 10 ** (peak_db / 20)


def motif(notes, total, peak_db, decay=6.0, bright=.35, gains=None, extra=None):
    track = np.zeros(int(SR * total))
    for i, (name, at) in enumerate(notes):
        place(track, mallet(NOTE[name], total - at, decay=decay, bright=bright), at,
              (gains or [1.0] * len(notes))[i])
    if extra is not None:
        extra(track)
    return finish(room(track), peak_db)


def build():
    rng = np.random.default_rng(SEED)
    sounds = {}
    # Confirmação: um toque discreto, mais definido que o foco atual.
    sounds["fb_confirmacao"] = motif([("D6", 0)], .16, -18, decay=28, bright=.25)
    # Resposta adequada: motivo curto que resolve na tônica (3ª → 5ª → 8ª).
    sounds["fb_adequado"] = motif([("F#5", 0), ("A5", .085), ("D6", .17)], .62, -12,
                                  decay=7, gains=[.75, .85, 1.0])
    # Revisar: gesto neutro e suspenso (2ª → 4ª), sem descida punitiva.
    sounds["fb_revisar"] = motif([("E5", 0), ("G5", .12)], .46, -15, decay=8, bright=.22,
                                 gains=[.9, .8])
    # Apoio revelado: díade calma; não soa como resolução.
    sounds["fb_apoio"] = motif([("D5", 0), ("A5", .02)], .42, -17, decay=7.5, bright=.18,
                               gains=[.7, .55])

    def paper(track):
        place(track, noise_burst(.09, 2500, 9000, 40, rng), 0, .35)

    # Registro/documento: folha + toque curto.
    sounds["fb_registro"] = motif([("A5", .05)], .4, -16, decay=10, extra=paper)

    def wood(track):
        place(track, noise_burst(.05, 300, 1800, 70, rng), 0, .5)

    # Item recebido: madeira + 5ª ascendente; devolvido: madeira + volta à tônica.
    sounds["fb_item_recebido"] = motif([("A5", .03), ("E6", .1)], .48, -14, decay=9, extra=wood,
                                       gains=[.85, .9])
    sounds["fb_item_emprestado"] = motif([("A5", .03), ("B5", .11)], .44, -15, decay=9, extra=wood,
                                         gains=[.85, .75])
    sounds["fb_item_devolvido"] = motif([("F#5", .03), ("D5", .12)], .52, -14, decay=8, extra=wood,
                                        gains=[.85, .95])
    # Missão/objetivo atualizado: dois toques que apontam adiante.
    sounds["fb_missao"] = motif([("A5", 0), ("D6", .09)], .38, -15, decay=10, gains=[.8, .9])

    # Conclusão: arpejo completo que abre em acorde, mais amplo que 'adequado'.
    def chord(track):
        for name in ("D5", "F#5", "A5"):
            place(track, mallet(NOTE[name], .9, decay=3.2, bright=.15), .36, .32)
    sounds["fb_conclusao"] = motif([("D5", 0), ("F#5", .09), ("A5", .18), ("D6", .27)], 1.25, -11,
                                   decay=4.5, gains=[.7, .75, .85, 1.0], extra=chord)
    # Fim do dia: descida calma até a tônica grave, longa e baixa.
    sounds["fb_fim_dia"] = motif([("A4", 0), ("F#4", .32), ("D4", .66)], 1.75, -15, decay=2.6,
                                 bright=.12, gains=[.7, .75, .9])

    # Mensagem: duas vibrações curtas (motor ~170 Hz modulado) antes de um toque.
    def buzz(track):
        for at in (0, .16):
            n = int(SR * .1)
            t = np.arange(n) / SR
            body = np.sin(2 * np.pi * 172 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t))
            body *= np.clip(t / .008, 0, 1) * np.clip((.1 - t) / .015, 0, 1)
            place(track, body, at, .55)
    sounds["fb_mensagem"] = motif([("B5", .34)], .7, -14, decay=12, extra=buzz)
    return sounds


def write(path, signal):
    data = (np.clip(signal, -1, 1) * 32767).astype("<i2").tobytes()
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(SR)
        out.writeframes(data)
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def measure(signal):
    peak = float(np.abs(signal).max())
    rms = float(np.sqrt((signal ** 2).mean()))
    # Pico com oversampling 4x por interpolação no domínio da frequência.
    over = np.fft.irfft(np.fft.rfft(signal), len(signal) * 4) * 4
    return {"seconds": round(len(signal) / SR, 3),
            "peak_dbfs": round(20 * np.log10(peak), 2),
            "true_peak_4x_dbtp": round(20 * np.log10(np.abs(over).max()), 2),
            "rms_dbfs": round(20 * np.log10(rms), 2)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--report")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    report = {"tool": "tools/audio/feedback_family.py", "seed": SEED, "sample_rate": SR,
              "method": "síntese aditiva offline + ruído filtrado com semente fixa; autoria própria",
              "human_listening": "not_claimed", "files": {}}
    for name, signal in build().items():
        digest = write(out / f"{name}.wav", signal)
        report["files"][name] = {"path": f"audio/local/ui/{name}.wav", "sha256": digest, **measure(signal)}
    text = json.dumps(report, ensure_ascii=False, indent=1)
    if args.report:
        Path(args.report).write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
