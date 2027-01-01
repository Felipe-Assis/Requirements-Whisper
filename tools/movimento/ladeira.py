"""Máscaras de vento, sombra e luz da Rua da Ladeira (game/images/planos_g2/ladeira/ar).

Uso: python tools/movimento/ladeira.py [largo pipa laje janela balcao rente sala]
A arte não é tocada. Cada camada que se mexe ganha até três imagens do tamanho do retângulo dela:
  _vento    r = quanto balança, g = fase (acima de .94 é pano pendurado; de .90 a .94, toldo), b = claridade: de dia, da sombra de folha;
            de noite, o grupo da janela que acende e apaga (1 = lâmpada);
  _recorte  r = o que sai do lugar, g = onde ele deixa de ser pintado, b = onde vale a claridade;
  _tras     o que aparece atrás do que saiu do lugar.
O desenho que as usa está em game/ui/styles/ar_de_cena.rpy.
"""
from pathlib import Path
import sys

import cv2
import numpy as np

from atras import copia_vizinho

RAIZ = Path(__file__).resolve().parents[2]
ARTE = RAIZ / "game/images/planos_g2"
SAIDA = ARTE / "ladeira/ar"
TRES = np.ones((3, 3), np.uint8)
DIA, TARDE, NOITE = "", "_dourada", "_noite"
LUZES = {"pipa": (DIA, TARDE), "largo": (DIA, TARDE, NOITE), "laje": (DIA, TARDE), "janela": (DIA, TARDE, NOITE), "balcao": (DIA, TARDE, NOITE), "rente": (DIA, TARDE),
         "sala": (DIA, NOITE)}


def le(nome):
    a = cv2.imdecode(np.frombuffer((ARTE / (nome if "." in nome[-5:] else nome + ".webp")).read_bytes(), np.uint8), cv2.IMREAD_UNCHANGED)
    return a if a.shape[2] == 4 else np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])


def junta(*nomes):
    base = le(nomes[0])
    for nome in nomes[1:]:
        cima = le(nome)
        base = np.where(cima[..., 3:] > 127, cima, base)
    return base


def grava(nome, *canais, perda=None):
    imagem = cv2.merge([np.clip(c, 0, 255).astype(np.uint8) for c in canais[2::-1] + canais[3:]])
    alvo = SAIDA / (nome + ".webp")
    alvo.write_bytes(cv2.imencode(".webp", imagem, [cv2.IMWRITE_WEBP_QUALITY, 101 if perda is None else perda])[1].tobytes())
    print(alvo.name, imagem.shape[:2][::-1], alvo.stat().st_size // 1024, "KB")


def area(forma, *poligonos):
    m = np.zeros(forma[:2], np.uint8)
    for p in poligonos:
        cv2.fillPoly(m, [np.array(p, np.int32)], 255)
    return m


def ret(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def macia(m, raio=1.0):
    return cv2.GaussianBlur(m, (0, 0), raio)


def sem_ilhas(m, menor):
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8))
    vale = dados[:, cv2.CC_STAT_AREA] >= menor
    vale[0] = False
    return vale[rotulos].astype(np.uint8) * 255


def verde(arte, flor=True, matiz=(23, 92), ilha=40):
    """Folha e flor, pela cor."""
    h, s, v = cv2.split(cv2.cvtColor(arte[..., :3], cv2.COLOR_BGR2HSV))
    b, g, r = (c.astype(int) for c in cv2.split(arte[..., :3]))
    m = (h > matiz[0]) & (h < matiz[1]) & (s > 62) & (g > b + 12)
    if flor:
        m |= ((h > 145) & (h < 176)) & (s > 60) & (v > 140) & (r > g + 40)
    m = ((m & (arte[..., 3] > 127)) * 255).astype(np.uint8)
    return sem_ilhas(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), ilha)


def peso_de(m, forca, alcance=10):
    """O peso passa do contorno e acaba aos poucos, para a borda não dobrar."""
    d = cv2.distanceTransform(255 - m, cv2.DIST_L2, 5)
    return cv2.GaussianBlur(np.clip(1 - d / alcance, 0, 1) * forca * 255, (0, 0), 3)


def fase_de(forma, base=.35):
    y, x = np.mgrid[0:forma[0], 0:forma[1]]
    return (base + .22 * np.sin(x * .013 + y * .004) + .16 * np.sin(y * .021 - x * .005 + 1)) * 255


def estende(valor, dentro):
    """Fora da região vale o ponto mais perto dela: a sombra que anda não lê a parede do vizinho."""
    _, rotulo = cv2.distanceTransformWithLabels(np.where(dentro > 0, 0, 255).astype(np.uint8), cv2.DIST_L2, 5,
                                                labelType=cv2.DIST_LABEL_PIXEL)
    tabela = np.zeros(rotulo.max() + 1, valor.dtype)
    tabela[rotulo[dentro > 0]] = valor[dentro > 0]
    return tabela[rotulo]


def claridade(arte, regioes, cor=None):
    """Quanto sol cada ponto recebe, de 0 a 255, parede por parede. regioes: (polígono, faixa de matiz ou None). cor: a
    arte em que se olha o matiz; de tardinha a sombra fica roxa, e vale a de dia."""
    forma = arte.shape
    luz, vale = np.full(forma[:2], 255, np.uint8), np.zeros(forma[:2], np.uint8)
    h, s, v = cv2.split(cv2.cvtColor((arte if cor is None else cor)[..., :3], cv2.COLOR_BGR2HSV))
    claro = cv2.medianBlur(cv2.cvtColor(arte[..., :3], cv2.COLOR_BGR2GRAY), 7)
    for poligono, matiz in regioes:
        m = area(forma, poligono)
        if matiz:
            a, b = matiz
            boa = (h >= a) & (h <= b) if a <= b else (h >= a) | (h <= b)
            m[~(boa & (s > 45))] = 0
            m = cv2.erode(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), TRES)
        if not m.any():
            continue
        # O sol da região é o que há de mais claro em volta: a parede escurece devagar de um lado para o outro.
        sol = estende(claro, m).astype(np.float32)
        sol = cv2.GaussianBlur(cv2.dilate(cv2.resize(sol, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), np.ones((11, 11), np.uint8)), (0, 0), 5)
        sol = cv2.resize(sol, forma[1::-1])
        luz[m > 0] = np.clip(255. * claro[m > 0] / np.maximum(sol[m > 0], 1), 60, 255)
        vale |= m
    return macia(estende(luz, vale), 1.5), macia(vale, 2)


def ver(nome, arte, *mascaras):
    """Folha de conferência, fora do repositório."""
    import os
    pasta = os.environ.get("AR_VER")
    if pasta:
        fundo = arte[..., :3] * .45
        quadros = [arte[..., :3]] + [np.clip(fundo + np.dstack([m * 0, m * .9, m * .9]), 0, 255) for m in mascaras]
        quadros = [cv2.resize(q.astype(np.uint8), (900, int(900 * q.shape[0] / q.shape[1]))) for q in quadros]
        cv2.imwrite("%s/m_%s.png" % (pasta, nome), np.vstack([np.hstack(quadros[i:i + 2] if i + 1 < len(quadros) else
            [quadros[i], quadros[i] * 0]) for i in range(0, len(quadros), 2)]))


COPA = [(0, 0), (735, 0), (700, 62), (560, 60), (470, 62), (455, 78), (420, 72), (395, 100), (330, 92), (318, 120),
        (352, 200), (352, 262), (300, 262), (240, 215), (185, 222), (135, 212), (95, 175), (100, 130), (62, 152), (0, 216)]


