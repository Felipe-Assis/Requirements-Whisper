"""Máscaras de vento, sombra e luz da Rua da Ladeira (game/images/planos_g2/ladeira/ar).

Uso: python tools/movimento/ladeira.py [largo pipa laje janela balcao rente]
A arte não é tocada. Cada camada que se mexe ganha até três imagens do tamanho do retângulo dela:
  _vento    r = quanto balança, g = fase (acima de .94 é pano pendurado), b = claridade: de dia, da sombra de folha;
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
LUZES = {"pipa": (DIA, TARDE), "largo": (DIA, TARDE, NOITE), "laje": (DIA, TARDE), "janela": (DIA, TARDE, NOITE), "balcao": (DIA, TARDE, NOITE), "rente": (DIA, TARDE)}


def le(nome):
    a = cv2.imdecode(np.frombuffer((ARTE / (nome + ".webp")).read_bytes(), np.uint8), cv2.IMREAD_UNCHANGED)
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


def claridade(arte, regioes):
    """Quanto sol cada ponto recebe, de 0 a 255, parede por parede. regioes: (polígono, faixa de matiz ou None)."""
    forma = arte.shape
    luz, vale = np.full(forma[:2], 255, np.uint8), np.zeros(forma[:2], np.uint8)
    h, s, v = cv2.split(cv2.cvtColor(arte[..., :3], cv2.COLOR_BGR2HSV))
    claro = cv2.medianBlur(cv2.cvtColor(arte[..., :3], cv2.COLOR_BGR2GRAY), 7)
    for poligono, matiz in regioes:
        m = area(forma, poligono)
        if matiz:
            a, b = matiz
            cor = (h >= a) & (h <= b) if a <= b else (h >= a) | (h <= b)
            m[~(cor & (s > 45))] = 0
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


def panos(arte, caixas, forca):
    """Roupa no varal: presa em cima, solta embaixo. Devolve recorte e peso."""
    solta, peso = np.zeros(arte.shape[:2], np.uint8), np.zeros(arte.shape[:2])
    y = np.mgrid[0:arte.shape[0], 0:arte.shape[1]][0]
    for poligono in caixas:
        m = area(arte.shape, poligono)
        y0, y1 = min(p[1] for p in poligono), max(p[1] for p in poligono)
        solta |= m
        largo = cv2.dilate(m, np.ones((15, 15), np.uint8)) > 0
        peso = np.maximum(peso, np.where(largo, np.clip((y - y0) / (y1 - y0), 0, 1.1) * forca * 255, 0))
    return macia(solta, .8), cv2.GaussianBlur(peso, (0, 0), 1.5)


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


def largo(luzes=("", "_dourada", "_noite")):
    for luz in luzes:
        noite = luz == "_noite"
        muro = le("ladeira/muro" + luz)
        forma = muro.shape
        opaco = np.where(muro[..., 3] > 127, 255, 0).astype(np.uint8)
        # A copa: folhas pela cor e o galho pelo desenho. Casa e morro que o recorte antigo trouxe junto ficam de fora.
        # De dia e de tardinha o desenho é o mesmo; a folha dourada se confunde com o céu, então vale a de dia.
        base = le("ladeira/muro") if luz == "_dourada" else muro
        h, s, v = cv2.split(cv2.cvtColor(base[..., :3], cv2.COLOR_BGR2HSV))
        dentro = area(forma, COPA)
        folha = verde(base, flor=False, matiz=(24, 92), ilha=90) & dentro
        galho = area(forma, [(0, 215), (0, 0), (160, 0), (262, 0), (318, 0), (452, 0), (440, 12), (360, 38), (280, 44), (232, 62),
                             (130, 115), (66, 150)])
        madeira = ((h < 16) | (h > 168)) & (v < 205) if noite else (s < 190) & (v < 130)
        galho = ((madeira & (galho > 0)) * 255).astype(np.uint8)
        escuro = ((v < 75) & (dentro > 0) & (cv2.dilate(folha, np.ones((7, 7), np.uint8)) > 0)) * np.uint8(255)
        copa = sem_ilhas(cv2.morphologyEx(folha | galho | escuro, cv2.MORPH_CLOSE, TRES), 200) & opaco
        # O galho quase não anda; a folha anda mais quanto mais longe dele.
        y, x = np.mgrid[0:forma[0], 0:forma[1]]
        longe = np.clip(cv2.distanceTransform(255 - cv2.morphologyEx(galho, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), cv2.DIST_L2, 5) / 70, 0, 1)
        peso = cv2.GaussianBlur(np.clip(.06 + .44 * longe + .10 * np.clip(x / 700, 0, 1), 0, .6) * 255, (0, 0), 6)
        pacote("copa" + luz, (0, 0, 768, 320), muro, peso, fase_de(forma, .30), solta=macia(copa, .7))

        # O muro sem a copa. Sobre o morro o buraco é vazado; sobre a casa amarela, pintado.
        casa = area(forma, [(0, 130), (70, 78), (205, 92), (205, 215), (275, 340), (0, 340)])
        fura = cv2.dilate(copa, np.ones((7, 7), np.uint8))
        fura |= dentro & ~casa
        fura &= cv2.dilate(dentro, np.ones((9, 9), np.uint8))
        h, s, v = cv2.split(cv2.cvtColor(muro[..., :3], cv2.COLOR_BGR2HSV))
        # Talo e folha solta que a máscara não pegou, sobre a parede da casa.
        resto = ((h < 13) | (h > 28) | (v < 105)) & (casa > 0) & (cv2.dilate(copa, np.ones((31, 31), np.uint8)) > 0) & (dentro > 0)
        resto &= area(forma, [(66, 150), (205, 215), (205, 92), (130, 60), (0, 130)]) > 0
        fura |= cv2.dilate((resto * 255).astype(np.uint8), np.ones((5, 5), np.uint8))
        flores = verde(muro, ilha=120) & area(forma, [(1215, 318), (1409, 318), (1409, 530), (1330, 530), (1300, 455), (1215, 440)])
        flores = cv2.morphologyEx(cv2.copyMakeBorder(flores, 20, 20, 20, 20, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE,
                                  cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))[20:-20, 20:-20] & opaco
        lona = area(forma, [(968, 545), (1284, 480), (1287, 492), (1262, 512), (1250, 545), (968, 572)])
        toldo = (((h < 16) & (s > 110) & (v > 90) & (lona > 0)) * 255).astype(np.uint8)
        toldo = sem_ilhas(cv2.dilate(cv2.morphologyEx(toldo, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)), TRES), 300)
        # Só a barra se solta. Em cima ela continua na lona, sem emenda.
        barra = np.clip((y - (571 - (x - 968) * .212) + 34) / 30, 0, 1)
        toldo[barra == 0] = 0
        solta = flores | toldo
        pe = np.hypot(x - 1385, y - 470)
        peso = np.maximum(peso_de(flores, 1) * np.clip(pe / 150, .1, 1) * .26, 0)
        peso = np.maximum(peso, peso_de(toldo, .24) * barra)
        fase = np.where(x < 1295, 255 * np.clip((x - 950) / 380, .02, .9), fase_de(forma))
        if noite:
            roupa, p = panos(muro, ROUPAS, .30)
            solta = np.maximum(solta, roupa)
            peso = np.where(p > 0, p, peso)
            fase = np.where(p > 0, 247, fase)
        fura2 = cv2.dilate(np.where(solta > 40, 255, 0).astype(np.uint8), np.ones((5, 5), np.uint8))
        fura2[(barra < .35) & (lona > 0)] = 0
        tras = por_tras(muro, (fura & casa) | (fura2 & opaco), cv2.dilate(copa | solta, TRES))
        tras[(fura > 0) & (casa == 0)] = 0
        if noite:
            lampada = np.maximum.reduce([255 * np.exp(-(((x - a) / l) ** 2 + ((y - b) / c) ** 2)) for a, b, l, c in
                ((1160, 600, 130, 90), (610, 590, 120, 120), (130, 540, 90, 150))])
            claro, regiao = np.full(forma[:2], 255, np.uint8), np.where(y > 480, lampada, 0).astype(np.uint8)
        else:
            claro, regiao = claridade(muro, [([(0, 200), (262, 358), (262, 436), (200, 436), (35, 318), (12, 335), (12, 695), (58, 728), (240, 700), (240, 822), (195, 850), (0, 940)], (4, 30))] + ([] if luz else
                [([(240, 335), (985, 345), (985, 780), (240, 780)], (168, 9))]))
        pacote("muro" + luz, (0, 0, 1424, 1024), muro, peso, fase, claro, regiao, solta, np.maximum(fura, fura2), tras)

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
        planta = verde(morro)
        beira = beirada(morro, le("ladeira/ceu" + luz))
        claro, regiao = janelas(morro, area(forma, ret(200, 20, 1536, 620))) if noite else (None, None)
        pacote("morro" + luz, (0, 0, 1536, 1024), morro, peso_de(planta, .17, 6), fase_de(forma), claro, regiao, fura=beira)

        if not noite:
            varal = le("ladeira/varal" + luz)
            solta, peso = panos(varal, ROUPAS, .30)
            fura = cv2.dilate(np.where(solta > 40, 255, 0).astype(np.uint8), np.ones((5, 5), np.uint8))
            # Atrás da roupa fica a parede lisa do muro, com a mesma sombra que ela já fazia ali.
            tras = muro.copy()
            tras[..., :3] = (muro[..., :3] * np.where(varal[..., 3:] > 127, .80, 1)).astype(np.uint8)
            pacote("varal" + luz, (328, 388, 1168, 618), varal, peso, np.full(forma[:2], 247), solta=solta, fura=fura, tras=tras)


def beirada(arte, ceu, passos=12, perto=62):
    """O céu antigo que ficou preso no contorno: o que parece céu e encosta no vazio. Traço solto no ar também sai."""
    vazio = arte[..., 3] < 128
    vazio |= sem_ilhas(np.where(vazio, 0, 255).astype(np.uint8), 5000) == 0
    parece = np.linalg.norm(arte[..., :3].astype(float) - ceu[..., :3], axis=2) < perto
    parece[300:] = False
    sai = vazio.copy()
    for _ in range(passos):
        sai |= (cv2.dilate(sai.astype(np.uint8), TRES) > 0) & parece
    return cv2.GaussianBlur((sai * 255).astype(np.uint8), (0, 0), .8)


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


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    SAIDA.mkdir(exist_ok=True)
    nomes = sys.argv[1:] or ("largo", "pipa", "laje", "janela", "balcao", "rente")
    with ProcessPoolExecutor(4) as fila:
        for feito in [fila.submit(globals()[nome], (luz,)) for nome in nomes for luz in LUZES[nome]]:
            feito.result()
