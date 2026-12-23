"""Recorta e monta a arte dos jogos "Shiu!", "A lâmpada que apagou" e "Sombra na tela".

  python tools/jogos_ludicos/arte.py

As folhas em fontes/ saíram de tools/arte/gerar_codex.py (objetos em fundo verde). A saída vai para
game/images/evolucao/jogos/. As medidas da sala, das sombras e dos retratos ficam em game/data/jogos_ludicos.json,
que o jogo e esta ferramenta leem; os retratos são recalculados aqui a partir de rostos.json.
"""

import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
FONTES = Path(__file__).with_name("fontes")
SAIDA = RAIZ / "game/images/evolucao/jogos"
DADOS = RAIZ / "game/data/jogos_ludicos.json"


def folha(nome):
    return Image.open(FONTES / (nome + ".webp"))


def chave(im):
    """Tira o verde do fundo e o reflexo verde das bordas."""
    a = np.asarray(im.convert("RGB")).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    maior = np.maximum(r, b)
    alfa = np.clip(255 - (g - maior - 30) * 255 / 130, 0, 255)
    a[..., 1] = np.minimum(g, maior + 18)
    return Image.fromarray(np.dstack([a, alfa]).astype("uint8"), "RGBA")


def corta(im, margem=3):
    x0, y0, x1, y1 = im.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox()
    return im.crop((max(0, x0 - margem), max(0, y0 - margem), x1 + margem, y1 + margem))


