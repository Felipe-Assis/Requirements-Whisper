"""A base de todo objeto pousado num móvel fica dentro do tampo, longe da borda.

O contorno do tampo foi marcado no fundo, em pixels da tela (1920x1080). Vale para todas as variantes
do fundo (hora, chuva, com e sem gente): VARIANTES confere que o móvel está no mesmo lugar. A base sai da posição usada pelo jogo e do alfa da
arte: a silhueta toda do que está deitado; a linha de baixo do que está em pé.

    python tools/test_tampos.py    # lista a folga de cada objeto
"""
import ast
import re
import unittest
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image

try:
    from .test_objetos_apoio import JOGO, bloco, ler
except ImportError:
    from test_objetos_apoio import JOGO, bloco, ler

MARGEM = 15
# Tampo distante aparece raso: exigir 15 px não deixaria lugar. Aí vale esta parte da profundidade.
RASO = 0.28
RAIO = [(1338 + 250 * np.cos(a), 600 + 37 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 48, endpoint=False)]
CONSULTORIO = [(180, 772), (625, 694), (1260, 790), (1260, 1080), (430, 1080), (180, 865)]
VIDRO = [(300, 696), (990, 642), (1130, 676), (1000, 733), (875, 745), (868, 718), (850, 707), (700, 722), (665, 740), (648, 770), (414, 798)]
FEIRA_PRACA = [(1336, 640), (1540, 631), (1865, 701), (1608, 718)]
TAMPOS = {
    "escritorio_medica_mesa": CONSULTORIO, "saude_consultorio_mesa_noite": CONSULTORIO,
    "startup_sala_vidro": VIDRO,  # recortado pelo encosto das cadeiras da frente
    "central_atendimento": [(430, 748), (640, 748), (640, 781), (619, 814), (430, 814)],
    "central_esquerda": [(122, 748), (262, 748), (247, 780), (246, 815), (20, 812)],
    "campus_sala": [(380, 640), (730, 630), (1380, 640), (1380, 850), (1290, 1080), (380, 1080)],
    "empresa_cafe": [(752, 574), (958, 558), (958, 591), (752, 610)],
    "cafe_esquina": RAIO,
    "cafe_torre_terreo": [(1377, 564), (1438, 539), (1680, 541), (1656, 569)],
    "joice_casa": [(767, 616), (1080, 616), (1145, 688), (692, 688)],
    "favor_galeria_balcao": [(0, 880), (1920, 880), (1920, 974), (0, 974)],
    "fogao": [(541, 492), (709, 487), (732, 500), (650, 513), (500, 509)],
    "pia": [(730, 481), (900, 480), (900, 499), (760, 499), (735, 507)],
    "favor_mercado_atelie": [(700, 423), (880, 423), (915, 455), (700, 459)],
    "favor_cine_foyer": [(340, 573), (520, 573), (640, 566), (640, 582), (520, 590), (340, 591)],
    "favor_praca": FEIRA_PRACA,
    "mesinha_cozinha": [(36, 632), (268, 586), (420, 599), (216, 651)],
    "mesa_cozinha": [(700, 600), (1648, 602), (1900, 823), (1900, 1000), (700, 1000)],
    "balcao_g3": [(0, 611), (1840, 611), (1920, 640), (1920, 718), (0, 718)],
    "balcao_g3_noite": [(0, 611), (1840, 611), (1920, 640), (1920, 748), (0, 748)],  # A frente desce mais que de dia.
    "feira_mesa": [(455, 648), (640, 622), (1100, 598), (1920, 562), (1920, 1080), (1290, 1080), (950, 917), (700, 785)],
    "banco_camisas": [(1408, 735), (1825, 709), (1887, 729), (1436, 753)],
    "quarto": [(1574, 554), (1842, 563), (1761, 600), (1574, 590)],  # À direita da cadeira, que cobre o resto
    "quarto_criado": [(121, 669), (290, 642), (432, 656), (260, 696)],
    "quarto_cama": [(790, 603), (885, 611), (1205, 631), (1195, 645), (1000, 692), (960, 690), (660, 672), (612, 668), (600, 642), (715, 616)],  # Colcha e dobra do lençol, sem a queda da frente
    "bg escritorio_interior_tarde_ocupado": [(1042, 571), (1060, 545), (1160, 570), (1190, 555), (1234, 555), (1240, 590), (1248, 627), (1148, 630)],
    "bg cozinha_noite": [(680, 519), (960, 530), (884, 551), (884, 558), (755, 553), (703, 561), (660, 545)],
}
_FAVOR, _INTERIOR, _JOICE = "favores/bg/", "evolucao/interiores/", "evolucao/joice/"
_CENTRAL = [_INTERIOR + "farol_central_dia_ocupado.png", _INTERIOR + "farol_central_noite_ocupado.png"]
_COZINHA = [_FAVOR + "republica_cozinha_tarde.png", _FAVOR + "republica_cozinha_noite.png"]
# Os fundos de cada tampo; o primeiro é aquele em que o contorno foi marcado.
_QUARTO = ["bg/planos/quarto_manha.webp", "evolucao/quarto/quarto_noite_base.png"]
VARIANTES = {
    "quarto": _QUARTO, "quarto_criado": _QUARTO, "quarto_cama": _QUARTO,
    "escritorio_medica_mesa": ["bg/profundidade/escritorio_medica_mesa.webp", "bg/profundidade/saude_consultorio_mesa_noite.webp"],
    "startup_sala_vidro": [_INTERIOR + "trocado_entrevista_dia.png", _INTERIOR + "trocado_entrevista_noite.png"],
    "central_atendimento": _CENTRAL, "central_esquerda": _CENTRAL,
    "campus_sala": ["evolucao/campus/planos/sala_dia_fundo.webp", "evolucao/campus/planos/sala_noite_fundo.webp"],
    "empresa_cafe": ["bg/empresa_cafe_%s.png" % v for v in ("tarde", "manha", "noite")],
    "cafe_esquina": ["bg/cafe_esquina_%s.png" % v for v in ("manha", "tarde", "noite", "chuva", "chuva_noite")],
    "cafe_torre_terreo": ["bg/cafe_torre_terreo_dia.png", "bg/cafe_torre_terreo_noite.png"],
    "joice_casa": [_JOICE + "casa_%s.png" % v for v in ("dia", "tarde", "noite", "chuva")] + [_JOICE + "planos/casa_chuva_noite.webp"],
    "favor_galeria_balcao": [_FAVOR + "galeria_balcao_tarde.png", _FAVOR + "galeria_balcao_noite.png"],
    "fogao": _COZINHA, "pia": _COZINHA, "mesinha_cozinha": _COZINHA,
    "favor_mercado_atelie": [_FAVOR + "mercado_atelie_tarde.png", _FAVOR + "mercado_atelie_noite.png"],
    "favor_cine_foyer": [_FAVOR + "cine_foyer_tarde.png", _FAVOR + "cine_foyer_noite.png"],
    "favor_praca": [_FAVOR + "praca_feira%s.png" % v for v in ("_ocupada", "_ocupada_noite", "", "_noite")],
    "mesa_cozinha": ["planos/g3/cozinha_mesa_meio.webp", "planos/g3/cozinha_mesa_meio_noite.webp"],
    "balcao_g3": ["planos/g3/galeria_balcao_meio.webp"], "balcao_g3_noite": ["planos/g3/galeria_balcao_meio_noite.webp"],
    "feira_mesa": ["planos_g2/feira_mesa_meio.webp", "planos_g2/feira_mesa_meio_noite.webp"],
}
# Só existe com uma luz, ou é um recorte próprio.
SEM_VARIANTE = {"banco_camisas", "bg escritorio_interior_tarde_ocupado", "bg cozinha_noite"}
FONTES = {"saude_ficha": "escritorio_medica_mesa", "trocado_roteiro": "startup_sala_vidro", "farol_atendimento": "central_esquerda"}
LEMBRANCAS = ("foto_joice_moldura", "foto_joice_bilhete", "nara_zine", "passe_colaborador", "amostra_tecido",
              "academia_cartao_com_carimbos", "academia_cartao_sem_carimbos", "bento_caderno_campo", "pontes_caderno_amarelo",
              "versoes_etiqueta", "guto_conta_lapis", "danilo_etiqueta_a0", "bento_plaquinha_teste")