def pacote(nome, caixa, arte, peso, fase, luz=None, regiao=None, solta=None, fura=None, tras=None):
    """Grava as três imagens do retângulo. O vento vai em meio tamanho; o recorte, inteiro, para a folha não serrilhar."""
    x0, y0, x1, y1 = caixa
    nada = np.zeros(arte.shape[:2], np.uint8)
    luz = np.full_like(nada, 255) if luz is None else luz
    regiao, solta = nada if regiao is None else regiao, nada if solta is None else solta
    fura = solta if fura is None else fura
    corta = lambda m: m[y0:y1, x0:x1]
    meio = lambda m, modo=cv2.INTER_AREA: cv2.resize(corta(np.clip(m, 0, 255).astype(np.uint8)), ((x1 - x0) // 2, (y1 - y0) // 2), interpolation=modo)
    grava(nome + "_vento", meio(peso), meio(fase), meio(luz, cv2.INTER_NEAREST if "noite" in nome else cv2.INTER_AREA))
    grava(nome + "_recorte", corta(solta), corta(fura), corta(regiao))
    if tras is not None:
        b, g, r, a = cv2.split(corta(tras.astype(np.uint8)))
        grava(nome + "_tras", r, g, b, np.where(cv2.dilate(corta(fura), np.ones((9, 9), np.uint8)) > 0, a, 0), perda=88)
    ver(nome, corta(arte), corta(peso), corta(solta), corta(regiao), 255 - corta(luz))


def por_tras(arte, fura, proibido=None, lado=90):
    """A mesma arte com o buraco pintado. O buraco é tratado em pedaços: a busca é por janela."""
    saida = arte.copy()
    n, _, dados, _ = cv2.connectedComponentsWithStats(cv2.dilate(fura, np.ones((9, 9), np.uint8)))
    for x, y, w, h, _ in dados[1:]:
        y0, y1, x0, x1 = max(0, y - 20), min(arte.shape[0], y + h + 20), max(0, x - lado), min(arte.shape[1], x + w + lado)
        pedaco, falta = saida[y0:y1, x0:x1], fura[y0:y1, x0:x1] > 0
        veta = (pedaco[..., 3] < 128) | (proibido[y0:y1, x0:x1] > 0 if proibido is not None else False)
        pinta = copia_vizinho(pedaco[..., :3], falta, veta, lado=lado, altura=8)
        pedaco[..., :3][falta] = np.clip(pinta, 0, 255)[falta]
    return saida


def peso_folha(folha, arte, forca):
    """Só a folha se mexe: o balanço acaba antes de encostar em prédio, fio ou poste. Contra o céu, a copa anda inteira."""
    dura = sem_ilhas(np.where((arte[..., 3] > 127) & (folha == 0), 255, 0).astype(np.uint8), 60)
    longe = cv2.distanceTransform(255 - dura, cv2.DIST_L2, 5)
    return peso_de(folha, forca, 6) * np.clip((longe - 1.5) / max(8, 70 * forca), 0, 1)


def panos(arte, caixas, forca, presa, contorno=True):
    """Roupa no varal. Os dois primeiros pontos de cada polígono são a beira de cima. Dali até "presa" pixels abaixo ela não
    se mexe, e por isso fio e pregador ficam inteiros. contorno: procura o risco preto em volta. Devolve recorte e peso."""
    solta, peso = np.zeros(arte.shape[:2], np.uint8), np.zeros(arte.shape[:2])
    y, x = np.mgrid[0:arte.shape[0], 0:arte.shape[1]]
    for poligono in caixas:
        (xa, ya), (xb, yb) = poligono[:2]
        desce = y - (ya + (x - xa) * (yb - ya) / float(xb - xa)) - presa
        m = area(arte.shape, poligono)
        # O contorno preto vai junto: o que ficasse apareceria riscado na parede.
        preto = (arte[..., 3] > 127) & (arte[..., :3].max(2) < 100) & (cv2.dilate(m, np.ones((11, 11), np.uint8)) > 0)
        m = np.where(desce > 0, cv2.dilate(m | np.where(preto & contorno, 255, 0).astype(np.uint8), TRES), 0).astype(np.uint8)
        alto = max(p[1] for p in poligono) - min(ya, yb) - presa
        solta |= m
        largo = cv2.dilate(m, np.ones((61, 61), np.uint8)) > 0
        peso = np.maximum(peso, np.where(largo, np.maximum(np.clip(desce / alto, 0, 1.1) * forca * 255, 4), 0))
    return solta, peso


def longe_de(m, alcance):
    """De 0, em cima da máscara, a 1, "alcance" pixels depois."""
    d = np.clip(cv2.distanceTransform(255 - m, cv2.DIST_L2, 5) / alcance, 0, 1)
    return d * d * (3 - 2 * d)


def encaixe(m):
    """(recorte, furo): o furo fica dentro do recorte cheio, e com o pano parado a soma é a própria arte."""
    solta = macia(cv2.dilate(m, TRES), .6)
    return solta, np.where(solta > 250, 255, 0).astype(np.uint8)


def so_o_toldo(cor, contorno):
    """A lona inteira, de cima até o recorte de baixo, com o contorno preto: a viga tem quase a mesma cor e fica de fora."""
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(np.where(cor, 255, 0).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
    lona = rotulos == 1 + np.argmax(dados[1:, cv2.CC_STAT_AREA])
    cheia = np.where(np.maximum.accumulate(lona, 0) & np.maximum.accumulate(lona[::-1], 0)[::-1], 255, 0).astype(np.uint8)
    return cv2.dilate(cheia, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * contorno + 1,) * 2))


def de_baixo(arte, m, sobe):
    """Atrás da barra: cada coluna continua para cima o que há logo abaixo dela. Viga e azulejo seguem inteiros."""
    saida, cols = arte.copy(), np.flatnonzero(m.any(0))
    fim = np.array([np.flatnonzero(m[:, x])[-1] for x in cols])
    cor = arte[fim + 2, cols].astype(float)
    # Onde a onda encosta na viga, no rejunte ou no próprio contorno, vale a cor do vão ao lado.
    claro = cor.max(1)
    perto = np.array([np.percentile(claro[max(0, k - 45):k + 46], 30) for k in range(len(cols))])
    bom = np.flatnonzero(np.abs(claro - perto) < 16)
    for k in range(len(cols)):
        cor_k = [np.interp(k, bom, cor[bom, c]) for c in range(cor.shape[1])]
        saida[max(0, fim[k] - sobe):fim[k] + 1, cols[k]] = cor_k
    return saida


def janelas(arte, dentro):
    """Numera janelas acesas. Devolve os números espalhados e onde eles valem."""
    h, s, v = cv2.split(cv2.cvtColor(arte[..., :3], cv2.COLOR_BGR2HSV))
    acesa = ((h > 14) & (h < 34) & (v > 215) & (s > 70) & (dentro > 0)).astype(np.uint8) * 255
    acesa = sem_ilhas(cv2.morphologyEx(acesa, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), 45)
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats(acesa)
    valor, boas = np.zeros(acesa.shape, np.uint8), []
    for i in range(1, n):
        x, y, w, hh, a = dados[i]
        if a < .55 * w * hh or w > 90:
            acesa[rotulos == i] = 0
        else:
            boas.append(i)
    # Vinte e quatro delas têm número (10 a 240) e se apagam, uma de cada vez; as outras ficam acesas.
    boas = [i for i in boas if 90 < dados[i][4] < 900]
    for k, i in enumerate(np.random.RandomState(7).permutation(boas)[:24]):
        valor[rotulos == i] = 10 * (k + 1)
    grupos = estende(valor, acesa)
    return grupos, macia(np.where(grupos > 0, cv2.dilate(acesa, np.ones((5, 5), np.uint8)), 0).astype(np.uint8), .8)


def copa_do_muro(muro, noite):
    """A copa e o galho: folhas pela cor e o galho pelo desenho. Casa e morro que o recorte antigo trouxe junto ficam de fora."""
    h, s, v = cv2.split(cv2.cvtColor(muro[..., :3], cv2.COLOR_BGR2HSV))
    dentro = area(muro.shape, COPA)
    folha = verde(muro, flor=False, matiz=(24, 92), ilha=90) & dentro
    galho = area(muro.shape, [(0, 215), (0, 0), (160, 0), (262, 0), (318, 0), (452, 0), (440, 12), (360, 38), (280, 44), (232, 62),
                              (130, 115), (66, 150)])
    madeira = ((h < 16) | (h > 168)) & (v < 205) if noite else (s < 190) & (v < 130)
    galho = ((madeira & (galho > 0)) * 255).astype(np.uint8)
    escuro = ((v < 75) & (dentro > 0) & (cv2.dilate(folha, np.ones((7, 7), np.uint8)) > 0)) * np.uint8(255)
    return sem_ilhas(cv2.morphologyEx(folha | galho | escuro, cv2.MORPH_CLOSE, TRES), 200), galho


def tapa_cobogo():
    """A varanda de cobogó atrás do muro de tijolo: na chegada sobrava uma tira dela, e o furo parecia letra. Vira mureta lisa,
    só onde o muro cobre com a câmera parada. Rodar de novo não muda nada."""
    for luz in (DIA, TARDE, NOITE):
        coberto = cv2.erode(np.where(le("ladeira/muro" + luz)[..., 3] == 255, 255, 0).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        for nome in ("casas", "morro"):
            arte = le("ladeira/" + nome + luz)
            nova = arte.copy()
            # A cor e as manchas são as da beirada da laje, logo abaixo.
            nova[370:393, 961:1095] = cv2.resize(arte[396:407, 961:1095], (134, 23), interpolation=cv2.INTER_CUBIC)
            nova[370:372, 1031:1095, :3] = arte[393, 1031:1095, :3]
            nova = np.where(coberto[..., None], nova, arte)
            if (nova != arte).any():
                (ARTE / ("ladeira/" + nome + luz + ".webp")).write_bytes(cv2.imencode(".webp", nova, [cv2.IMWRITE_WEBP_QUALITY, 101])[1].tobytes())


ATRAS_DAS_FLORES = [(1283, 312), (1420, 312), (1420, 500), (1390, 490), (1391, 469), (1393, 459), (1402, 458), (1406, 447), (1402, 434), (1397, 432),
                    (1402, 429), (1402, 418), (1390, 409), (1391, 392), (1388, 374), (1378, 372), (1364, 368), (1361, 359), (1350, 352), (1341, 361),
                    (1334, 354), (1325, 351), (1323, 340), (1306, 333), (1289, 336), (1283, 332)]


def solta_atras_das_flores():
    """A parede e a árvore de trás vinham coladas no recorte das flores do muro e apareciam quadradas quando a câmera andava.
    Passam para as casas, no mesmo lugar: parado fica igual."""
    for luz in (DIA, TARDE, NOITE):
        muro, casas = le("ladeira/muro" + luz), le("ladeira/casas" + luz)
        fora = area(muro.shape, ATRAS_DAS_FLORES)
        tampado = muro[..., 3] == 255
        leva = (cv2.dilate(fora, np.ones((3, 3), np.uint8)) > 0) & tampado
        casas[leva] = muro[leva]
        # Atrás da folha alta, a parede de cima continua; à direita da birosca, a rua continua um pouco por baixo dela.
        casas[319:336, 1268:1282] = np.where(tampado[319:336, 1268:1282, None], casas[299:316, 1268:1282], casas[319:336, 1268:1282])
        for y in range(500, 746):
            beira = np.flatnonzero(muro[y, :, 3]).max() + 1
            for k in range(14):
                # Na altura da folha solta vale o calçamento de baixo; no canteiro, a própria parede dele.
                casas[y, beira - 1 - k] = casas[y + 20 * (y < 520), beira + (0 if y > 652 else min(k, 9))]
        muro[..., 3] = np.minimum(muro[..., 3], 255 - cv2.GaussianBlur(fora, (3, 3), 0))
        for nome, arte in (("muro", muro), ("casas", casas)):
            if (arte != le("ladeira/" + nome + luz)).any():
                (ARTE / ("ladeira/" + nome + luz + ".webp")).write_bytes(cv2.imencode(".webp", arte, [cv2.IMWRITE_WEBP_QUALITY, 101])[1].tobytes())


def largo(luzes=("", "_dourada", "_noite")):
    for luz in luzes:
        noite = luz == "_noite"
        muro = le("ladeira/muro" + luz)
        forma = muro.shape
        opaco = np.where(muro[..., 3] > 127, 255, 0).astype(np.uint8)
        dentro = area(forma, COPA)
        copa, galho = copa_do_muro(muro, noite) if noite else (0, 0)
        # De noite o galho tem partes roxas que a cor não pega. O desenho é o de dia, e nas outras luzes vale o dele.
        copa_dia, galho_dia = copa_do_muro(le("ladeira/muro"), False)
        copa, galho = copa | copa_dia, galho | galho_dia
        # Furo pequeno no meio do galho ou da folha é falha da cor, e não fresta.
        copa = (copa | (255 - sem_ilhas(255 - copa, 90))) & opaco
        # O galho quase não anda; a folha anda mais quanto mais longe dele.
        y, x = np.mgrid[0:forma[0], 0:forma[1]]
        longe = np.clip(cv2.distanceTransform(255 - cv2.morphologyEx(galho, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), cv2.DIST_L2, 5) / 70, 0, 1)
        peso = cv2.GaussianBlur(np.clip(.05 + .34 * longe + .08 * np.clip(x / 700, 0, 1), 0, .46) * 255, (0, 0), 6)
        pacote("copa" + luz, (0, 0, 768, 320), muro, peso, fase_de(forma, .30), solta=macia(copa, .7))

        # O muro sem a copa. Sobre o morro o buraco é vazado; sobre a casa amarela, pintado.
        casa = area(forma, [(0, 130), (70, 78), (205, 92), (205, 215), (275, 340), (0, 340)])
        fura = cv2.dilate(copa, np.ones((7, 7), np.uint8))
        fura |= dentro & ~casa
        fura &= cv2.dilate(dentro, np.ones((9, 9), np.uint8))
        h, s, v = cv2.split(cv2.cvtColor(le("ladeira/muro")[..., :3], cv2.COLOR_BGR2HSV))
        # Talo e folha solta que a máscara não pegou, sobre a parede da casa.
        resto = ((h < 13) | (h > 28) | (v < 105)) & (casa > 0) & (cv2.dilate(copa, np.ones((31, 31), np.uint8)) > 0) & (dentro > 0)
        resto &= area(forma, [(84, 126), (180, 222), (205, 215), (205, 92), (130, 60)]) > 0
        fura |= cv2.dilate((resto * 255).astype(np.uint8), np.ones((5, 5), np.uint8))
        h, s, v = cv2.split(cv2.cvtColor(muro[..., :3], cv2.COLOR_BGR2HSV))
        flores = verde(le("ladeira/muro"), ilha=120) & area(forma, [(1215, 318), (1409, 318), (1409, 530), (1330, 530), (1300, 455), (1215, 440)]) & ~area(forma, ATRAS_DAS_FLORES)
        flores = cv2.morphologyEx(cv2.copyMakeBorder(flores, 20, 20, 20, 20, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE,
                                  cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))[20:-20, 20:-20] & opaco
        lona = area(forma, [(968, 545), (1284, 480), (1287, 492), (1262, 512), (1250, 545), (968, 572)])
        toldo = (((h < 16) & (s > 110) & (v > 90) & (lona > 0)) * 255).astype(np.uint8)
        toldo = sem_ilhas(cv2.dilate(cv2.morphologyEx(toldo, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)), TRES), 300)
        # Só a barra se solta. Em cima ela continua na lona, sem emenda.
        barra = np.clip((y - (571 - (x - 968) * .212) + 34) / 30, 0, 1)
        toldo[barra == 0] = 0
        pe = np.hypot(x - 1385, y - 470)
        peso = peso_folha(flores, le("ladeira/muro"), .26) * np.clip(pe / 150, .1, 1)
        estica = np.where(peso > 1, 255, 0).astype(np.uint8)
        # As pontas do toldo estão presas na armação.
        toldo = np.where((barra > 0) & (x < 1262), cv2.dilate(toldo, np.ones((7, 7), np.uint8)), 0).astype(np.uint8)
        peso = np.where(cv2.dilate(toldo, np.ones((13, 13), np.uint8)) > 0, 255 * .17 * barra * np.clip((x - 1000) / 26, 0, 1) * np.clip((1258 - x) / 30, 0, 1), peso)
        peso = np.where(cv2.dilate(toldo, np.ones((9, 9), np.uint8)) > 0, np.maximum(peso, 4), peso)
        solta = toldo
        tras = de_baixo(muro, toldo, 12)
        fase = np.where(x < 1295, 235, fase_de(forma))
        if noite:
            roupa, p = panos(muro, ROUPAS, .30, 6)
            solta = solta | roupa
            peso = np.where(p > 0, p, peso)
            fase = np.where(p > 0, 247, fase)
            tras = atras_da_roupa(tras, roupa)
        tras = liso(tras, casa & opaco, cv2.dilate(fura | copa, TRES), (4, 9, 20, 45, 300))
        # O galho da noite tem frestas transparentes: fechadas com a cor dele, a janela acesa do morro não passa.
        tronco = cv2.morphologyEx(galho, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        fresta = cv2.dilate(tronco & ~opaco, np.ones((5, 5), np.uint8)) & tronco
        tras = liso(tras, tronco, fresta, (3, 9, 45))
        tras[(fura > 0) & (casa == 0) & (fresta == 0)] = 0
        tras[..., 3][fresta > 0] = 255
        fura |= fresta
        if noite:
            lampada = np.maximum.reduce([255 * np.exp(-(((x - a) / l) ** 2 + ((y - b) / c) ** 2)) for a, b, l, c in
                ((1160, 600, 130, 90), (610, 590, 120, 120), (130, 540, 90, 150))])
            claro, regiao = np.full(forma[:2], 255, np.uint8), np.where(y > 480, lampada, 0).astype(np.uint8)
        else:
            claro, regiao = claridade(muro, [([(0, 200), (262, 358), (262, 436), (200, 436), (35, 318), (12, 335), (12, 695), (58, 728), (240, 700), (240, 822), (195, 850), (0, 940)], (4, 30))] + ([] if luz else
                [([(240, 335), (985, 345), (985, 780), (240, 780)], (168, 9))]))
        solta, furo = encaixe(solta)
        pacote("muro" + luz, (0, 0, 1424, 1024), muro, peso, fase, claro, regiao, np.maximum(solta, estica), fura | furo, tras)

        # Chão. De dia, a sombra da árvore anda; de tardinha, só ela, e não a das pessoas. De noite, a luz das lâmpadas no piso.
        if noite:
            chao = le("ladeira/chao_noite")
            hh, ss, vv = cv2.split(cv2.cvtColor(chao[..., :3], cv2.COLOR_BGR2HSV))
            quente = np.clip((chao[..., 2].astype(float) - chao[..., 0]) * 2.2, 0, 255) * (y > 775)
            claro, regiao = np.full(forma[:2], 255, np.uint8), cv2.GaussianBlur(quente, (0, 0), 5).astype(np.uint8)
        else:
            chao = junta("ladeira/chao" + luz, "ladeira/sombra" + luz)
            if luz:
                piso = [(250, 815), (540, 805), (566, 870), (620, 905), (745, 965), (765, 1024), (0, 1024), (30, 1000), (240, 885)]
            else:
                piso = [(255, 812), (980, 812), (1260, 842), (1425, 846), (1418, 930), (1480, 1024), (0, 1024), (20, 1005), (240, 885)]
            bueiro = area(forma, [(1155, 930), (1320, 930), (1320, 985), (1155, 985)])
            claro, regiao = claridade(chao, [(piso, None)])
            regiao = np.where(cv2.dilate(bueiro, TRES) > 0, 0, regiao).astype(np.uint8)
        pacote("chao" + luz, (0, 724, 1536, 1024), chao, np.zeros(forma[:2]), fase_de(forma), claro, regiao)

        b, g, r = cv2.split(sem_nuvem(le("ladeira/ceu" + luz), 1262, 1496, 320))
        grava("ceu" + luz, r, g, b, perda=92)

        # Morro e casas são a mesma pintura em dois recortes.
        morro = junta("ladeira/morro" + luz, "ladeira/casas" + luz)
        # A planta se mede de dia, e vale nas três luzes: a janela acesa tem o amarelo da folha de sol.
        morro_dia = junta("ladeira/morro", "ladeira/casas")
        # A casa verde-clara tem matiz de folha, mas é bem menos viva.
        viva = cv2.cvtColor(morro_dia[..., :3], cv2.COLOR_BGR2HSV)[..., 1] > 105
        planta = np.where(viva | (area(forma, [(752, 490), (1030, 490), (1030, 700), (752, 700)]) == 0), verde(morro_dia), 0).astype(np.uint8)
        beira = beirada(morro, le("ladeira/ceu" + luz))
        claro, regiao = janelas(morro, area(forma, ret(200, 20, 1536, 620))) if noite else (None, None)
        pacote("morro" + luz, (0, 0, 1536, 1024), morro, peso_folha(planta, morro_dia, .17), fase_de(forma), claro, regiao, fura=beira)

        if not noite:
            varal = le("ladeira/varal" + luz)
            solta, peso = panos(le("ladeira/varal"), ROUPAS, .30, 6)
            tras = atras_da_roupa(varal, solta)
            pacote("varal" + luz, (328, 388, 1168, 618), varal, peso, np.full(forma[:2], 247), solta=encaixe(solta)[0], fura=encaixe(solta)[1], tras=tras)


def beirada(arte, ceu, passos=12, perto=62, ate=300):
    """O céu antigo que ficou preso no contorno: o que parece céu e encosta no vazio. Traço solto no ar também sai."""
    vazio = arte[..., 3] < 128
    vazio |= sem_ilhas(np.where(vazio, 0, 255).astype(np.uint8), 5000) == 0
    parece = np.linalg.norm(arte[..., :3].astype(float) - ceu[..., :3], axis=2) < perto
    parece[ate:] = False
    sai = vazio.copy()
    for _ in range(passos):
        sai |= (cv2.dilate(sai.astype(np.uint8), TRES) > 0) & parece
    return cv2.GaussianBlur((sai * 255).astype(np.uint8), (0, 0), .8)


def atras_da_roupa(arte, roupa):
    """A parede, com a sombra que a roupa faz nela, sem a roupa nem o contorno dela."""
    falta = cv2.dilate(roupa, np.ones((11, 11), np.uint8))
    # O pano preso, o fio e o pregador não entram na conta: a cor deles escorreria pela parede.
    em_cima = cv2.dilate(falta, np.ones((23, 1), np.uint8), anchor=(0, 0)) & ~falta
    fora = falta | cv2.dilate(em_cima, np.ones((5, 61), np.uint8))
    x, y, w, h = cv2.boundingRect(fora)
    fora = np.where(arte[..., 3] < 128, 255, fora).astype(np.uint8)
    x0, y0, x1, y1 = max(0, x - 20), max(0, y - 20), x + w + 20, y + h + 20
    saida = arte.copy()
    saida[y0:y1, x0:x1, :3] = cv2.inpaint(arte[y0:y1, x0:x1, :3].copy(), fora[y0:y1, x0:x1], 6, cv2.INPAINT_TELEA)
    return np.where(falta[..., None] > 0, saida, arte)


def sem_nuvem(ceu, x0, x1, y1):
    """Tira a nuvem pintada entre x0 e x1, juntando o azul dos dois lados, e guarda só a faixa que aparece."""
    faixa = ceu[:y1, :, :3].astype(np.float32)
    a, b = [cv2.GaussianBlur(faixa[:, x - 12:x + 12].mean(1, keepdims=True), (1, 31), 0) for x in (x0, x1)]
    k = np.clip((np.arange(faixa.shape[1]) - x0) / (x1 - x0), 0, 1)[None, :, None]
    dentro = cv2.GaussianBlur(((np.arange(faixa.shape[1]) > x0) & (np.arange(faixa.shape[1]) < x1)).astype(np.float32)[None], (31, 1), 0)[..., None]
    limpa = a * (1 - k) + b * k
    grao = np.random.RandomState(3).normal(0, .8, faixa.shape[:2])[..., None]
    return faixa * (1 - dentro) + (limpa + grao) * dentro


def pipa(luzes=("", "_dourada")):
    """A pipa solta da linha, e o Samuel com o braço separado no ombro."""
    for luz in luzes:
        linha = le("ladeira/linha" + luz)
        x0, y0, x1, y1 = 1144, 8, 1204, 72
        m = area(linha.shape, [(1154, 26), (1183, 17), (1192, 50), (1159, 65)])
        m = np.where(cv2.dilate(m, TRES) > 0, linha[..., 3], 0)
        voo = np.dstack([estende_cor(linha, m), m])[y0:y1, x0:x1]
        voo = cv2.resize(voo, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
        b, g, r, a = cv2.split(voo)
        grava("pipa_voo" + luz, r, g, b, macia(a, 2.2))

        gente = le("ladeira/pipa" + luz)
        x0, y0, x1, y1 = CAIXA_SAMUEL
        braco = area(gente.shape, [(886, 281), (899, 277), (909, 266), (911, 253), (922, 249), (929, 253), (927, 267), (911, 285), (897, 296), (890, 299), (885, 291)])
        ombro = area(gente.shape, [(880, 276), (893, 276), (896, 292), (892, 300), (880, 300)])
        # A beirada clara que veio com o recorte antigo, entre o braço e o corpo, não é dele.
        h, s, v = cv2.split(cv2.cvtColor(gente[..., :3], cv2.COLOR_BGR2HSV))
        pele = ((s > 95) | (v < 75)) & (gente[..., 3] > 100)
        corpo = np.where((braco > 0) & (ombro == 0), 0, gente[..., 3])
        corpo[area(gente.shape, [(891, 300), (896, 288), (912, 278), (930, 270), (930, 300), (900, 304)]) > 0] = 0
        so_braco = sem_ilhas(np.where((braco > 0) & pele, 255, 0).astype(np.uint8), 30)
        for nome, a in (("pipa_corpo", corpo), ("pipa_braco", macia(so_braco, .6))):
            b, g, r = cv2.split(gente[..., :3])
            grava(nome + luz, *[c[y0:y1, x0:x1] for c in (r, g, b, a.astype(np.uint8))])


def estende_cor(arte, m):
    return np.dstack([estende(arte[..., i], m) for i in range(3)])


CAIXA_SAMUEL = (845, 240, 940, 315)

# As roupas do largo, uma a uma, presas pelos pregadores.
ROUPAS = ([(349, 520), (389, 522), (390, 594), (348, 594)], [(398, 522), (437, 516), (441, 587), (401, 593)],
          [(821, 455), (860, 458), (868, 480), (859, 487), (859, 516), (822, 515), (822, 487), (814, 481)],
          [(874, 458), (908, 451), (912, 518), (875, 523)],
          [(1085, 406), (1113, 407), (1114, 453), (1086, 453)], [(1119, 407), (1151, 403), (1153, 455), (1120, 459)])


def nuvens_da_arte(nome, ceu, altura, corte, miolo=(480, 1160)):
    """As nuvens pintadas saem do céu e viram uma tira que dá a volta sem emenda. Cada nuvem vai inteira para a faixa de
    cima ou a de baixo de "corte", e cada faixa anda na velocidade dela. "miolo": colunas onde o azul se mede melhor."""
    def separa(pedaco):
        f = pedaco[..., :3].astype(np.float32)
        linha = np.empty((altura, 1, 3), np.float32)
        for y in range(altura):
            c = f[y, miolo[0]:miolo[1]]
            g = c.mean(1)
            linha[y, 0] = np.median(c[g <= np.percentile(g, 25)], axis=0)
        base = np.repeat(cv2.GaussianBlur(linha, (1, 0), sigmaX=.01, sigmaY=5).reshape(altura, 1, 3), f.shape[1], 1)
        dif = f - base
        a = np.clip(np.linalg.norm(dif, axis=2) / 95 - .07, 0, 1)
        a[dif.mean(2) < 0] = 0
        cor = np.clip(np.where(a[..., None] > 0, base + dif / np.maximum(a, .05)[..., None], 255), 0, 255)
        n, rotulos, dados, centros = cv2.connectedComponentsWithStats((a > .03).astype(np.uint8))
        a[(dados[rotulos, cv2.CC_STAT_AREA] < 25) | (rotulos == 0)] = 0
        return base, cor, a, rotulos, centros

    base, cor, a, rotulos, centros = separa(ceu[:altura])
    # A volta tem duas telas. A segunda usa o céu que a cidade esconde na arte; a nuvem que a borda cortava se completa
    # no espelho dela, e assim nada começa no meio.
    _, cor2, a2, rotulos2, centros2 = separa(ceu[430:430 + altura])
    espelho = np.zeros_like(a)
    for borda in (0, -1):
        for i in set(rotulos[:, borda][a[:, borda] > 0]):
            espelho = np.maximum(espelho, np.where(rotulos == i, a, 0))
    espelho, cor_e, rot_e = espelho[:, ::-1], cor[:, ::-1], rotulos[:, ::-1]
    perto = cv2.dilate((espelho > 0).astype(np.uint8), np.ones((31, 31), np.uint8)) > 0
    fora = set(rotulos2[perto]) | set(rotulos2[:, 0]) | set(rotulos2[:, -1]) | set(rotulos2[-3:].ravel()) | set(rotulos2[:3].ravel())
    a2 = np.where(np.isin(rotulos2, list(fora)), 0, a2)
    atlas = []
    for alta in (True, False):
        um = np.where((centros[:, 1] < corte)[rotulos] == alta, a, 0)
        dois = np.where((centros2[:, 1] < corte)[rotulos2] == alta, a2, 0) + np.where((centros[:, 1] < corte)[rot_e] == alta, espelho, 0)
        c2 = np.where((espelho > 0)[..., None], cor_e, cor2)
        atlas.append(np.dstack([np.concatenate([cor, c2], 1), np.concatenate([um, dois], 1) * 255]))
    b, g, r, a = cv2.split(np.concatenate(atlas, 0))
    grava(nome + "_nuvens", r, g, b, a, perda=86)
    b, g, r = cv2.split(base)
    grava(nome + "_ceu", r, g, b, perda=92)


def continua_atras():
    """Atrás da mureta e da casa de telhado havia outra pintura, que aparecia em tira quando a câmera andava: cerca e telhas
    na casa, sombra azul no chão. Só muda o que está coberto com a câmera parada, e rodar de novo não muda nada."""
    def salva(nome, nova):
        (ARTE / ("ladeira/laje/" + nome + ".webp")).write_bytes(cv2.imencode(".webp", nova, [cv2.IMWRITE_WEBP_QUALITY, 101])[1].tobytes())

    for luz in (DIA, TARDE):
        mureta = le("ladeira/laje/mureta" + luz)[..., 3] == 255
        casa = le("ladeira/laje/pontes" + luz)
        # A casa e as plantas continuam espelhadas por baixo da mureta.
        nova = casa.copy()
        for x in range(casa.shape[1]):
            topo = int(np.argmax(mureta[:, x]))
            if casa[topo - 3, x, 3] == 255:
                nova[topo:topo + 30, x] = casa[topo - 33:topo - 3, x][::-1]
        if not (nova != casa)[nova[..., 3] > 0].any():
            # Já foi feito: o chão também.
            continue
        salva("pontes" + luz, nova)
        # O chão já continua certo; só a cor acompanha a da beira.
        chao = le("ladeira/laje/curva" + luz)
        coberto = mureta | (casa[..., 3] == 255)
        cheio = chao[..., 3] == 255
        visto = cheio & ~cv2.dilate(coberto.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        longe = cv2.distanceTransform((~visto).astype(np.uint8), cv2.DIST_L2, 5)
        faixa = coberto & cheio & (longe <= 34)
        cor = chao[..., :3].astype(np.float32)

        def media(m):
            m = m.astype(np.float32)
            return cv2.GaussianBlur(cor * m[..., None], (0, 0), 9) / (cv2.GaussianBlur(m, (0, 0), 9)[..., None] + 1e-4)

        ganho = np.clip(media(visto & (longe == 0)) / (media(faixa) + 1e-4), .5, 2.2)
        nova = chao.copy()
        nova[faixa, :3] = np.clip(cor * ganho, 0, 255)[faixa]
        salva("curva" + luz, nova)


def laje(luzes=(DIA, TARDE)):
    for luz in luzes:
        arte = lambda nome: le("ladeira/laje/" + nome + luz)
        de_dia = lambda nome: le("ladeira/laje/" + nome)
        ceu = arte("ceu")
        forma = ceu.shape
        y, x = np.mgrid[0:forma[0], 0:forma[1]]
        nuvens_da_arte("laje" + luz, ceu, 360, 128)

        baia = arte("baia")
        h, s, v = cv2.split(cv2.cvtColor(baia[..., :3], cv2.COLOR_BGR2HSV))
        agua = area(forma, [(0, 321), (775, 321), (760, 340), (800, 344), (1535, 346), (1535, 1023), (0, 1023)])
        agua = cv2.erode(agua, TRES) & np.where(baia[..., 3] > 127, 255, 0).astype(np.uint8)
        # Brilho: de tardinha, só na esteira do sol que a arte já pintou; de dia, espalhado e mais forte ao longe.
        if luz:
            reflexo = arte("reflexo")
            quente = ((baia[..., 2].astype(int) > baia[..., 0] - 12) & (agua > 0)) * 255.
            brilho = np.clip(cv2.GaussianBlur(quente, (0, 0), 16) * 3, 0, 255)
            centro = 760 + (y - 330) * .25
            brilho = np.maximum(brilho, 255 * np.exp(-((x - centro) / (95 + (y - 320) * .5).clip(60)) ** 2))
        else:
            brilho = 90 + 90 * np.exp(-((x - 980) / 260.) ** 2)
        x0, y0, x1, y1 = (0, 300, 1536, 540)
        grava("laje_baia" + luz + "_agua", *[m.astype(np.uint8)[y0:y1, x0:x1] for m in (macia(agua, 1.2), np.clip(brilho, 0, 255), agua)])
        # A serra do horizonte tem quase a cor do céu: fica como está.
        beira = beirada(baia, ceu, 14, 66, 330)
        beira[:, :930] = 0
        pacote("laje_baia" + luz, (0, 120, 1536, 540), baia, peso_folha(verde(de_dia("baia")) & area(forma, ret(700, 200, 1536, 344)), de_dia("baia"), .05),
               fase_de(forma), fura=beira)
        barco = arte("barco")
        casco = area(forma, [(1048, 365), (1049, 372), (1076, 372), (1082, 367), (1081, 365), (1073, 365), (1073, 362), (1066, 361), (1065, 358), (1062, 358), (1061, 361), (1053, 362), (1053, 365)])
        b, g, r = cv2.split(barco[348:380, 1040:1092, :3])
        grava("laje_barco" + luz, r, g, b, macia(casco, .5)[348:380, 1040:1092])

        for nome, caixa, forca in (("cidade", (0, 120, 1536, 600), .13), ("copas", (0, 130, 1536, 780), .20)):
            a = arte(nome)
            # Um resto de azul atrás da ponta da antena.
            resto = np.zeros(forma[:2], np.uint8)
            if nome == "copas":
                h, s, v = cv2.split(cv2.cvtColor(le("ladeira/laje/copas")[..., :3], cv2.COLOR_BGR2HSV))
                resto = cv2.dilate(np.where((h > 98) & (h < 125) & (s > 60) & (v > 150) & (area(forma, ret(1205, 400, 1290, 424)) > 0), 255, 0).astype(np.uint8), TRES)
            atras = np.where(baia[..., 3:] > 127, baia[..., :3], ceu[..., :3])
            pacote("laje_" + nome + luz, caixa, a, peso_folha(verde(de_dia(nome)) & ~area(forma, ret(415, 120, 590, 400)), de_dia(nome), forca), fase_de(forma),
                   fura=np.maximum(np.maximum(beirada(a, ceu, 30, 70, 330), beirada(a, atras, 14, 48, 420)), resto))

        curva = arte("curva")
        rua = [(0, 690), (185, 735), (309, 616), (703, 633), (951, 683), (1188, 667), (1199, 780), (827, 1023), (0, 1023)]
        rua2 = [(1215, 690), (1330, 690), (1400, 810), (1500, 900), (1530, 1023), (840, 1023), (1215, 790)]
        risco = cv2.dilate((cv2.cvtColor(curva[..., :3], cv2.COLOR_BGR2GRAY) > 205).astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
        claro, regiao = claridade(curva, [(rua, None), (rua2, None)])
        regiao = np.where((risco > 0) | (verde(curva) > 0), 0, regiao).astype(np.uint8)
        roupa, p = panos(le("ladeira/laje/curva"), VARAL_DA_CURVA, .22, 3)
        # O telhado da quadra, a casa amarela e as portas verdes têm cor de folha.
        peso = peso_folha(verde(de_dia("curva")) & ~area(forma, ret(296, 530, 850, 660), [(1398, 380), (1536, 380), (1536, 692), (1398, 648)],
                                                        [(74, 564), (94, 558), (106, 545), (124, 530), (134, 500), (260, 500), (260, 680), (74, 680)]), de_dia("curva"), .20)
        pacote("laje_curva" + luz, (0, 320, 1536, 880), curva, np.where(p > 0, p, peso), np.where(p > 0, 247, fase_de(forma)), claro, regiao,
               np.maximum(encaixe(roupa)[0], np.where((p == 0) & (peso > 1), 255, 0)), encaixe(roupa)[1], atras_da_roupa(curva, roupa))

        # A pipa presa balança pela ponta; a rabiola continua dela.
        pontes = arte("pontes")
        pipa_ = area(forma, [(1231, 417), (1183, 448), (1200, 509), (1249, 466)])
        h, s, v = cv2.split(cv2.cvtColor(pontes[..., :3], cv2.COLOR_BGR2HSV))
        azul = ((h > 84) & (h < 103) & (s > 105) & (y < 408) & (pontes[..., 3] > 0)) * np.uint8(255)
        longe = np.hypot(x - 1231, y - 417)
        peso = np.clip(longe / 420, 0, .75) * 255
        folha = verde(de_dia("pontes"), ilha=600) & area(forma, ret(480, 560, 1536, 1024)) & ~area(forma, ret(775, 600, 1115, 790))
        perto = cv2.dilate(pipa_, np.ones((25, 25), np.uint8)) > 0
        fura = np.maximum(cv2.dilate(pipa_, np.ones((9, 9), np.uint8)), azul)
        tras = pontes.copy()
        tras[fura > 0] = 0
        solta = np.where(perto, macia(cv2.dilate(pipa_, TRES), .7), np.where(peso_folha(folha, de_dia("pontes"), .17) > 1, 255, 0))
        pacote("laje_pontes" + luz, (480, 340, 1440, 860), pontes, np.where(perto, peso, peso_folha(folha, de_dia("pontes"), .17)),
               np.where(perto, 247, fase_de(forma)), solta=solta, fura=fura, tras=tras)
        rabiola = arte("rabiola")
        h, s, v = cv2.split(cv2.cvtColor(rabiola[..., :3], cv2.COLOR_BGR2HSV))
        fita = (((h > 90) & (h < 128) & (s > 50)) | ((s < 60) & (v > 150))) & (rabiola[..., 3] > 127)
        fita = cv2.morphologyEx((fita * 255).astype(np.uint8), cv2.MORPH_CLOSE, TRES)
        fita = sem_ilhas(cv2.dilate(fita, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) & np.where(rabiola[..., 3] > 127, 255, 0).astype(np.uint8), 20)
        pacote("laje_rabiola" + luz, (1040, 480, 1280, 680), rabiola, peso, np.full(forma[:2], 247), solta=macia(fita, .5))

        mureta = arte("mureta")
        frente = [(0, 700), (95, 700), (1535, 822), (1535, 1023), (0, 1023)]
        claro, regiao = claridade(mureta, [(frente, None)])
        # A sombra do varal é pano, não folha: fica de fora, e balança como pano.
        varal = area(forma, [(0, 865), (20, 865), (380, 950), (560, 1000), (640, 1023), (0, 1023)])
        regiao = np.where(cv2.dilate(varal, TRES) > 0, 0, regiao).astype(np.uint8)
        peso = peso_de(varal, .10, 3) * np.clip((y - 880) / 90., 0, 1)
        pacote("laje_mureta" + luz, (0, 660, 1536, 1024), mureta, peso, np.full(forma[:2], 247), claro, macia(regiao, 2))


VARAL_DA_CURVA = ([(1424, 568), (1450, 583), (1449, 632), (1436, 629), (1423, 621)], [(1454, 585), (1480, 589), (1479, 643), (1466, 643), (1454, 639)],
                  [(1484, 589), (1516, 582), (1517, 635), (1498, 640), (1485, 638)])


def liso(arte, dentro, falta, raios=(14, 40, 110, 300)):
    """Parede lisa e interior escuro: o que falta vem do degradê em volta, e não de um pedaço copiado."""
    saida, vale = arte.copy(), ((dentro > 0) & (falta == 0)).astype(np.float32)
    f, cheia = arte[..., :3].astype(np.float32), np.zeros(arte.shape[:2] + (3,), np.float32)
    resta = np.ones(arte.shape[:2], bool)
    for raio in raios:
        peso = cv2.GaussianBlur(vale, (0, 0), raio)
        usa = resta & (peso > .06)
        cheia[usa] = (cv2.GaussianBlur(f * vale[..., None], (0, 0), raio) / np.maximum(peso, 1e-4)[..., None])[usa]
        resta &= ~usa
    cheia = cv2.GaussianBlur(cheia, (0, 0), 5) + np.random.RandomState(3).normal(0, 1.2, arte.shape[:2])[..., None]
    m = (falta > 0) & (dentro > 0)
    saida[..., :3][m] = np.clip(cheia, 0, 255)[m]
    return saida


VAO = [(502, 86), (972, 168), (976, 858), (502, 880)]
SEM_VARAO = [(502, 114), (972, 196), (976, 858), (502, 880)]


def junta_renda():
    """O recorte antigo da cortina da esquerda deixou a beirada de renda no fundo. Ela passa para a cortina, no mesmo lugar."""
    dia = le("ladeira_janela_fundo")
    v = cv2.cvtColor(dia[..., :3], cv2.COLOR_BGR2HSV)[..., 2]
    for luz in (DIA, TARDE):
        pano_, fundo = le("ladeira/cortina" + luz), le("ladeira_janela_fundo" + luz)
        tem = np.where(pano_[..., 3] > 127, 255, 0).astype(np.uint8)
        vao = area(tem.shape, SEM_VARAO)
        renda = np.where((v > 125) & (cv2.dilate(tem, np.ones((29, 29), np.uint8)) > 0) & (tem == 0) & (vao > 0), 255, 0).astype(np.uint8)
        renda = cv2.dilate(renda, np.ones((5, 5), np.uint8)) & ~tem & vao
        pano_ = np.where(renda[..., None] > 0, fundo, pano_)
        pano_[..., 3] = np.maximum(tem, renda)
        cv2.imwrite(str(ARTE / ("ladeira/cortina" + luz + ".webp")), pano_, [cv2.IMWRITE_WEBP_QUALITY, 101])


def janela(luzes=(DIA, TARDE, NOITE)):
    esquerda = le("ladeira/cortina")[..., 3]
    forma = esquerda.shape
    y, x = np.mgrid[0:forma[0], 0:forma[1]]
    vao = area(forma, VAO)
    esquerda = np.where((esquerda > 127) & (vao > 0), 255, 0).astype(np.uint8)
    dia = le("ladeira_janela_fundo")
    v = cv2.cvtColor(dia[..., :3], cv2.COLOR_BGR2HSV)[..., 2]
    direita = ((v > 100) & (area(forma, [(800, 150), (976, 168), (976, 862), (846, 866), (846, 560), (800, 300)]) > 0)) * np.uint8(255)
    direita = sem_ilhas(cv2.morphologyEx(direita, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), 3000)
    # Da renda até o batente é tudo pano: os furinhos do bordado vão junto.
    for linha in np.flatnonzero(direita.any(1)):
        direita[linha, np.flatnonzero(direita[linha])[0]:976] = 255
    direita &= vao
    # Presa no varão e na braçadeira: estufa entre as duas e balança solta embaixo. O mínimo é para o desenho: o que tem
    # peso zero não é pintado.
    def pano(m, braco, beira, sentido):
        alto = np.clip((y - 110) / (braco - 110.), 0, 1)
        peso = np.where(y < braco, .30 * np.sin(alto * np.pi), .30 * np.clip((y - braco - 70) / 170., 0, 1))
        peso = peso * np.clip((x - beira) * sentido / 110., 0, 1)
        return np.where(cv2.dilate(m, np.ones((71, 71), np.uint8)) > 0, np.maximum(peso * 255, 4), 0)
    peso_e, peso_d = pano(esquerda, 610, 505, 1), pano(direita, 610, 972, -1)
    varal = ([(1448, 369), (1550, 381), (1552, 557), (1500, 559), (1448, 555)], [(1569, 381), (1669, 364), (1679, 544), (1630, 554), (1578, 557)])
    for luz in luzes:
        arte = le("ladeira_janela_fundo" + luz)
        roupa, peso = panos(dia, varal, .34, 14)
        cortina = direita if luz != NOITE else direita | esquerda
        peso = np.maximum(peso, peso_d if luz != NOITE else np.maximum(peso_d, peso_e))
        # A renda que o recorte antigo deixou no fundo, debaixo da cortina da esquerda, apareceria quando ela estufa.
        resto = cv2.dilate(esquerda | direita, np.ones((15, 15), np.uint8)) & area(forma, SEM_VARAO)
        tras = atras_da_roupa(arte, roupa)
        tras = np.where(resto[..., None] > 0, liso(arte, cv2.erode(vao, np.ones((9, 9), np.uint8)) | resto, resto), tras)
        solta = np.maximum(macia(cv2.dilate(cortina, TRES), .7), encaixe(roupa)[0])
        if luz == NOITE:
            claro = np.full(forma[:2], 255, np.uint8)
            regiao = 200 * np.exp(-(((x - 740) / 620.) ** 2 + ((y - 520) / 480.) ** 2)) * (x < 1236)
        else:
            casa = [(0, 0), (1200, 0), (1236, 40), (1236, 1079), (0, 1079)]
            rosa = [(1240, 130), (1450, 130), (1790, 360), (1738, 430), (1738, 790), (1919, 790), (1919, 985), (1240, 985)]
            if luz:
                rosa = [(1240, 130), (1450, 130), (1730, 330), (1730, 420), (1400, 420), (1240, 560)]
            claro, regiao = claridade(arte, [(casa, (4, 34)), (rosa, (165, 12))], dia)
            fora = area(forma, VAO, ret(340, 850, 1120, 945))
            # Só a parede: madeira, mural e sombra da roupa ficam onde estão.
            regiao = np.where(cv2.dilate(fora, TRES) > 0, 0, regiao)
            # Em volta do varal a sombra das folhas para aos poucos: a da roupa fica parada, e um corte reto apareceria.
            regiao = regiao * longe_de(area(forma, ret(1440, 350, 1700, 570)), 110) * longe_de(area(forma, ret(1290, 780, 1465, 960), ret(340, 850, 1120, 970)), 70)
        pacote("janela" + luz, (0, 0, 1920, 1080), arte, peso, np.full(forma[:2], 247), claro, regiao, solta, encaixe(roupa)[1] | resto, tras)
        if luz != NOITE:
            pano_ = le("ladeira/cortina" + luz)
            pacote("cortina" + luz, (480, 60, 760, 920), pano_, peso_e, np.full(forma[:2], 247), solta=cv2.dilate(esquerda, TRES))


def balcao(luzes=(DIA, TARDE, NOITE)):
    dia = le("ladeira_balcao_fundo")
    for luz in luzes:
        arte = le("ladeira_balcao_fundo" + luz)
        forma = arte.shape
        y, x = np.mgrid[0:forma[0], 0:forma[1]]
        # O desenho é o mesmo nas três luzes, e de dia as cores se separam melhor. O contorno preto vai junto.
        h, s, v = cv2.split(cv2.cvtColor(dia[..., :3], cv2.COLOR_BGR2HSV))
        fecha = lambda m, n: cv2.morphologyEx(np.where(m, 255, 0).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((n, n), np.uint8))
        # O varal fica acima do quadro: a camisa e a toalha já chegam soltas.
        camisa = [(89, -60), (223, -60), (223, 34), (209, 36), (209, 130), (160, 134), (114, 131), (114, 43), (88, 29)]
        roupa, peso = panos(dia, (camisa, [(223, -60), (322, -60), (337, 129), (285, 144), (224, 147)]), .26, 0)
        lona = area(forma, [(440, 92), (1584, 58), (1600, 160), (440, 196)])
        toldo = so_o_toldo(((h < 14) | (h > 172)) & (s > 120) & (v > 150) & (lona > 0), 7)
        barra = np.clip((y - 105 + (x - 444) * .0305) / 40, 0, 1)
        flores = verde(dia, ilha=150) & area(forma, [(1700, 0), (1919, 0), (1919, 520), (1800, 520), (1790, 240), (1700, 130)])
        flores = fecha(flores > 0, 9)
        estica = peso_folha(flores, dia, .22) * np.clip(np.hypot(x - 1919, y) / 320, .25, 1)
        # As pontas do toldo estão presas na armação.
        viga = 177 - (x - 840) * .0277
        barra_ = np.where((barra > 0) & (x > 444) & ((x < 636) | (y < viga - 3)), toldo, 0).astype(np.uint8)
        pontas = np.clip((x - 500) / 60, 0, 1) * np.clip((1560 - x) / 60, 0, 1)
        estica = np.where(cv2.dilate(barra_, np.ones((25, 25), np.uint8)) > 0, np.maximum(255 * .22 * barra * pontas, 4), estica)
        peso = np.maximum(peso, estica)
        fase = np.where(x < 400, 247, np.where(x < 1640, 235, fase_de(forma)))
        solta, fura = encaixe(roupa | barra_)
        solta = np.maximum(solta, np.where((estica > 1) & (x > 1640), 255, 0))
        tras = de_baixo(arte, barra_, 20)
        # Dentro da birosca, o que fica entre o toldo e a viga é só o escuro do vão.
        vao = (barra_ == 0) & (toldo == 0) & (y < viga - 3) & (y > viga - 34) & (x > 636) & (x < 1560)
        cols = np.flatnonzero(vao.sum(0) >= 4)
        meio = np.array([np.median(arte[vao[:, c], c], axis=0) for c in cols])
        vao_cor = np.dstack([np.interp(np.arange(forma[1]), cols, cv2.blur(meio, (1, 31))[:, c]) for c in range(meio.shape[1])])
        tras = np.where(((barra_ > 0) & (x > 636) & (x < 1560))[..., None], vao_cor, tras).astype(np.uint8)
        tras = atras_da_roupa(tras, roupa)
        if luz == NOITE:
            claro = np.full(forma[:2], 255, np.uint8)
            morno = np.clip((arte[..., 2].astype(float) - arte[..., 0]) * 1.6 - 40, 0, 255) * (x < 1900)
            # Salgado, engradado e flor têm a cor quente deles; a luz vale no vão, no balcão, no azulejo e no piso.
            vale = area(forma, ret(600, 170, 1560, 560), ret(470, 560, 1660, 640), ret(735, 640, 1180, 1079), ret(1180, 655, 1630, 720), ret(1640, 640, 1919, 1079))
            regiao = cv2.GaussianBlur(morno * (vale > 0), (0, 0), 6)
        else:
            parede, lado = [(0, 0), (460, 0), (460, 770), (230, 580), (230, 520), (0, 350)], [(1686, 0), (1740, 130), (1740, 540), (1800, 540), (1865, 480), (1865, 720), (1686, 1030)]
            mureta, piso = [(0, 385), (152, 545), (152, 1020), (0, 1020)], [(1700, 1040), (1880, 700), (1919, 640), (1919, 1079), (1700, 1079)]
            pano = [(560, 60), (1610, 0), (1640, 0), (1578, 54), (462, 86)]
            claro, regiao = claridade(arte, [(parede, (160, 12)), (lado, (4, 34)), (mureta, (4, 34)), (piso, None), (pano, None)], dia)
            fora = area(forma, ret(385, 0, 450, 1079)) | cv2.dilate(flores, np.ones((5, 5), np.uint8))
            regiao = regiao * (1 - cv2.GaussianBlur((fora > 0).astype(np.float32), (0, 0), 7)) * longe_de(area(forma, ret(80, 0, 340, 150)), 90)
        pacote("balcao" + luz, (0, 0, 1920, 1080), arte, peso, fase, claro, regiao, solta, fura, tras)
        if luz == DIA:
            vidro = area(forma, [(1352, 560), (1338, 552), (1358, 440), (1380, 400), (1600, 400), (1610, 430), (1612, 560)], ret(594, 452, 728, 572))
            grava("balcao_vidro", *[macia(cv2.erode(vidro, TRES), 2)[380:580, 580:1630]] * 3)


def rente(luzes=(DIA, TARDE)):
    for luz in luzes:
        arte = le("ladeira/rente/cimento" + luz)
        forma = arte.shape
        baixo = [(400, 1023), (600, 860), (800, 690), (1180, 520), (1250, 340), (1536, 260), (1536, 1023)]
        cima = [(0, 122), (470, 122), (330, 210), (0, 420)], [(1080, 122), (1536, 122), (1536, 300), (1250, 200)]
        claro, regiao = claridade(arte, [(p, None) for p in (baixo,) + cima])
        # O risco de giz e a beira da sombra da tampinha ficam quietos.
        regiao = np.where(cv2.dilate(le("ladeira/rente/sombra" + luz)[..., 3], np.ones((45, 45), np.uint8)) > 0, 0, regiao).astype(np.uint8)
        cv2.polylines(regiao, [np.array([(970, 298), (1100, 480), (1235, 662), (317, 655)])], False, 0, 52)
        pacote("rente" + luz, (0, 110, 1536, 974), arte, np.zeros(forma[:2]), fase_de(forma), claro, macia(regiao.astype(np.uint8), 2))


# A sala do Pontes vê a rua pela porta: (arte, caixa, vão da porta, roupas do varal da rua, sombra de folha no chão,
# copa e canteiros).
_VAO = [(1234, 236), (1290, 208), (1476, 134), (1476, 545), (1234, 470)]
_ROUPA = ([(1336, 334), (1368, 339), (1367, 374), (1334, 370)], [(1372, 339), (1400, 337), (1398, 381), (1371, 380)],
          [(1404, 332), (1433, 322), (1435, 364), (1406, 371)])
_ROUPA_NOITE = ([(1337, 341), (1368, 343), (1368, 381), (1335, 377)], [(1372, 343), (1400, 341), (1399, 385), (1371, 384)],
                [(1405, 334), (1434, 326), (1436, 368), (1407, 377)])
_PLANTAS = ([(1274, 199), (1478, 115), (1478, 252), (1453, 241), (1380, 265), (1325, 288), (1285, 285), (1274, 235)], ret(1233, 300, 1259, 358),
            [(1277, 375), (1369, 378), (1414, 394), (1417, 366), (1453, 353), (1478, 358), (1478, 456), (1414, 442), (1386, 422), (1285, 440)])
SALA = {
    "manha": ("../favores/bg/pontes_sala_manha%s.png", (1000, 110, 1500, 980), _VAO, (_ROUPA, _ROUPA_NOITE),
              ([(1120, 625), (1480, 715), (1480, 960), (1360, 910), (1100, 830), (1010, 740)], [(1236, 560), (1474, 620), (1474, 700), (1236, 615)]), _PLANTAS),
    "tarde": ("../favores/bg/pontes_sala_tarde%s.png", (1000, 110, 1500, 980), _VAO, (_ROUPA, _ROUPA_NOITE),
              ([(1120, 625), (1480, 715), (1480, 980), (1360, 920), (1100, 810), (1010, 720)], [(1236, 560), (1474, 620), (1474, 700), (1236, 615)]), _PLANTAS),
    "fazer": ("../favores/bg/pontes_sala_fazer%s.png", (1000, 110, 1500, 980),
              [(1268, 222), (1310, 205), (1477, 134), (1477, 600), (1268, 480)],
              (([(1335, 337), (1368, 340), (1367, 373), (1333, 369)], [(1371, 340), (1400, 337), (1397, 379), (1371, 378)],
                [(1403, 332), (1432, 323), (1435, 363), (1406, 370)]),) * 2,
              ([(1200, 650), (1480, 750), (1480, 960), (1360, 915), (1180, 830), (1120, 730)], [(1272, 560), (1474, 640), (1474, 725), (1272, 640)]),
              ([(1268, 217), (1481, 125), (1481, 237), (1451, 232), (1404, 243), (1298, 288), (1268, 261)], ret(1268, 344, 1298, 388),
               [(1277, 379), (1316, 373), (1375, 391), (1416, 382), (1428, 355), (1478, 350), (1478, 456), (1428, 450), (1413, 420), (1286, 438)])),
    "animais": ("animais_sala_fundo%s.webp", (460, 80, 900, 480), [(485, 92), (872, 130), (872, 470), (485, 470)],
                (([(518, 225), (565, 236), (564, 275), (518, 268)], [(571, 236), (613, 236), (612, 283), (572, 282)],
                  [(620, 238), (659, 231), (661, 272), (621, 277)]),) * 2,
                ([(486, 408), (870, 392), (870, 452), (486, 470)],),
                ([(484, 90), (876, 125), (876, 155), (793, 190), (700, 182), (640, 170), (560, 140), (484, 115)],
                 [(484, 264), (610, 300), (610, 325), (484, 332)], [(636, 284), (664, 262), (710, 262), (712, 342), (650, 342), (634, 315)],
                 [(736, 235), (800, 235), (834, 280), (834, 320), (736, 320)])),
    "bancada": ("../planos/g3/pontes_fazer_fundo%s.webp", (1260, 140, 1920, 1010),
                [(1531, 222), (1620, 200), (1830, 160), (1830, 800), (1531, 690)],
                (([(1628, 361), (1668, 366), (1667, 406), (1625, 401)], [(1675, 366), (1713, 359), (1710, 413), (1674, 412)],
                  [(1719, 358), (1764, 343), (1766, 394), (1721, 403)]),) * 2,
                ([(1290, 735), (1520, 725), (1910, 840), (1910, 1000), (1720, 950), (1480, 890)], [(1534, 620), (1828, 690), (1828, 800), (1534, 700)]),
                ([(1516, 226), (1832, 156), (1832, 256), (1812, 252), (1780, 220), (1724, 268), (1592, 302), (1560, 276)],
                 [(1528, 368), (1571, 376), (1571, 420), (1528, 416)], [(1548, 420), (1652, 412), (1676, 440), (1736, 440), (1740, 418), (1796, 380),
                  (1832, 380), (1832, 500), (1756, 500), (1736, 472), (1564, 484)])),
}


def sala(luzes=(DIA, NOITE)):
    """Só a rua, lá fora, e a sombra das folhas que entra pela porta. Folha e pano são recortados, e a casa fica parada."""
    for nome, (arquivo, caixa, vao, roupas, chao, plantas) in SALA.items():
        for luz in luzes:
            arte = le(arquivo % luz)
            forma, porta = arte.shape, area(arte.shape, vao)
            # De noite a folha é quase preta: clareada, a cor dela se separa como de dia.
            clara = arte if luz == DIA else np.dstack([np.clip(arte[..., :3] * 2.6, 0, 255).astype(np.uint8), arte[..., 3]])
            roupa, peso = panos(arte, roupas[luz == NOITE], .10, 4, contorno=False)
            h, s, v = cv2.split(cv2.cvtColor(clara[..., :3], cv2.COLOR_BGR2HSV))
            flor = np.where(((h < 14) | (h > 160)) & (s > 60) & (v > 140), 255, 0).astype(np.uint8) & area(forma, *plantas[1:])
            folha = sem_ilhas(cv2.morphologyEx(verde(clara) & area(forma, *plantas) | flor, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), 60)
            if luz == NOITE:
                # Janela e lampião acesos não são folha.
                folha &= ~cv2.dilate(np.where(arte[..., :3].max(2) > 165, 255, 0).astype(np.uint8), np.ones((9, 9), np.uint8))
            folha &= porta & ~cv2.dilate(roupa, np.ones((9, 9), np.uint8))
            # Perto do batente e do beiral ela para: por cima deles não passa.
            beira = np.clip(cv2.distanceTransform(porta, cv2.DIST_L2, 5) / 16, 0, 1)
            solta, fura = encaixe(roupa | folha)
            estica = np.where(cv2.dilate(folha, np.ones((13, 13), np.uint8)) > 0, np.maximum(255 * .13 * beira, 2), 0)
            perto = cv2.dilate(roupa, np.ones((9, 9), np.uint8)) > 0
            fase = np.where(perto, 247, fase_de(forma))
            peso = np.where(perto, peso, np.where(estica > 0, estica, 0))
            claro, regiao = None, None
            if luz == DIA:
                claro, _ = claridade(arte, [(p, None) for p in chao])
                regiao = 255 * np.clip(cv2.distanceTransform(area(forma, *chao), cv2.DIST_L2, 5) / 40, 0, 1)
            pacote("sala_" + nome + luz, caixa, arte, peso, fase, claro, regiao, solta, fura, atras_da_roupa(arte, roupa | folha))


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    SAIDA.mkdir(exist_ok=True)
    nomes = sys.argv[1:] or ("largo", "pipa", "laje", "janela", "balcao", "rente", "sala")
    if "janela" in nomes:
        junta_renda()
    if "laje" in nomes:
        continua_atras()
    if "largo" in nomes:
        tapa_cobogo()
        solta_atras_das_flores()
    with ProcessPoolExecutor(4) as fila:
        for feito in [fila.submit(globals()[nome], (luz,)) for nome in nomes for luz in LUZES[nome]]:
            feito.result()
