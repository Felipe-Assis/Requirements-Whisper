"""Gera os apoios das poses para o jogo, inclusive quando a arte vem sob demanda."""

import hashlib
from io import BytesIO
from pathlib import Path

from PIL import Image


GAME = Path(__file__).resolve().parents[1] / "game"
DESTINO = GAME / "data/sombra_solas.rpy"


def medir(pose):
    if pose.size != (1024, 1536):
        return None
    if "A" not in pose.getbands():
        pose = pose.convert("RGBA")
    alfa = pose.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    caixa = alfa.getbbox()
    if not caixa or not 1380 < caixa[3] < 1536:
        return None
    base = caixa[3]

    # Um pé pode estar mais alto que o outro.
    for altura in (54, 78, 36, 100):
        faixa = [x for x in range(0, 1024, 4) if alfa.getpixel((x, base - altura))]
        vao, meio = max(((b - a, (a + b) // 2) for a, b in zip(faixa, faixa[1:])), default=(0, 0))
        if vao >= 12:
            break
    else:
        return None

    pes = []
    for inicio, fim in ((0, meio), (meio, 1024)):
        sola = alfa.crop((inicio, base - 94, fim, base)).getbbox()
        if not sola:
            return None
        a, b, c, d = sola
        if not 42 <= c - a <= 236 or d - b < 36:
            return None
        # O centro do retângulo no SDK preserva o meio pixel nas larguras ímpares.
        x = inicio + (a + c) / 2
        y = base - 94 + d - 6
        esquerda = max(inicio, int(x) - 150)
        direita = min(fim, int(x) + 150)
        perna = alfa.crop((esquerda, y - 380, direita, y - 372)).getbbox()
        desvio = 0
        if perna and 32 < perna[2] - perna[0] < 175:
            desvio = esquerda + (perna[0] + perna[2]) / 2 - x
        pes.append((x, y, (c - a) * .54, desvio))
    return tuple(pes)


def gerar():
    linhas = []
    resumo = hashlib.sha256()
    for pasta in ("images/characters", "images/planos_g2/pessoas"):
        for caminho in sorted((GAME / pasta).rglob("*"), key=lambda p: p.as_posix()):
            if caminho.suffix.lower() not in (".png", ".webp"):
                continue
            nome = caminho.relative_to(GAME).as_posix()
            dados = caminho.read_bytes()
            resumo.update(nome.encode("utf-8") + b"\0" + hashlib.sha256(dados).digest())
            with Image.open(BytesIO(dados)) as pose:
                pes = medir(pose)
            if pes:
                linhas.append(f"    {nome!r}: {pes!r},\n")
    return (
        "# Gerado por python tools/sombra_solas.py\n"
        f"# Imagens de origem: {resumo.hexdigest()[:16]}\n"
        "define SOMBRA_SOLAS = {\n" + "".join(linhas) + "}\n"
    )


if __name__ == "__main__":
    DESTINO.write_text(gerar(), encoding="utf-8", newline="\n")
