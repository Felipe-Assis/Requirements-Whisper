"""Peças dos momentos de história (M03), tiradas das próprias ilustrações.

Uso: python tools/movimento/gestos.py
"""
import os
import cv2
import numpy as np


RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = os.path.join(RAIZ, "game/images/movimento")


def arte(caminho):
    return cv2.imread(os.path.join(RAIZ, "game/images", caminho))


def poligono(forma, pontos, borda=0):
    m = np.zeros(forma[:2], np.uint8)
    cv2.fillPoly(m, [np.array(pontos)], 255)
    return cv2.GaussianBlur(m, (0, 0), borda) if borda else m


def grava(nome, imagem, qualidade=92):
    cv2.imwrite(os.path.join(SAIDA, "gesto_%s.webp" % nome), imagem, [cv2.IMWRITE_WEBP_QUALITY, qualidade])


def copia_faixas(fundo, a, falta, fora, faixas):
    """Cada faixa (de, até, jeito) cobre o buraco de lado a lado. O jeito diz o que há ali:
    "espelho": as duas bordas espelhadas, com passagem perto da esquerda (a serra);
    "risco": só linhas deitadas, levadas de uma borda à outra com a inclinação delas (água ao longe, ciclovia);
    número: cópia do lado que melhor emenda nas duas bordas, com a fonte tantas linhas abaixo.
    A cor da borda corrige a da cópia, porque o sol clareia a esquerda."""
    borda = lambda v: cv2.GaussianBlur(v.mean(1, keepdims=True).astype(np.float32).reshape(-1, 1, 3), (1, 0), sigmaX=0.01, sigmaY=5)
    for de, ate, jeito in faixas:
        xs = np.nonzero(falta[de:ate].any(0))[0]
        x0, x1, n = xs[0], xs[-1] + 1, 8
        largo, t = x1 - x0, np.linspace(0, 1, x1 - x0)[None, :, None]
        if jeito == "espelho":
            t = np.clip((t - .15) * 4 + .5, 0, 1)
            nova = a[de:ate, x0 - largo:x0][:, ::-1] * (1 - t) + a[de:ate, x1:x1 + largo][:, ::-1] * t
        elif jeito == "risco":
            esq, dire = (a[de - 8:ate + 8, x:x + 6].mean(1) for x in (x0 - 6, x1))
            y = np.arange(ate - de) + 8
            desce = min(range(-6, 7), key=lambda d: np.abs(esq[y + d] - dire[y]).mean())
            coluna = lambda c, onde: np.stack([np.interp(onde, np.arange(len(c)), c[:, q]) for q in range(3)], 1)
            nova = np.stack([coluna(esq, y + desce * k) * (1 - k) + coluna(dire, y - desce * (1 - k)) * k for k in t.ravel()], 1)
        else:
            melhor = (np.inf,)
            for dy in range(jeito - 4, jeito + 5):
                for x in range(n, a.shape[1] - largo - n):
                    if abs(x - x0) < largo + n or fora[de + dy:ate + dy, x - n:x + largo + n].any():
                        continue
                    peca = a[de + dy:ate + dy, x - n:x + largo + n]
                    esq, dire = a[de:ate, x0 - n:x0] - peca[:, :n], a[de:ate, x1:x1 + n] - peca[:, -n:]
                    # O que a correção de cor não resolve é o desenho que não emenda.
                    erro = sum(np.abs(d - d.mean((0, 1))).mean() for d in (esq, dire)) + abs(dy - jeito) * .2
                    if erro < melhor[0]:
                        melhor = erro, peca[:, n:-n], esq, dire
            _erro, peca, esq, dire = melhor
            nova = peca + borda(esq) * (1 - t) + borda(dire) * t
        if jeito in ("espelho", "risco"):
            # Entra aos poucos no que já está pronto em cima.
            k = np.clip(np.arange(ate - de) / (10 if jeito == "espelho" else 4), 0, 1)[:, None, None]
            nova = fundo[de - 1:de, x0:x1] * (1 - k) + nova * k
        fundo[de:ate, x0:x1] = nova
    # As bordas do buraco e as emendas entre faixas ficam sem corte.
    # Só dos lados: em cima e embaixo a máscara continua.
    de, ate = faixas[0][0], faixas[-1][1]
    k = cv2.GaussianBlur(cv2.dilate(falta[de:ate].astype(np.float32), np.ones((1, 5))), (0, 0), 2, borderType=cv2.BORDER_REPLICATE)[..., None]
    fundo[de:ate] = a[de:ate] * (1 - k) + fundo[de:ate] * k


