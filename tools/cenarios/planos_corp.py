"""Monta os planos dos lugares da rota corporativa.

  python tools/cenarios/planos_corp.py <planos.json> <staging> [nome ...]

Cada lugar nasce de uma arte-chave e de duas edições dela: sem o móvel ("limpo") e só o
móvel sobre magenta ("meio"). O Codex desloca alguns pixels a cada edição; por isso a
edição é alinhada à chave e só decide a máscara: a cor do móvel e tudo o que não mudou no
fundo vêm da própria arte-chave. Grava em game/images/planos/<nome>_fundo.webp e _meio.webp.

planos.json: [{"nome", "chave", "limpo", "meio"}]; cada valor é um id do staging ou um caminho
dentro de game/. "sobe" e "estica" erguem o móvel acima da caixa de fala, como em planos_escritorios.py;
"espelha" troca os lados.
Sem "meio", o móvel pode vir de peças soltas sobre magenta: "no_meio" (na frente das
pessoas) e "no_fundo" (pintadas no fundo), listas de {"folha", "caixa", "escala", "em",
"luz": [r, g, b]}. "recorte" [x, y, largura] aproxima o fundo, em pixels da tela. "pessoas"
separa quem foi desenhado dentro da arte: lista de {"id", "arte", "partes": {arquivo: [x0, x1]}}.
"""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, TELA, sem_magenta  # noqa: E402
from planos_escritorios import subir  # noqa: E402


def abrir(staging, chave):
    return Image.open(JOGO / chave if "/" in chave else Path(staging) / chave / "out.png")


def encaixe(chave, edicao, mascara=None):
    """Deslocamento e escala que levam a edição de volta à chave."""
    cinza = [cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2GRAY).astype(np.float32) for im in (chave, edicao)]
    m = np.eye(2, 3, dtype=np.float32)
    criterio = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    cc, m = cv2.findTransformECC(cinza[0], cinza[1], m, cv2.MOTION_AFFINE, criterio, mascara, 5)
    return cc, m


def levar(im, m):
    a = np.array(im)
    borda = cv2.BORDER_REPLICATE if a.shape[2] == 3 else cv2.BORDER_CONSTANT
    return Image.fromarray(cv2.warpAffine(a, m, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=borda))


def pecas(staging, lista):
    quadro = Image.new("RGBA", TELA, (0, 0, 0, 0))
    for p in lista:
        im = abrir(staging, p["folha"])
        im = im if im.mode == "RGBA" else sem_magenta(im)
        im = im.crop(p.get("caixa") or (0, 0, *im.size))
        im = im.resize((round(im.width * p["escala"]), round(im.height * p["escala"])), Image.LANCZOS)
        a = np.array(im).astype(np.float32)
        a[..., :3] *= np.array(p.get("luz", (1, 1, 1)), np.float32)
        camada = Image.new("RGBA", TELA, (0, 0, 0, 0))
        camada.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)), tuple(p["em"]))
        quadro.alpha_composite(camada)
    return quadro


def pessoas(chave, staging, p):
    """Cada pessoa num arquivo do tamanho da tela, no lugar em que foi desenhada."""
    bruto = abrir(staging, p["id"]).convert("RGB").resize(chave.size)
    desenho = abrir(staging, p["arte"]).convert("RGB").resize(chave.size)
    recorte = sem_magenta(bruto)
    opaco = (np.array(recorte.getchannel("A")) > 200).astype(np.uint8)
    _, m = encaixe(desenho, bruto, cv2.erode(opaco, np.ones((9, 9))) * 255)
    figura = desenho.convert("RGBA")
    figura.putalpha(levar(recorte, m).getchannel("A"))
    fora = 255 - cv2.dilate(opaco, np.ones((41, 41))) * 255
    _, m = encaixe(chave, desenho, fora)
    figura = levar(figura, m).resize(TELA, Image.LANCZOS)
    for arquivo, (x0, x1) in p["partes"].items():
        so = Image.new("RGBA", TELA, (0, 0, 0, 0))
        so.paste(figura.crop((x0, 0, x1, TELA[1])), (x0, 0))
        so.save(JOGO / arquivo, optimize=True)


def montar(p, staging):
    chave = abrir(staging, p["chave"]).convert("RGB")
    saida = JOGO / "images" / "planos"
    aviso = []
    meio = None
    if p.get("meio"):
        bruto = abrir(staging, p["meio"]).convert("RGB").resize(chave.size)
        recorte = sem_magenta(bruto)
        opaco = (np.array(recorte.getchannel("A")) > 200).astype(np.uint8)
        cc, m = encaixe(chave, bruto, cv2.erode(opaco, np.ones((9, 9))) * 255)
        aviso.append("meio cc %.3f dx %.1f dy %.1f" % (cc, m[0, 2], m[1, 2]))
        recorte = levar(recorte, m)
        meio = chave.convert("RGBA")
        meio.putalpha(recorte.getchannel("A"))
    fundo = chave
    if p.get("limpo"):
        limpo = abrir(staging, p["limpo"]).convert("RGB").resize(chave.size)
        fora = np.full(chave.size[::-1], 255, np.uint8)
        if meio:
            fora[cv2.dilate((np.array(meio.getchannel("A")) > 8).astype(np.uint8), np.ones((41, 41))) > 0] = 0
        cc, m = encaixe(chave, limpo, fora)
        aviso.append("limpo cc %.3f dx %.1f dy %.1f" % (cc, m[0, 2], m[1, 2]))
        limpo = levar(limpo, m)
        # Longe do móvel, a arte-chave; perto dele, a edição, com passagem suave.
        troca = Image.fromarray(255 - fora).filter(ImageFilter.GaussianBlur(10))
        fundo = Image.composite(limpo, chave, troca)
    if p.get("recorte"):
        x, y, largura = p["recorte"]
        fundo = fundo.resize(TELA, Image.LANCZOS).crop((x, y, x + largura, y + largura * 9 // 16))
    for quem in p.get("pessoas", ()):
        pessoas(chave, staging, quem)
    if p.get("espelha"):
        fundo = fundo.transpose(Image.FLIP_LEFT_RIGHT)
        meio = meio.transpose(Image.FLIP_LEFT_RIGHT)
    fundo = fundo.resize(TELA, Image.LANCZOS)
    if p.get("no_fundo"):
        fundo.paste(pecas(staging, p["no_fundo"]), mask=pecas(staging, p["no_fundo"]).getchannel("A"))
    if p.get("no_meio"):
        pecas(staging, p["no_meio"]).save(saida / (p["nome"] + "_meio.webp"), quality=90, method=6)
    fundo.save(saida / (p["nome"] + "_fundo.webp"), quality=90, method=6)
    if meio:
        subir(meio.resize(TELA, Image.LANCZOS), p.get("sobe", 0), p.get("estica", 1000)).save(saida / (p["nome"] + "_meio.webp"), quality=90, method=6)
    print(p["nome"], *aviso, sep=" | ")


def main(planos, staging, *nomes):
    for p in json.loads(Path(planos).read_text("utf-8")):
        if not nomes or p["nome"] in nomes:
            montar(p, staging)


if __name__ == "__main__":
    main(*sys.argv[1:])
