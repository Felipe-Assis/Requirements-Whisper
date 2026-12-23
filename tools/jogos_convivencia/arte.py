"""Grava no jogo a arte dos jogos "O tapa certo", "Só a lanterna" e "Todo mundo de olho aberto".

  python tools/jogos_convivencia/arte.py <staging> [poses] [sala] [maquina] [objetos] [sons]

<staging>/<nome>/out.png vem de tools/arte/gerar_codex.py; os pedidos estão em
docs/evolucao25d/prompts/jogos-convivencia.json. Sem partes, grava tudo.
"""

import math
import sys
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools/cenarios"))
from g1 import luz, recorta_pose, salva, tela  # noqa: E402
from joice import so_a_figura  # noqa: E402

IMAGENS = RAIZ / "game/images"
SALA = IMAGENS / "evolucao/joice/planos"
DESTINO = IMAGENS / "evolucao/convivencia"

POSES = {
    "sofa-desenha": "joice/desenha_neutral.png",
    "kaua-anota2": "co_dev/anota.png",
    "ingrid-foto": "co_qualidade/foto.png",
    "kaua-corre": "co_dev/corrida.png",
    "vini-corre": "st_ceo/corrida.png",
    "joseph-corre": "developer_coding/corrida.png",
}
# Vidros da janela em cada plano da sala, na tela de 1920x1080, sem a moldura.
VIDROS = {"casa": ((760, 122, 890, 436), (914, 122, 1144, 436)), "sofa": ((1190, 0, 1518, 222), (1556, 0, 1920, 222))}


def poses(st):
    for nome, destino in POSES.items():
        if (st / nome / "out.png").exists():
            salva(so_a_figura(recorta_pose(st / nome / "out.png")), IMAGENS / "characters" / destino)