def onibus_tarde():
    """A palmeira da esquerda vira uma camada; atrás dela ficam céu, mar e calçadão."""
    a = arte("cidade/onibus_janela_tarde.webp").astype(np.float32)[:760, :640]
    vidro = np.maximum(poligono(a.shape, [(76, 0), (520, 0), (520, 78), (76, 38)]), poligono(a.shape, [(68, 122), (640, 162), (640, 760), (64, 760)]))
    copa = poligono(a.shape, [(60, 0), (528, 0), (520, 90), (575, 200), (560, 260), (470, 345), (300, 372), (240, 300), (60, 340)])
    tronco = poligono(a.shape, [(176, 180), (248, 180), (238, 330), (214, 560), (204, 630), (206, 748), (138, 748), (148, 560)])
    fundo = a.copy()
    # Folha e casca têm pouco azul; céu, nuvem e sol têm muito, mesmo no lado dourado.
    dentro = cv2.GaussianBlur(np.maximum(copa, tronco), (0, 0), 3) / 255
    alfa = cv2.GaussianBlur(np.clip((182 - a[..., 0]) / 70, 0, 1), (0, 0), 1.2) * np.clip(dentro * 1.6, 0, 1)
    # O sol fica no lugar dele.
    longe_do_sol = 1 - cv2.GaussianBlur(cv2.circle(np.zeros(a.shape[:2], np.float32), (82, 313), 30, 1, -1), (0, 0), 5)
    alto = 440
    perto = cv2.GaussianBlur(cv2.dilate((alfa > 0.12).astype(np.float32), np.ones((17, 17))), (0, 0), 4) * longe_do_sol
    peso = ((perto < 0.05) & (vidro > 0)).astype(np.float32)
    peso[alto:] = 0
    vale, ceu = np.zeros(a.shape[:2], np.float32), np.zeros_like(a)
    for passo in (6, 14, 32, 70, 200):
        soma = cv2.GaussianBlur(peso, (0, 0), passo)
        k = np.clip(soma / (0.08 if passo < 200 else 1e-3), 0, 1) * (1 - vale)
        ceu += cv2.GaussianBlur(a * peso[..., None], (0, 0), passo) / (soma[..., None] + 1e-5) * k[..., None]
        vale += k
    ceu /= np.maximum(vale, 1e-3)[..., None]
    k = np.clip(perto * 1.3, 0, 1)[..., None]
    fundo[:alto] = (a * (1 - k) + ceu * k)[:alto]
    # Atrás do tronco entra a orla ao lado, uma faixa por altura. De gente e do outro tronco não se copia.
    baixo = (cv2.dilate(tronco, np.ones((1, 5), np.uint8)) > 0).astype(np.float32)
    baixo[:alto] = baixo[748:] = 0
    gente = [[(88, 500), (146, 500), (146, 632), (88, 632)], [(205, 488), (350, 488), (350, 720), (205, 720)],
             [(370, 488), (460, 488), (460, 652), (370, 652)], [(590, 380), (640, 380), (640, 760), (590, 760)], [(430, 400), (640, 400), (640, 498), (430, 498)]]
    copia_faixas(fundo, a, baixo > 0, np.maximum.reduce([poligono(a.shape, f) for f in gente] + [255 - vidro]) > 0,
        ((alto, 498, "espelho"), (498, 511, "risco"), (511, 541, 32), (541, 584, 0), (584, 609, 0), (609, 688, 0), (688, 748, "risco")))
    # Parada, a camada refaz a ilustração: onde o céu refeito difere da arte, ela cobre a diferença.
    alfa[:alto] = np.maximum(alfa, np.clip(np.abs(a - fundo).max(2) / 45, 0, 1))[:alto]
    alfa[alto:] = (cv2.GaussianBlur(cv2.erode(baixo, np.ones((1, 7))), (0, 0), 2))[alto:]
    # A camada guarda a cor da folha também onde a barra da janela a esconde.
    cor = (a - fundo * (1 - alfa[..., None])) / np.maximum(alfa[..., None], 0.05)
    fv = ((alfa > 0.5) & (vidro > 0)).astype(np.float32)
    cheio = cv2.GaussianBlur(a * fv[..., None], (0, 0), 9) / (cv2.GaussianBlur(fv, (0, 0), 9)[..., None] + 1e-4)
    cor = np.where((vidro > 0)[..., None], cor, cheio)
    alfa = np.where(vidro > 0, alfa, cv2.GaussianBlur(np.where(vidro > 0, alfa, 0), (0, 0), 12) / (cv2.GaussianBlur((vidro > 0).astype(np.float32), (0, 0), 12) + 1e-3))
    grava("onibus_fundo", np.clip(fundo, 0, 255).astype(np.uint8))
    grava("onibus_palmeira", np.dstack([np.clip(cor, 0, 255), np.clip(alfa, 0, 1) * 255]).astype(np.uint8))
    grava("onibus_vidro", cv2.merge([cv2.GaussianBlur(vidro, (3, 3), 0)] * 3))


