"""Mais uma forma de boca para quem só alternava boca fechada e dentes cerrados.

  python tools/rostos/bocas.py folhas <staging> <tipo> <pose> [<pose> ...]     (tipos em BOCAS)
  python tools/rostos/bocas.py recortar <staging> [--trocar <pose> ...] [--ajustes a.json]

Chaves opcionais do registro (data/rostos.json), além de "olhos" e "boca":
  boca_aberta  o desenho original mostra os dentes; "boca" é a fechada.
  boca_dentes  o desenho original é de boca fechada; "boca" é a aberta.
Sem elas a pose alterna o original com "boca", como sempre.

"folhas" soma folhas de seis rostos em <staging> para tools/arte/gerar_codex.py.
"recortar" usa os recortes que já existem para saber onde fica a boca, grava as
peças e o registro e monta conferencia-NN.png, que precisa ser olhada. Nas poses
de --trocar a forma nova toma o lugar da que já existe (a aberta, se a pose tem
"boca_aberta"; senão "boca"). --jogo lê os sprites de outra pasta game/ (antes de
"folhas" ou "recortar"); --saida grava em outra. Lábios quase da cor da pele no
original: a força fica em labio_claro.json.
"""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

import folha as F
import recortar as R

CELULA = F.CELULA
# Os filtros de recortar.py contam com um rosto de uns 400 px.
LADO = 400
# Original fechado e troca antiga de dentes cerrados: a boca aberta passa a ser "boca".
DENTES_NA_TROCA = {"images/characters/joice/mesa_caring.png", "images/characters/joice/mesa_thinking.png"}
BOCAS = {
    "aberta": (
        "a boca ABERTA de quem está falando, no meio de um 'á' numa conversa calma: abertura arredondada, um pouco mais "
        "estreita que a boca original, com altura de mais ou menos metade da largura, interior escuro cor de vinho, só a "
        "ponta dos dentes de cima e um pouco da língua rosada embaixo. Não é risada, grito nem susto: sobra bastante "
        "queixo entre o lábio de baixo e o contorno do rosto, e o cavanhaque ou a barba não são cobertos"
    ),
    "fechada": "a boca FECHADA num sorriso leve, só com um traço, sem dentes",
    # Quem tem lábios pintados no original: só um traço ou um buraco escuro parece outra pessoa.
    "aberta_labios": (
        "a boca entreaberta de quem está falando, no meio de uma sílaba numa conversa calma, COM OS DOIS LÁBIOS DESENHADOS: o lábio "
        "de cima e o lábio de baixo continuam cheios, com a mesma cor de batom, o mesmo brilho, a mesma espessura e a mesma largura que "
        "têm na imagem, contornando a abertura inteira. Eles só se afastam um pouco. A abertura é pequena; dentro dela, vinho médio "
        "(nunca preto) com a ponta dos dentes de cima e um pouco da língua rosada. O ar do rosto é o mesmo: quem está sério, pensativo "
        "ou preocupado continua assim, com os cantos da boca como estavam, sem virar sorriso; quem sorri continua sorrindo"
    ),
    "aberta_lisa": (
        "a boca entreaberta de quem está falando, no meio de uma sílaba numa conversa calma, no traço fino do desenho e sem batom: "
        "abertura pequena, pouco mais estreita que a boca original, com a mesma inclinação; dentro dela, vinho médio (nunca preto) com a "
        "ponta dos dentes de cima e um pouco da língua rosada, e um traço curto de sombra sob o lábio de baixo. Se há bigode, ele fica "
        "exatamente como está e a abertura começa encostada embaixo dele. O ar do rosto é o mesmo: quem está sério, pensativo ou "
        "preocupado continua assim, sem virar sorriso"
    ),
    "fechada_labios": (
        "a boca FECHADA, em repouso, COM OS DOIS LÁBIOS DESENHADOS: lábio de cima e lábio de baixo cheios, encostados um no outro, com a "
        "mesma cor de batom, o mesmo brilho e a mesma espessura que têm em volta da boca aberta da imagem, e a linha escura fina entre "
        "eles. Sem dentes. Nunca só um traço. O ar do rosto é o mesmo: quem sorri fecha num sorriso leve; quem está sério ou preocupado "
        "fecha sério"
    ),
    "fechada_seria": (
        "a boca FECHADA, em repouso e SÉRIA, só com um traço fino quase reto, sem dentes, sem batom e sem lábios cheios, com um traço curto "
        "de sombra embaixo. Os cantos NÃO sobem: nunca um sorriso, porque o rosto está sério, pensativo ou assustado. Se há bigode ou "
        "barba, os fios ficam exatamente como estão"
    ),
    "olhos": "",
}
PROMPT_OLHOS = (
    "Edite a imagem anexada: uma folha 1024x1536 com cabeças de personagens de visual novel numa grade de 2 colunas por "
    "3 linhas, uma cabeça por célula de 512x512. Em CADA cabeça mude SOMENTE os dois olhos: fechados, no meio de um piscar, com a "
    "pálpebra lisa na cor da pele, uma dobra fina e clara da pálpebra e um traço escuro de cílios curvado PARA BAIXO (como um U aberto), "
    "na altura da pálpebra de baixo, na mesma inclinação dos olhos originais. Sem íris nem branco do olho, sem sobra do traço do olho aberto. "
    "As SOBRANCELHAS ficam idênticas: mesma forma, mesma altura, mesma inclinação e mesma cor. Boca, nariz, óculos, barba, mão no queixo, "
    "contorno do rosto, cabelo, orelhas, roupa, fundo cinza liso e linhas da grade idênticos: mesma posição, mesmo tamanho, mesmas cores e "
    "mesmo traço de cada cabeça dentro da sua célula. Não recentre, não redimensione, não acrescente halo, contorno claro, sombra ou texto. "
    "Células vazias continuam vazias. Saída em 1024x1536."
)
PROMPT = (
    "Edite a imagem anexada: uma folha 1024x1536 com cabeças de personagens de visual novel numa grade de 2 colunas por "
    "3 linhas, uma cabeça por célula de 512x512. Em CADA cabeça mude SOMENTE a boca: {boca}, na mesma posição "
    "e inclinação da boca original, no mesmo traço e com a mesma cor de lábio da personagem. O queixo e o contorno do "
    "rosto não mudam. Barba, bigode, óculos, mão no queixo e brincos ficam exatamente como estão, por cima ou em volta. "
    "Olhos, sobrancelhas, nariz, contorno do rosto, cabelo, orelhas, roupa, fundo cinza liso e linhas da grade idênticos: mesma "
    "posição, mesmo tamanho, mesmas cores e mesmo traço de cada cabeça dentro da sua célula. Não recentre, não "
    "redimensione, não acrescente halo, contorno claro, sombra ou texto. Células vazias continuam vazias. Saída em 1024x1536."
)


