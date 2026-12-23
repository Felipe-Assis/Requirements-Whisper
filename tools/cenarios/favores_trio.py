"""Peças dos favores de Guto, Danilo e Bento montadas a partir de arte que já existe.

  python tools/cenarios/favores_trio.py [folha dos Joões, arara]

Grava em game/images/favores/objetos: a panela seca de boca para baixo, a plaquinha sem
gravação (o texto é escrito pelo jogo) e o verso com o código. Em game/images/favores/animais:
Pingo deitado com o cadarço azul no lugar da coleira. Em game/images/planos_g2: a calçada de perto.
"""

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
OBJETOS = RAIZ / "game/images/favores/objetos"
ANIMAIS = RAIZ / "game/images/favores/animais"

# Onde a arara do plano aberto aparece no plano da mesa.
MESA = (1199, 234, 1458, 527)


def salvar(im, nome, pasta=OBJETOS):
    im.save(pasta / nome, "WEBP", quality=92, method=6)


def panela():
    im = Image.open(OBJETOS / "jantar_panela_funda.png").convert("RGBA")
    # A faixa lisa do corpo, sem tampa, vira o corpo inteiro: de boca para baixo, o fundo fica em cima.
    faixa = im.crop((380, 520, 1010, 820)).transpose(Image.FLIP_TOP_BOTTOM).resize((796, 520), Image.LANCZOS)
    tela = Image.new("RGBA", (1000, 720), (0, 0, 0, 0))
    forma = Image.new("L", tela.size, 0)
    d = ImageDraw.Draw(forma)
    d.rectangle((102, 90, 898, 590), fill=255)
    d.ellipse((102, 520, 898, 690), fill=255)
    corpo = Image.new("RGBA", tela.size, (150, 138, 129, 255))
    corpo.paste(faixa.convert("RGB"), (102, 90))
    corpo.paste(faixa.crop((0, 420, 796, 520)).convert("RGB"), (102, 600))
    d = ImageDraw.Draw(tela)
    contorno, metal = (72, 62, 56, 255), (158, 147, 139, 255)
    for lado in ((20, 470, 150, 570), (850, 470, 980, 570)):
        d.rounded_rectangle(lado, 40, outline=contorno, width=40)
        d.rounded_rectangle([v + (7 if i < 2 else -7) for i, v in enumerate(lado)], 34, outline=metal, width=26)
    tela.paste(corpo, (0, 0), forma)
    d.line((102, 90, 102, 605), fill=contorno, width=8)
    d.line((898, 90, 898, 605), fill=contorno, width=8)
    d.arc((102, 520, 898, 690), 0, 180, fill=contorno, width=8)
    d.arc((102, 494, 898, 664), 0, 180, fill=(196, 186, 178, 255), width=6)
    d.ellipse((102, 14, 898, 166), fill=(186, 178, 172, 255), outline=contorno, width=8)
    d.ellipse((165, 40, 835, 140), outline=(150, 141, 135, 255), width=5)
    salvar(tela.resize((500, 360), Image.LANCZOS), "panela_secando.webp")


def placa():
    im = Image.open(OBJETOS / "bento_plaquinha_teste.png").convert("RGBA")
    a = np.array(im)
    hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV)
    # O disco, com a argola e sem o cordão azul.
    azul = (hsv[..., 0] > 95) & (hsv[..., 0] < 125) & (hsv[..., 1] > 50)
    a[..., 3] = np.where(azul, 0, a[..., 3])
    disco = Image.fromarray(a).crop((690, 320, 1360, 990))
    m = Image.new("L", disco.size, 0)
    ImageDraw.Draw(m).ellipse((30, 38, 648, 660), fill=255)
    disco.putalpha(Image.fromarray(np.minimum(np.array(m), np.array(disco.getchannel("A")))))
    salvar(disco, "placa_verso.webp")
    b = np.array(disco).astype(np.float32)
    lado = b.shape[0]
    furo = np.zeros((lado, lado), np.uint8)
    cv2.circle(furo, (338, 349), 292, 1, -1)
    cv2.circle(furo, (289, 135), 56, 0, -1)
    codigo = np.zeros((lado, lado), np.uint8)
    cv2.fillPoly(codigo, [np.array([(112, 170), (520, 105), (580, 530), (170, 600)])], 1)
    # Tom geral: média do metal em volta. Textura: o risco diagonal do próprio disco.
    dentro = (b[..., 3] > 250).astype(np.float32)
    fora = dentro * (1 - codigo)
    soma = cv2.GaussianBlur(b[..., :3] * fora[..., None], (0, 0), 70)
    tom = soma / np.maximum(cv2.GaussianBlur(fora, (0, 0), 70), 1e-3)[..., None]
    risco = cv2.filter2D(np.random.default_rng(23).normal(0, 1, (lado, lado)).astype(np.float32), -1,
                         np.fliplr(np.eye(21, dtype=np.float32)) / 21)
    novo = tom + risco[..., None] * 22
    borda = cv2.GaussianBlur(furo.astype(np.float32), (0, 0), 5)[..., None]
    b[..., :3] = b[..., :3] * (1 - borda) + novo * borda
    salvar(Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)), "placa_frente.webp")


