"""Fim de tarde nos planos abertos da torre, com as cores que o mesmo lugar já tem em outra arte.

Uso: py -3 tools/cenarios/poente.py
Compara duas artes de mesmo enquadramento, uma de dia e outra de sol baixo, e aplica a mesma troca de cor
ao plano aberto de dia. O desenho não muda: móveis, gente e telas ficam onde estavam.
"""
from pathlib import Path

import numpy as np
from PIL import Image

IMAGENS = Path(__file__).resolve().parents[2] / "game/images"
N = 17
TROCAS = (
    ("planos/central_baia_fundo.webp", "planos/central_baia_poente_fundo.webp",
     {"evolucao/interiores/farol_central_dia_ocupado.png": "evolucao/interiores/farol_central_poente_ocupado.webp"}),
    ("bg/compasso_escritorio_tarde.png", "bg/compasso_escritorio_festa.png",
     {"bg/compasso_escritorio_tarde.png": "bg/compasso_escritorio_poente.webp",
      "bg/compasso_escritorio_tarde_ocupado.png": "bg/compasso_escritorio_poente_ocupado.webp"}),
)


def abre(nome):
    return np.asarray(Image.open(IMAGENS / nome).convert("RGB")).astype(float)


def cantos(arte):
    """Os oito vizinhos de cada cor na tabela e o peso de cada um."""
    q = arte / 255 * (N - 1)
    i = np.floor(q).astype(int).clip(0, N - 2)
    f = q - i
    for d in np.ndindex(2, 2, 2):
        yield tuple(i[..., c] + d[c] for c in range(3)), np.prod([np.abs(1 - d[c] - f[..., c]) for c in range(3)], axis=0)


def tabela(dia, poente):
    soma, peso = np.zeros((N, N, N, 3)), np.zeros((N, N, N))
    for lugar, w in cantos(dia):
        np.add.at(peso, lugar, w)
        np.add.at(soma, lugar, w[..., None] * poente)
    cor = np.where(peso[..., None] > 50, soma / np.maximum(peso, 1)[..., None], np.nan)
    # Cor que o par não tem herda das vizinhas.
    for _ in range(40):
        for eixo in range(3):
            soma = (np.roll(soma, 1, eixo) + 2 * soma + np.roll(soma, -1, eixo)) / 4
            peso = (np.roll(peso, 1, eixo) + 2 * peso + np.roll(peso, -1, eixo)) / 4
        cor = np.where(np.isnan(cor) & (peso[..., None] > 5), soma / np.maximum(peso, 1e-9)[..., None], cor)
    return np.nan_to_num(cor)


def main():
    for dia, poente, artes in TROCAS:
        cor = tabela(abre(dia)[::2, ::2], abre(poente)[::2, ::2])
        for entra, sai in artes.items():
            arte = sum(w[..., None] * cor[lugar] for lugar, w in cantos(abre(entra)))
            Image.fromarray(arte.clip(0, 255).astype("uint8")).save(IMAGENS / sai, quality=92, method=6)
            print(sai)


if __name__ == "__main__":
    main()