def cidade_apagada(im, vidros):
    """Tira o brilho das janelas das casas: a luz acabou no morro inteiro, não só na sala."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    for x0, y0, x1, y1 in vidros:
        v = a[y0:y1, x0:x1]
        quente = np.clip((v[..., 0] - v[..., 2] + 6) / 40, 0, 1) * np.clip((v.max(axis=2) - 45) / 40, 0, 1)
        quente *= np.clip((v[..., 0] - v[..., 1]) / 12, 0, 1)  # a planta na frente do vidro é verde
        quente = cv2.GaussianBlur(cv2.dilate(quente, np.ones((5, 5))), (0, 0), 2.0)[..., None]
        a[y0:y1, x0:x1] = v * (1 - quente) + np.array([24, 34, 58]) * quente
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def assento(im):
    """A sombra de quem senta no sofá, igual à do plano da chuva (tools/cenarios/joice.py)."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    for x, y, rx, ry in ((665, 572, 130, 26), (782, 628, 92, 18)):
        a *= 1 - .42 * np.exp(-(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2) ** 2)[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def sala(st):
    casa = tela(st / "casa_chuva_noite/out.png").convert("RGB")
    sofa = tela(st / "sofa_chuva_noite/out.png").convert("RGB")
    salva(casa, SALA / "casa_chuva_noite.webp")
    salva(assento(sofa), SALA / "sofa_chuva_noite.webp")
    salva(assento(tela(st / "sofa_vela/out.png")), SALA / "sofa_vela.webp")
    salva(tela(st / "casa_vela/out.png").convert("RGB"), SALA / "casa_vela.webp")
    salva(luz(assento(cidade_apagada(sofa, VIDROS["sofa"])), (.20, .25, .42)).convert("RGB"), SALA / "sofa_apagao.webp")
    # O que a lanterna do celular mostra: a sala sem lâmpada, em luz branca.
    salva(luz(cidade_apagada(casa, VIDROS["casa"]), (.94, 1.0, 1.10)).convert("RGB"), DESTINO / "sala_lanterna.webp")
    # O escuro em volta do facho: quatro vezes menor que na tela, com o furo no centro.
    w, h = 960, 540
    yy, xx = np.mgrid[:h, :w]
    d = np.hypot(xx - w / 2 + .5, yy - h / 2 + .5)
    alfa = np.interp(d, [0, 30, 52, 74], [0, 18, 120, 240])
    breu = np.dstack([np.full((h, w), v, np.float32) for v in (5, 8, 20)] + [alfa]).astype(np.uint8)
    salva(Image.fromarray(breu, "RGBA"), DESTINO / "breu.webp")


def maquina(st):
    im = Image.open(st / "maquina/out.png").convert("RGB")
    cx, cy, r = im.width * .5295, im.height * .284, im.width * .076
    # O mostrador: escala, faixa verde e o centro do ponteiro.
    k = 4
    disco = Image.new("RGBA", (int(2 * r * k),) * 2)
    d = ImageDraw.Draw(disco)
    c = r * k
    d.arc([c * .16, c * .16, c * 1.84, c * 1.84], -90 - 15, -90 + 55, fill="#2f8f57", width=int(c * .13))
    d.arc([c * .16, c * .16, c * 1.84, c * 1.84], -90 + 62, -90 + 120, fill="#b8432f", width=int(c * .13))
    for g in range(-120, 121, 20):
        a = math.radians(g - 90)
        p = .80 if g % 60 == 0 else .88
        d.line([c + math.cos(a) * c * p, c + math.sin(a) * c * p, c + math.cos(a) * c * .98, c + math.sin(a) * c * .98], fill="#3a3f42", width=int(c * .025))
    disco = disco.resize((int(2 * r),) * 2, Image.LANCZOS)
    im.paste(disco, (int(cx - r), int(cy - r)), disco)
    salva(im.resize((1215, 810), Image.LANCZOS), DESTINO / "maquina.webp")
    lado = 200
    p = Image.new("RGBA", (lado * k, lado * k))
    d = ImageDraw.Draw(p)
    m = lado * k / 2
    d.polygon([(m - 14, m + 50), (m + 14, m + 50), (m + 4, m - m * .80), (m - 4, m - m * .80)], fill="#8c1f16")
    d.ellipse([m - 30, m - 30, m + 30, m + 30], fill="#2c3033")
    salva(p.resize((lado, lado), Image.LANCZOS), DESTINO / "ponteiro.webp")
    for nome, cor in (("vermelha", (255, 74, 48)), ("verde", (92, 230, 130))):
        yy, xx = np.mgrid[:120, :120]
        dist = np.hypot(xx - 59.5, yy - 59.5)
        a = np.where(dist < 15, 235, 150 * np.exp(-((dist - 15) / 17) ** 2))
        cor = np.array(cor) + (np.clip(1 - dist / 12, 0, 1) * 90)[..., None]
        salva(Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype(np.uint8), "RGBA"), DESTINO / ("luz_%s.webp" % nome))
    # O contato dos pés com o chão, na foto da equipe.
    sombra = Image.new("L", (400, 80))
    ImageDraw.Draw(sombra).ellipse([40, 22, 360, 58], fill=150)
    preto = Image.new("RGBA", sombra.size, "#0c0a10")
    preto.putalpha(sombra.filter(ImageFilter.GaussianBlur(9)))
    salva(preto, DESTINO / "sombra_pe.webp")
    # Vapor: três sopros sobrepostos.
    v = Image.new("L", (220, 260))
    d = ImageDraw.Draw(v)
    for x, y, r, t in ((110, 200, 34, 150), (84, 140, 46, 120), (134, 88, 52, 90), (100, 44, 34, 60)):
        s = Image.new("L", v.size)
        ImageDraw.Draw(s).ellipse([x - r, y - r, x + r, y + r], fill=t)
        v = Image.fromarray(np.maximum(np.asarray(v), np.asarray(s)))
    branco = Image.new("RGBA", v.size, "#ffffff")
    branco.putalpha(v.filter(ImageFilter.GaussianBlur(14)))
    salva(branco, DESTINO / "vapor.webp")


