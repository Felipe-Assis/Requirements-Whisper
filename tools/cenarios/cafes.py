"""Monta o plano próximo do café (balcão) e do refeitório (salão aberto).

  python tools/cenarios/cafes.py <staging> [pasta_previas]

<staging> tem as imagens geradas com docs/evolucao25d/prompts/cafes.json. Grava:
- os dois fundos em game/images/bg/profundidade/;
- as camadas de frente em game/images/frente/ (nítida e "_perto", desfocada);
- as poses do balcão em game/images/characters/, já cortadas pela borda do
  tampo e com a sombra de contato, para mostrar com o transform de cada lugar.
As coordenadas estão em pixels da tela 1920x1080.
"""

import os
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, TELA, sem_magenta  # noqa: E402

E = 1920 / 1672.0
# Bordas do balcão, medidas em cafe_limpo: o lado da pia e o lado da janela.
BORDA_CAFE = [(-10, 828), (0, 825), (300, 730), (600, 625), (780, 560), (900, 509), (1020, 459)]
BORDA_JANELA = [(1200, 646), (1260, 661), (1380, 683), (1500, 710), (1620, 741), (1740, 777), (1860, 814), (1930, 838)]

# pose: (arquivo, escala, x, y do canto do quadro gerado na tela, contorno dos braços apoiados)
# O contorno (em pixels do quadro gerado) guarda o que passa por cima do tampo.
LUGAR = {
    "cesar": dict(escala=0.50, em=(265, 142), lado="esq",
                  braco=[(238, 1062), (420, 1068), (600, 1056), (780, 1042), (1024, 1040)]),
    "aline": dict(escala=0.48, em=(275, 118), lado="esq",
                  braco=[(60, 1165), (250, 1172), (520, 1170), (524, 1196), (556, 1206), (558, 1234), (594, 1237), (596, 1250), (1024, 1250)]),
    "lucas": dict(escala=0.50, em=(1222, 72), lado="dir",
                  braco=[(0, 1240), (190, 1240), (400, 1254), (690, 1268), (790, 1262), (1024, 1262)]),
}
POSES = {
    "developer_coding/cafe_neutral": ("cesar_neutral", "cesar"),
    "developer_coding/cafe_serious": ("cesar_serious", "cesar"),
    "developer_coding/cafe_thinking": ("cesar_thinking", "cesar"),
    "developer_quality/cafe_positive": ("aline_positive", "aline"),
    "developer_test/cafe_enthusiastic": ("lucas_enthusiastic", "lucas"),
    "developer_test/cafe_confident": ("lucas_confident", "lucas"),
    "developer_test/cafe_thinking": ("lucas_thinking", "lucas"),
}


def tela(im):
    return im.convert("RGB").resize(TELA, Image.LANCZOS)


def poligono(pontos, desfoque=0.7):
    # Quatro vezes maior: borda inclinada sem degraus.
    m = Image.new("L", (TELA[0] * 4, TELA[1] * 4), 0)
    ImageDraw.Draw(m).polygon([(x * 4, y * 4) for x, y in pontos], fill=255)
    m = m.resize(TELA, Image.LANCZOS)
    return m.filter(ImageFilter.GaussianBlur(desfoque)) if desfoque else m


def limpa(quadro):
    """Zera a cor de pixels quase transparentes (o WebP os guardaria)."""
    saida = Image.new("RGBA", quadro.size, (0, 0, 0, 0))
    saida.paste(quadro, mask=quadro.getchannel("A").point(lambda v: 255 if v > 3 else 0))
    return saida


def grava(im, caminho, **kw):
    caminho = JOGO / caminho
    caminho.parent.mkdir(parents=True, exist_ok=True)
    im.save(caminho, **kw)


