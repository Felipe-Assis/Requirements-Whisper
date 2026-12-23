"""Grava no jogo a arte gerada do campus e de Joice: poses sem magenta e planos no tamanho da tela.

  python tools/cenarios/g1.py <staging> [nome ...]

Cada nome é uma pasta de <staging> com out.png. Os pedidos estão em
docs/evolucao25d/prompts/g1.json. Sem nomes, refaz tudo o que houver.
"""

import math
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from planos import JOGO, TELA, sem_magenta  # noqa: E402

IMAGENS = JOGO / "images"
CAMPUS = IMAGENS / "evolucao/campus/planos"

POSES = {
    "helena-quadro": "characters/helena/quadro_neutral.png",
    "helena-mesa": "characters/helena/folhas_neutral.png",
    "helena-caixa": "characters/helena/caixa_neutral.png",
    "joice-mural": "characters/joice/mural_neutral.png",
    "joice-celular": "characters/joice/celular_neutral.png",
    "joice-banco": "characters/joice/banco_neutral.png",
    "joice-cafe": "characters/joice/cafe_neutral.png",
    "joice-tapete": "characters/joice/tapete_neutral.png",
    "joice-sofa": "characters/joice/sofa_neutral.png",
    "nina-cadeira": "characters/favor_nina/cadeira_neutral.png",
    "colega": "characters/colega_optativa/neutral.png",
}


def recorta_pose(arquivo):
    """sem_magenta tira o reflexo roxo até 18 px da borda e mancha tecido vinho. Aqui a cor
    do desenho volta a partir de 4 px para dentro."""
    original = Image.open(arquivo).convert("RGB")
    pose = np.array(sem_magenta(original))
    dentro = cv2.distanceTransform((pose[..., 3] > 230).astype(np.uint8), cv2.DIST_L2, 5) > 4
    pose[dentro, :3] = np.asarray(original)[dentro]
    return Image.fromarray(pose, "RGBA")