def terraco_festa():
    """Onde a festa fica à meia-luz enquanto a conversa baixa na mureta."""
    m = poligono((540, 960), [(500, 0), (960, 0), (960, 540), (640, 540), (560, 420), (600, 300)], 48)
    grava("festa", cv2.merge([m] * 3), 85)


def sol_da_tarde():
    """O sol no piso do escritório da Saúde."""
    a = arte("bg/escritorio_interior_tarde_ocupado.png")[80:944].astype(np.float32)
    piso = poligono(a.shape, [(330, 560), (1010, 560), (1130, 864), (0, 864), (60, 700), (370, 600)])
    b, _g, r = cv2.split(a)
    sol = np.clip((r - 188) / 30, 0, 1) * np.clip((r - b - 40) / 30, 0, 1) * (piso / 255)
    sol = cv2.GaussianBlur(cv2.morphologyEx(sol.astype(np.float32), cv2.MORPH_OPEN, np.ones((5, 5))), (0, 0), 2)
    grava("sol_tarde", cv2.resize(cv2.merge([(sol * 255).astype(np.uint8)] * 3), (800, 450), interpolation=cv2.INTER_AREA), 88)


def mural():
    """Uma tirinha ainda presa e a cortiça que aparece quando ela sai."""
    a = arte("momentos/aviso.webp")
    grava("tirinha", a[962:1134, 486:542])
    grava("vao", a[955:1146, 543:597])