OBJ = "images/favores/objetos/%s.png"


@lru_cache(None)
def alfa(caminho, area):
    im = Image.open(JOGO / caminho).convert("RGBA").getchannel("A")
    return im.crop((area[0], area[1], area[0] + area[2], area[1] + area[3])) if area else im


def base(caminho, area, deitado, x, chao, largura, altura):
    """Pontos da tela em que o objeto toca o tampo."""
    # Recortes da feira trazem a sombra pintada, sempre translúcida.
    a = np.array(alfa(caminho, area).resize((int(largura), int(altura)), Image.LANCZOS)) > (40 if area else 215)
    colunas = np.nonzero(a.any(0))[0]
    fundo = a.shape[0] - 1 - a[::-1].argmax(0)
    if deitado:
        pontos = [(c, a[:, c].argmax()) for c in colunas] + [(c, fundo[c]) for c in colunas]
    else:
        limite = fundo[colunas].max() - 0.07 * altura
        pontos = [(c, fundo[c]) for c in colunas if fundo[c] >= limite]
    return [(x - largura / 2.0 + c, chao - altura + 1 + y) for c, y in pontos]


def folga(tampo, pontos):
    contorno = np.float32(tampo)
    return min(cv2.pointPolygonTest(contorno, (float(px), float(py)), True) for px, py in pontos)


