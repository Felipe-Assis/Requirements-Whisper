"""Pinta o que o móvel da frente esconde, para ele não aparecer duas vezes quando a câmera anda.

Uso: python tools/cenarios/atras_moveis.py <pasta de saída> [lugar ...]
A pintura sem o móvel está em placas/. Ela só entra debaixo do móvel: o resto é a arte do jogo, ponto a ponto.
"""
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
JOGO = os.path.join(os.path.dirname(os.path.dirname(AQUI)), "game", "images")

# "fundo": a arte do jogo. "meio": o móvel. "atras": o fundo novo, que só entra com a câmera; a cena parada não muda.
# "rodape": (x, altura na arte, quanto a placa o pintou mais baixo), da esquerda para a direita.
# "cadeiras": onde a placa tem cadeiras de trás, que ficam na altura em que foram pintadas.
# "beirada": pedaços do móvel que faltavam no recorte. "sobra": parede e chão que iam com ele.
# "chao_aberto": piso com mancha de sol, em que a emenda é larga.
# "chao": até onde, abaixo do rodapé, a placa se ajusta. "folga": quanto o fundo novo passa do móvel.
# "piso": o trecho que mede a cor do piso e o trecho que a recebe.
# "media": há cadeira encostada na emenda; o tom vem do lugar todo, e não do vizinho.
VIDRO = {"cadeiras": (330, 480, 790, 860), "sobra": [(1070, 633), (1086, 630), (1090, 640), (1078, 846), (1070, 846)],
    "chao_aberto": [(1055, 690), (1115, 690), (1115, 941), (1055, 941)]}
PISO = [[(1405, 584), (1565, 592), (1565, 606), (1405, 606)], [(1401, 596), (1580, 596), (1623, 618), (1623, 1079), (1401, 1079)]]
LUGARES = {
    "copa_almoco": {"fundo": "bg/copa_casarao_almoco.png", "meio": "planos/copa_almoco_meio.webp", "atras": "planos/copa_almoco_limpo.webp",
        "rodape": [(1120, 606, 0), (1370, 668, 12), (1560, 725, 10)], 
        "beirada": [[(1325, 558), (1351, 558), (1351, 747), (1330, 747), (1316, 738)]]},
    "sala_vidro_dia": dict(VIDRO, fundo="evolucao/interiores/trocado_entrevista_dia.png", meio="planos/sala_vidro_dia_meio.webp",
        atras="planos/sala_vidro_dia_limpo.webp", rodape=[(240, 640, 42), (846, 595, 40), (1095, 666, 33.4), (1500, 772, 26)]),
    "sala_vidro_noite": dict(VIDRO, fundo="evolucao/interiores/trocado_entrevista_noite.png", meio="planos/sala_vidro_noite_meio.webp",
        atras="planos/sala_vidro_noite_limpo.webp", rodape=[(240, 640, 41), (846, 595, 42), (1095, 666, 41.4), (1500, 772, 29)]),
    "casarao_quadro": {"fundo": "planos/casarao_quadro_fundo.webp", "meio": "planos/casarao_quadro_meio.webp",
        "atras": "planos/casarao_quadro_atras.webp", "rodape": [(1060, 726, 0), (1085, 729, 27), (1378, 768, 27), (1384, 769, 0)], "chao": 60, "folga": 11, "media": True,
        "beirada": [[(1300, 740), (1300, 715), (1350, 776), (1400, 840), (1441, 895), (1563, 1080), (1480, 1080), (1330, 800)],
            [(564, 619), (567, 613), (580, 607), (597, 604), (618, 603), (640, 606), (655, 610), (662, 614), (650, 617), (600, 620)]]},
    "galeria_balcao": {"fundo": "planos/g3/galeria_balcao_fundo.webp", "meio": "planos/g3/galeria_balcao_meio.webp",
        "atras": "planos/g3/galeria_balcao_atras.webp", "piso": PISO},
    "galeria_balcao_noite": {"fundo": "planos/g3/galeria_balcao_fundo_noite.webp", "meio": "planos/g3/galeria_balcao_meio_noite.webp",
        "atras": "planos/g3/galeria_balcao_atras_noite.webp", "piso": PISO},
    # De dia o chão e os pés do armário estão inteiros, no mesmo desenho: servem de placa na luz da noite.
    "consultorio_noite": {"fundo": "bg/profundidade/saude_consultorio_mesa_noite.webp", "meio": "frente/saude_consultorio_mesa_noite.webp",
        "atras": "planos/saude_consultorio_mesa_noite_atras.webp", "placa": "bg/profundidade/escritorio_medica_mesa.webp"},
}