def sem_verde(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    excesso = g - np.maximum(r, b)
    alfa = np.clip((190 - excesso) / 150, 0, 1)
    limpo = (a - (1 - alfa[..., None]) * np.array([0, 255, 0])) / np.maximum(alfa, .05)[..., None]
    # A lombada e a pele não têm verde acima do vermelho: o que sobrar é reflexo do fundo.
    borda = cv2.distanceTransform((alfa > .9).astype(np.uint8), cv2.DIST_L2, 5) < 8
    teto = np.maximum(limpo[..., 0], limpo[..., 2])
    limpo[..., 1] = np.where(borda, np.minimum(limpo[..., 1], teto), limpo[..., 1])
    return Image.fromarray(np.dstack([limpo.clip(0, 255), alfa * 255]).astype(np.uint8), "RGBA")


def objetos(st):
    folha = sem_verde(Image.open(st / "miudos/out.png"))
    m = folha.width // 2
    for nome, x, y in (("vela", 0, 0), ("fosforo", 1, 0), ("caderno", 0, 1), ("mao", 1, 1)):
        q = folha.crop((x * m, y * m, (x + 1) * m, (y + 1) * m))
        q = q.crop(q.getchannel("A").point(lambda v: 255 * (v > 60)).getbbox())
        q.thumbnail((320, 320), Image.LANCZOS)
        if nome == "vela":
            # A mesma vela da mesinha (sofa_vela), apagada: o que vai do bolso para a mesa não muda de pires.
            q = recorta_pose(st / "vela-bolso/out.png")
            q = q.crop(q.getchannel("A").point(lambda v: 255 * (v > 60)).getbbox())
            q.thumbnail((320, 320), Image.LANCZOS)
        salva(q, DESTINO / (nome + ".webp"))
        if nome == "caderno":
            # Caído no tapete: deitado, achatado pelo ângulo da sala e com sombra de contato.
            d = q.rotate(82, expand=True, resample=Image.BICUBIC)
            d = d.resize((300, 112), Image.LANCZOS)
            chao = Image.new("RGBA", (340, 176))
            sombra = Image.new("L", chao.size)
            ImageDraw.Draw(sombra).ellipse((14, 62, 326, 142), fill=150)
            chao.putalpha(sombra.filter(ImageFilter.GaussianBlur(9)))
            chao.alpha_composite(d, (20, 14))
            salva(chao, DESTINO / "caderno_chao.webp")
    salva(Image.open(st / "desenho/out.png").convert("RGB").resize((1120, 840), Image.LANCZOS), DESTINO / "desenho_joice.webp")


def sons(st):
    """Batida na lata, chiado e fósforo riscado: sintetizados aqui, sem gravação de terceiros."""
    hz, acaso = 44100, np.random.default_rng(7)

    def ruido(seg, grave, agudo):
        """Ruído só entre duas frequências."""
        f = np.fft.rfft(acaso.normal(size=int(hz * seg)))
        q = np.fft.rfftfreq(int(hz * seg), 1 / hz)
        return np.fft.irfft(f * ((q > grave) & (q < agudo)), int(hz * seg))

    def grava(nome, onda, pico):
        onda = onda / np.abs(onda).max() * pico
        onda[-400:] *= np.linspace(1, 0, 400)
        with wave.open(str(RAIZ / "game/audio/local/sfx" / (nome + ".wav")), "wb") as w:
            w.setparams((1, 2, hz, 0, "NONE", ""))
            w.writeframes((onda * 32767).astype("<i2").tobytes())

    t = np.arange(int(hz * .42)) / hz
    lata = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in
               ((142, 1.0, 26), (287, .7, 20), (431, .45, 17), (698, .3, 22), (1130, .16, 30), (1745, .08, 38)))
    grava("tapa_lata", lata + ruido(.42, 200, 3500) * np.exp(-t * 90) * 1.6, .8)
    t = np.arange(int(hz * .9)) / hz
    grava("chiado_vapor", ruido(.9, 2600, 9000) * np.minimum(t / .06, 1) * np.exp(-t * 3.2), .34)
    t = np.arange(int(hz * .8)) / hz
    risco = ruido(.8, 1500, 7000) * np.exp(-((t - .10) / .06) ** 2)
    chama = ruido(.8, 250, 2600) * np.clip((t - .14) / .05, 0, 1) * np.exp(-np.clip(t - .19, 0, None) * 6)
    grava("fosforo_risca", risco + chama * 1.4, .6)


if __name__ == "__main__":
    staging, partes = Path(sys.argv[1]), sys.argv[2:]
    for f in (poses, sala, maquina, objetos, sons):
        if not partes or f.__name__ in partes:
            f(staging)