def exigida(tampo, pontos):
    """15 px, ou a parte da profundidade do tampo no meio do objeto quando ele é raso."""
    meio = np.mean([p[0] for p in pontos])
    ys = [y for y in np.arange(400, 1081) if cv2.pointPolygonTest(np.float32(tampo), (float(meio), float(y)), False) >= 0]
    return min(MARGEM, RASO * (max(ys) - min(ys))) if ys else MARGEM


def objetos():
    """(móvel, nome, pontos da base) de tudo que o jogo pousa."""
    apoio = bloco(ler("data/objetos_apoio.rpy"), "OBJETOS_APOIO")

    def ponto(movel, nome, caminho, x, chao, largura, altura=None):
        area, sombra = apoio[caminho]
        altura = altura or int(round(area[3] * largura / float(area[2])))
        return movel, nome, base(caminho, area, sombra == "deitado", x, chao, largura, altura)

    # Telas "Objetos da sala"
    texto = ler("data/interiores_exploracao.rpy")
    arquivo = dict(re.findall(r'"(\w+)": \{"arquivo": "([^"]+)", "recorte"', texto))
    for fundo, itens in bloco(texto, "INTERIOR_EXPLORACAO_APOIO").items():
        for nome, medida in itens.items():
            if nome not in ("lado", "painel"):
                yield ponto(fundo, nome, arquivo[nome], *medida)
    for nome, caminho, w, h, x, y in re.findall(r'"(\w+)": \{"arquivo": "([^"]+)", "tamanho": \((\d+), (\d+)\), "pos": \((\d+), (\d+)\)', ler("scripts/mechanics/interiores_integracao.rpy")):
        w, h, x, y = int(w), int(h), int(x), int(y)
        yield ponto(FONTES[nome], nome, caminho, x + w / 2.0, y + h, w, h)
    salas = ler("logic/favores_mundo.rpy")
    salas = salas[salas.index("FAVORES_OBJETOS = {"):salas.index("FAVORES_OBJETOS_PAINEL")]
    for sala, corpo in re.findall(r'"(favor_\w+)": \[(.*?)\n        \]', salas, re.S):
        for asset, x, y, w, h in re.findall(r'"\w+", "(\w+)", "objetos", \((\d+), (\d+)\), \((\d+), (\d+)\)', corpo):
            x, y, w, h = int(x), int(y), int(w), int(h)
            movel = {"jantar_panela_funda": "fogao", "jantar_bilhete_tigela": "pia"}.get(asset, sala)
            if asset.startswith("feira_"):
                for luz in ("", "_noite"):
                    yield movel, asset + luz, base("images/planos_g2/feira/%s%s.webp" % (asset, luz), None, asset == "feira_caderno_receitas", x, y, w, h)
            elif movel in TAMPOS:
                yield ponto(movel, asset, OBJ % asset, x, y, w, h)
    noite = ler("scripts/mechanics/quarto_objetos.rpy")
    caneca = "images/evolucao/quarto/caneca_noite.webp"
    x, y, w, h = map(int, re.search(
        rf'add "{re.escape(caneca)}" pos \((\d+), (\d+)\) xysize \((\d+), (\d+)\)', noite).groups())
    yield "quarto_criado", "caneca_noite", base(caneca, None, False, x + w / 2, y + h, w, h)
    quarto = ler("data/favores_mundo.rpy")
    lugares = re.search(r'"mesa": (\[\(.*\)\]),', quarto)[1]
    tamanhos = ast.literal_eval(re.search(r"FAVORES_QUARTO_TAM = (\{.*?\})", quarto, re.S)[1])
    for (x, y, escala, deitado), movel in zip(ast.literal_eval(lugares), ("quarto_cama", "quarto_criado", "quarto_cama")):
        for caminho in apoio:
            nome = caminho.rsplit("/", 1)[1].split(".")[0]
            if nome in LEMBRANCAS:
                w, h = tamanhos.get(nome, (150, 110))
                yield ponto(movel, nome, caminho, x, y, int(w * escala), int(h * escala * deitado))
    # Cenas
    for arq, movel in (("05_jantar", "mesa_cozinha"), ("11_catalogo", "balcao_g3")):
        for nome, x, y, w in re.findall(r'g3_objeto\("(\w+)", (\d+), (\d+), (\d+)', ler("story/favores/%s.rpy" % arq)):
            for m in ("mesinha_cozinha",) if nome == "jantar_panela_funda" else (movel, "balcao_g3_noite") if movel == "balcao_g3" else (movel,):
                yield ponto(m, nome, OBJ % nome, int(x), int(y), int(w))
    catalogo = ler("story/favores/11_catalogo_paginas.rpy")
    x, y = re.search(r"transform catalogo_expositor_retorno:.*?xpos (\d+).*?ypos (\d+)", catalogo, re.S).groups()
    for formato in ("catalogo", "vitrine"):
        for m in ("balcao_g3", "balcao_g3_noite"):
            yield ponto(m, "expositor_" + formato, OBJ % ("sergio_expositor_" + formato), int(x), int(y), int(re.search(r"objeto_apoiado\(caminho, (\d+)\)", catalogo)[1]))
    for arq, movel in (("18_conta_sopa", "mesinha_cozinha"), ("19_camisas", "banco_camisas")):
        for nome, x, y, w, giro in set(re.findall(r'trio_objeto\("(\w+\.\w+)", (\d+), (\d+), (\d+)(?:, giro=(-?\d+))?', ler("story/favores/%s.rpy" % arq))):
            movel, nome, pontos = ponto(movel, nome, "images/favores/objetos/" + nome, int(x), int(y), int(w))
            s, c = np.sin(np.radians(int(giro or 0))), np.cos(np.radians(int(giro or 0)))
            dx, dy = np.array(pontos).T - [[int(x)], [int(y)]]
            yield movel, nome, list(zip(int(x) + dx * c - dy * s, int(y) + dx * s + dy * c))
    texto = ler("data/planos_g2.rpy")
    for nome, x, y in re.findall(r'\("(feira_\w+)", (\d+), (\d+)\)', texto):
        for luz in ("", "_noite"):
            caminho = "images/planos_g2/feira/%s%s.webp" % (nome, luz)
            w, h = alfa(caminho, None).size
            yield "feira_mesa", nome + luz, base(caminho, None, nome == "feira_caderno_receitas", int(x) + w / 2.0, int(y) + h, w, h)
    vagas = dict((n, (int(x), int(y))) for n, x, y in re.findall(r'"(feira_\w+)": \((\d+), (\d+)\)', texto))
    for vaga, (x, y) in vagas.items():
        for nome, (w, h) in bloco(texto, "G2_FEIRA_TROCAS").items():
            yield ponto("feira_mesa", nome + " em " + vaga, OBJ % nome, x, y, w, h)
    for fundo, x, y, z in re.findall(r'"(bg \w+)": \((\d+), (\d+), ([\d.]+)\)', ler("scripts/mechanics/arte_objetos.rpy")):
        if fundo in TAMPOS:  # o quarto é conferido à parte
            caminho = "images/evolucao/jogabilidade/notebook_mesa_manha.png"
            w, h = alfa(caminho, None).size
            yield fundo, "notebook", base(caminho, (0, 0, w, h), False, int(x), int(y), w * float(z), h * float(z))