def le(caminho):
    im = cv2.imread(caminho, cv2.IMREAD_UNCHANGED)
    if im is None:
        raise SystemExit("não abriu " + caminho)
    return im


def cresce(m, n):
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1,) * 2))


def sobe_rodape(placa, regra):
    """A linha do chão volta à altura da arte; longe dela, a placa fica como está."""
    alto, largo = placa.shape[:2]
    x = np.arange(largo)
    linha, desce = (np.interp(x, [p[0] for p in regra["rodape"]], [p[i] for p in regra["rodape"]]) for i in (1, 2))
    peso = np.interp(np.arange(alto)[:, None] - linha[None], [-95, -40, 5, regra.get("chao", 190)], [0, 1, 1, 0])
    de_x, de_y = np.tile(x[None], (alto, 1)).astype(np.float32), (np.arange(alto)[:, None] + desce * peso).astype(np.float32)
    if "cadeiras" not in regra:
        return cv2.remap(placa, de_x, de_y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    x0, y0, x1, y1 = regra["cadeiras"]
    b, g, r = (canal.astype(int) for canal in cv2.split(placa))
    cadeira = np.zeros((alto, largo), np.uint8)
    cadeira[y0:y1, x0:x1] = (np.maximum(b, g) - r > 8)[y0:y1, x0:x1] * 255
    cadeira = cv2.morphologyEx(cv2.morphologyEx(cadeira, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    # Atrás da cadeira vai a parede ao lado, espelhada, com o rodapé na mesma linha.
    sem = cv2.remap(placa, de_x, de_y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    for contorno in cv2.findContours(cadeira, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        x0, y0, larga, alta = cv2.boundingRect(contorno)
        if larga < 60:
            continue
        x1, linhas = x0 + larga + 6, np.arange(y0 - 60, min(alto, y0 + alta + 20))
        colunas = np.arange(x1 - 60, x1)
        espelho = np.tile((2 * x1 - colunas)[None], (len(linhas), 1))
        de_la = linhas[:, None] + (linha[espelho[0]] - linha[colunas])[None]
        sem[linhas[0]:linhas[-1] + 1, colunas[0]:colunas[-1] + 1] = cv2.remap(sem, espelho.astype(np.float32), de_la.astype(np.float32), cv2.INTER_CUBIC)
    fica = cv2.GaussianBlur(cresce(cadeira, 2), (0, 0), .8)[..., None] / 255.
    return np.round(placa * fica + sem * (1 - fica)).astype(np.uint8)


def no_tom(placa, arte, fora, rente):
    """A placa na luz da arte, medida em volta do móvel. "rente": junto da emenda vale o vizinho, e não a média."""
    peso = fora.astype(np.float32) / 255

    def media(im, escalas):
        borra = lambda canal, s: cv2.GaussianBlur(canal, (0, 0), s).reshape(*peso.shape, -1)
        base = sum(borra(peso, s) * v for s, v in escalas) + 1e-6
        return sum(borra(im.astype(np.float32) * peso[..., None], s) * v for s, v in escalas) / base

    a, b = (media(im, ((8, 1), (30, .05), (120, .002)) if rente else ((30, 1), (120, .02))) for im in (arte, placa))
    return np.clip(placa * np.clip(a / np.maximum(b, 1), .6, 1.5), 0, 255)


def continua_luz(placa, arte, fora, linha):
    """No chão, a sombra e a mancha de sol seguem por baixo do móvel: entre dois lados da perna, uma passa à outra."""
    livre = (fora > 0).astype(np.float32)
    claro = lambda im: cv2.GaussianBlur(np.float32(im).mean(2) * livre, (0, 0), 3)
    razao = np.clip(claro(arte) / np.maximum(claro(placa), .5), .5, 1.7)
    largo, luz = placa.shape[1], np.ones(placa.shape[:2], np.float32)
    for y in range(int(linha.min()), placa.shape[0]):
        muda = np.flatnonzero(np.diff(np.concatenate([[1], livre[y], [1]])))
        for a, b in zip(muda[::2], muda[1::2]):
            x = np.arange(a, b)
            x = x[y > linha[x]]
            esq, dire = razao[y, a - 2] if a > 2 else 1, razao[y, b + 1] if b < largo - 2 else 1
            perto = max(b - a, 70.)
            luz[y, x] = 1 + (esq - 1) * np.clip(1 - (x - a) / perto, 0, 1) + (dire - 1) * np.clip(1 - (b - x) / perto, 0, 1)
    return np.clip(placa * cv2.GaussianBlur(luz, (0, 0), 2)[..., None], 0, 255)


def preenche(pontos, forma):
    return cv2.fillPoly(np.zeros(forma, np.uint8), [np.array(pontos, np.int32)], 255, cv2.LINE_AA)


def grava(saida, caminho, im, qualidade):
    destino = os.path.join(saida, caminho)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    cv2.imwrite(destino, im, [cv2.IMWRITE_WEBP_QUALITY, qualidade])
    print(caminho, os.path.getsize(destino) // 1024, "KB")


def monta(nome, saida):
    regra = LUGARES[nome]
    fundo, meio = le(os.path.join(JOGO, regra["fundo"]))[..., :3], le(os.path.join(JOGO, regra["meio"]))
    alto, largo = fundo.shape[:2]
    no_meio = lambda im: cv2.resize(im, meio.shape[1::-1], interpolation=cv2.INTER_LINEAR)
    if "beirada" in regra:
        # O que o recorte já cobria fica ponto a ponto; o pedaço novo tem a cor da arte que está debaixo dele.
        novo = no_meio(np.maximum.reduce([preenche(pontos, (alto, largo)) for pontos in regra["beirada"]]))
        cobre = meio[..., 3]
        novo[(novo > 0) & (cobre > 0) & (cobre < 255)] = 255
        a = meio[..., 3:] / 255.
        cena = np.round(meio[..., :3] * a + no_meio(fundo) * (1 - a))
        meio = np.where((novo > cobre)[..., None], np.dstack([cena, novo]), meio).astype(np.uint8)
    if "sobra" in regra:
        meio[..., 3] = np.minimum(meio[..., 3], 255 - no_meio(preenche(regra["sobra"], (alto, largo))))
    if "beirada" in regra or "sobra" in regra:
        grava(saida, regra["meio"], meio, 101)
    placa = le(os.path.join(JOGO, regra["placa"]) if "placa" in regra else os.path.join(AQUI, "placas", nome + ".webp"))[..., :3]
    placa = cv2.resize(placa, (largo, alto), interpolation=cv2.INTER_CUBIC)
    if "rodape" in regra:
        placa = sobe_rodape(placa, regra)
    cobre = cv2.resize(meio[..., 3], (largo, alto), interpolation=cv2.INTER_AREA)
    tampa = cresce((cobre > 0).astype(np.uint8) * 255, regra.get("folga", 5))
    original = placa
    placa = no_tom(placa, fundo, 255 - cresce(tampa, 3), "media" not in regra)
    if "rodape" in regra and "media" not in regra:
        placa = continua_luz(placa, fundo, 255 - cresce(tampa, 3), np.interp(np.arange(largo), *zip(*[p[:2] for p in regra["rodape"]])))
    if "piso" in regra:
        # Ao lado do batente escuro, a cor do vizinho mancharia o piso: vale a do próprio piso, acima do balcão.
        visto, resto = (preenche(pontos, (alto, largo)) for pontos in regra["piso"])
        cor = np.array(cv2.mean(fundo, visto)[:3]) / np.array(cv2.mean(original, visto)[:3])
        resto = cv2.GaussianBlur(resto, (0, 0), 1)[..., None] / 255.
        placa = np.clip(original * cor, 0, 255) * resto + placa * (1 - resto)
    troca = cv2.GaussianBlur(tampa, (0, 0), 1.2)[..., None] / 255.
    if "chao_aberto" in regra:
        troca = np.maximum(troca, cv2.GaussianBlur(preenche(regra["chao_aberto"], (alto, largo)), (0, 0), 12)[..., None] / 255.)
    grava(saida, regra["atras"], np.round(placa * troca + fundo * (1 - troca)).astype(np.uint8), 92)


if __name__ == "__main__":
    for lugar in sys.argv[2:] or LUGARES:
        monta(lugar, sys.argv[1])
