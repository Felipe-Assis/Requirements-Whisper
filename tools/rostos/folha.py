"""Monta as folhas de cabeças que o Codex edita para os rostos vivos.

  python tools/rostos/folha.py <staging> <pose> [<pose> ...]

<pose> é o caminho do sprite dentro de game/, por exemplo
images/characters/developer_ai/positive.png. Cada folha 1024x1536 leva seis
cabeças ampliadas, então uma imagem gerada atende seis poses. Grava
<staging>/<folha>.png, <staging>/folhas.json (o que há em cada célula) e
<staging>/tarefas.json, pronto para tools/arte/gerar_codex.py. Depois de gerar:
python tools/rostos/recortar.py <staging>
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
JOGO = RAIZ / "game"
CELULA, COLUNAS, LINHAS = 512, 2, 3
FUNDO = (200, 204, 200)

PROMPT = (
    "Edite a imagem anexada: uma folha 1024x1536 com cabeças de personagens de visual novel numa grade de "
    "2 colunas por 3 linhas, uma cabeça por célula de 512x512. Em CADA cabeça mude SOMENTE duas coisas: "
    "(1) os dois olhos fechados naturalmente, como no meio de um piscar: pálpebra lisa na cor da pele e um traço "
    "escuro curvo de cílios na altura da pálpebra de baixo, sem íris nem branco do olho; "
    "(2) a boca trocada: se está ABERTA na imagem, fechada num sorriso leve, só com um traço, na mesma posição; "
    "se está FECHADA, aberta de leve como quem fala uma vogal curta, pequena, com interior escuro simples, na mesma posição. "
    "Barba, bigode, óculos, mão no queixo e brincos ficam exatamente como estão, por cima ou em volta. "
    "Sobrancelhas, nariz, contorno do rosto, cabelo, orelhas, roupa, fundo cinza liso e linhas da grade idênticos: "
    "mesma posição, mesmo tamanho, mesmas cores e mesmo traço de cada cabeça dentro da sua célula. Não recentre, "
    "não redimensione, não acrescente halo, contorno claro, sombra ou texto. Saída em 1024x1536."
)


def caixa_da_cabeca(im):
    """Quadrado em volta da cabeça. A figura começa no topo do cabelo e a
    largura é medida nas primeiras linhas, antes de os ombros abrirem."""
    alfa = im.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    topo = alfa.getbbox()[1]
    faixa = alfa.crop((0, topo, im.width, topo + 150)).getbbox()
    lado = max(260, min(400, int((faixa[2] - faixa[0]) * 1.6)))
    x = (faixa[0] + faixa[2]) // 2 - lado // 2
    return (x, topo - 8, x + lado, topo - 8 + lado)


def main(staging, poses):
    staging.mkdir(parents=True, exist_ok=True)
    folhas, tarefas = {}, []
    por_folha = COLUNAS * LINHAS
    for n in range(0, len(poses), por_folha):
        fid = f"folha{n // por_folha + 1:02d}"
        folha = Image.new("RGB", (CELULA * COLUNAS, CELULA * LINHAS), FUNDO)
        folhas[fid] = []
        for i, pose in enumerate(poses[n:n + por_folha]):
            im = Image.open(JOGO / pose).convert("RGBA")
            caixa = caixa_da_cabeca(im)
            cabeca = im.crop(caixa).resize((CELULA, CELULA), Image.LANCZOS)
            origem = (i % COLUNAS * CELULA, i // COLUNAS * CELULA)
            folha.paste(cabeca, origem, cabeca)
            folhas[fid].append({"pose": pose, "caixa": caixa, "origem": origem})
        d = ImageDraw.Draw(folha)
        for c in range(1, COLUNAS):
            d.line((c * CELULA, 0, c * CELULA, folha.height), fill=(120, 120, 120), width=2)
        for li in range(1, LINHAS):
            d.line((0, li * CELULA, folha.width, li * CELULA), fill=(120, 120, 120), width=2)
        arquivo = staging / f"{fid}.png"
        folha.save(arquivo)
        tarefas.append({"id": fid, "prompt": PROMPT, "refs": [arquivo.resolve().as_posix()]})
    (staging / "folhas.json").write_text(json.dumps(folhas, indent=1), encoding="utf-8")
    (staging / "tarefas.json").write_text(json.dumps(tarefas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(folhas), "folhas para", len(poses), "poses em", staging)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