def salva(im, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, **({"quality": 92, "method": 6} if destino.suffix == ".webp" else {"optimize": True}))
    print(destino.relative_to(JOGO), im.size, destino.stat().st_size // 1024, "KB")


def luz(im, cor, foco=None, ganho=0.0):
    """Tinge a arte do dia para a noite; "foco" (x, y, rx, ry) é a poça de luz da luminária."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    c = a[..., :3] * np.array(cor)
    if foco:
        yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
        x, y, rx, ry = foco
        g = np.exp(-(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2))
        c *= 1 + ganho * g[..., None] * np.array([1.0, 0.86, 0.66])
    a[..., :3] = np.clip(c, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def tela(origem):
    return Image.open(origem).resize(TELA, Image.LANCZOS)


def noite(staging):
    """A mesa com o livro serve ao dia e à noite; o primeiro plano é o do dia, escurecido."""
    fundo = tela(staging / "noite-fundo/out.png").convert("RGB")
    dia = sem_magenta(tela(staging / "mesa-neutra/out.png"))
    salva(dia, CAMPUS / "sala_dia_mesa_livro.webp")
    mesa = luz(dia, (.72, .64, .66), (960, 760, 620, 170), .30)
    salva(fundo, CAMPUS / "sala_noite_fundo.webp")
    salva(mesa, CAMPUS / "sala_noite_mesa.webp")
    salva(luz(Image.open(CAMPUS / "sala_dia_frente.webp"), (.50, .46, .52)), CAMPUS / "sala_noite_frente.webp")
    # Fundo e mesa juntos: a ampliação dos objetos clicáveis recorta uma imagem só.
    junto = fundo.convert("RGBA")
    junto.alpha_composite(mesa)
    salva(junto.convert("RGB"), CAMPUS / "sala_noite.webp")


def quadro(staging):
    fundo = tela(staging / "quadro-fundo/out.png").convert("RGB")
    salva(fundo, CAMPUS / "sala_quadro.webp")
    salva(luz(fundo, (.62, .55, .60), (820, 330, 760, 560), .62).convert("RGB"), CAMPUS / "sala_quadro_noite.webp")


def recorta(im, *poligonos):
    """O que está dentro dos polígonos (coordenadas da tela), com borda suave."""
    n = 4
    mascara = Image.new("L", (TELA[0] * n, TELA[1] * n))
    for pontos in poligonos:
        ImageDraw.Draw(mascara).polygon([(x * n, y * n) for x, y in pontos], fill=255)
    im = im.convert("RGBA")
    im.putalpha(mascara.resize(TELA, Image.LANCZOS))
    return im


def palco(staging):
    fundo = tela(staging / "mostra-perto/out.png").convert("RGB")
    salva(fundo, IMAGENS / "bg/planos/mostra_palco.webp")
    # A plateia de costas, só nas pontas: o meio é dos cartões. Perto da câmera, fora de foco.
    folha = sem_magenta(Image.open(staging / "publico/out.png"))
    lado = folha.width // 4
    frente = Image.new("RGBA", TELA)
    for qual, x, topo, zoom in ((2, -120, 500, 1.62), (3, 1660, 590, 1.5)):
        pessoa = folha.crop((qual * lado, 0, (qual + 1) * lado, folha.height))
        pessoa = pessoa.crop(pessoa.getchannel("A").point(lambda v: 255 * (v > 128)).getbbox())
        pessoa = pessoa.resize((round(pessoa.width * zoom), round(pessoa.height * zoom)), Image.LANCZOS)
        camada = Image.new("RGBA", TELA)
        camada.paste(pessoa, (x, topo))
        # A cadeira segue até embaixo da tela.
        base = topo + pessoa.height
        if base < TELA[1]:
            linha = pessoa.crop((0, pessoa.height - 12, pessoa.width, pessoa.height - 11))
            camada.paste(linha.resize((pessoa.width, TELA[1] - base + 12)), (x, base - 12))
        frente.alpha_composite(camada)
    frente = luz(frente, (.62, .56, .60)).filter(ImageFilter.GaussianBlur(2.2))
    salva(frente, IMAGENS / "bg/planos/mostra_palco_frente.webp")


def atelie(staging):
    noturno = (.52, .54, .70)
    livre = tela(staging / "atelie-livre/out.png").convert("RGB")
    perto = tela(staging / "atelie-mesa/out.png").convert("RGB")
    # O tampo e o tecido passam na frente de quem está do outro lado da mesa.
    tampo = recorta(perto, [(0, 613), (500, 636), (660, 642), (1000, 654), (1500, 685), (1600, 687), (1700, 679),
                            (1800, 663), (1920, 636), (1920, 1080), (0, 1080)])
    # Com a câmera andando, o tampo pintado no fundo apareceria duas vezes: ali entra piso.
    limpo = perto.copy()
    piso = perto.crop((1000, 604, 1600, 646)).resize((1920, 150), Image.LANCZOS)
    beira = Image.new("L", TELA)
    ImageDraw.Draw(beira).polygon([(0, 600), (480, 622), (490, 566), (668, 566), (672, 628), (1000, 640), (1600, 674),
                                   (1720, 660), (1920, 618), (1920, 1080), (0, 1080)], fill=255)
    camada = Image.new("RGB", TELA, piso.getpixel((960, 140)))
    camada.paste(piso, (0, 566))
    limpo.paste(camada, (0, 0), beira.filter(ImageFilter.GaussianBlur(3)))
    # A almofada de alfinetes passa da beira do tampo: vale o que difere do piso limpo.
    a = np.array(tampo)
    difere = np.abs(np.asarray(perto).astype(int) - np.asarray(limpo).astype(int)).max(axis=2)[572:644, 495:662]
    a[572:644, 495:662, 3] = np.maximum(a[572:644, 495:662, 3], np.clip((difere - 34) * 8, 0, 255))
    tampo = Image.fromarray(a, "RGBA")
    # Maior e presa embaixo: o tecido precisa aparecer acima da caixa de fala.
    grande = tampo.resize((2304, 1296), Image.LANCZOS)
    tampo = grande.crop((192, 216, 2112, 1296))
    destino = IMAGENS / "favores/bg/planos"
    for nome, im, foco in (("atelie_livre", livre, (950, 420, 900, 520)), ("atelie_mesa", limpo, (950, 560, 950, 520)),
                           ("atelie_mesa_tampo", tampo, (950, 560, 950, 520))):
        salva(im, destino / (nome + ".webp"))
        noite_ = luz(im, noturno, foco, .75)
        salva(noite_ if im.mode == "RGBA" else noite_.convert("RGB"), destino / (nome + "_noite.webp"))


def salao(staging):
    folha = sem_magenta(Image.open(staging / "salao-pecas/out.png"))
    meio = folha.width // 2
    for nome, x in (("manequim_joice", 0), ("visitante_costas", meio)):
        peca = folha.crop((x, 0, x + meio, folha.height))
        peca = peca.crop(peca.getchannel("A").point(lambda v: 255 * (v > 128)).getbbox())
        salva(peca, IMAGENS / "favores/objetos" / (nome + ".webp"))


def elipse(cx, cy, rx, ry, de, ate):
    return [(cx + rx * math.cos(math.radians(g)), cy + ry * math.sin(math.radians(g))) for g in range(de, ate + 1, 5)]


def joice(staging):
    """Os móveis que passam na frente de Joice saem dos próprios fundos, um por luz."""
    mesa_cafe = [elipse(1339, 600, 251, 41, 180, 360) + elipse(1339, 616, 251, 42, 0, 180),
                 [(1310, 650), (1358, 650), (1356, 860), (1420, 888), (1468, 925), (1466, 942), (1436, 938), (1375, 905),
                  (1392, 978), (1388, 988), (1358, 986), (1352, 930), (1325, 890), (1262, 912), (1228, 948), (1202, 946),
                  (1206, 932), (1240, 898), (1302, 868)]]
    mesinha = [[(758, 612), (1076, 612), (1147, 684), (1147, 701), (693, 701), (692, 685)],
               [(705, 700), (1136, 700), (1135, 826), (1114, 826), (1106, 722), (735, 722), (728, 826), (706, 826)],
               [(754, 720), (776, 720), (774, 761), (755, 761)], [(1065, 720), (1086, 720), (1085, 761), (1069, 761)]]
    braco = [[(170, 600), (180, 590), (230, 587), (260, 573), (290, 577), (325, 580), (360, 595), (400, 602), (425, 612),
              (437, 630), (439, 795), (430, 825), (175, 815)]]
    destino = IMAGENS / "evolucao/joice/planos"
    for origem, nome, partes in [("bg/cafe_esquina_" + h, "mesa_cafe_" + h, mesa_cafe) for h in ("manha", "tarde", "noite", "chuva")] + \
            [("evolucao/joice/casa_" + h, "mesinha_" + h, mesinha) for h in ("dia", "tarde", "noite", "chuva")] + \
            [("evolucao/joice/casa_" + h, "braco_sofa_" + h, braco) for h in ("dia", "tarde", "noite", "chuva")]:
        im = Image.open(IMAGENS / (origem + ".png")).convert("RGB")
        # O mesmo corte de fit="cover" que o jogo faz.
        k = max(TELA[0] / im.width, TELA[1] / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        x, y = (im.width - TELA[0]) // 2, (im.height - TELA[1]) // 2
        salva(recorta(im.crop((x, y, x + TELA[0], y + TELA[1])), *partes), destino / (nome + ".webp"))


def folhas(staging):
    """Tufo do canto de baixo e galho do canto de cima, para as cenas ao ar livre."""
    folha = sem_magenta(tela(staging / "folhas-frente/out.png"))
    vazio = Image.new("RGBA", TELA)
    tufo, galho = vazio.copy(), vazio.copy()
    parte = folha.crop((0, 600, 500, 1080))
    grande = parte.resize((round(parte.width * 1.45), round(parte.height * 1.45)), Image.LANCZOS)
    tufo.paste(grande.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (TELA[0] - grande.width + 60, 470))
    galho.paste(folha.crop((1400, 0, 1920, 480)), (1400, 0))
    for nome, im in (("tufo", tufo), ("galho", galho)):
        im = im.filter(ImageFilter.GaussianBlur(2.0))
        salva(im, IMAGENS / "favores/bg/planos" / ("folhas_%s.webp" % nome))
        salva(luz(im, (.42, .47, .66)), IMAGENS / "favores/bg/planos" / ("folhas_%s_noite.webp" % nome))


def celular(staging):
    """A mão com o celular: a tela verde vira buraco, e o jogo põe a foto por baixo."""
    im = np.array(sem_magenta(tela(staging / "mao-celular/out.png")))
    r, g, b = (im[..., i].astype(int) for i in range(3))
    verde = np.clip((g - np.maximum(r, b) - 40) / 120, 0, 1)
    im[..., 3] = (im[..., 3] * (1 - verde)).astype(np.uint8)
    im[..., 1] = np.where(verde > 0, np.maximum(r, b), g)
    salva(Image.fromarray(im, "RGBA"), IMAGENS / "favores/objetos/mao_celular.webp")
    folha = sem_magenta(tela(staging / "folhas-frente/out.png")).crop(FOLHA_CAIDA)
    salva(folha, IMAGENS / "favores/objetos/folha_caida.webp")


FOLHA_CAIDA = (1636, 50, 1712, 158)
PLANOS = {"celular": celular, "joice": joice, "folhas": folhas, "atelie": atelie, "salao": salao, "noite": noite, "quadro": quadro, "palco": palco}


def main():
    staging, nomes = Path(sys.argv[1]), sys.argv[2:]
    for nome, destino in POSES.items():
        if (nome in nomes or not nomes) and (staging / nome / "out.png").exists():
            salva(recorta_pose(staging / nome / "out.png"), IMAGENS / destino)
    for nome, faz in PLANOS.items():
        if nome in nomes or not nomes:
            faz(staging)


if __name__ == "__main__":
    main()
