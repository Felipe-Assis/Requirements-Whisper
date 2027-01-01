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

# As máscaras de vento e recorte não mudam. O céu limpo e a cor atrás
# das folhas precisam acompanhar a arte, ou o movimento revela o azul do dia.
ABERTOS = {
    "bg/academia_exterior_dia": "academia",
    "bg/aceleradora_exterior_dia": "aceleradora",
    "bg/bandejao_exterior_dia": "bandejao",
    "bg/cafe_esquina_exterior_dia": "cafe",
    "bg/cineclube_exterior_dia": "cineclube",
    "bg/galeria_exterior_dia": "galeria",
    "bg/mercado_exterior_dia": "mercado",
    "bg/empresa_exterior_tarde": "saude",
    "bg/fachada_instituto_tarde": "instituto",
    "bg/torre_vertice_exterior_tarde": "torre",
    "favores/bg/orla_tarde": "orla",
    "favores/bg/copa_aterro_dia": "copa",
}


def abertos():
    artes = {"evolucao/cidade/praia_areia_tarde.png": "evolucao/cidade/praia_areia_poente.webp"}
    for base, lugar in ABERTOS.items():
        artes[base + ".png"] = base.rsplit("_", 1)[0] + "_poente.webp"
        for parte in ("ceu", "tras"):
            origem = "tarde_" + parte if base.endswith("_tarde") else parte + "_dia"
            artes[f"movimento/mov_{lugar}_{origem}.webp"] = f"movimento/mov_{lugar}_poente_{parte}_dia.webp"
    for parte in ("fundo", "meio"):
        artes[f"planos_g2/copa_mesa_{parte}.webp"] = f"planos_g2/copa_mesa_{parte}_poente.webp"
    return artes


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
    ("bg/casarao_exterior_manha.png", "bg/casarao_exterior_tarde.png", abertos(), 1.3, 1.0),
    # Os quadros da viagem e as fachadas com gente.
    ("bg/casarao_exterior_manha.png", "bg/casarao_exterior_tarde.png",
     {arte: arte.rsplit(".", 1)[0] + "_poente.webp" for arte in (
         "bg/transicao_campus.png", "bg/transicao_elevador.png", "cidade/campus_manha.webp", "cidade/torre_elevador.webp", "cidade/predio_tarde_gente.webp",
         "cidade/republica_tarde_gente.webp", "cidade/aceleradora_gente.webp", "cidade/bandejao_gente.webp")}, 1.3, 1.0),
)
# Nuvem rosada que a troca deixa para trás: onde fica o céu (esquerda, alto, direita, baixo).
CEU_DE_DIA = {
    "bg/profundidade/onibus_cidade_dia.webp": (0, 0, 1920, 345),
    "cidade/casarao_tarde_gente_dia.webp": (1604, 0, 1920, 330),
    "cidade/torre_tarde_gente_dia.webp": (1236, 0, 1920, 330),
}


def nuvem_branca(arte, quadro):
    """Clareia o pêssego e o rosa claros do céu; folha, telhado e morro têm pouca luz ou muita cor e ficam."""
    x, y, x2, y2 = quadro
    ceu = np.asarray(arte).astype(float)
    parte = ceu[y:y2, x:x2]
    luz = parte @ (0.3, 0.59, 0.11)
    quente = ((parte[..., 0] - parte[..., 2]) / 40).clip(0, 1) * ((luz - 150) / 35).clip(0, 1)
    quente *= ((125 - (parte.max(-1) - parte.min(-1))) / 30).clip(0, 1)
    quente *= ((y2 - np.arange(y, y2)) / 25).clip(0, 1)[:, None]
    branca = (luz * 1.06)[..., None] * (0.965, 0.995, 1.04)
    ceu[y:y2, x:x2] = parte + quente[..., None] * (branca - parte)
    return Image.fromarray(ceu.clip(0, 255).astype("uint8"))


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
            if sai in CEU_DE_DIA:
                arte = nuvem_branca(arte, CEU_DE_DIA[sai])
            if entra.endswith("_meio.webp"):
                arte.putalpha(Image.open(IMAGENS / entra).getchannel("A"))
            arte.save(IMAGENS / sai, quality=92, method=6)
            print(sai)


if __name__ == "__main__":
    main()
