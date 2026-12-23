"""Monta os planos das cenas internas dos favores (docs/evolucao25d/g3.md).

  python tools/cenarios/internas_g3.py <staging> [parte ...]

<staging>/<id>/out.png são as imagens geradas com docs/evolucao25d/prompts/g3.json. Sem partes, refaz tudo.
Pessoas e móvel saem do mesmo quadro (<id>-recorte): o contorno do tampo, em pixels da imagem gerada, separa
os dois sem emenda. Os balcões da galeria e da academia saem do próprio fundo que o jogo já usa.
"""

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from planos import sem_magenta  # noqa: E402

JOGO = Path(__file__).resolve().parents[2] / "game"
PLANOS = JOGO / "images/planos/g3"
GENTE = JOGO / "images/characters"
TELA = (1920, 1080)


def sem_fundo(im):
    """sem_magenta sem a poeira quase invisível que sobra longe do desenho e engana quem mede a figura."""
    p = np.asarray(sem_magenta(im)).copy()
    perto = cv2.dilate((p[..., 3] > 200).astype(np.uint8), np.ones((9, 9), np.uint8))
    p[perto == 0] = 0
    return Image.fromarray(p, "RGBA")


def abre(staging, tid):
    return Image.open(staging / tid / "out.png")


def grava(im, caminho):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    im.save(caminho, **({"quality": 92, "method": 6} if caminho.suffix == ".webp" else {}))
    print(caminho.relative_to(JOGO).as_posix(), im.size, caminho.stat().st_size // 1024, "KB")


def enquadra(im, amplia=1.0, x=0.5, y=0.5):
    """Leva o quadro gerado à tela. amplia > 1 corta as bordas; x e y dizem de que lado."""
    e = max(TELA[0] / im.width, TELA[1] / im.height) * amplia
    im = im.resize((round(im.width * e), round(im.height * e)), Image.LANCZOS)
    esq, topo = round((im.width - TELA[0]) * x), round((im.height - TELA[1]) * y)
    return im.crop((esq, topo, esq + TELA[0], topo + TELA[1]))


def mascara(tamanho, poligono, folga=0):
    """Contorno com borda suave. folga aumenta (ou, negativa, diminui) a área em pixels."""
    m = Image.new("L", (tamanho[0] * 2, tamanho[1] * 2))
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in poligono], fill=255)
    m = np.asarray(m.resize(tamanho, Image.LANCZOS)).astype(np.float32) / 255
    if folga:
        disco = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (abs(folga) * 2 + 1,) * 2)
        m = (cv2.dilate if folga > 0 else cv2.erode)(m, disco)
    return m


def com_alfa(im, m):
    saida = np.asarray(im.convert("RGBA")).copy()
    saida[..., 3] = np.round(saida[..., 3] * m).astype(np.uint8)
    # Restos soltos do recorte (fiapos entre o braço e o tampo) não ficam.
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats((saida[..., 3] > 20).astype(np.uint8))
    for i in range(1, n):
        if dados[i, cv2.CC_STAT_AREA] < 500:
            saida[rotulos == i] = 0
    saida[saida[..., 3] < 6] = 0
    return Image.fromarray(saida, "RGBA")


def sprite(quadro, x, y, zoom=1.0):
    """Recorta 1024x1536 a partir de (x, y) da tela, para mostrar com esse zoom."""
    lado = (round(1024 * zoom), round(1536 * zoom))
    im = quadro.crop((x, y, x + lado[0], y + lado[1]))
    return im if im.size == (1024, 1536) else im.resize((1024, 1536), Image.LANCZOS)