def celula(im, colunas, linhas, c, l):
    w, h = im.size
    return corta(im.crop((c * w // colunas, l * h // linhas, (c + 1) * w // colunas, (l + 1) * h // linhas)))


def cabe(im, lado):
    im = im.copy()
    im.thumbnail((lado, lado), Image.LANCZOS)
    return im


def grava(im, nome, qualidade=88):
    destino = SAIDA / (nome + ".webp")
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, "WEBP", quality=qualidade, method=6)


# ---- Shiu! ----

def encontro(o, d, q):
    """Fração do caminho de o até d em que a linha entra no retângulo, ou None."""
    a, b = 0.0, 1.0
    for i in (0, 1):
        dx, menor, maior = d[i] - o[i], q[i], q[i + 2]
        if abs(dx) < 1e-9:
            if not menor <= o[i] <= maior:
                return None
            continue
        t1, t2 = sorted(((menor - o[i]) / dx, (maior - o[i]) / dx))
        a, b = max(a, t1), min(b, t2)
        if a > b:
            return None
    return a


def claridade(origem, moveis, tamanho):
    """Polígono do que se vê a partir da origem."""
    w, h = tamanho
    pontos = []
    for i in range(1440):
        ang = i / 1440 * 2 * math.pi
        d = (origem[0] + math.cos(ang) * 4 * w, origem[1] + math.sin(ang) * 4 * w)
        t = encontro(origem, d, (-1, -1, -1, -1)) or 1.0
        for eixo, limite in ((0, w), (1, h)):
            passo = d[eixo] - origem[eixo]
            if passo > 1e-9:
                t = min(t, (limite - origem[eixo]) / passo)
            elif passo < -1e-9:
                t = min(t, -origem[eixo] / passo)
        for q in moveis:
            c = encontro(origem, d, q)
            if c is not None:
                t = min(t, c + 0.002)
        pontos.append((origem[0] + (d[0] - origem[0]) * t, origem[1] + (d[1] - origem[1]) * t))
    return pontos


def shiu(dados):
    sala = dados["shiu"]
    planta = folha("planta").convert("RGB")
    # A divisória de baixo é a mesma da folha, deitada: a Daiana pediu mais um esconderijo.
    planta.paste(planta.crop((458, 264, 520, 746)).rotate(90, expand=True).resize((236, 44), Image.LANCZOS), (546, 562))
    grava(planta.resize((1200, 800), Image.LANCZOS), "bg/shiu_sala", 86)
    for olho, origem in sala["olhos"].items():
        tamanho = (1536, 1024)
        mascara = Image.new("L", tamanho, 214)
        d = ImageDraw.Draw(mascara)
        # Penumbra: por cima da mesa só se vê o que é alto.
        d.polygon(claridade(origem, [m["r"] for m in sala["moveis"] if m["alto"]], tamanho), fill=96)
        d.polygon(claridade(origem, [m["r"] for m in sala["moveis"]], tamanho), fill=0)
        im = Image.new("RGBA", tamanho, (8, 20, 43, 255))
        im.putalpha(mascara)
        grava(im.resize((1200, 800), Image.LANCZOS), "objetos/shiu_olhar_" + olho, 80)
    festa = chave(folha("festa"))
    for nome, (c, l) in {"bolo": (0, 0), "balao": (1, 0), "som": (1, 1)}.items():
        grava(cabe(celula(festa, 2, 2, c, l), 200), "objetos/shiu_" + nome)
    for nome, pasta in {"cesar": "developer_test", "lucas": "developer_ai", "daiana": "developer_quality"}.items():
        im = Image.open(RAIZ / ("game/images/characters/%s/portrait.png" % pasta)).convert("RGBA")
        n = im.height
        x = (im.width - n) // 2
        fundo = Image.new("RGBA", (n, n), (202, 226, 220, 255))
        fundo.alpha_composite(im.crop((x, 0, x + n, n)))
        fundo = fundo.resize((400, 400), Image.LANCZOS)
        disco = Image.new("L", (400, 400), 0)
        ImageDraw.Draw(disco).ellipse((2, 2, 398, 398), fill=255)
        fundo.putalpha(disco)
        ImageDraw.Draw(fundo).ellipse((6, 6, 394, 394), outline=(255, 250, 235, 255), width=16)
        grava(fundo.resize((200, 200), Image.LANCZOS), "objetos/shiu_" + nome)


# ---- A lâmpada que apagou ----

def cabo(meio, queda):
    """O fio entre as duas pontas da tela, com a barriga no meio. O jogo usa a mesma conta (jl_fio_y)."""
    im = Image.new("RGBA", (1920 * 2, (queda + 20) * 2), (0, 0, 0, 0))
    pontos = [(x * 2, (10 + queda - queda * ((x - 960) / 960.0) ** 2) * 2) for x in range(-4, 1928, 4)]
    d = ImageDraw.Draw(im)
    d.line(pontos, fill=(20, 16, 14, 255), width=14, joint="curve")
    d.line(pontos, fill=(92, 78, 66, 255), width=5, joint="curve")
    return im.resize((1920, queda + 20), Image.LANCZOS)


def lampada(dados):
    grava(folha("terraco").convert("RGB"), "bg/terraco_apagado", 90)
    luz = chave(folha("luz"))
    for nome, (c, l) in {"apagada": (0, 0), "acesa": (1, 0), "queimada": (0, 1), "garra": (1, 1)}.items():
        grava(cabe(celula(luz, 2, 2, c, l), 330), "objetos/lampada_" + nome)
    halo = Image.new("L", (300, 300), 0)
    y, x = np.mgrid[0:300, 0:300]
    r = np.hypot(x - 149.5, y - 149.5) / 150
    halo = Image.fromarray((np.clip(1 - r, 0, 1) ** 2 * 200).astype("uint8"), "L")
    im = Image.new("RGBA", (300, 300), (255, 205, 100, 255))
    im.putalpha(halo)
    grava(im, "objetos/lampada_halo")
    for nome, (meio, queda) in dados["lampada"]["fios"].items():
        grava(cabo(meio, queda), "objetos/lampada_fio_" + nome)


# ---- Sombra na tela ----

def objetos_cine():
    cine = chave(folha("cine"))
    nomes = ("caixa_0", "rolo_0", "rolo_1", "chapeu_0", "guarda_1", "guarda_0", "paleto_0")
    pecas = {n: celula(cine, 4, 2, i % 4, i // 4) for i, n in enumerate(nomes)}
    paleto = pecas["paleto_0"]
    # O gancho do cabide apareceria na sombra como um pescoço fino.
    pecas["paleto_0"] = corta(paleto.crop((0, round(paleto.height * 0.135), paleto.width, paleto.height)))
    pecas["caixa_1"] = pecas["caixa_0"].copy()
    d = ImageDraw.Draw(pecas["caixa_0"])
    w, h = pecas["caixa_0"].size
    for i in range(4):
        x = w * (0.075 + i * 0.225)
        d.rounded_rectangle((x, h * 0.34, x + w * 0.175, h * 0.66), 8, fill=(0, 0, 0, 0), outline=(70, 44, 26, 255), width=4)
    return pecas


def contorno(alfa, tamanho):
    """Onde a sombra precisa cair: miolo leve e borda tracejada."""
    folga = 8
    base = Image.new("L", (tamanho[0] + 2 * folga, tamanho[1] + 2 * folga), 0)
    base.paste(alfa.resize(tamanho, Image.LANCZOS).point(lambda v: 255 if v > 100 else 0), (folga, folga))
    borda = ImageChops.subtract(base.filter(ImageFilter.MaxFilter(9)), base.filter(ImageFilter.MinFilter(3)))
    y, x = np.mgrid[0:base.height, 0:base.width]
    traco = Image.fromarray((((x + y) // 11 % 3 != 0) * 255).astype("uint8"), "L")
    alfa_final = ImageChops.lighter(ImageChops.multiply(borda, traco), base.point(lambda v: 46 if v else 0))
    im = Image.new("RGBA", base.size, (122, 48, 12, 255))
    im.putalpha(alfa_final)
    return im


def sombra(dados):
    regra = dados["sombra"]
    largura, altura = regra["tela"][2:]
    pecas = objetos_cine()
    regra["proporcao"] = {}
    silhuetas = {}
    for nome, im in sorted(pecas.items()):
        regra["proporcao"][nome] = round(im.width / im.height, 3)
        grava(cabe(im, 260), "objetos/cine_" + nome)
        s = Image.new("RGBA", im.size, (14, 15, 22, 255))
        s.putalpha(im.getchannel("A"))
        silhuetas[nome] = cabe(s, 460)
        grava(silhuetas[nome], "objetos/sombra_" + nome)
    for fase in regra["fases"]:
        for tipo, lado, nivel, _x, _y, *outra in fase["alvos"]:
            nomes, desenhos = [], []
            for tipo, lado, nivel in [(tipo, lado, nivel)] + outra:
                nome = "%s_%d" % (tipo, lado)
                h = round(altura * regra["alturas"][tipo][nivel - 1] / 100)
                tam = (round(h * regra["proporcao"][nome]), h)
                nomes.append("%s_%d" % (nome, nivel))
                desenhos.append(contorno(silhuetas[nome].getchannel("A"), tam))
            # Parte com duas soluções: os dois contornos, um sobre o outro.
            im = Image.new("RGBA", tuple(max(d.size[k] for d in desenhos) for k in (0, 1)), (122, 48, 12, 0))
            for d in desenhos:
                im.alpha_composite(d, ((im.width - d.width) // 2, (im.height - d.height) // 2))
            grava(im, "objetos/alvo_" + "_".join(nomes))
    # A sala do cineclube, aproximada até a tela ocupar o lugar da área de jogo.
    x0, y0, w0 = regra["sala_tela"]
    escala = largura / w0
    sala = Image.open(RAIZ / "game/images/favores/bg/cine_sala_projecao.png").convert("RGB")
    recorte = (x0 - regra["tela"][0] / escala, y0 - regra["tela"][1] / escala)
    fundo = sala.transform((1920, 1080), Image.AFFINE, (1 / escala, 0, recorte[0], 0, 1 / escala, recorte[1]), Image.BICUBIC, fillcolor=(10, 6, 8))
    grava(fundo, "bg/cine_sala_perto", 88)
    projetor = chave(folha("projetor"))
    grava(cabe(celula(projetor, 2, 1, 0, 0), 300), "objetos/cine_projetor")
    grava(cabe(celula(projetor, 2, 1, 1, 0), 300), "objetos/cine_luminaria")
    # O facho que sai da lente e abre até a tela, atrás do trilho.
    feixe = Image.new("L", (1040 * 2, 130 * 2), 0)
    ImageDraw.Draw(feixe).polygon([(0, 118), (2080, 0), (2080, 260), (0, 142)], fill=255)
    luz = Image.new("RGBA", (1040, 130), (255, 236, 176, 255))
    luz.putalpha(feixe.resize((1040, 130), Image.LANCZOS).point(lambda v: v * 90 // 255))
    grava(luz, "objetos/cine_feixe")
    # Verso do programa: a pessoa da parada, recortada das mesmas sombras da terceira imagem.
    papel = Image.new("RGBA", (760, 900), (239, 229, 205, 255))
    ruido = np.random.default_rng(7).normal(0, 5, (900, 760, 1))
    papel = Image.fromarray(np.clip(np.asarray(papel)[..., :3] + ruido, 0, 255).astype("uint8"), "RGB").convert("RGBA")
    ImageDraw.Draw(papel).rectangle((36, 36, 723, 863), outline=(126, 58, 40, 255), width=4)
    for tipo, lado, nivel, x, y in regra["fases"][2]["alvos"]:
        nome = "%s_%d" % (tipo, lado)
        h = 8.4 * regra["alturas"][tipo][nivel - 1]
        im = silhuetas[nome].resize((round(h * regra["proporcao"][nome]), round(h)), Image.LANCZOS)
        cx = 350 + (x - 47) / 100 * 8.4 * 100 * largura / altura
        papel.alpha_composite(im, (round(cx - im.width / 2), round(20 + 8.4 * y - im.height / 2)))
    grava(papel.convert("RGB"), "objetos/cine_programa_verso", 90)


def retratos(dados):
    """Quadrado do rosto em cada pose usada nas falas: [x, y, lado]."""
    rostos = json.loads((RAIZ / "game/data/rostos.json").read_text(encoding="utf-8"))
    for ficha in dados["retratos"].values():
        olhos, boca = (rostos[ficha["arquivo"]][p] for p in ("olhos", "boca"))
        w, h = Image.open(RAIZ / "game" / olhos["arquivo"]).size
        cx, cy = olhos["pos"][0] + w / 2, olhos["pos"][1] + h / 2
        lado = min(470, max(330, 5.2 * (boca["pos"][1] - olhos["pos"][1])))
        ficha["area"] = [round(cx - lado / 2), max(0, round(cy - lado * 0.46)), round(lado)]


def main():
    dados = json.loads(DADOS.read_text(encoding="utf-8"))
    retratos(dados)
    shiu(dados)
    lampada(dados)
    sombra(dados)
    DADOS.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
