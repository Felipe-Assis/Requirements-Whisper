"""Monta as camadas de movimento das fachadas que não têm esboço em camadas.

Uso: python tools/movimento/mascaras.py cafe
A arte não é tocada. Daqui saem só as máscaras (o que é céu, planta e galho perto da câmera),
o peso do vento e uma versão da arte sem as plantas, que aparece quando uma folha sai do lugar.
As medidas são pixels da arte, 1536x1024. Os canais são os de game/ui/styles/movimento_ambientes.rpy.
"""
import base64
from io import BytesIO
from pathlib import Path
import re
import sys

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "game/images/movimento"
L, A = 1536, 1024

# "ceu": contorno folgado do céu, sem parede clara dentro. Cada planta: contorno folgado, "pe" (de onde ela
# balança), "peso" na ponta, "fase", e "junto" quando está perto da câmera e anda mais que o lugar.
# "flor" aceita também rosa; "fundo_ceu" pega tudo o que não é céu dentro do contorno.
LUGARES = {
    "cafe": {
        "dia": "cafe_esquina_exterior_dia", "noite": "cafe_esquina_exterior_noite",
        "ceu": [(160, 0), (1536, 0), (1536, 330), (1250, 330), (1215, 165), (1000, 82), (560, 112), (215, 150), (160, 70)],
        "plantas": [
            {"contorno": [(110, 0), (1000, 0), (1000, 70), (940, 95), (800, 128), (640, 125), (560, 80), (420, 80), (330, 60), (140, 92)], "pe": (60, 60), "peso": .55, "fase": .10, "junto": True},
            {"contorno": [(1250, 0), (1536, 0), (1536, 80), (1420, 95), (1330, 75), (1250, 40)], "pe": (1480, 90), "peso": .5, "fase": .55},
            {"contorno": [(1225, 205), (1345, 180), (1430, 200), (1440, 560), (1390, 560), (1330, 420), (1260, 340)], "pe": (1400, 560), "peso": .30, "fase": .35},
            {"contorno": [(1490, 130), (1536, 130), (1536, 560), (1500, 560)], "pe": (1530, 560), "peso": .25, "fase": .75},
            {"contorno": [(165, 60), (430, 60), (470, 110), (400, 125), (215, 140), (165, 135)], "pe": (320, 260), "peso": .22, "fase": .62},
            {"contorno": [(0, 255), (170, 255), (200, 380), (150, 450), (0, 450)], "pe": (70, 640), "peso": .22, "fase": .30, "flor": True},
        ],
    },
}


def le(nome):
    return cv2.imread(str(RAIZ / "game/images/bg" / (nome + ".png")))


def area(pontos):
    m = np.zeros((A, L), np.uint8)
    cv2.fillPoly(m, [np.array(pontos, np.int32)], 255)
    return m


def macia(m, raio=1.1):
    return cv2.GaussianBlur(m, (0, 0), raio)


def ceu(arte, contorno):
    """Azul, ou claro sem cor: nuvem. Só o que fica ligado ao azul."""
    h, s, v = cv2.split(cv2.cvtColor(arte, cv2.COLOR_BGR2HSV))
    b, g, r = (c.astype(int) for c in cv2.split(arte))
    azul = (h > 92) & (h < 125) & (s > 28) & (v > 200) & (b > r + 14)
    nuvem = (s < 60) & (v > 205) & (b >= r - 4)
    m = ((azul | nuvem) & (area(contorno) > 0)).astype(np.uint8)
    n, rotulos = cv2.connectedComponents(m)
    com_azul = np.bincount(rotulos[azul & (m > 0)], minlength=n) > 12
    com_azul[0] = False
    return com_azul[rotulos].astype(np.uint8) * 255