def sol_no_chao(nome, caminho, *areas, linhas=(80, 944), lugar=False):
    """r = claridade do piso, sem as juntas; g = onde o sol pode andar."""
    a = arte(caminho)[slice(*linhas)]
    claro = cv2.morphologyEx(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    claro = cv2.GaussianBlur(claro, (0, 0), 2.5)
    onde = cv2.GaussianBlur(cv2.erode(np.maximum.reduce([poligono(a.shape, c) for c in areas]), np.ones((15, 15), np.uint8)), (0, 0), 7)
    if lugar:
        # Num lugar de RW_AMBIENTES é a sombra da copa no piso, em _longe. Fora do piso, o claro da beirada: nada anda ali.
        v = onde / 255.
        beira = cv2.GaussianBlur(claro * v, (0, 0), 40) / np.maximum(cv2.GaussianBlur(v, (0, 0), 40), .01)
        piso = np.where(cv2.GaussianBlur(v, (0, 0), 40) > .01, claro * v + beira * (1 - v), 150.).astype(np.uint8)
        m = cv2.resize(cv2.merge([piso, np.zeros_like(piso), np.zeros_like(piso)]), (768, 512), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(SAIDA, "mov_%s_longe.webp" % nome), m, [cv2.IMWRITE_WEBP_QUALITY, 101])
        return
    m = cv2.merge([np.zeros_like(claro), onde, claro])
    grava(nome, cv2.resize(m, (800, 450), interpolation=cv2.INTER_AREA), 99)


def vidro_do_compasso():
    """O vidro entre os montantes da janela, no fim da tarde."""
    a = arte("planos/compasso_janela_poente_fundo.webp")
    faixa = poligono(a.shape, [(0, 0), (260, 0), (1125, 330), (1125, 385), (0, 575)])
    claro = a.max(2) > 120
    m = cv2.morphologyEx((claro & (faixa > 0)).astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    grava("vidro_compasso", cv2.resize(cv2.merge([cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (0, 0), 1)] * 3), (960, 540), interpolation=cv2.INTER_AREA), 88)


if __name__ == "__main__":
    # A praça não é cortada no jogo: entra inteira, presa embaixo.
    sol_no_chao("praca_tarde", "favores/bg/praca_tarde.png", [(590, 585), (850, 585), (1125, 692), (1536, 706), (1536, 1024), (0, 1024), (0, 842), (235, 798), (310, 742), (440, 708), (550, 640)], linhas=(0, 1024), lugar=True)
    # No Aterro, a sombra da amendoeira no calçamento.
    for hora, nome in (("dia", "aterro"), ("tarde", "aterro_tarde")):
        sol_no_chao(nome, "bg/aterro_parque_%s.png" % hora, [(770, 596), (900, 612), (1040, 655), (1536, 840), (1536, 1024), (295, 1024), (325, 930), (440, 830), (600, 745), (735, 660)], linhas=(0, 1024), lugar=True)
    # No auditório a caixa de fala cobre o piso: a mesma luz anda também na parede da janela.
    sol_no_chao("auditorio_sol", "bg/demo_day_auditorio.png", [(715, 645), (1000, 645), (1080, 864), (660, 864)], [(236, 20), (384, 20), (384, 250), (340, 280), (335, 490), (236, 440)])
    vidro_do_compasso()
    mural()
    onibus_tarde()
    terraco_festa()
    sol_da_tarde()
    for nome, caminho, piso in (
            ("jardim", "favores/bg/jardim_joice.png", [(390, 735), (760, 700), (900, 690), (1280, 645), (1480, 660), (1440, 740), (1430, 810), (1536, 850), (1536, 1024), (30, 1024), (235, 905), (232, 830), (180, 745)]),
            ("feira", "favores/bg/praca_feira.png", [(520, 590), (700, 510), (1000, 590), (1040, 690), (1090, 770), (1290, 870), (1536, 850), (1536, 1024), (0, 1024), (0, 790), (230, 775), (390, 710), (480, 660)]),
            ("campo_chegada", "evolucao/gente/campo_chegada.webp", [(385, 720), (900, 760), (1536, 905), (1536, 1024), (230, 1024), (255, 880), (370, 760)]),
            ("campo_beira", "evolucao/gente/campo_beira.webp", [(330, 770), (720, 690), (960, 720), (1536, 920), (1536, 1024), (120, 1024), (170, 870)]),
            ("campo_mar", "evolucao/gente/campo_mar.webp", [(0, 856), (1536, 856), (1536, 1024), (0, 1024)])):
        sol_no_chao(nome, caminho, piso, linhas=(0, 1024), lugar=True)
