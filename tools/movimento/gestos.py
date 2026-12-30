"""Peças dos momentos de história (M03), tiradas das próprias ilustrações.

Uso: python tools/movimento/gestos.py
"""
import os
import cv2
import numpy as np

from atras import copia_vizinho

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
    # Atrás do tronco entra a orla ao lado, copiada na mesma altura. De gente e do outro tronco não se copia.
    baixo = (cv2.dilate(tronco, np.ones((1, 5), np.uint8)) > 0).astype(np.float32)
    baixo[:alto] = baixo[748:] = 0
    fora = [[(88, 500), (156, 500), (156, 632), (88, 632)], [(200, 488), (350, 488), (350, 720), (200, 720)],
            [(370, 488), (460, 488), (460, 652), (370, 652)], [(596, 380), (640, 380), (640, 760), (596, 760)], [(430, 400), (640, 400), (640, 514), (430, 514)]]
    fora = np.maximum.reduce([poligono(a.shape, f) for f in fora] + [255 - vidro])
    faixa = np.s_[alto - 12:760]
    fundo[faixa] = np.where(baixo[faixa][..., None] > 0, copia_vizinho(a[faixa], baixo[faixa] * 255, fora[faixa], lado=520), fundo[faixa])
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


def sol_no_chao(nome, caminho, *areas, linhas=(80, 944)):
    """r = claridade do piso, sem as juntas; g = onde o sol pode andar."""
    a = arte(caminho)[slice(*linhas)]
    claro = cv2.morphologyEx(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    claro = cv2.GaussianBlur(claro, (0, 0), 2.5)
    onde = cv2.GaussianBlur(cv2.erode(np.maximum.reduce([poligono(a.shape, c) for c in areas]), np.ones((15, 15), np.uint8)), (0, 0), 7)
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
    sol_no_chao("praca_sol", "favores/bg/praca_tarde.png", [(590, 585), (850, 585), (1125, 692), (1536, 706), (1536, 1024), (0, 1024), (0, 842), (235, 798), (310, 742), (440, 708), (550, 640)], linhas=(0, 1024))
    # No auditório a caixa de fala cobre o piso: a mesma luz anda também na parede da janela.
    sol_no_chao("auditorio_sol", "bg/demo_day_auditorio.png", [(715, 645), (1000, 645), (1080, 864), (660, 864)], [(236, 20), (384, 20), (384, 250), (340, 280), (335, 490), (236, 440)])
    vidro_do_compasso()
    mural()
    onibus_tarde()
    terraco_festa()
    sol_da_tarde()