def joaos(folha):
    """Separa os dois Joões da folha gerada (docs/evolucao25d/prompts/ext-favores.json)."""
    pasta = RAIZ / "game/images/characters/joaos"
    pasta.mkdir(exist_ok=True)
    im = Image.open(folha).convert("RGBA")
    meio = im.width // 2
    for nome, parte in (("atrasado", im.crop((0, 0, meio, im.height))), ("goleiro", im.crop((meio, 0, im.width, im.height)))):
        corpo = parte.crop(parte.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox())
        corpo.save(pasta / (nome + ".png"), optimize=True)
        if nome == "goleiro":
            a = np.array(corpo)
            hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV)
            verde = (hsv[..., 0] > 28) & (hsv[..., 0] < 50) & (hsv[..., 1] > 70)
            verde = cv2.dilate(cv2.morphologyEx(verde.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8)) > 0
            claro = a[..., :3].max(axis=2, keepdims=True) / 200.0
            a[..., :3] = np.where(verde[..., None], np.clip(claro * np.array([134, 24, 42]), 0, 255), a[..., :3])
            Image.fromarray(a).save(pasta / "goleiro_vinho.png", optimize=True)


def arara(folha):
    """As oito camisas na arara do ateliê, nos dois planos e nas duas luzes."""
    pasta = RAIZ / "game/images/favores/bg/planos"
    nova = Image.open(folha).convert("RGB")
    # Onde o recorte entra em cada plano, em 1920x1080.
    for plano, caixa in (("atelie_livre", (1030, 270, 1430, 670)), ("atelie_mesa", MESA)):
        dia = Image.open(pasta / (plano + ".webp")).convert("RGB")
        e = dia.width / 1920
        x0, y0, x1, y1 = [round(v * e) for v in caixa]
        remendo = np.array(nova.resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
        borda = np.zeros(remendo.shape[:2], np.float32)
        m = round(16 * e)
        borda[m:-m, m:-m] = 1
        borda = cv2.GaussianBlur(borda, (0, 0), m / 2.2)[..., None]
        for luz in ("", "_noite"):
            base = Image.open(pasta / (plano + luz + ".webp")).convert("RGB")
            a = np.array(base).astype(np.float32)
            trecho = a[y0:y1, x0:x1]
            claro = np.array(dia).astype(np.float32)[y0:y1, x0:x1]
            # A mesma luz do fundo: quanto cada região escurece da tarde para a noite.
            ganho = cv2.GaussianBlur(trecho, (0, 0), 30 * e) / np.maximum(cv2.GaussianBlur(claro, (0, 0), 30 * e), 1)
            a[y0:y1, x0:x1] = trecho * (1 - borda) + np.clip(remendo * ganho, 0, 255) * borda
            Image.fromarray(a.astype(np.uint8)).save(pasta / (plano + "_camisas" + luz + ".webp"), quality=92, method=6)


def cadarco():
    im = Image.open(ANIMAIS / "pingo_deitado.png").convert("RGBA")
    a = np.array(im)
    hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV).astype(int)
    area = np.zeros(a.shape[:2], bool)
    area[320:620, 480:720] = True
    coleira = area & (hsv[..., 0] > 65) & (hsv[..., 0] < 115) & (hsv[..., 1] > 45)
    coleira = cv2.dilate(coleira.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    novo = hsv.copy()
    novo[..., 0] = 107
    novo[..., 1] = np.clip(hsv[..., 1] * 0.8, 70, 150)
    novo[..., 2] = np.clip(hsv[..., 2] * 1.55, 0, 235)
    rgb = cv2.cvtColor(novo.astype(np.uint8), cv2.COLOR_HSV2RGB)
    a[..., :3] = np.where(coleira[..., None], rgb, a[..., :3])
    salvar(Image.fromarray(a), "pingo_cadarco.webp", ANIMAIS)


def calcada():
    """Plano baixo da calçada do Centro Pontes, recortado da rua: Pingo perto, o portão ao fundo."""
    planos = RAIZ / "game/images/planos_g2"
    for luz in ("", "_noite"):
        im = Image.open(planos / f"pontes_rua_fundo{luz}.webp").convert("RGB").crop((500, 440, 1500, 1002))
        im = im.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
        salvar(im, f"pontes_calcada_fundo{luz}.webp", planos)


if __name__ == "__main__":
    calcada()
    panela()
    placa()
    cadarco()
    if len(sys.argv) > 1:
        joaos(sys.argv[1])
        arara(sys.argv[2])
