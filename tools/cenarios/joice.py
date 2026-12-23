"""Grava no jogo a arte gerada para Joice: poses, planos e as versões do desenho.

  python tools/cenarios/joice.py <staging> [nome ...]

Cada nome é uma pasta de <staging> com out.png. Os pedidos estão em
docs/evolucao25d/prompts/joice.json. Sem nomes, refaz tudo o que houver.
"""

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g1 import IMAGENS, luz, recorta_pose, salva, tela  # noqa: E402

JOICE = IMAGENS / "characters/joice"
POSES = {
    "joice-notebook": "notebook_neutral.png",
    "joice-lab": "lab_neutral.png",
    "joice-hd": "hd_neutral.png",
    "joice-escrivaninha": "escrivaninha_neutral.png",
    "joice-abraco": "abraco_neutral.png",
    "joice-selfie": "selfie_neutral.png",
    # Segunda leva: edições dos desenhos originais dela, com o mesmo corpo e o mesmo traço.
    "abraco": "abraco_neutral.png",
    "notebook": "notebook_neutral.png",
    "cafe": "cafe_neutral.png",
    "cafe-positive": "cafe_positive.png",
    "mural": "mural_neutral.png",
    "celular": "celular_neutral.png",
    "hd": "hd_neutral.png",
    "hd-thinking": "hd_thinking.png",
    "hd-positive": "hd_positive.png",
    "lab": "lab_neutral.png",
    "lab-thinking": "lab_thinking.png",
    "lab-positive": "lab_positive.png",
    "escrivaninha": "escrivaninha_neutral.png",
    "escrivaninha-thinking": "escrivaninha_thinking.png",
    "escrivaninha-positive": "escrivaninha_positive.png",
    "tapete": "tapete_neutral.png",
    "tapete-thinking": "tapete_thinking.png",
}
# Planos em que ela senta sem móvel recortado: a sombra do assento (x, y, rx, ry) já vai no fundo.
SENTADA = {
    "tapete-dia": ((700, 1005, 330, 60),),
    "tapete-tarde": ((700, 1005, 330, 60),),
    "tapete-noite": ((700, 1005, 330, 60),),
    "sofa-chuva": ((665, 572, 130, 26), (782, 628, 92, 18)),
    "chao-dia": ((850, 616, 232, 48),),
    "chao-tarde": ((850, 616, 232, 48),),
    "chao-noite": ((850, 616, 232, 48),),
}


def so_a_figura(im):
    """Tira os pontos soltos e o reflexo roxo que o recorte do magenta deixa entre os cachos."""
    a = np.array(im)
    perto = cv2.distanceTransform((a[..., 3] > 230).astype(np.uint8), cv2.DIST_L2, 5) < 20
    cor = a[..., :3].astype(int)
    roxo = np.where(perto & (cor.max(axis=2) < 170), np.minimum(cor[..., 0], cor[..., 2]) - cor[..., 1], 0).clip(0)
    a[..., 0] -= roxo.astype(np.uint8)
    a[..., 2] -= roxo.astype(np.uint8)
    _, partes, medidas, _ = cv2.connectedComponentsWithStats((a[..., 3] > 0).astype(np.uint8))
    a[partes != 1 + medidas[1:, cv2.CC_STAT_AREA].argmax()] = 0
    return Image.fromarray(a, "RGBA")


def area_da_blusa(a):
    """A malha marrom entre as bordas da jaqueta, com o colar por cima, até o contorno."""
    lab = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2LAB)
    m = cv2.inRange(lab, (46, 137, 129), (124, 151, 147)) // 255
    fora = np.ones_like(m)
    fora[285:625, 385:600] = 0
    m[fora > 0] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8))
    contornos, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return cv2.drawContours(np.zeros_like(m), [max(contornos, key=cv2.contourArea)], -1, 1, -1)


