"""Monta os planos em profundidade da rota de saúde e da casa a partir das imagens geradas.

  python tools/cenarios/planos_saude.py <staging> [grupo ...]

<staging> tem as saídas de docs/evolucao25d/prompts/saude.json. Cada grupo grava o
fundo em game/images/bg/profundidade/, o que fica na frente em game/images/frente/ e
as poses sentadas em game/images/characters/<id>/mesa_neutral.png. O registro das camadas e
as posições estão em game/data/planos_saude.rpy.
"""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rostos"))
from frente import JOGO, TELA, cobrir  # noqa: E402

FUNDOS = JOGO / "images/bg/profundidade"
FRENTE = JOGO / "images/frente"
# Quadro das poses sentadas: a figura fica no centro e encosta na base.
QUADRO = (720, 800)


def sem_magenta(im):
    """Como em frente.py, mas só tira o reflexo do magenta perto do recorte: a blusa
    lilás da Dra. Michelle perderia a cor."""
    a = np.asarray(im.convert("RGB")).astype(np.int32)
    excesso = (np.minimum(a[..., 0], a[..., 2]) - a[..., 1]).clip(0, 255)
    alfa = ((120 - excesso) * 255 // 70).clip(0, 255).astype(np.uint8)
    alfa = cv2.GaussianBlur(cv2.erode(alfa, np.ones((3, 3), np.uint8)), (0, 0), 0.6)
    borda = cv2.dilate((alfa < 250).astype(np.uint8), np.ones((9, 9), np.uint8))
    for canal in (0, 2):
        a[..., canal] -= excesso * borda
    return Image.fromarray(np.dstack([a.clip(0, 255).astype(np.uint8), alfa]))


def abre(staging, nome):
    return Image.open(staging / nome / "out.png")


def fundo(im, nome):
    im.save(FUNDOS / f"{nome}.webp", quality=92, method=6)


def limpa(im):
    """Zera a cor de onde não há nada, para o arquivo ficar leve."""
    saida = Image.new("RGBA", im.size, (0, 0, 0, 0))
    saida.paste(im, mask=im.getchannel("A").point(lambda v: 255 if v > 3 else 0))
    return saida


def camada(im, nome):
    limpa(im).save(FRENTE / f"{nome}.webp", quality=92, method=6)


def recorte_cheio(im):
    """Peça sobre magenta no enquadramento do fundo, do tamanho da tela."""
    alto = im.width * 9 // 16
    topo = (im.height - alto) // 2
    peca = np.array(sem_magenta(im.crop((0, topo, im.width, topo + alto)).resize(TELA, Image.LANCZOS)))
    # Pontos soltos do fundo que não ficaram magenta puro.
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats((peca[..., 3] > 3).astype(np.uint8))
    peca[..., 3][np.isin(rotulos, [i for i in range(1, n) if dados[i][4] < 600])] = 0
    return Image.fromarray(peca)


def figuras(im, quantas):
    """As maiores figuras da folha, da esquerda para a direita."""
    rgba = sem_magenta(im)
    alfa = np.array(rgba.getchannel("A"))
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats((alfa > 40).astype(np.uint8))
    maiores = sorted(range(1, n), key=lambda i: -dados[i][4])[:quantas]
    saida = []
    for i in sorted(maiores, key=lambda i: dados[i][0]):
        x, y, w, h = dados[i][:4]
        so = np.array(rgba)
        perto = cv2.dilate((rotulos == i).astype(np.uint8), np.ones((3, 3)))
        so[..., 3] = np.where(perto > 0, so[..., 3], 0)
        saida.append(limpa(Image.fromarray(so).crop((x - 1, y - 1, x + w + 1, y + h + 1))))
    return saida


def com_sombra(im, elipses, forca=110, folga=30):
    """A peça com sombra de contato no piso. Elipses em pixels da peça."""
    base = Image.new("RGBA", (im.width, im.height + folga), (0, 0, 0, 0))
    m = Image.new("L", base.size, 0)
    for e in elipses:
        ImageDraw.Draw(m).ellipse(e, fill=forca)
    m = m.filter(ImageFilter.GaussianBlur(9))
    base.paste((24, 16, 12, 255), mask=m)
    base.putalpha(m)
    base.alpha_composite(im)
    return base


def tom(im, cor, brilho=1.0, saturacao=1.0):
    """Outra luz na mesma arte: multiplica pela cor e acerta brilho e saturação."""
    alfa = im.getchannel("A") if im.mode == "RGBA" else None
    a = np.asarray(im.convert("RGB")).astype(np.float32) * (np.array(cor, np.float32) / 255.0) * brilho
    saida = ImageEnhance.Color(Image.fromarray(a.clip(0, 255).astype(np.uint8))).enhance(saturacao)
    if alfa:
        saida.putalpha(alfa)
    return saida


TARDE = ((255, 236, 208), 1.0, 1.04)
MANHA = ((238, 244, 255), 1.03, 0.94)
NOITE = ((128, 142, 196), 0.92, 0.9)


def sentados(staging):
    """Cada colega na cadeira azul. (id, folha, ordem, cadeira, tamanho da cadeira)."""
    cadeiras = figuras(abre(staging, "cadeiras"), 3)
    ids = (("a", ("developer_requirements", "developer_ai", "developer_quality", "developer_management")),
           ("b", ("developer_project", "developer_test", "developer_coding", "developer_security")))
    for folha, nomes in ids:
        for n, (quem, figura) in enumerate(zip(nomes, figuras(abre(staging, f"sentados_{folha}"), 4))):
            # A cadeira acompanha o lado para o qual a pessoa está virada.
            cadeira = cadeiras[0 if quem in ("developer_requirements", "developer_coding") else 2]
            k = 560 / cadeira.width
            cadeira = cadeira.resize((560, round(cadeira.height * k)), Image.LANCZOS)
            quadro = Image.new("RGBA", QUADRO, (0, 0, 0, 0))
            quadro.alpha_composite(cadeira, ((QUADRO[0] - 560) // 2, QUADRO[1] - 560))
            quadro.alpha_composite(figura, ((QUADRO[0] - figura.width) // 2, QUADRO[1] - figura.height))
            limpa(quadro).save(JOGO / f"images/characters/{quem}/mesa_neutral.png", optimize=True)


def reuniao(staging):
    fundo(cobrir(abre(staging, "reuniao_equipe")), "sala_reunioes_tarde_equipe")
    sala = cobrir(abre(staging, "reuniao_perto"))
    # O vidro saiu mais verde que o da sala.
    mesa = tom(recorte_cheio(abre(staging, "reuniao_mesa")), (236, 238, 240), 0.98, 0.55)
    for hora, im, cores in (("manha", tom(sala, *MANHA), MANHA), ("tarde", sala, None), ("noite", cobrir(abre(staging, "reuniao_noite")), NOITE)):
        fundo(im, f"sala_reunioes_mesa_{hora}")
        camada(tom(mesa, *cores) if cores else mesa, f"sala_reunioes_mesa_{hora}")


def escritorio(staging):
    for nome in ("quadro", "bancada"):
        base = cobrir(abre(staging, nome))
        fundo(base, f"escritorio_manha_{nome}")
        fundo(tom(base, *TARDE), f"escritorio_tarde_{nome}")
    mesa = recorte_cheio(abre(staging, "bancada_mesa"))
    camada(mesa, "escritorio_manha_bancada")
    camada(tom(mesa, *TARDE), "escritorio_tarde_bancada")
    fundo(cobrir(abre(staging, "bancada_noite")), "escritorio_noite_bancada")
    camada(tom(mesa, *NOITE), "escritorio_noite_bancada")


def consulta(staging):
    fundo(cobrir(abre(staging, "consulta_fundo")), "escritorio_medica_mesa")
    mesa = recorte_cheio(abre(staging, "consulta_mesa"))
    camada(mesa, "escritorio_medica_mesa")
    fundo(cobrir(abre(staging, "consulta_noite")), "saude_consultorio_mesa_noite")
    camada(tom(mesa, *NOITE), "saude_consultorio_mesa_noite")
    # Quadros do tamanho da tela: mostre em cafe_lugar.
    nomes = ("developer_requirements/entrevista", "doutora_1/mesa", "doutora_2/mesa")
    cheio = recorte_cheio(abre(staging, "consulta_pessoas"))
    # As frestas das cadeiras vieram com sombra sobre o magenta; a blusa lilás é clara e fica.
    a = np.array(cheio).astype(np.int16)
    fresta = (np.minimum(a[..., 0], a[..., 2]) - a[..., 1] > 14) & (a[..., :3].max(axis=2) < 175) & (a[..., 0] - a[..., 1] > 40) & (a[..., 0] - a[..., 2] > 8)
    fresta = cv2.dilate(cv2.morphologyEx(fresta.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((5, 5), np.uint8))
    a[..., 3][fresta > 0] = 0
    cheio = Image.fromarray(a.astype(np.uint8))
    alfa = np.array(cheio.getchannel("A"))
    n, rotulos, dados, _ = cv2.connectedComponentsWithStats((alfa > 40).astype(np.uint8))
    maiores = sorted(sorted(range(1, n), key=lambda i: -dados[i][4])[:3], key=lambda i: dados[i][0])
    for nome, i in zip(nomes, maiores):
        so = np.array(cheio)
        so[..., 3] = np.where(cv2.dilate((rotulos == i).astype(np.uint8), np.ones((3, 3))) > 0, so[..., 3], 0)
        # Furinhos na roupa lilás, que passou perto do magenta: opacos de novo.
        n2, buracos, d2, _ = cv2.connectedComponentsWithStats((so[..., 3] < 250).astype(np.uint8))
        so[..., 3][np.isin(buracos, [j for j in range(1, n2) if d2[j][4] < 500])] = 255
        limpa(Image.fromarray(so)).save(JOGO / f"images/characters/{nome}_neutral.png", optimize=True)


def casa(staging):
    fundo(cobrir(abre(staging, "noite_mesa")), "quarto_noite_mesa")
    camada(recorte_cheio(abre(staging, "noite_mesa_frente")), "quarto_noite_mesa")
    fundo(cobrir(abre(staging, "cozinha")), "cozinha_noite_mesa")
    pasta = JOGO / "images/characters/npc_roommate"
    pasta.mkdir(exist_ok=True)
    rafa = figuras(abre(staging, "cozinha_rafa"), 1)[0]
    w, h = rafa.size
    com_sombra(rafa, ((20, h - 130, w - 60, h + 10), (w * 0.42, h - 90, w - 20, h + 20))).save(pasta / "mesa_neutral.png", optimize=True)


def rua(staging):
    fundo(cobrir(abre(staging, "ponto")), "transito_manha_ponto")
    onibus, passageiros = None, []
    for peca in figuras(abre(staging, "ponto_pecas"), 4):
        if peca.width > 500:
            onibus = peca
        elif peca.height > 600 and peca.width < 260:
            passageiros.append(peca)
    # O ônibus vem da direita (ponto de fuga) para a esquerda: espelhado, com o letreiro no sentido certo.
    espelho = np.array(onibus.transpose(Image.FLIP_LEFT_RIGHT))
    w, h = onibus.size
    letreiro = np.float32(LETREIRO)
    destino = np.float32([(w - 1 - x, y) for x, y in letreiro])[[1, 0, 3, 2]]
    k = cv2.getPerspectiveTransform(letreiro, destino)
    direito = cv2.warpPerspective(np.array(onibus), k, (w, h), flags=cv2.INTER_LANCZOS4)
    area = cv2.fillConvexPoly(np.zeros((h, w), np.uint8), destino.astype(np.int32), 255)[..., None] / 255.0
    onibus = limpa(Image.fromarray((espelho * (1 - area) + direito * area).astype(np.uint8)))
    com_sombra(onibus, ((30, h - 90, w * 0.62, h + 14), (w * 0.4, h - 130, w - 20, h - 20)), 150).save(
        FRENTE / "transito_manha_onibus.webp", quality=92, method=6)
    # Quem espera, na calçada, mais perto que a parada.
    quadro = Image.new("RGBA", TELA, (0, 0, 0, 0))
    for peca, x, topo, k in zip(passageiros[:2], (1130, 1400), (560, 500), (0.86, 1.0)):
        peca = peca.resize((round(peca.width * k), round(peca.height * k)), Image.LANCZOS)
        quadro.alpha_composite(peca.crop((0, 0, peca.width, min(peca.height, TELA[1] - topo))), (x, topo))
    camada(quadro, "transito_manha_ponto")


# Cantos do letreiro no recorte do ônibus: em cima à esquerda, em cima à direita, embaixo à direita, embaixo à esquerda.
LETREIRO = ((362, 44), (752, 44), (752, 124), (362, 120))


def onibus(staging):
    for periodo, dentro, rua_ in (("tarde", "onibus", "cidade_dia"), ("noite", "onibus_noite", "cidade_noite")):
        limpa(recorte_cheio(abre(staging, dentro))).save(FUNDOS / f"onibus_{periodo}.webp", quality=92, method=6)
        faixa = abre(staging, rua_).convert("RGB")
        faixa = faixa.resize((TELA[0], round(faixa.height * TELA[0] / faixa.width)), Image.LANCZOS)
        # Os vidros ocupam a metade de cima da tela: casas e copas ficam na altura deles.
        faixa.crop((0, 200, TELA[0], 200 + TELA[1])).filter(ImageFilter.GaussianBlur(1.6)).save(
            FUNDOS / f"onibus_cidade_{periodo}.webp", quality=88, method=6)


def festa(staging):
    fundo(cobrir(abre(staging, "festa")), "escritorio_festa_bolo")
    camada(recorte_cheio(abre(staging, "festa_mesa")), "escritorio_festa_bolo")


def expressoes(staging):
    """Folhas com a cabeça da pose neutra repetida; o Codex troca só a expressão."""
    from folha import CELULA, FUNDO, caixa_da_cabeca
    for folha, celulas in FOLHAS.items():
        if not all((JOGO / f"images/characters/{pose}_neutral.png").exists() for pose, _, _ in celulas):
            continue
        im = Image.new("RGB", (1024, 1536), FUNDO)
        lista, pedidos = [], []
        for i, (pose, estado, pedido) in enumerate(celulas):
            arquivo = f"images/characters/{pose}_neutral.png"
            corpo = Image.open(JOGO / arquivo).convert("RGBA")
            caixa = CABECAS.get(pose) or caixa_da_cabeca(corpo)
            cabeca = corpo.crop(caixa).resize((CELULA, CELULA), Image.LANCZOS)
            origem = (i % 2 * CELULA, i // 2 * CELULA)
            im.paste(cabeca, origem, cabeca)
            lista.append({"pose": arquivo, "caixa": caixa, "origem": origem, "estado": estado, "folha": folha})
            pedidos.append(f"célula {i + 1}: {pedido}")
        im.save(staging / f"{folha}.png")
        (staging / f"{folha}.json").write_text(json.dumps(
            [{"id": folha, "refs": [(staging / f"{folha}.png").as_posix()], "prompt": EXPRESSOES + "; ".join(pedidos) + "."}],
            ensure_ascii=False, indent=1), encoding="utf-8")
        (staging / f"{folha}-celulas.json").write_text(json.dumps(lista, indent=1), encoding="utf-8")


EXPRESSOES = (
    "Edite a imagem anexada: uma folha 1024x1536 com cabeças de personagens de visual novel numa grade de 2 colunas por "
    "3 linhas (células de 512x512, contadas da esquerda para a direita e de cima para baixo). Em CADA cabeça troque SOMENTE "
    "a expressão: sobrancelhas, direção do olhar e boca. Olhos sempre abertos. Contorno do rosto, cabelo, óculos, barba, "
    "nariz, orelhas, brincos, mãos, roupa, fundo cinza e posição ficam idênticos: mesmo tamanho, mesmas cores e mesmo traço. "
    "Não recentre, não redimensione, sem texto e sem linhas de grade. Expressões: ")
PENSA = "pensativa: olhar para o lado e um pouco para cima, uma sobrancelha levantada, boca fechada pequena"
SERIA = "séria: sobrancelhas baixas e retas, olhar firme, boca fechada reta"
FOLHAS = {
    "expr_mesa": (("developer_requirements/mesa", "thinking", PENSA), ("developer_requirements/mesa", "positive",
                  "animada, falando: sorriso aberto mostrando os dentes de cima, sobrancelhas erguidas"),
                  ("developer_requirements/mesa", "serious", SERIA), ("developer_quality/mesa", "thinking", PENSA),
                  ("developer_quality/mesa", "serious", SERIA),
                  ("developer_coding/mesa", "positive", "satisfeito: sobrancelhas relaxadas, sorriso discreto de boca fechada")),
    "expr_consulta": (("developer_requirements/entrevista", "thinking", PENSA + ", olhando para as médicas à direita"),
                      ("developer_requirements/entrevista", "positive", "atenta: sorriso leve de boca fechada, olhando para a direita"),
                      ("doutora_1/mesa", "serious", SERIA + ", olhando para quem vê"),
                      ("doutora_2/mesa", "serious", "cansada e séria: sobrancelhas franzidas, olhando para quem vê, boca fechada reta"),
                      ("doutora_2/mesa", "positive", "rindo com simpatia, olhos abertos, sorriso aberto, olhando para quem vê"),
                      ("doutora_1/mesa", "thinking", "ouvindo: boca fechada num sorriso leve, olhando para a esquerda")),
}
# Cabeças que a medida automática erra: há mão, coque ou braço na faixa do topo.
CABECAS = {"doutora_2/mesa": (1350, 130, 1850, 630)}


# Expressões em que a cabeça virou de frente: troca a cabeça toda, até a linha em que o
# corpo é o mesmo. Contorno em pixels da célula.
VIRADAS = {("doutora_1/mesa", "serious"): [[0, 0], [512, 0], [512, 250], [400, 268], [330, 330], [250, 372], [170, 330], [110, 268], [0, 250]],
           ("doutora_2/mesa", "serious"): [[0, 0], [512, 0], [512, 330], [350, 345], [290, 395], [205, 372], [120, 345], [100, 300], [0, 300]],
           ("doutora_2/mesa", "positive"): [[0, 0], [512, 0], [512, 330], [350, 345], [290, 395], [205, 372], [120, 345], [100, 300], [0, 300]]}


def viradas(staging):
    pasta = JOGO / "images/characters"
    for c in json.loads((staging / "expr_consulta-celulas.json").read_text("utf-8")):
        pose = c["pose"].split("characters/")[1].replace("_neutral.png", "")
        if (pose, c["estado"]) not in VIRADAS:
            continue
        x0, y0, x1, y1 = c["caixa"]
        lado, (ox, oy) = x1 - x0, c["origem"]
        corpo = Image.open(pasta / f"{pose}_neutral.png").convert("RGBA")
        folha = Image.open(staging / "expr_consulta/out.png").convert("RGB")
        nova = np.array(folha.crop((ox, oy, ox + CELULA, oy + CELULA)).resize((lado, lado), Image.LANCZOS))
        # O cinza da folha vira transparência.
        claro = (np.abs(nova.astype(int) - np.array(FUNDO_FOLHA)).max(axis=2) < 22).astype(np.uint8)
        n, rotulos, dados, _ = cv2.connectedComponentsWithStats(claro, connectivity=4)
        borda = set(rotulos[0]) | set(rotulos[:, 0]) | set(rotulos[:, -1])
        # O vão entre a mecha solta e o rosto também é fundo; brinco e caneta são menores.
        fora = np.isin(rotulos, [r for r in range(1, n) if r in borda or dados[r][4] > 250]) & (claro > 0)
        alfa = cv2.GaussianBlur(cv2.erode((~fora).astype(np.uint8) * 255, np.ones((3, 3), np.uint8)), (0, 0), 0.7)
        cabeca = np.dstack([nova, alfa]).astype(np.float32)
        area = cv2.fillPoly(np.zeros((lado, lado), np.uint8), [np.round(np.array(VIRADAS[pose, c["estado"]]) * lado / CELULA).astype(np.int32)], 1)
        area = cv2.GaussianBlur(area.astype(np.float32), (0, 0), 2.0)[..., None]
        velha = np.array(corpo.crop(c["caixa"])).astype(np.float32)
        peso = area * cabeca[..., 3:] + (1 - area) * velha[..., 3:]
        cor = (area * cabeca[..., 3:] * cabeca[..., :3] + (1 - area) * velha[..., 3:] * velha[..., :3]) / np.maximum(peso, 1)
        corpo.paste(Image.fromarray(np.dstack([cor, peso]).clip(0, 255).astype(np.uint8), "RGBA"), (x0, y0))
        corpo.save(pasta / f"{pose}_{c['estado']}.png", optimize=True)


CELULA, FUNDO_FOLHA = 512, (200, 204, 200)


def rostos(staging):
    """As folhas de piscar e falar das poses novas, com as caixas de cabeça daqui."""
    sys.path.insert(0, str(JOGO.parent / "tools/rostos"))
    import folha
    medida = folha.caixa_da_cabeca
    neutras = [f"{p}/mesa" for p in SENTADOS_ORDEM] + ["developer_requirements/entrevista", "doutora_1/mesa", "doutora_2/mesa", "npc_roommate/mesa"]
    for pasta, poses in (("rostos", [(p, "neutral") for p in neutras]), ("rostos_viradas", list(VIRADAS))):
        caixas = iter([CABECAS.get(p) for p, _ in poses])
        folha.caixa_da_cabeca = lambda im: next(caixas) or medida(im)
        folha.main(staging / pasta, [f"images/characters/{p}_{estado}.png" for p, estado in poses])


SENTADOS_ORDEM = ("developer_requirements", "developer_quality", "developer_coding", "developer_ai",
                  "developer_management", "developer_project", "developer_test", "developer_security")


GRUPOS = {f.__name__: f for f in (sentados, reuniao, escritorio, consulta, casa, rua, onibus, festa, expressoes, viradas, rostos)}

if __name__ == "__main__":
    for grupo in sys.argv[2:] or GRUPOS:
        GRUPOS[grupo](Path(sys.argv[1]))
        print(grupo, "ok")