def folhagem(arte, planta, m_ceu):
    dentro = area(planta["contorno"]) > 0
    h, s, v = cv2.split(cv2.cvtColor(arte, cv2.COLOR_BGR2HSV))
    b, g, r = (c.astype(int) for c in cv2.split(arte))
    cor = (h > 19) & (h < 92) & (s > 62) & (g > b + 12)
    if planta.get("flor"):
        cor |= ((h > 145) | (h < 9)) & (s > 45) & (v > 110) & (r > g + 25)
    m = (cor & dentro & (m_ceu == 0)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    # O contorno escuro da folha faz parte dela.
    m = cv2.dilate(m, np.ones((3, 3), np.uint8)) & np.where(dentro & (m_ceu == 0), 255, 0).astype(np.uint8)
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats(m)
    grande = dados[:, cv2.CC_STAT_AREA] > 60
    grande[0] = False
    return grande[rotulos].astype(np.uint8) * 255


def sem_planta(arte, m):
    """Pinta por trás em meio tamanho: só aparece uma beirada, enquanto a folha se afasta."""
    p = cv2.resize(arte, (L // 2, A // 2), interpolation=cv2.INTER_AREA)
    k = cv2.dilate(cv2.resize(m, (L // 2, A // 2), interpolation=cv2.INTER_AREA), np.ones((5, 5), np.uint8))
    p = cv2.inpaint(p, (k > 20).astype(np.uint8), 5, cv2.INPAINT_TELEA)
    # Longe das plantas ninguém lê esta imagem: um cinza liso pesa pouco.
    perto = macia(cv2.dilate(m, np.ones((21, 21), np.uint8)), 4)[..., None] / 255
    return (cv2.resize(p, (L, A), interpolation=cv2.INTER_CUBIC) * perto + 110 * (1 - perto)).astype(np.uint8)


def sem_nuvem(arte, m):
    """Um degradê liso com as cores do céu, sem as nuvens pintadas."""
    y, x = np.nonzero(cv2.erode(m, np.ones((5, 5), np.uint8)))
    cor = arte[y, x].astype(float)
    # Fica com a parte mais azul de cada faixa de altura.
    vale = np.zeros(len(y), bool)
    for faixa in range(0, A, 32):
        i = np.nonzero((y >= faixa) & (y < faixa + 32))[0]
        if len(i):
            claro = cor[i].sum(1)
            vale[i[claro <= np.percentile(claro, 45)]] = True
    X = lambda x, y: np.stack([np.ones_like(x), x, y], 1)
    conta = np.linalg.lstsq(X(x[vale] / L, y[vale] / A), cor[vale], rcond=None)[0]
    gy, gx = np.mgrid[0:32, 0:48]
    gy = np.minimum(gy / 31, np.percentile(y, 97) / A)
    return np.clip(X((gx / 47).ravel(), gy.ravel()) @ conta, 0, 255).reshape(32, 48, 3).astype(np.uint8)


def suave(peso, planta, passo=8):
    """O peso não dá degrau dentro da planta: degrau dobra a folha."""
    p = np.where(planta, peso, 1000.)
    cone = [(dy, dx, passo * np.hypot(dy, dx)) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx]
    for _ in range(40):
        q = np.pad(p, 1, constant_values=1000.)
        p = np.minimum.reduce([p] + [q[1 + dy:q.shape[0] - 1 + dy, 1 + dx:q.shape[1] - 1 + dx] + c for dy, dx, c in cone])
    return np.where(peso > 0, np.minimum(peso, p), 0)


def grava(nome, r, g, b, perda=None):
    opcoes = [cv2.IMWRITE_WEBP_QUALITY, 101 if perda is None else perda]
    alvo = DESTINO / ("mov_%s.webp" % nome)
    alvo.write_bytes(cv2.imencode(".webp", cv2.merge([b, g, r]), opcoes)[1].tobytes())
    print(alvo.name, alvo.stat().st_size)


def do_cafe():
    """Vidro e toldo do esboço da rodada 5, que usa a arte a 1600 de largura, a partir da linha 80."""
    texto = (RAIZ / "docs/evolucao-2026-12-28/prototipos/vivo5/cafe.js").read_text(encoding="utf-8")
    dados = re.search(r'"M":"data:image/webp;base64,([A-Za-z0-9+/=]+)"', texto).group(1)
    m = cv2.imdecode(np.frombuffer(base64.b64decode(dados), np.uint8), 1)
    inteira = np.zeros((A, L, 3), np.uint8)
    inteira[80:944] = cv2.resize(m, (L, 864), interpolation=cv2.INTER_AREA)
    return inteira[..., 2], inteira[..., 1]


def lugar(nome):
    regra = LUGARES[nome]
    dia, noite = le(regra["dia"]), le(regra["noite"])
    zero = np.zeros((A, L), np.uint8)
    m_ceu = ceu(dia, regra["ceu"])
    mascaras = [folhagem(dia, p, m_ceu) for p in regra["plantas"]]
    longe, junto = zero.copy(), zero.copy()
    peso, fase, dona = np.zeros((A, L)), np.zeros((A, L)), np.full((A, L), 1e9)
    y, x = np.mgrid[0:A, 0:L]
    for p, m in zip(regra["plantas"], mascaras):
        alvo = junto if p.get("junto") else longe
        np.maximum(alvo, m, out=alvo)
        # O peso passa do contorno, para a folha poder sair dele. Entre duas plantas, vale a mais perto.
        d = cv2.distanceTransform(255 - m, cv2.DIST_L2, 5)
        dist = np.hypot(x - p["pe"][0], y - p["pe"][1])
        ponta = dist[m > 0].max()
        meu = d < np.minimum(dona, 26)
        peso = np.where(meu, p["peso"] * np.clip(dist / ponta, 0, 1.05) * np.clip((26 - d) / 12, 0, 1), peso)
        # A fase corre um pouco dentro da copa, para os galhos não irem todos juntos.
        fase = np.where(d < dona, p["fase"] + .12 * np.sin(x * .011) * np.sin(y * .013 + p["fase"] * 9), fase)
        dona = np.minimum(dona, d)
    pequeno = lambda m, modo=cv2.INTER_AREA: cv2.resize(m, (L // 4, A // 4), interpolation=modo)
    toda = cv2.max(longe, junto)
    # Atrás de folha contra o céu há céu.
    perto_do_ceu = cv2.dilate(m_ceu, np.ones((41, 41), np.uint8)) & cv2.dilate(toda, np.ones((5, 5), np.uint8)) & area(regra["ceu"])
    azul = cv2.max(m_ceu, perto_do_ceu)
    grava(nome + "_camadas", macia(longe), macia(azul, .9), macia(junto))
    p8 = np.round(suave(pequeno(peso) * 255, pequeno(toda) > 100)).astype(np.uint8)
    f8 = np.round(np.clip(pequeno(cv2.GaussianBlur(fase, (0, 0), 10)), 0, .92) * 255).astype(np.uint8)
    grava(nome + "_vento", p8, f8, pequeno(cv2.dilate(toda, np.ones((5, 5), np.uint8))))
    for hora, arte in (("dia", dia), ("noite", noite)):
        b, g, r = cv2.split(sem_planta(arte, toda))
        grava("%s_tras_%s" % (nome, hora), r, g, b, 82)
        b, g, r = cv2.split(sem_nuvem(arte, m_ceu))
        grava("%s_ceu_%s" % (nome, hora), r, g, b)
    meio = lambda m: cv2.resize(m, (L // 2, A // 2), interpolation=cv2.INTER_AREA)
    vidro, toldo = do_cafe() if nome == "cafe" else (zero, zero)
    # O toldo ondula: a fase corre ao longo dele, uma volta só.
    onda = np.round(np.tile(np.linspace(.04, .90, L), (A, 1)) * 255).astype(np.uint8)
    grava(nome + "_longe", meio((toldo * .16).astype(np.uint8)), meio(onda), np.full((A // 2, L // 2), 255, np.uint8))
    grava(nome + "_luzes", meio(vidro), meio(zero), meio(zero), 90)


if __name__ == "__main__":
    for nome in sys.argv[1:]:
        lugar(nome)
