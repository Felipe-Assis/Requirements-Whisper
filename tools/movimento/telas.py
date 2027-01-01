"""Máscara e luz das telas acesas (M05), a partir das medidas da rodada 7.

Uso: python tools/movimento/telas.py <pasta temporária> [arte ...]
Grava game/images/movimento/telas/<arte>_{k,l1,l2,l3}.webp e escreve em <pasta>/telas.json os cantos de cada tela.
A geometria e o cálculo da luz são os do esboço aprovado (docs/.../rodada-7/ferramentas/telas); aqui ficam só
as artes que o jogo usa e, nas que têm gente sentada, os monitores que mudaram de lugar e quem os cobre.
"""
import copy, hashlib, json, os, runpy, sys, types
from concurrent.futures import ProcessPoolExecutor
import cv2
import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTE = os.path.join(RAIZ, "docs/evolucao-2026-12-28/achados/rodada-7/ferramentas/telas")
SAIDA = os.path.join(RAIZ, "game/images/movimento/telas")
G = os.path.join(RAIZ, "game/images/").replace("\\", "/")
sys.dont_write_bytecode = True


def ret(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# arte: (cena do esboço, coluna de cantos: 1 dia, 2 noite, telas trocadas ou novas, telas que não existem, gente)
# "gente": contorno a olho de quem está na frente da tela; o corte fino sai da cor.
SAUDE_DIA = {"m3": [(580.5, 408), (648.5, 408), (648, 453.5), (580, 453.5)], "m4": [(771.3, 409.5), (843.2, 412), (840.8, 463), (769.3, 454.5)]}
SAUDE_NOITE = {"m3": [(571.3, 411), (644.8, 411), (644.2, 454), (571, 454)]}
HOMEM = [(500, 475), (505, 455), (530, 443), (537, 437), (529, 420), (526, 400), (532, 390), (545, 387), (556, 392), (559, 405), (559, 420), (554, 430), (557, 440), (572, 450), (590, 475)]
RAPAZ = [(700, 470), (703, 455), (722, 442), (727, 435), (725, 410), (730, 398), (742, 392), (756, 397), (758, 412), (754, 428), (750, 440), (764, 450), (775, 470)]
DEV = [(852, 498), (858, 490), (884, 481), (888, 473), (883, 460), (885, 445), (893, 440), (906, 440), (914, 446), (917, 458), (913, 470), (916, 480), (938, 487), (946, 498)]
CENTRAL = {"p1": ret(350, 439.5, 443.5, 496.5), "p2": [(451.7, 438.5), (534.5, 438.5), (534.5, 502), (451.7, 497)], "ea": ret(80.5, 475.5, 171, 517)}
TI = [(270, 510), (285, 490), (300, 478), (305, 470), (292, 455), (287, 435), (300, 420), (325, 418), (340, 425), (342, 445), (339, 465), (345, 474), (338, 479), (332, 478), (322, 485), (350, 496), (368, 515)]
MOCA = [(1000, 515), (1005, 500), (1025, 490), (1026, 480), (1010, 470), (1007, 458), (1018, 448), (1022, 430), (1045, 423), (1066, 432), (1069, 455), (1064, 470), (1071, 477), (1065, 482), (1056, 485), (1078, 498), (1085, 515)]
MOCO = [(1405, 512), (1412, 502), (1438, 492), (1445, 480), (1434, 462), (1430, 440), (1440, 425), (1480, 420), (1493, 430), (1489, 450), (1488, 468), (1494, 475), (1488, 478), (1483, 482), (1475, 485), (1490, 496), (1512, 505), (1515, 512)]
MOCA_NOITE = [(1410, 515), (1420, 500), (1450, 490), (1452, 480), (1432, 465), (1440, 430), (1470, 422), (1492, 435), (1493, 455), (1488, 470), (1496, 477), (1490, 481), (1485, 484), (1472, 487), (1482, 500), (1505, 507), (1512, 518)]
# Costas e encosto de quem está de costas para nós: a tela fica do outro lado e não os ilumina.
COSTAS = {"escritorio_interior": [[(493, 440), (560, 440), (600, 470), (585, 510), (570, 520), (590, 560), (590, 700), (490, 700)],
        [(695, 440), (765, 440), (780, 470), (775, 500), (760, 520), (760, 700), (690, 700)]],
    "compasso_escritorio": [[(850, 490), (880, 478), (925, 478), (945, 490), (948, 590), (845, 590)]]}
B, I = "bg/", "evolucao/interiores/"
ARTES = {
    "escritorio_interior_manha": ("saude7", 1, {}, (), []),
    "escritorio_interior_noite": ("saude7", 1, {}, (), []),
    "escritorio_interior_manha_ocupado": ("saude7", 1, SAUDE_DIA, (), [HOMEM, RAPAZ]),
    "escritorio_interior_tarde_ocupado": ("saude7", 1, SAUDE_DIA, (), [HOMEM, RAPAZ]),
    "escritorio_interior_noite_ocupado": ("saude7", 1, SAUDE_NOITE, (), [HOMEM]),
    "startup_coworking_manha": ("startup7", 1, {}, (), []),
    "startup_coworking_tarde": ("startup7", 1, {}, (), []),
    "startup_coworking_noite": ("startup7", 2, {}, (), []),
    "compasso_escritorio_manha": ("compasso7", 1, {}, (), []),
    "compasso_escritorio_tarde": ("compasso7", 1, {}, (), []),
    "compasso_escritorio_noite": ("compasso7", 1, {}, (), []),
    "compasso_escritorio_manha_ocupado": ("compasso7", 1, {}, (), [DEV]),
    "compasso_escritorio_tarde_ocupado": ("compasso7", 1, {}, (), [DEV]),
    "compasso_escritorio_noite_ocupado": ("compasso7", 1, {}, (), []),
    "farol_central_dia_ocupado": ("central7", 1, dict(CENTRAL, q1=ret(970, 440, 1074.5, 496.5), q2=[(1085.5, 440), (1180, 440.5), (1179.5, 502), (1085, 496.5)],
        r1=ret(1336, 440.5, 1423.5, 497), r2=[(1530, 442), (1593, 442.3), (1592.5, 503), (1530, 498.5)]),
        ("eb", "fa", "fb", "ga", "gb", "ia", "ib", "ja", "jb", "ka", "kb", "la", "lb", "na", "nb"), [TI, MOCA, MOCO]),
    "farol_central_noite_ocupado": ("central7", 1, dict(CENTRAL, r1=[(1492, 440.5), (1605, 441.5), (1605, 502.5), (1487, 498)]),
        ("eb", "fa", "fb", "ia", "ib", "la", "lb", "na", "nb"), [TI, MOCA_NOITE]),
}


# Nos planos próximos o corte já está feito (1920 x 1080). A mesma bancada em outra hora
# reaproveita as medidas. Cada posto usa a programação do monitor correspondente na sala.
PLANOS = {
    "escritorio_interior_tarde": "bg/planos/escritorio_chegada_fundo",
    **{"escritorio_%s_bancada" % h: "bg/profundidade/escritorio_%s_bancada" % h for h in ("manha", "tarde", "noite")},
    "compasso_escritorio_telas_tarde": "planos/compasso_chegada_fundo",
    **{"compasso_escritorio_telas_" + h: "planos/compasso_telas_%s_fundo" % h for h in ("poente", "noite")},
    **{"central_atendimento_baia_" + h: "planos/central_baia" + sufixo + "_fundo"
       for h, sufixo in (("tarde", ""), ("poente", "_poente"))},
    "central_baia_tarde_meio": "planos/central_baia_meio",
    "central_baia_poente_meio": "planos/central_baia_poente_meio",
}


def plano(arte):
    arquivo = PLANOS[arte] + ".webp"
    frente = {}
    if arte == "escritorio_interior_tarde":
        base, horizonte = "saude7", 411
        telas = [
            ("m8", [(621, 444), (644, 445), (642, 472), (618, 470)], 487),
            ("m7", [(711, 451), (740, 452), (737, 485), (706, 482)], 496),
            ("m6", [(772, 452), (807, 453), (803, 493), (768, 489)], 509),
            ("m5", [(873, 454), (915, 456), (911, 499), (868, 496)], 519),
            ("m4", [(996, 457), (1045, 459), (1040, 512), (991, 508)], 530),
            ("m3", [(1157, 462), (1221, 464), (1215, 524), (1153, 519)], 544),
            ("m1", [(1348, 467), (1423, 469), (1417, 536), (1342, 531)], 557),
            ("m0", [(1588, 477), (1688, 480), (1681, 562), (1581, 556)], 581)]
        frente["m1"] = [(1330, 519), (1353, 523), (1365, 545), (1330, 545)]
        frente["m0"] = [(1560, 548), (1593, 553), (1612, 576), (1560, 576)]
        mesas = [[(600, 480), (1800, 592), (1800, 637), (600, 489)]]
    elif arte.endswith("_bancada"):
        base, horizonte = "saude7", 423
        telas = [
            ("m5", [(-31, 477), (78, 480), (96, 574), (17, 590)], 608),
            ("m0", [(121, 479), (200, 481), (212, 550), (136, 564)], 584),
            ("m7", [(279, 486), (335, 488), (343, 536), (287, 541)], 556),
            ("m3", [(384, 490), (437, 491), (437, 531), (389, 533)], 544)]
        frente["m0"] = [(196, 559), (207, 551), (228, 547), (228, 576), (196, 576)]
        if "noite" in arte:
            telas[2:] = [("m4", [(279, 489), (336, 490), (345, 541), (287, 546)], 558),
                         ("m3", [(386, 492), (439, 493), (446, 533), (393, 535)], 546)]
            frente["m4"] = [(303, 541), (318, 536), (339, 538), (350, 546), (350, 560), (303, 560)]
            frente["m3"] = [(370, 529), (400, 527), (410, 542), (370, 542)]
        else:
            telas.append(("m6", [(449, 493), (539, 494), (536, 535), (449, 535)], 545))
            frente["m7"] = [(340, 498), (323, 506), (312, 538), (300, 546), (360, 546), (360, 498)]
            frente["m3"] = [(370, 487), (381, 500), (395, 505), (401, 511), (410, 540), (370, 540)]
            frente["m6"] = [(440, 480), (490, 480), (484, 495), (486, 500), (498, 505), (513, 540), (440, 540)]
        mesas = [[(0, 609), (180, 579), (165, 604), (0, 647)], [(263, 562), (291, 555), (276, 583), (251, 589)]]
    elif arte.startswith("compasso"):
        base, horizonte = "compasso7", 406
        telas = [("a", ret(1157, 442, 1262, 498), 508),
                 ("b", ret(1539, 452, 1644, 510), 522),
                 ("g", ret(1655, 449, 1771, 509), 522)]
        frente["a"] = [(1195, 504), (1200, 484), (1209, 478), (1240, 475), (1270, 477), (1270, 510)]
        if "noite" in arte:
            frente["b"] = [(1626, 514), (1630, 488), (1636, 479), (1649, 475), (1650, 520)]
            frente["g"] = [(1648, 476), (1690, 472), (1721, 475), (1731, 481), (1731, 520), (1648, 520)]
        else:
            frente["b"] = [(1567, 520), (1567, 506), (1587, 501), (1596, 477), (1615, 463), (1636, 455), (1636, 440), (1650, 440), (1650, 520)]
            frente["g"] = [(1648, 438), (1675, 438), (1677, 451), (1704, 465), (1708, 472), (1724, 476), (1731, 486), (1728, 520), (1648, 520)]
        mesas = [ret(1150, 505, 1195, 514), ret(1284, 506, 1368, 516), ret(1446, 520, 1577, 530), ret(1732, 518, 1840, 529)]
    elif arte.endswith("_meio"):
        base, horizonte = "central7", 356
        telas = [("p1", [(1432, 444), (1641, 458), (1594, 732), (1395, 662)], 810),
                 ("p2", [(1672, 466), (1706, 460), (1648, 825), (1616, 753)], 826)]
        mesas = [[(675, 842), (1190, 702), (1430, 706), (1510, 735), (1510, 811), (1600, 814), (1630, 890), (1740, 940), (1740, 1080), (820, 1080)]]
    else:
        base, horizonte = "central7", 356
        telas = [("tv", ret(727, 225, 992, 345), 550)]
        mesas = []
    s = dict(dia=arquivo, noite=arquivo, crop=(0, 0, 1920, 1080), cam=(960, horizonte, 1450, 1.55),
             mesa=.76, frente=frente, raio={}, tampos=mesas,
             telas=[(nome, q, None, (0, y), -30 if nome.startswith("p") else 0, 0) for nome, q, y in telas])
    if telas[0][0] == "tv":
        s.update(profundidade={"tv": 7.8}, planos=[("y", 1.34, ret(744, 396, 966, 414), (0, 1, 0))])
    return base, s, []


def cena(arte):
    if arte in PLANOS:
        return plano(arte)
    base, col, trocas, sem, gente = ARTES[arte]
    fonte = runpy.run_path(os.path.join(FONTE, "cenas.py"))["S"]
    s = copy.deepcopy(fonte[base])
    pasta = I if base == "central7" else B
    s["dia"] = s["noite"] = pasta + arte + ".png"
    telas = []
    for nome, q in trocas.items():
        if nome not in [t[0] for t in s["telas"]]:
            telas.append((nome, q, None, None, 0, 0))
    for t in s["telas"]:
        if t[0] in sem:
            continue
        q = trocas.get(t[0]) or (t[2] if col == 2 and t[2] else t[1])
        # O corte de baixo do biombo só vale para o monitor do esboço.
        telas.append((t[0], q, None, None if t[0] in trocas and base == "central7" else t[3], t[4], t[5]))
    s["telas"] = sorted(telas)
    if base == "central7":
        s["profundidade"].update(p=9.0, q=9.0, r=8.8)
    s["raio"] = s.get("raio", {})
    s["frente"] = dict(s.get("frente", {}), **(s.get("frente_noite" if col == 2 else "frente_dia", {})))
    if gente and base == "saude7":
        # A cadeira que cobria estes dois monitores saiu do lugar quando alguém sentou.
        s["frente"].pop("m2", None)
        s["frente"].pop("m3", None)
    s["gente"] = s.get("gente", []) + [dict(p=p, z={"saude7": 11.0, "compasso7": 13.0, "central7": 8.5}.get(base)) for p in gente]
    return base, s, gente


def recorta(img, p, x0, y0):
    """Corte fino de uma pessoa, em volta do contorno a olho, com o triplo da resolução."""
    e = 3
    p = np.array(p, float) - [x0, y0]
    a, b = np.maximum(p.min(0) - 14, 0).astype(int), (p.max(0) + 14).astype(int)
    q = cv2.resize(img[a[1]:b[1], a[0]:b[0]], None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC)
    m = np.zeros(q.shape[:2], np.uint8)
    cv2.fillPoly(m, [np.round((p - a) * e).astype(int)], 1)
    g = np.full(m.shape, cv2.GC_BGD, np.uint8)
    g[cv2.dilate(m, np.ones((19, 19))) > 0] = cv2.GC_PR_BGD
    g[m > 0] = cv2.GC_PR_FGD
    g[cv2.erode(m, np.ones((23, 23))) > 0] = cv2.GC_FGD
    cv2.grabCut(q, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
    f = cv2.medianBlur(((g == 1) | (g == 3)).astype(np.uint8) * 255, 7)
    # Só o corpo: pedaços soltos da tela não contam. Um fio a mais cobre o contorno escuro do desenho.
    n, rot, est, _ = cv2.connectedComponentsWithStats(f)
    f = (rot == 1 + np.argmax(est[1:, 4])).astype(np.uint8) * 255
    f = cv2.dilate(f, np.ones((3, 3), np.uint8))
    r = np.zeros(img.shape[:2], np.uint8)
    r[a[1]:b[1], a[0]:b[0]] = cv2.resize(f, (b[0] - a[0], b[1] - a[1]), interpolation=cv2.INTER_AREA)[:r.shape[0] - a[1], :r.shape[1] - a[0]]
    return r


def mascara(s, base, gente, img):
    cx0, cy0, cx1, cy1 = s["crop"]
    W, H, Z = cx1 - cx0, cy1 - cy0, 6
    K = np.zeros((H, W, 3), np.uint8)
    perto = np.full((H, W), 1e9)

    def pol(p):
        m = np.zeros((H * Z, W * Z), np.uint8)
        cv2.fillPoly(m, [np.round((np.array(p, float) - [cx0, cy0]) * Z - .5).astype(int)], 255)
        return m

    corpos = np.maximum.reduce([recorta(img, p, cx0, cy0) for p in gente] or [np.zeros((H, W), np.uint8)])
    for i, t in enumerate(s["telas"]):
        r = s["raio"].get(t[0], .03 if base == "startup7" else .012)
        M = cv2.getPerspectiveTransform(np.array(ret(0, 0, 1, 1), np.float32), np.array(t[1], np.float32))
        rx, ry = (r, r * .47) if t[0][0] == "c" and base == "startup7" else (r, r * 1.6)
        p = [(x + rx * np.cos(g), y + ry * np.sin(g)) for x, y, g0 in ((1 - rx, ry, -90), (1 - rx, 1 - ry, 0), (rx, 1 - ry, 90), (rx, ry, 180))
             for g in np.radians(np.linspace(g0, g0 + 90, 7))]
        m = pol(cv2.perspectiveTransform(np.array([p], np.float32), M)[0])
        if t[0] in s["frente"]:
            m[pol(s["frente"][t[0]]) > 0] = 0
        if np.ndim(t[3]) == 0 and t[3]:
            m[int(round((t[3] - cy0) * Z)):] = 0
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
        m = (m * (1 - corpos / 255.0)).astype(np.uint8)
        K[..., 0] = np.maximum(K[..., 0], m)
        d = cv2.distanceTransform((m < 8).astype(np.uint8), cv2.DIST_L2, 5)
        k = (d < 4) & (d < perto)
        perto[k] = d[k]
        K[k, 2] = i * 12 + 6
    return K


def faz(arg):
    arte, tmp = arg
    base, s, gente = cena(arte)
    cx0, cy0, cx1, cy1 = s["crop"]
    img = cv2.imread(G + s["dia"])[cy0:cy1, cx0:cx1]
    Image.fromarray(mascara(s, base, gente, img)).save(f"{SAIDA}/{arte}_k.webp", lossless=True, quality=100, method=6)
    # O cálculo da luz é o do esboço, sem cópia: ele lê "cenas" e grava luzv_<cena>.npy na pasta atual.
    pasta = os.path.join(tmp, arte)
    os.makedirs(pasta, exist_ok=True)
    os.chdir(pasta)
    sys.modules["cenas"] = types.SimpleNamespace(S={base: s}, G=G, ret=ret, __all__=["S", "G", "ret"])
    sys.argv = ["luz.py", base, "2"]
    fala, sys.stdout = sys.stdout, open(os.devnull, "w")
    try:
        runpy.run_path(os.path.join(FONTE, "luz.py"))
    finally:
        sys.stdout = fala
    V = np.load(f"luzv_{base}.npy")
    # Duas telas do mesmo posto dividem uma luz: no máximo nove, em três texturas.
    nomes = [t[0] for t in s["telas"]]
    grupo = [n if n == "tv" or base != "central7" else n[0] for n in nomes]
    luzes = list(dict.fromkeys(grupo))
    V = [np.clip(sum(v for v, g in zip(V, grupo) if g == q), 0, 1) for q in luzes]
    sombra = np.zeros(img.shape[:2], np.uint8)
    for p in COSTAS.get(arte.rsplit("_", 2)[0], [])[:len(gente)] if gente else []:
        cv2.fillPoly(sombra, [np.array(p) - [cx0, cy0]], 255)
    sombra = 1 - cv2.GaussianBlur(sombra, (0, 0), 3) / 255.0
    # A luz é calculada na metade do tamanho.
    sombra = cv2.resize(sombra, V[0].shape[::-1], interpolation=cv2.INTER_AREA)
    V = [v * sombra for v in V]
    for j in range(0, len(V), 3):
        c = [np.sqrt(v) for v in V[j:j + 3]] + [np.zeros_like(V[0])] * 3
        Image.fromarray((np.dstack(c[:3]) * 255 + .5).astype(np.uint8)).save(f"{SAIDA}/{arte}_l{j // 3 + 1}.webp", quality=82, method=6)
    ih, iw = cv2.imread(G + s["dia"]).shape[:2]
    return arte, dict(cena=base, arquivo="images/" + s["dia"], tamanho=(iw, ih), recorte=(cx0, cy0, cx1 - cx0, cy1 - cy0),
        telas=[(n, [(round(x - cx0, 1), round(y - cy0, 1)) for x, y in t[1]], luzes.index(g)) for n, t, g in zip(nomes, s["telas"], grupo)])


def junta_iguais(artes):
    """A mesma sala em outra hora tem a mesma máscara: fica um arquivo só, e "mapas" diz de que arte ele é."""
    donos = {}
    for arte, dados in artes.items():
        for fim in ("k", "l1", "l2", "l3"):
            arquivo = f"{SAIDA}/{arte}_{fim}.webp"
            if os.path.exists(arquivo):
                dono = donos.setdefault((fim, hashlib.md5(open(arquivo, "rb").read()).hexdigest()), arte)
                if dono != arte:
                    dados.setdefault("mapas", {})[fim] = dono
                    os.remove(arquivo)
    return artes


if __name__ == "__main__":
    tmp = os.path.abspath(sys.argv[1])
    os.makedirs(SAIDA, exist_ok=True)
    with ProcessPoolExecutor(4) as fila:
        feito = dict(fila.map(faz, [(a, tmp) for a in sys.argv[2:] or [*ARTES, *PLANOS]]))
    alvo = os.path.join(tmp, "telas.json")
    antes = json.load(open(alvo, encoding="utf8")) if os.path.exists(alvo) else {}
    json.dump(junta_iguais(dict(antes, **feito)), open(alvo, "w", encoding="utf8"))
    print(len(feito), "artes")
