"""Grava no jogo a arte gerada do campus e de Joice: poses sem magenta e planos no tamanho da tela.

  python tools/cenarios/g1.py <staging> [nome ...]

Cada nome é uma pasta de <staging> com out.png. Os pedidos estão em
docs/evolucao25d/prompts/g1.json. Sem nomes, refaz tudo o que houver.
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from planos import JOGO, TELA, sem_magenta  # noqa: E402

IMAGENS = JOGO / "images"
CAMPUS = IMAGENS / "evolucao/campus/planos"

POSES = {
    "helena-quadro": "characters/helena/quadro_neutral.png",
    "helena-mesa": "characters/helena/folhas_neutral.png",
    "helena-caixa": "characters/helena/caixa_neutral.png",
    "joice-mural": "characters/joice/mural_neutral.png",
    "colega": "characters/colega_optativa/neutral.png",
}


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


PLANOS = {"noite": noite, "quadro": quadro}


def main():
    staging, nomes = Path(sys.argv[1]), sys.argv[2:]
    for nome, destino in POSES.items():
        if (nome in nomes or not nomes) and (staging / nome / "out.png").exists():
            salva(sem_magenta(Image.open(staging / nome / "out.png")), IMAGENS / destino)
    for nome, faz in PLANOS.items():
        if nome in nomes or not nomes:
            faz(staging)


if __name__ == "__main__":
    main()
