"""Gera os apoios das poses para o jogo, inclusive quando a arte vem sob demanda."""

import hashlib
from io import BytesIO
from pathlib import Path

from PIL import Image


GAME = Path(__file__).resolve().parents[1] / "game"
DESTINO = GAME / "data/sombra_solas.rpy"
PASTAS = ("characters", "planos_g2/pessoas", "evolucao/figurinos", "evolucao/harmonizacao", "favores/personagens")

# Na escala da arte, cada apoio traz x, y, raio horizontal e desvio da canela.
# As variantes com a mesma base compartilham a medida quando só muda o rosto.
VALERIA = ((508, 1508, 44, -9), (570, 1377, 32, -10))
SERGIO = ((320, 1520, 74, 26), (628, 1499, 130, -39))
SERGIO_RETORNO = ((312, 1521, 84, 25), (621, 1503, 138, -34))
BENTO = ((337, 1511, 60, 41), (593, 1480, 111, -45))  # A guia chega abaixo dos pés.
JOICE = ((387, 1520, 46, 0), (584, 1522, 43, 0))  # A barra do vestido cobre os tornozelos.
MANUAIS = {
    "characters/co_mentora/neutral.png": VALERIA,
    "characters/co_mentora/serious.png": ((489, 1508, 44, -7), (556, 1431, 42, -11)),
    "evolucao/figurinos/co_mentora_retorno.png": VALERIA,
    "evolucao/figurinos/co_mentora_retorno_positive.png": VALERIA,
    "evolucao/figurinos/co_mentora_retorno_thinking.png": VALERIA,
    "evolucao/figurinos/co_solicitante_retorno.png": ((376, 1486, 111, 44), (683, 1509, 74, -59)),
    "evolucao/figurinos/co_solicitante_retorno_positive.png": ((375, 1490, 112, 45), (683, 1510, 77, -59)),
    "evolucao/figurinos/co_solicitante_retorno_thinking.png": ((375, 1488, 113, 47), (683, 1510, 76, -59)),
    "characters/colega_optativa/neutral.png": ((398, 1444, 85, 28), (653, 1378, 49, -24)),
    "characters/st_mobile/chegada.png": ((306, 1507, 64, 65), (740, 1438, 111, -95)),
    # A ponta do mocassim da direita cruza a divisão entre os tornozelos.
    "planos_g2/pessoas/iara_envelope.webp": ((420, 1493, 80, 32), (562, 1509, 68, -18)),
    # Na corrida só há um apoio. Os dois recortes usam o mesmo ponto no chão.
    "characters/co_dev/corrida.png": ((233, 1463, 49, 0),) * 2,
    "characters/developer_coding/corrida.png": ((229, 1485, 67, 0),) * 2,
    "characters/st_ceo/corrida.png": ((151, 1472, 63, 0),) * 2,
    # Recortes menores: medidos já ampliados para 1536 de altura e centrados na folha de 1024.
    "characters/joaos/atrasado.png": ((575, 1524, 66, 14),) * 2,
    "characters/joaos/goleiro.png": ((495, 1524, 65, -45),) * 2,
    "characters/joaos/goleiro_vinho.png": ((495, 1524, 65, -45),) * 2,
    # Agachados: a mão e o joelho também chegam perto do chão, e a medida automática não acha as solas.
    "characters/yasmin/giz.png": ((365, 1500, 91, -20), (490, 1481, 75, -35)),
    "characters/samuel/tampinha.png": ((322, 1485, 62, 25), (660, 1460, 108, -50)),
}
for expressao in ("neutral", "positive", "thinking"):
    MANUAIS[f"characters/sergio/{expressao}.png"] = SERGIO
    MANUAIS[f"characters/sergio/retorno_{expressao}.png"] = SERGIO_RETORNO
    MANUAIS[f"characters/bento/retorno_{expressao}.png"] = BENTO
    MANUAIS[f"characters/joice/celebracao_{expressao}.png"] = JOICE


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
        pes.append((x, y, round((c - a) * .54, 1), desvio))
    return tuple(pes)


def gerar():
    linhas = []
    resumo = hashlib.sha256()
    for pasta in PASTAS:
        for caminho in sorted((GAME / "images" / pasta).rglob("*"), key=lambda p: p.as_posix()):
            if caminho.suffix.lower() not in (".png", ".webp"):
                continue
            nome = caminho.relative_to(GAME).as_posix()
            dados = caminho.read_bytes()
            resumo.update(nome.encode("utf-8") + b"\0" + hashlib.sha256(dados).digest())
            with Image.open(BytesIO(dados)) as pose:
                pes = MANUAIS.get(nome.removeprefix("images/")) or medir(pose)
            if pes:
                linhas.append(f"    {nome!r}: {pes!r},\n")
    return (
        "# Gerado por python tools/sombra_solas.py\n"
        f"# Imagens de origem: {resumo.hexdigest()[:16]}\n"
        "define SOMBRA_SOLAS = {\n" + "".join(linhas) + "}\n"
    )


if __name__ == "__main__":
    DESTINO.write_text(gerar(), encoding="utf-8", newline="\n")