def tela(arquivo):
    """O fundo em tons de cinza, no corte 16:9 central."""
    with Image.open(JOGO / "images" / arquivo) as im:
        im = im.convert("RGBA")
        a = np.array(im.resize((1920, int(round(im.height * 1920.0 / im.width))), Image.LANCZOS)).astype(np.float32)
    corte = (a.shape[0] - 1080) // 2
    return cv2.GaussianBlur(a[..., :3].mean(2) * a[..., 3] / 255.0, (0, 0), 1)[corte:corte + 1080]


def arestas(cinza, tampo, alcance=22):
    """Por lado do contorno: a força da mudança no desenho a cada pixel de distância, de -alcance a +alcance."""
    saida = []
    for p, q in zip(tampo, tampo[1:] + tampo[:1]):
        p, d = np.array(p, float), np.array(q, float) - np.array(p, float)
        normal = np.array([-d[1], d[0]]) / np.hypot(*d)
        ao_longo = p + np.linspace(0.15, 0.85, 60)[:, None] * d
        pontos = ao_longo[:, None, :] + np.arange(-alcance, alcance + 1)[None, :, None] * normal
        v = cv2.remap(cinza, pontos[..., 0].astype(np.float32), pontos[..., 1].astype(np.float32), cv2.INTER_LINEAR)
        saida.append(np.abs(np.median(np.diff(v, axis=1), axis=0)))
    return saida