def mesa_e_gente(im, tampo, pessoas, **quadro):
    """tampo: contorno do móvel e do que está sobre ele. pessoas: {nome: (x inicial, x final)}."""
    recorte = sem_fundo(im)
    dentro = mascara(im.size, tampo)
    # O contorno do tampo passa um pouco por fora do polígono. Onde não há braço, esse fio é do móvel, e não da
    # pessoa: a abertura vertical separa o que é fino (fio) do que é alto (corpo, cadeira).
    fora = (np.asarray(recorte)[..., 3] / 255.0 * (1 - dentro)).astype(np.float32)
    corpo = cv2.morphologyEx(fora, cv2.MORPH_OPEN, np.ones((15, 1), np.uint8))
    fio = (mascara(im.size, tampo, 12) > 0.5) & (corpo < 0.3)
    dentro = np.where(fio, 1, dentro)
    # O móvel avança dois pixels por baixo de quem se apoia nele: a borda não deixa ver o fundo.
    movel = enquadra(com_alfa(recorte, np.maximum(mascara(im.size, tampo, 2), fio)), **quadro)
    gente = {}
    for nome, (de, ate) in pessoas.items():
        coluna = np.zeros((im.height, im.width), np.float32)
        coluna[:, de:ate] = 1
        gente[nome] = enquadra(com_alfa(recorte, (1 - dentro) * coluna), **quadro)
    return movel, gente


def jantar(st):
    grava(enquadra(abre(st, "jt-fundo").convert("RGB")), PLANOS / "cozinha_mesa_fundo.webp")
    a = lambda x, y: (x / 1.8, y / 1.8 + 330)
    b = lambda x, y: (x / 1.8 + 700, y / 1.8 + 330)
    tampo = [a(-9, 575), a(60, 558), a(240, 522), a(330, 503), a(400, 490), a(470, 466), a(520, 446), a(583, 432),
             a(584, 422), a(610, 402), a(680, 386), a(740, 379), a(800, 377), a(905, 383), a(915, 350), a(1022, 325),
             a(1016, 250), a(1085, 238), a(1155, 250), a(1140, 318), a(1190, 308), a(1285, 308), a(1330, 292),
             a(1450, 284), a(1560, 287), a(1640, 301), a(1688, 305), a(1678, 190), a(1735, 179), a(1797, 190),
             b(525, 303), b(770, 318), b(775, 330), b(850, 321), b(920, 317), b(1000, 320), b(1080, 335), b(1100, 347),
             b(1189, 352), b(1181, 250), b(1250, 239), b(1318, 250), b(1308, 368), b(1340, 370), b(1398, 408),
             b(1440, 440), b(1565, 558), (1680, 740), (1680, 950), (-5, 950)]
    mesa, gente = mesa_e_gente(abre(st, "jt-recorte"), tampo, {"lia": (0, 562), "colega": (562, 1055), "guto": (1055, 1672)})
    grava(mesa, PLANOS / "cozinha_mesa_meio.webp")
    # À noite só mudam o ambiente e a luz do tampo; as pessoas são as mesmas.
    grava(enquadra(abre(st, "jt-fundo-noite").convert("RGB")), PLANOS / "cozinha_mesa_fundo_noite.webp")
    grava(mesa_e_gente(abre(st, "jt-mesa-noite"), tampo, {})[0], PLANOS / "cozinha_mesa_meio_noite.webp")
    grava(sprite(gente["lia"], -190, 20), GENTE / "favor_lia/mesa.png")
    grava(sprite(gente["colega"], 400, 110), GENTE / "amigo/mesa.png")
    grava(sprite(gente["guto"], 980, 90), GENTE / "favor_guto/mesa.png")
    comida = sem_fundo(abre(st, "jt-comida"))
    for nome, (de, ate) in {"jantar_travessa_arroz": (0, 760), "jantar_cesta_pao_fruta": (760, 1536)}.items():
        parte = comida.crop((de, 0, ate, comida.height))
        parte = com_alfa(parte, 1.0)
        parte = parte.crop(parte.getchannel("A").getbbox())
        grava(parte.resize((480, round(parte.height * 480 / parte.width)), Image.LANCZOS),
              JOGO / "images/favores/objetos" / (nome + ".png"))


def noite(im):
    """O mesmo escurecimento dos fundos noturnos (TintMatrix "#aab8ff" sobre BrightnessMatrix -0.12)."""
    p = np.asarray(im.convert("RGBA")).astype(np.float32)
    p[..., :3] = np.clip(p[..., :3] - 0.12 * 255, 0, 255) * np.array([0xaa, 0xb8, 0xff]) / 255
    return Image.fromarray(p.round().astype(np.uint8), "RGBA")