def caixa(jogo, peca):
    w, h = Image.open(jogo / peca["arquivo"]).size
    x, y = peca["pos"]
    return np.array([x, y, x + w, y + h], float)


def medidas(jogo, pose, pecas, ajuste=None):
    """(caixa quadrada do rosto, caixa da boca no original, distância olhos-boca)."""
    boca = np.array(ajuste, float) if ajuste else caixa(jogo, pecas["boca"])
    im = Image.open(jogo / pose)
    if "olhos" not in pecas:
        x0, y0, x1, y1 = F.caixa_da_cabeca(im.convert("RGBA"))
        return (x0, y0, x1, y1), boca, (x1 - x0) * 0.22
    olhos = caixa(jogo, pecas["olhos"])
    dist = (boca[1] + boca[3] - olhos[1] - olhos[3]) / 2
    lado = int(round(max(4.3 * dist, 1.9 * (olhos[2] - olhos[0]))))
    cx, cy = (olhos[0] + olhos[2] + boca[0] + boca[2]) / 4, olhos[1:4:2].mean() * 0.65 + boca[1:4:2].mean() * 0.35
    x0, y0 = int(round(cx - lado / 2)), int(round(cy - lado / 2))
    return (x0, y0, x0 + lado, y0 + lado), boca, dist


