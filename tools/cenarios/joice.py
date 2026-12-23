"""Grava no jogo a arte gerada para Joice: poses, planos e as versões do desenho.

  python tools/cenarios/joice.py <staging> [nome ...]

Cada nome é uma pasta de <staging> com out.png. Os pedidos estão em
docs/evolucao25d/prompts/joice.json. Sem nomes, refaz tudo o que houver.
"""

import sys
from pathlib import Path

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
}


def planos(staging, nome):
    im = tela(staging / nome / "out.png").convert("RGB")
    if nome == "lab-monitor":
        salva(im, IMAGENS / "evolucao/campus/planos/laboratorio_monitor.webp")
        return
    destino = IMAGENS / "evolucao/joice/planos"
    salva(im, destino / "escrivaninha.webp")
    # À noite a sala escurece e a luminária manda mais no quadro.
    salva(luz(im, (.70, .62, .72), (1560, 560, 560, 420), .55).convert("RGB"), destino / "escrivaninha_noite.webp")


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
            salva(recorta_pose(staging / nome / "out.png"), JOICE / POSES[nome])
        elif nome in ("lab-monitor", "mesa-casa"):
            planos(staging, nome)
        elif nome == "etiqueta":
            etiqueta(staging)
        elif nome == "versoes":
            versoes()


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