def balcao(fundo, contorno, destino, com_noite=True, **quadro):
    """Recorta o balcão do fundo que o jogo já usa, na cor do dia e na da noite."""
    im = Image.open(JOGO / "images/favores/bg" / fundo).convert("RGBA")
    peca = enquadra(com_alfa(im, mascara(im.size, contorno)), **quadro)
    grava(peca, PLANOS / (destino + ".webp"))
    if com_noite:
        grava(noite(peca), PLANOS / (destino + "_noite.webp"))


def cineclube(st):
    grava(enquadra(abre(st, "cn-plateia").convert("RGB")), PLANOS / "cine_plateia_fundo.webp")
    grava(enquadra(abre(st, "cn-cabine").convert("RGB")), PLANOS / "cine_cabine_fundo.webp")
    grava(sem_fundo(abre(st, "cn-ademar")), GENTE / "favor_ademar/poltrona.png")


def portfolio(st):
    # Um pouco ampliado e preso embaixo: a dobra da folha sobe para fora da caixa de fala.
    grava(enquadra(abre(st, "nr-fundo").convert("RGB"), 1.07, y=1), PLANOS / "galeria_artistas_fundo.webp")
    # Os lápis são violeta de verdade: a limpeza do magenta os deixaria cinza.
    original = np.asarray(abre(st, "nr-recorte").convert("RGB"))
    recorte = np.asarray(sem_fundo(abre(st, "nr-recorte"))).copy()
    lapis = np.zeros(recorte.shape[:2], bool)
    lapis[415:545, 40:175] = True
    lapis &= recorte[..., 3] == 255
    recorte[lapis, :3] = original[lapis]
    grava(enquadra(Image.fromarray(recorte, "RGBA"), 1.07, y=1), GENTE / "nara/mesa.png")
    grava(sem_fundo(abre(st, "nr-banca")), JOGO / "images/favores/objetos/nara_banca.png")
    folhas_da_vitrine()