def folhas(staging, jogo, tipo, poses, ajustes):
    staging.mkdir(parents=True, exist_ok=True)
    registro = json.loads((jogo / "data/rostos.json").read_text("utf-8"))
    arq = staging / "folhas.json"
    todas = json.loads(arq.read_text("utf-8")) if arq.exists() else {}
    tarefas = json.loads((staging / "tarefas.json").read_text("utf-8")) if todas else []
    base = sum(k.startswith(tipo + "-") for k in todas)
    for n in range(0, len(poses), 6):
        fid = f"{tipo}-{base + n // 6 + 1:02d}"
        tela = Image.new("RGB", (CELULA * 2, CELULA * 3), F.FUNDO)
        todas[fid] = []
        for i, pose in enumerate(poses[n:n + 6]):
            c = medidas(jogo, pose, registro[pose], ajustes.get(pose))[0]
            rosto = Image.open(jogo / pose).convert("RGBA").crop(c).resize((CELULA, CELULA), Image.LANCZOS)
            origem = (i % 2 * CELULA, i // 2 * CELULA)
            tela.paste(rosto, origem, rosto)
            todas[fid].append({"pose": pose, "caixa": c, "origem": origem, "tipo": tipo})
        d = ImageDraw.Draw(tela)
        d.line((CELULA, 0, CELULA, tela.height), fill=(120, 120, 120), width=2)
        for li in (1, 2):
            d.line((0, li * CELULA, tela.width, li * CELULA), fill=(120, 120, 120), width=2)
        tela.save(staging / f"{fid}.png")
        tarefas.append({"id": fid, "prompt": PROMPT_OLHOS if tipo == "olhos" else PROMPT.format(boca=BOCAS[tipo]), "refs": [(staging / f"{fid}.png").resolve().as_posix()]})
    arq.write_text(json.dumps(todas, indent=1), encoding="utf-8")
    (staging / "tarefas.json").write_text(json.dumps(tarefas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(todas), "folhas em", staging)


def queixo(base, regiao, boca):
    """Onde o original manda: traços longos que saem da área, menos os da própria boca."""
    escuro = (cv2.cvtColor(base, cv2.COLOR_RGB2GRAY) < 90).astype(np.uint8)
    n, rot, st, _ = cv2.connectedComponentsWithStats(escuro)
    m = np.zeros_like(escuro)
    x0, y0, x1, y1 = boca
    for i in range(1, n):
        alvo = rot == i
        if max(st[i, 2], st[i, 3]) < 45 or not (alvo & (regiao > 0)).any() or not (alvo & (regiao == 0)).any():
            continue
        if alvo[y0:y1, x0:x1].sum() < 0.2 * alvo.sum():
            m[alvo] = 1
    return m


def chave_da_peca(item, pecas, trocar):
    """Chave do registro que recebe a peça."""
    if item["tipo"] == "olhos":
        return "olhos"
    forma = item["tipo"].split("_")[0]
    if item["pose"] in trocar and not (forma == "aberta" and "boca_aberta" in pecas):
        return "boca"
    return "boca_" + forma


# Quem tem no original lábios quase da cor da pele: quanto da cor de batom da folha volta para o tom da pele.
LABIO_CLARO = json.loads((Path(__file__).parent / "labio_claro.json").read_text("utf-8"))


def clarear_labios(rgba, quanto):
    lab = cv2.cvtColor(rgba[..., :3].astype(np.float32) / 255, cv2.COLOR_RGB2LAB)
    solido = rgba[..., 3] > 200
    pele = np.median(lab[solido & (lab[..., 0] > np.percentile(lab[..., 0][solido], 50))], axis=0)
    # Só o lábio: mais vermelho que a pele e sem ser traço nem interior da boca.
    peso = np.clip((lab[..., 1] - pele[1] - 2) / 6, 0, 1) * np.clip((lab[..., 0] - pele[0] * 0.5) / (pele[0] * 0.12), 0, 1)
    peso = cv2.GaussianBlur(peso.astype(np.float32), (0, 0), 0.6)[..., None] * quanto
    cor = cv2.cvtColor((lab + (pele - lab) * peso).astype(np.float32), cv2.COLOR_LAB2RGB)
    return np.dstack([(cor * 255).clip(0, 255).round().astype(np.uint8), rgba[..., 3]])


def processar(jogo, saida, item, tela, registro, ajuste, chave):
    pose, pecas = item["pose"], registro[item["pose"]]
    im = Image.open(jogo / pose).convert("RGBA")
    _, cx_boca, dist = medidas(jogo, pose, pecas, ajuste)
    x0, y0, x1, y1 = item["caixa"]
    lado = x1 - x0
    fator = LADO / lado
    rosto = im.crop((x0, y0, x1, y1)).resize((LADO, LADO), Image.LANCZOS)
    fundo = Image.new("RGBA", rosto.size, (*F.FUNDO, 255))
    base = np.array(Image.alpha_composite(fundo, rosto).convert("RGB"))
    alfa = np.array(rosto.getchannel("A"))
    ox, oy = item["origem"]
    nova = tela.crop((ox + 3, oy + 3, ox + CELULA - 3, oy + CELULA - 3))
    quadro = Image.new("RGB", (LADO, LADO), F.FUNDO)
    quadro.paste(nova.resize((395, 395), Image.LANCZOS), (2, 2))
    nova, _, cc = R.alinhar(base, np.array(quadro))
    dif = cv2.GaussianBlur(np.abs(base.astype(int) - nova.astype(int)).max(axis=2).astype(np.float32), (0, 0), 1.0)
    lista, rotulos, forte = R.manchas(dif, alfa)
    # Área onde a boca pode mudar: folga para os lados e, se ela abre, mais para baixo (na fechada, isso pegaria o queixo).
    abaixo = 0.08 if item["tipo"].startswith("fechada_") else 0.2 if "_" in item["tipo"] else 0.42
    c = cx_boca + np.array([-0.3, -0.1, 0.3, abaixo]) * dist
    if chave == "olhos":
        c = caixa(jogo, pecas["olhos"])
    a, b, e, g = np.clip(((c - [x0, y0, x0, y0]) * fator).round().astype(int), 0, LADO)
    dentro = np.zeros_like(forte)
    dentro[b:g, a:e] = 1
    pesos = {m["rotulo"]: float((dif * forte * dentro)[rotulos == m["rotulo"]].sum()) for m in lista}
    maior = max(pesos.values(), default=0)
    if maior == 0:
        print(pose, "sem boca nova")
        return None
    regiao = np.isin(rotulos, [r for r, p in pesos.items() if p > 0.05 * maior]) & (forte > 0) & (dentro > 0)
    regiao = regiao.astype(np.uint8)
    imagem, (px, py), desvio = R.peca(base, nova, alfa, regiao)
    o = ((cx_boca - [x0, y0, x0, y0]) * fator).round().astype(int).clip(0, LADO)
    m = queixo(base, cv2.dilate(regiao, np.ones((15, 15), np.uint8)), o)
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    # A boca encostada na barba faz um traço só com ela: onde ela estava, vale o desenho novo.
    m[o[1] - 4:o[3] + 4, o[0] - 6:o[2] + 6] = 0
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0)
    # De volta ao tamanho do sprite, com a cor multiplicada pelo alfa para a borda não escurecer.
    cheio = np.zeros((LADO, LADO, 4), np.float32)
    cheio[py:py + imagem.height, px:px + imagem.width] = np.array(imagem)
    if chave == "olhos":
        m[:] = 0
    canal = cheio[..., 3:] * (1 - m[..., None])
    cheio = np.dstack([cheio[..., :3] * canal / 255, canal])
    cheio = cv2.resize(cheio, (lado, lado), interpolation=cv2.INTER_AREA if lado < LADO else cv2.INTER_LINEAR)
    canal = cheio[..., 3:]
    cor = np.where(canal > 2, cheio[..., :3] * 255 / np.maximum(canal, 1), 0)
    rgba = np.dstack([cor, np.where(canal > 2, canal, 0)]).clip(0, 255).round().astype(np.uint8)
    ys, xs = np.where(rgba[..., 3] > 0)
    rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    if chave != "olhos" and pose in LABIO_CLARO:
        rgba = clarear_labios(rgba, LABIO_CLARO[pose])
    # O nome pode vir de outra forma (os dentes de mesa_caring estão em __boca): quem já tem arquivo fica com ele.
    arquivo = pecas[chave]["arquivo"] if chave in pecas else R.nome_da_peca(pose, chave)
    (saida / arquivo).parent.mkdir(parents=True, exist_ok=True)
    imagem, canto = Image.fromarray(rgba, "RGBA"), (int(xs.min()) + x0, int(ys.min()) + y0)
    if chave != "olhos" and pose in R.CONTORNO_DA_BOCA:
        imagem, canto = R.dentro_do_contorno(imagem, canto, R.CONTORNO_DA_BOCA[pose])
    imagem.save(saida / arquivo, lossless=True, method=6)
    aviso = [f"cor longe: {desvio}"] if max(abs(desvio)) > 14 else []
    if cc < 0.9:
        aviso.append(f"alinhamento {cc:.3f}")
    print(f"{pose[len('images/'):]:52s} {item['tipo']:8s} cc {cc:.3f}", "; ".join(aviso) or "ok")
    return {"arquivo": arquivo, "pos": list(canto)}


def conferencia(jogo, saida, linhas, arquivo):
    """Original e cada forma de boca, ampliados."""
    s = 420
    cols = ("", "boca", "boca_dentes", "boca_aberta", "olhos")
    tela = Image.new("RGB", (s * len(cols), (s + 22) * len(linhas)), (142, 168, 152))
    d = ImageDraw.Draw(tela)
    for n, (pose, cx, pecas) in enumerate(linhas):
        for c, qual in enumerate(cols):
            y = n * (s + 22) + 22
            if qual and qual not in pecas:
                continue
            quadro = Image.open(jogo / pose).convert("RGBA")
            if qual:
                p = pecas[qual]
                onde = saida if (saida / p["arquivo"]).exists() else jogo
                quadro.alpha_composite(Image.open(onde / p["arquivo"]).convert("RGBA"), tuple(p["pos"]))
            quadro = quadro.crop(cx).resize((s, s), Image.LANCZOS)
            tela.paste(quadro, (c * s, y), quadro)
            d.text((c * s + 4, y - 16), pose[7:] if not qual else qual, fill="black")
    tela.save(arquivo)


def recortar(staging, jogo, saida, ajustes, trocar):
    base = json.loads((jogo / "data/rostos.json").read_text("utf-8"))
    registro = json.loads(json.dumps(base))
    linhas = []
    for fid, itens in json.loads((staging / "folhas.json").read_text("utf-8")).items():
        pronta = staging / fid / "out.png"
        if not pronta.exists():
            print(fid, "ainda não gerada")
            continue
        tela = Image.open(pronta).convert("RGB")
        if tela.size != (1024, 1536):
            tela = tela.resize((1024, 1536), Image.LANCZOS)
        for item in itens:
            pose = item["pose"]
            chave = chave_da_peca(item, base[pose], trocar)
            nova = processar(jogo, saida, item, tela, base, ajustes.get(pose), chave)
            if nova is None:
                continue
            if chave in ("boca", "olhos") or pose in trocar:
                registro[pose][chave] = nova
            elif pose in DENTES_NA_TROCA:
                registro[pose].update(boca=nova, boca_dentes=base[pose].get("boca_dentes", base[pose]["boca"]))
            else:
                registro[pose][chave] = nova
            linhas.append((pose, item["caixa"], registro[pose]))
    destino = saida / "data/rostos.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(dict(sorted(registro.items())), indent=1) + "\n", encoding="utf-8")
    for n in range(0, len(linhas), 6):
        conferencia(jogo, saida, linhas[n:n + 6], staging / f"conferencia-{n // 6 + 1:02d}.png")
    print(len(linhas), "poses com boca nova")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--jogo", type=Path, default=R.JOGO)
    acoes = p.add_subparsers(dest="acao", required=True)
    f = acoes.add_parser("folhas")
    f.add_argument("staging", type=Path)
    f.add_argument("tipo", choices=tuple(BOCAS))
    f.add_argument("poses", nargs="+")
    c = acoes.add_parser("recortar")
    c.add_argument("staging", type=Path)
    c.add_argument("--trocar", nargs="*", default=())
    c.add_argument("--saida", type=Path)
    for s in (f, c):
        s.add_argument("--ajustes", type=Path, help='{"<pose>": [x0, y0, x1, y1]}: a boca do original no sprite inteiro')
    a = p.parse_args()
    ajustes = json.loads(a.ajustes.read_text("utf-8")) if a.ajustes else {}
    if a.acao == "folhas":
        folhas(a.staging, a.jogo, a.tipo, a.poses, ajustes)
    else:
        recortar(a.staging, a.jogo, a.saida or a.jogo, ajustes, a.trocar)


if __name__ == "__main__":
    main()