def coloca(quadro, peca, escala, em, desfoque=0.0, sombra=None):
    peca = peca.resize((round(peca.width * escala), round(peca.height * escala)), Image.LANCZOS)
    folha = Image.new("RGBA", TELA, (0, 0, 0, 0))
    if sombra:
        # Elipse achatada sob a base, puxada para o lado oposto ao da luz.
        dx, forca = sombra
        alto = max(10, round(peca.width * 0.13))
        base = Image.new("L", TELA, 0)
        x0, y1 = em[0] + peca.width * 0.06, em[1] + peca.height
        ImageDraw.Draw(base).ellipse((x0 + min(0, dx), y1 - alto, x0 + peca.width * 0.88 + max(0, dx), y1 + alto * 0.45), fill=forca)
        folha.paste((52, 28, 16, 255), mask=base.filter(ImageFilter.GaussianBlur(5)))
    x, y = em
    r = peca.crop((max(0, -x), max(0, -y), min(peca.width, TELA[0] - x), min(peca.height, TELA[1] - y)))
    folha.alpha_composite(r, (max(0, x), max(0, y)))
    if desfoque:
        # Cor premultiplicada: a borda desfocada não escurece.
        a = np.asarray(folha).astype(np.float32)
        a[..., :3] *= a[..., 3:] / 255
        a = cv2.GaussianBlur(a, (0, 0), desfoque)
        a[..., :3] /= np.maximum(a[..., 3:], 1) / 255
        folha = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    quadro.alpha_composite(folha)


def sentado(im, lugar):
    """Quadro da tela com a pessoa: corpo cortado pela borda do tampo, braços por cima dele."""
    s, (x, y) = lugar["escala"], lugar["em"]
    quadro = Image.new("RGBA", TELA, (0, 0, 0, 0))
    coloca(quadro, im, s, (x, y))
    braco = [(x + px * s, y + py * s) for px, py in lugar["braco"]]
    # Atrás do balcão: tudo que está acima da borda do tampo naquele lado.
    if lugar["lado"] == "esq":
        atras = BORDA_CAFE + [(1020, -10), (-10, -10)]
    else:
        atras = BORDA_JANELA + [(1930, -10), (1200, -10)]
    sobre = braco + [(braco[-1][0], -10), (braco[0][0], -10)]
    mascara = ImageChops.lighter(poligono(atras), poligono(sobre))
    alfa = ImageChops.multiply(quadro.getchannel("A"), mascara)
    quadro.putalpha(alfa)
    # Sombra de contato: a silhueta escorregada para baixo, só sobre o tampo.
    tampo = ImageChops.invert(poligono(atras, 1.5))
    sombra = Image.new("L", TELA, 0)
    for dy, forca, d in ((7, 0.55, 3), (22, 0.32, 11)):
        m = ImageChops.offset(alfa, 6 if lugar["lado"] == "dir" else 10, dy)
        m.paste(0, (0, 0, TELA[0], dy))
        m = m.filter(ImageFilter.GaussianBlur(d)).point(lambda v, f=forca: int(v * f))
        sombra = ImageChops.lighter(sombra, m)
    sombra = ImageChops.multiply(sombra, tampo)
    fundo = Image.new("RGBA", TELA, (58, 28, 14, 0))
    fundo.putalpha(sombra)
    fundo.alpha_composite(quadro)
    return limpa(fundo)