def folhas_da_vitrine():
    """A folha pendurada na banca, no retorno: a janela às seis no lugar da arara. Mesmo quadro da banca, para
    encaixar por cima: uma impressão (tema) ou as duas tentativas, a segunda torta (processo)."""
    obra = Image.open(JOGO / "images/favores/artefatos/nara_obra_janela.png").convert("RGB")
    papel = np.asarray(obra.crop((900, 110, 1500, 260)).resize((470, 118))).astype(float)
    papel = np.vstack([papel, papel[::-1]] * 2)[:340, :460]
    motivo = np.asarray(obra.crop((120, 125, 1420, 875))).astype(float)
    tinta = Image.fromarray(np.clip(motivo / np.median(motivo, axis=(0, 1)) * 255, 0, 255).astype("uint8"))
    # Por dentro do contorno, sem tocar nos prendedores, no pincel nem na dobra da ponta.
    contorno = [(252, 102), (700, 100), (700, 350), (650, 352), (634, 390), (600, 412), (326, 425), (300, 402), (284, 428), (252, 429)]
    mascara = Image.new("L", (1536, 1024), 0)
    ImageDraw.Draw(mascara).polygon(contorno, fill=255)
    for nome, impressoes in (("tema", ((400, 0, 275, 140),)), ("processo", ((222, 0, 262, 175), (212, -7, 478, 165)))):
        folha = np.ones((1024, 1536, 3)) * 255.0
        folha[98:98 + papel.shape[0], 246:246 + papel.shape[1]] = papel * (np.array([254, 228, 199]) / papel.mean(axis=(0, 1)))
        for largura, giro, x, y in impressoes:
            copia = tinta.resize((largura, largura * tinta.height // tinta.width), Image.LANCZOS)
            copia = copia.rotate(giro, expand=True, fillcolor=(255, 255, 255), resample=Image.BICUBIC)
            a, l = copia.height, copia.width
            folha[y:y + a, x:x + l] *= np.asarray(copia) / 255.0
        saida = Image.fromarray(np.clip(folha, 0, 255).astype("uint8")).convert("RGBA")
        saida.putalpha(mascara.filter(ImageFilter.GaussianBlur(1)))
        grava(saida, JOGO / ("images/favores/objetos/nara_folha_%s.png" % nome))


def catalogo(st):
    # O telefone pintado no canto do balcão sai do quadro: nesta cena o fone está com Sérgio.
    quadro = {"amplia": 1.18, "x": 1, "y": 1}
    fundo = Image.open(JOGO / "images/favores/bg/galeria_balcao_tarde.png").convert("RGB")
    balcao("galeria_balcao_tarde.png", [(-5, 748), (62, 710), (205, 705), (1423, 705), (1541, 760), (1541, 1030), (-5, 1030)],
           "galeria_balcao_meio", **quadro)
    # Com a câmera, o balcão desce mais que o fundo: a parede continua por trás dele, espelhada, senão o tampo aparece em dobro.
    tela = np.asarray(enquadra(fundo, **quadro)).copy()
    tampo = np.asarray(Image.open(PLANOS / "galeria_balcao_meio.webp"))[..., 3].argmax(axis=0) - 5
    for x, y in enumerate(tampo):
        tela[y:y + 70, x] = tela[y - 70:y, x][::-1]
    grava(Image.fromarray(tela), PLANOS / "galeria_balcao_fundo.webp")
    grava(sem_fundo(abre(st, "sg-telefone")), GENTE / "sergio/telefone.png")
    grava(enquadra(abre(st, "sg-fundo").convert("RGB")), PLANOS / "galeria_oficina_fundo.webp")
    grava(enquadra(sem_fundo(abre(st, "sg-recorte"))), GENTE / "sergio/bancada.png")


def academia(st):
    contorno = [(-5, 583), (25, 580), (46, 583), (53, 586), (181, 564), (294, 542), (344, 530), (456, 506), (578, 511),
                (581, 527), (571, 536), (571, 731), (550, 748), (437, 832), (350, 907), (250, 957), (112, 985), (112, 1030), (-5, 1030)]
    # O jogo prende estes fundos embaixo da tela.
    balcao("academia_recepcao_manha.png", contorno, "academia_balcao_manha", com_noite=False, y=1)
    balcao("academia_recepcao_tarde.png", contorno, "academia_balcao_tarde", y=1)
    # Só da cintura para cima: ele fica atrás do balcão, e as pernas apareceriam por baixo do tampo.
    mural = np.asarray(sem_fundo(abre(st, "ac-mural"))).copy()
    mural[900:] = 0
    grava(Image.fromarray(mural, "RGBA"), GENTE / "malu/mural.png")
    grava(sem_fundo(abre(st, "ac-grupo")), PLANOS / "academia_grupo.webp")


def voluntariado(st):
    grava(enquadra(abre(st, "al-fundo").convert("RGB")), PLANOS / "pontes_fazer_fundo.webp")
    grava(enquadra(abre(st, "al-fundo-noite").convert("RGB")), PLANOS / "pontes_fazer_fundo_noite.webp")
    grava(enquadra(sem_fundo(abre(st, "al-recorte"))), GENTE / "aline/caderno.png")
    grava(sem_fundo(abre(st, "al-faixa")), GENTE / "aline/faixa.png")
    # A folhagem do refeitório, espelhada para o lado da porta.
    folhas = ImageOps.mirror(Image.open(JOGO / "images/frente/refeitorio_planta.webp").convert("RGBA"))
    grava(folhas, PLANOS / "pontes_fazer_frente.webp")
    grava(noite(folhas), PLANOS / "pontes_fazer_frente_noite.webp")


def plateia(st):
    """Público de costas no traço do elenco. Só a faixa das pessoas muda: a tela onde o filme é projetado fica no lugar."""
    for luz in ("acesa", "projecao", "escura"):
        sala = Image.open(JOGO / f"images/favores/bg/cine_sala_{luz}.png").convert("RGB")
        faixa = Image.new("L", sala.size, 0)
        ImageDraw.Draw(faixa).polygon([(150, 540), (1200, 540), (1200, 640), (1175, 790), (150, 790)], fill=255)
        sala = Image.composite(abre(st, "pl-" + luz).convert("RGB"), sala, faixa.filter(ImageFilter.GaussianBlur(4)))
        sala.save(JOGO / f"images/favores/bg/cine_sala_{luz}_publico.png", optimize=True)


PARTES = {f.__name__: f for f in (jantar, cineclube, plateia, portfolio, catalogo, academia, voluntariado)}


if __name__ == "__main__":
    for parte in sys.argv[2:] or PARTES:
        PARTES[parte](Path(sys.argv[1]))