class Tampos(unittest.TestCase):
    def test_movel_no_mesmo_lugar_em_todas_as_variantes(self):
        self.assertEqual(set(VARIANTES) | SEM_VARIANTE | {"saude_consultorio_mesa_noite"}, set(TAMPOS))
        for movel, fundos in VARIANTES.items():
            marcadas = arestas(tela(fundos[0]), TAMPOS[movel])
            for fundo in fundos[1:]:
                for lado, (aqui, ali) in enumerate(zip(marcadas, arestas(tela(fundo), TAMPOS[movel]))):
                    onde = int(aqui.argmax())
                    if aqui[onde] > 15 and abs(onde - 22) <= 4:  # Só os lados que são mesmo a borda desenhada do móvel.
                        with self.subTest(movel=movel, fundo=fundo, lado=lado):
                            self.assertGreater(ali[onde - 4:onde + 5].max(), 0.33 * aqui[onde])

    def test_toda_variante_do_fundo_foi_conferida(self):
        fonte = "\n".join(p.read_text(encoding="utf-8") for p in JOGO.rglob("*.rpy") if "tests" not in p.parts)
        # Outros enquadramentos com o mesmo começo de nome; não recebem estes objetos.
        fora = ("_exterior_", "_cabeceira", "_noite_mesa", "_baia", "_quadro", "_vela", "_balcao", "_g3")
        for movel, fundos in VARIANTES.items():
            for nome, arquivo in re.findall(r'image bg (%s\w*) = [^"\n]*"images/([^"]+)"' % movel, fonte):
                if not any(f in nome[len(movel):] for f in fora) and not (movel == "favor_praca" and "_feira" not in nome):
                    with self.subTest(fundo=nome):
                        self.assertIn(arquivo, fundos)

    def test_base_dentro_do_tampo_com_margem(self):
        vistos = set()
        for movel, nome, pontos in objetos():
            vistos.add(movel)
            with self.subTest(movel=movel, objeto=nome):
                self.assertGreaterEqual(folga(TAMPOS[movel], pontos), exigida(TAMPOS[movel], pontos))
        self.assertEqual(vistos, set(TAMPOS))


if __name__ == "__main__":
    for movel, nome, pontos in objetos():
        f, e = folga(TAMPOS[movel], pontos), exigida(TAMPOS[movel], pontos)
        xs, ys = [p[0] for p in pontos], [p[1] for p in pontos]
        print("%-6s %-34s %-44s folga %6.1f  exigida %4.1f  x %d-%d y %d-%d" % ("ok" if f >= e else "FALTA", movel, nome, f, e, min(xs), max(xs), min(ys), max(ys)))