def blusa(staging):
    """Só a blusa muda na pose do abraço: o resto do desenho fica ponto por ponto igual."""
    pose = np.array(Image.open(JOICE / "abraco_neutral.png").convert("RGBA"))
    nova = np.array(Image.open(staging / "abraco-blusa/out.png").convert("RGB"))
    original = np.array(Image.open(JOICE / "campus_laugh.png").convert("RGBA"))
    area = area_da_blusa(nova)
    # A cor da malha é a do desenho original; o colar fica de fora da conta.
    ganho = np.median(original[area_da_blusa(original) > 0][:, :3], axis=0) / np.median(nova[area > 0], axis=0)
    cor = nova * np.where((nova.max(axis=2) < 150)[..., None], ganho, 1.0)
    # Dois pontos além da malha: a emenda cai no contorno escuro da jaqueta.
    junta = cv2.dilate(area | area_da_blusa(pose), np.ones((5, 5), np.uint8)).astype(np.float32)
    junta = cv2.GaussianBlur(junta, (0, 0), 0.8)[..., None]
    pose[..., :3] = (pose[..., :3] * (1 - junta) + cor * junta).clip(0, 255).round().astype(np.uint8)
    salva(Image.fromarray(pose, "RGBA"), JOICE / "abraco_neutral.png")


def planos(staging, nome):
    im = tela(staging / nome / "out.png").convert("RGB")
    if nome == "lab-monitor":
        salva(im, IMAGENS / "evolucao/campus/planos/laboratorio_monitor.webp")
        return
    destino = IMAGENS / "evolucao/joice/planos"
    if nome in SENTADA:
        a = np.asarray(im).astype(np.float32)
        yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
        # No sol da tarde, a sombra cinza deixava o tapete amarelo esverdeado.
        forca = np.array((.36, .46, .46) if nome == "chao-tarde" else (.42, .42, .42))
        for x, y, rx, ry in SENTADA[nome]:
            a *= 1 - forca * np.exp(-(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2) ** 2)[..., None]
        salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), destino / (nome.replace("-", "_") + ".webp"))
        return
    salva(luz(im, (1.02, 1.10, 1.20)).convert("RGB"), destino / "escrivaninha.webp")
    salva(luz(im, (1.0, .93, .84)).convert("RGB"), destino / "escrivaninha_tarde.webp")
    # À noite a sala escurece e a luminária manda mais no quadro.
    salva(luz(im, (.74, .62, .50), (1560, 560, 620, 460), .50).convert("RGB"), destino / "escrivaninha_noite.webp")


def etiqueta(staging):
    im = recorta_pose(staging / "etiqueta/out.png")
    im = im.crop(im.getchannel("A").point(lambda v: 255 * (v > 40)).getbbox())
    im.thumbnail((620, 620), Image.LANCZOS)
    salva(im, IMAGENS / "favores/objetos/versoes_etiqueta.png")


def versoes():
    """O mesmo detalhe do caderno em cada arquivo: inteiro, reduzido, ampliado depois de reduzido e o antigo."""
    caderno = Image.open(IMAGENS / "evolucao/joice/caderno_colecao.png").convert("RGB")
    e = caderno.width / 930
    tamanho = (960, 720)

    def detalhe(x, y, largura):
        return caderno.crop([round(v * e) for v in (x, y, x + largura, y + largura * .75)]).resize(tamanho, Image.LANCZOS)

    novo, antigo = detalhe(700, 42, 190), detalhe(296, 52, 160)
    pequeno = novo.resize((60, 45), Image.LANCZOS)
    destino = IMAGENS / "favores/artefatos"
    salva(novo, destino / "versoes_inteira.webp")
    salva(antigo, destino / "versoes_antiga.webp")
    salva(pequeno.resize(tamanho, Image.NEAREST), destino / "versoes_reduzida.webp")
    salva(pequeno.resize(tamanho, Image.BICUBIC), destino / "versoes_ampliada.webp")


def main(staging, nomes):
    nomes = nomes or [p.parent.name for p in sorted(staging.glob("*/out.png"))] + ["versoes"]
    for nome in nomes:
        if nome in POSES:
            salva(so_a_figura(recorta_pose(staging / nome / "out.png")), JOICE / POSES[nome])
        elif nome in ("lab-monitor", "mesa-casa", *SENTADA):
            planos(staging, nome)
        elif nome == "abraco-blusa":
            blusa(staging)
        elif nome == "etiqueta":
            etiqueta(staging)
        elif nome == "versoes":
            versoes()


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
