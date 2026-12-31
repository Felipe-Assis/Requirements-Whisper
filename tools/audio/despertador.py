"""Bip do despertador da abertura, feito só com senoides e um pouco de sala.

Uso: python tools/audio/despertador.py [saida.ogg]
"""
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

TAXA = 48000
SAIDA = Path(__file__).resolve().parents[2] / "game/audio/local/sfx/alarm_clock.ogg"


def bip(frequencia, duracao=0.085):
    t = np.arange(int(TAXA * duracao)) / TAXA
    # Alto-falante pequeno: a nota, uma quinta fraca e a terceira harmônica.
    som = np.sin(2 * np.pi * frequencia * t) + 0.22 * np.sin(2 * np.pi * frequencia * 1.5 * t) + 0.10 * np.sin(2 * np.pi * frequencia * 3 * t)
    borda = np.clip(np.minimum(t, duracao - t) / 0.004, 0, 1)
    return som * np.sin(borda * np.pi / 2) ** 2


def despertador():
    seco = np.zeros(int(TAXA * 2.8))
    for i in range(4):
        # Dois toques por vez, o segundo um pouco mais agudo.
        for atraso, nota in ((0.0, 1760), (0.13, 1975)):
            k = int(TAXA * (0.01 + i * 0.68 + atraso))
            b = bip(nota)
            seco[k:k + len(b)] += b
    # Quarto pequeno: um ruído que some em 0,25 s, diferente em cada ouvido.
    sorte = np.random.default_rng(7)
    t = np.arange(int(TAXA * 0.25)) / TAXA
    lados = []
    for _ in range(2):
        cauda = np.convolve(sorte.standard_normal(len(t)), np.ones(6) / 6, "same") * np.exp(-t / 0.045)
        cauda *= 0.35 / np.sqrt((cauda ** 2).sum())
        lados.append(seco + np.convolve(seco, cauda)[:len(seco)])
    som = np.stack(lados, 1)
    fim = int(TAXA * 0.05)
    som[-fim:] *= np.linspace(1, 0, fim)[:, None]
    # Mesmo volume médio do bip antigo, para as cenas não mudarem.
    return som * 0.131 / np.sqrt((som.mean(1) ** 2).mean())


if __name__ == "__main__":
    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else SAIDA
    sf.write(destino, despertador(), TAXA, format="OGG", subtype="VORBIS")
    print(destino)