def cafe(st, previas):
    fundo = tela(Image.open(st / "cafe_limpo/out.png"))
    grava(fundo.resize((1672, 941), Image.LANCZOS), "images/bg/profundidade/empresa_cafe_tarde_balcao.webp", quality=92, method=6)
    folha = sem_magenta(Image.open(st / "frente_cafe/out.png"))
    # A folha do vaso ao lado invade a faixa do moedor.
    moedor = folha.crop((10, 95, 440, 960))
    moedor.paste((0, 0, 0, 0), (391, 155, 430, 380))
    bule, acucar = folha.crop((910, 190, 1260, 552)), folha.crop((1265, 280, 1520, 556))
    pao = folha.crop((1125, 670, 1515, 900))
    # Na mesa, à frente das pessoas.
    mesa = Image.new("RGBA", TELA, (0, 0, 0, 0))
    coloca(mesa, bule, 0.44, (930, 408), sombra=(-34, 130))
    coloca(mesa, acucar, 0.36, (1072, 492), sombra=(-20, 130))
    coloca(mesa, pao, 0.50, (842, 518), sombra=(-22, 130))
    grava(limpa(mesa), "images/frente/empresa_cafe_balcao.webp", quality=92, method=6)
    perto = Image.new("RGBA", TELA, (0, 0, 0, 0))
    coloca(perto, moedor, 1.02, (-150, 250), desfoque=6)
    grava(limpa(perto), "images/frente/empresa_cafe_balcao_perto.webp", quality=88, method=6)

    quadros = {}
    for destino, (origem, lugar) in POSES.items():
        im = sem_magenta(Image.open(st / origem / "out.png"))
        q = sentado(im, LUGAR[lugar])
        quadros[destino] = q
    # Vinícius em pé do lado da pia, atrás do balcão.
    vini = Image.new("RGBA", TELA, (0, 0, 0, 0))
    coloca(vini, sem_magenta(Image.open(st / "vini_positive/out.png")), 0.40, (560, 120))
    vini.putalpha(ImageChops.multiply(vini.getchannel("A"), poligono(BORDA_CAFE + [(1020, -10), (-10, -10)])))
    quadros["developer_ai/cafe_positive"] = limpa(vini)
    for destino, q in quadros.items():
        grava(q, f"images/characters/{destino}.png")
        print(destino, q.getbbox())
    if previas:
        def monta(nome, *quem):
            t = fundo.convert("RGBA")
            for q in quem:
                t.alpha_composite(quadros[q])
            t.alpha_composite(limpa(mesa))
            t.alpha_composite(limpa(perto))
            ImageDraw.Draw(t).line((0, 648, 1920, 648), fill=(255, 0, 0, 255))
            t.convert("RGB").save(previas / f"{nome}.png")
        monta("cafe1", "developer_coding/cafe_neutral", "developer_test/cafe_enthusiastic")
        monta("cafe2", "developer_ai/cafe_positive", "developer_coding/cafe_thinking", "developer_test/cafe_confident")
        monta("cafe3", "developer_ai/cafe_positive", "developer_quality/cafe_positive", "developer_test/cafe_enthusiastic")


def refeitorio(st, previas):
    """Plano próximo, sem móvel na frente: só o canteiro da janela, à esquerda."""
    fundo = Image.open(st / "ref_aberto/out.png").convert("RGB").resize((1672, 941), Image.LANCZOS)
    d = ImageDraw.Draw(fundo)
    # O relógio que a cena manda conferir e o bilhete da placa, iguais aos do plano aberto.
    sdk = os.environ.get("RENPY_SDK", "C:/Program Files (x86)/renpy-8.5.3-sdk")
    fonte = ImageFont.truetype(sdk + "/renpy/common/DejaVuSans.ttf", 17)
    d.text((1083, 240), "12:58", font=fonte, fill=(222, 232, 236), anchor="mm")
    d.polygon([(1484, 212), (1512, 215), (1509, 236), (1481, 233)], fill=(244, 209, 84))
    grava(fundo, "images/bg/profundidade/refeitorio_tarde_perto.webp", quality=92, method=6)

    planta = sem_magenta(Image.open(st / "frente_ref/out.png")).crop((405, 10, 915, 1000))
    lado = Image.new("RGBA", TELA, (0, 0, 0, 0))
    coloca(lado, planta, 1.25, (-420, 240), desfoque=9)
    grava(limpa(lado), "images/frente/refeitorio_planta.webp", quality=88, method=6)

    alvo = sem_magenta(Image.open(st / "aline_bandeja/out.png"))
    alvo = alvo.crop(alvo.getbbox())
    alvo = alvo.resize((round(alvo.width * 0.62), round(alvo.height * 0.62)), Image.LANCZOS)
    grava(limpa(alvo), "images/characters/developer_quality/refeitorio_bandeja.png")


def main(st, previas=None):
    st = Path(st)
    previas = Path(previas) if previas else None
    if previas:
        previas.mkdir(parents=True, exist_ok=True)
    cafe(st, previas)
    refeitorio(st, previas)


if __name__ == "__main__":
    main(*sys.argv[1:])
