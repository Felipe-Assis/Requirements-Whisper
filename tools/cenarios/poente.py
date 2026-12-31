"""A mesma arte em outra hora da tarde, com as cores de um par que já existe nas duas luzes.

Uso: py -3 tools/cenarios/poente.py
Compara duas artes de mesmo enquadramento, uma em cada luz, e aplica a mesma troca de cor a outra arte.
A ordem do par diz o sentido: de dia para sol baixo ou o contrário. O desenho não muda: móveis, gente e telas ficam onde estavam.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance

IMAGENS = Path(__file__).resolve().parents[2] / "game/images"
N = 17
# De, para, artes e, quando a troca lava a cor, quanto devolver de saturação e contraste.
TROCAS = (
    ("planos/central_baia_fundo.webp", "planos/central_baia_poente_fundo.webp",
     {"evolucao/interiores/farol_central_dia_ocupado.png": "evolucao/interiores/farol_central_poente_ocupado.webp"}),
    ("bg/compasso_escritorio_tarde.png", "bg/compasso_escritorio_festa.png",
     {"bg/compasso_escritorio_tarde.png": "bg/compasso_escritorio_poente.webp",
      "bg/compasso_escritorio_tarde_ocupado.png": "bg/compasso_escritorio_poente_ocupado.webp"}),
    # A madeira vem do coworking e o céu da janela, da torre.
    ("bg/startup_coworking_manha.png bg/compasso_escritorio_tarde.png", "bg/startup_coworking_tarde.png bg/compasso_escritorio_festa.png",
     {"bg/escritorio_interior_tarde_ocupado.png": "bg/escritorio_interior_poente_ocupado.webp"}),
    ("bg/casarao_exterior_manha.png", "bg/casarao_exterior_tarde.png",
     {"bg/republica_exterior_manha.png": "bg/republica_exterior_tarde.png",
      "movimento/mov_republica_tras_dia.webp": "movimento/mov_republica_tarde_tras.webp",
      "movimento/mov_republica_ceu_dia.webp": "movimento/mov_republica_tarde_ceu.webp"}),
    ("bg/casarao_exterior_manha.png", "bg/casarao_exterior_tarde.png",
     {"evolucao/interiores/startup_terraco_dia.png": "evolucao/interiores/startup_terraco_poente.webp"}, 1.3, 1.0),
    ("bg/casarao_exterior_tarde.png", "bg/casarao_exterior_manha.png",
     {"cidade/casarao_tarde_gente.webp": "cidade/casarao_tarde_gente_dia.webp",
      "cidade/torre_tarde_gente.webp": "cidade/torre_tarde_gente_dia.webp",
      "bg/profundidade/onibus_cidade_tarde.webp": "bg/profundidade/onibus_cidade_dia.webp"}, 1.45, 1.12),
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
    for dia, poente, artes, *realce in TROCAS:
        cor = tabela(*(np.concatenate([abre(n)[::2, ::2].reshape(-1, 3) for n in par.split()]) for par in (dia, poente)))
        for entra, sai in artes.items():
            arte = sum(w[..., None] * cor[lugar] for lugar, w in cantos(abre(entra)))
            arte = Image.fromarray(arte.clip(0, 255).astype("uint8"))
            if realce:
                arte = ImageEnhance.Contrast(ImageEnhance.Color(arte).enhance(realce[0])).enhance(realce[1])
            arte.save(IMAGENS / sai, quality=92, method=6)
            print(sai)


if __name__ == "__main__":
    main()
