"""Recorta olhos e boca das folhas editadas e atualiza o registro dos rostos.

  python tools/rostos/recortar.py <staging>                   # todas as folhas prontas
  python tools/rostos/recortar.py <staging> --ajustes a.json  # caixas à mão (ver docs/rostos)

Lê <staging>/folhas.json e <staging>/<folha>/out.png (tools/rostos/folha.py e
tools/arte/gerar_codex.py). Para cada pose: alinha a cabeça editada com a
original, acerta a cor, acha o que mudou nos olhos e na boca e grava só esses
pedaços em game/images/rostos/, com o alfa do sprite. Atualiza
game/data/rostos.json e grava <staging>/conferencia-NN.png, que precisa ser olhada.
"""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
JOGO = RAIZ / "game"
REGISTRO = JOGO / "data" / "rostos.json"
CELULA = 512
# Diferença de cor (0 a 255) que conta como mudança de desenho, e não repintura.
LIMIAR = 34
# Olhos já fechados no desenho: piscar em cima daria um salto, só a boca mexe.
SEM_PISCAR = {
    "images/characters/samuel/rindo.png",
    "images/characters/yasmin/positive.png",
    "images/characters/joice/cafe_olhos.png",
    "images/characters/joice/campus_laugh.png",
    "images/characters/joice/mesa_laugh.png",
    "images/characters/malu/positive.png",
    "images/characters/malu/retorno_positive.png",
    "images/characters/nara/positive.png",
    "images/characters/nara/retorno_positive.png",
    "images/characters/doutora_2/positive.png",
    "images/characters/joice/casa_positive.png",
    "images/characters/joice/celebracao_positive.png",
    "images/characters/joice/chuva_positive.png",
    "images/characters/joice/passeio_positive.png",
    "images/characters/joice/vermelho_positive.png",
    "images/evolucao/figurinos/co_dev_retorno_positive.png",
    "images/evolucao/figurinos/co_solicitante_base_positive.png",
    "images/evolucao/figurinos/developer_quality_retorno_positive.png",
    "images/evolucao/figurinos/developer_test_retorno_positive.png",
    "images/evolucao/figurinos/joice_casual_preto_positive.png",
    "images/evolucao/figurinos/st_mentora_retorno_positive.png",
    "images/evolucao/figurinos/st_mobile_retorno_positive.png",
}
# A boca nova erra o queixo ou a armação por poucos pixels: aqui esses traços ficam os do original.
MANTER_CONTORNO = {
    "images/characters/bento/portrait.png",
    "images/characters/copa_danilo/b_copia.png",
    "images/characters/copa_danilo/b_diferencas.png",
    "images/characters/copa_danilo/b_escuta.png",
    "images/characters/favor_dora/alternativo_explicando.png",
    "images/characters/favor_lia/alternativo_explicando.png",
    "images/characters/favor_nair/alternativo_explicando.png",
    "images/characters/favor_nair/explicando.png",
    "images/characters/helena/positive.png",
    "images/characters/joice/celebracao_neutral.png",
    "images/characters/joice/celebracao_positive.png",
    "images/characters/st_npc_rayane/retorno_positive.png",
    "images/evolucao/figurinos/developer_ai_retorno_positive.png",
    "images/evolucao/figurinos/emily_campo_positive.png",
    "images/evolucao/figurinos/joice_praia_positive.png",
}
# Risadas: a peça da boca fica dentro deste contorno (pixels do sprite), senão o queixo sai com emenda.
CONTORNO_DA_BOCA = {
    "images/characters/joice/campus_laugh.png": [(455, 240), (517, 221), (521, 234), (514, 259), (499, 280), (483, 284), (469, 277), (464, 267), (455, 255)],
    "images/characters/joice/mesa_laugh.png": [(496, 277), (565, 254), (567, 271), (557, 299), (543, 318), (527, 317), (511, 301), (498, 289)],
}
# Bocejos: nem piscar nem falar.
PARADOS = {
    "images/characters/amigo/base.png",
    "images/evolucao/figurinos/npc_roommate_retorno.png",
}


def alinhar(base, nova):
    """Leva a cabeça editada para cima da original (deslocamento e escala)."""
    cinza = [cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_RGB2GRAY), (5, 5), 0) for i in (base, nova)]
    m = np.eye(2, 3, dtype=np.float32)
    criterio = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    try:
        # O que mudou de propósito atrapalha pouco: é pequeno perto da cabeça.
        cc, m = cv2.findTransformECC(cinza[0], cinza[1], m, cv2.MOTION_AFFINE, criterio, None, 5)
    except cv2.error:
        cc = 0.0
    saida = cv2.warpAffine(nova, m, (base.shape[1], base.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                           borderMode=cv2.BORDER_REPLICATE)
    return saida, m, cc


def manchas(dif, alfa):
    """Componentes de mudança, já fundidos com os vizinhos muito próximos."""
    forte = ((dif > LIMIAR) & (alfa > 250)).astype(np.uint8)
    # A borda da figura sempre difere um pouco: fica de fora.
    dentro = cv2.erode((alfa > 250).astype(np.uint8), np.ones((9, 9), np.uint8))
    # A borda da célula (grade e sobra do alinhamento) também não é rosto.
    dentro[:10, :] = dentro[-10:, :] = dentro[:, :10] = dentro[:, -10:] = 0
    forte = cv2.morphologyEx(forte & dentro, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    junto = cv2.dilate(forte, np.ones((7, 7), np.uint8))
    n, rotulos, stats, centros = cv2.connectedComponentsWithStats(junto)
    lista = []
    for i in range(1, n):
        peso = float((dif * forte)[rotulos == i].sum())
        x, y, w, h, _ = stats[i]
        lista.append({"rotulo": i, "peso": peso, "caixa": (x, y, x + w, y + h), "cx": centros[i][0], "cy": centros[i][1]})
    return sorted(lista, key=lambda c: -c["peso"]), rotulos, forte


def escolher(lista, lado, inclina=0.35):
    """Dois olhos (par na mesma altura) e a boca (abaixo deles, entre os dois)."""
    fortes = [c for c in lista if c["peso"] > 0.04 * lista[0]["peso"]][:12]
    melhor = None
    for i, a in enumerate(fortes):
        for b in fortes[i + 1:]:
            dx, dy = abs(a["cx"] - b["cx"]), abs(a["cy"] - b["cy"])
            if not (0.10 * lado < dx < 0.45 * lado and dy < inclina * dx):
                continue
            meio, alto = (a["cx"] + b["cx"]) / 2, (a["cy"] + b["cy"]) / 2
            bocas = [c for c in fortes if c is not a and c is not b
                     and 0.08 * lado < c["cy"] - alto < 0.42 * lado and abs(c["cx"] - meio) < 0.8 * dx]
            if not bocas:
                continue
            boca = bocas[0]
            nota = min(a["peso"], b["peso"]) + 0.5 * boca["peso"]
            if melhor is None or nota > melhor[0]:
                melhor = (nota, [a, b], [boca])
    if melhor is None:
        return None
    _, olhos, boca = melhor
    # Pedaços soltos encostados (cílio, canto da boca) entram junto.
    for grupo in (olhos, boca):
        for c in fortes:
            if c in olhos or c in boca:
                continue
            for p in list(grupo):
                x0, y0, x1, y1 = p["caixa"]
                if x0 - 14 < c["cx"] < x1 + 14 and y0 - 12 < c["cy"] < y1 + 12:
                    grupo.append(c)
                    break
    return {"olhos": olhos, "boca": boca}


def contorno(base, area):
    """Traços longos do original que passam por fora da área (queixo, maxilar, armação)."""
    escuro = (cv2.cvtColor(base, cv2.COLOR_RGB2GRAY) < 90).astype(np.uint8)
    cheio = cv2.morphologyEx(escuro, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    n, rotulos, stats, _ = cv2.connectedComponentsWithStats(escuro & (1 - cheio))
    fora = set(np.unique(rotulos[area == 0]))
    linhas = [i for i in range(1, n) if i in fora and max(stats[i, 2], stats[i, 3]) > 45]
    return np.isin(rotulos, linhas).astype(np.uint8)


def peca(base, nova, alfa, regiao, manter_contorno=False):
    """Recorte com borda suave; a cor é acertada pelo anel em volta da mudança."""
    nucleo = cv2.dilate(regiao, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    # Fecha buracos: o interior do olho inteiro vem do desenho novo.
    contornos, _ = cv2.findContours(nucleo, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    nucleo = np.zeros_like(nucleo)
    for c in contornos:
        cv2.drawContours(nucleo, [cv2.convexHull(c)], -1, 1, -1)
    anel = (cv2.dilate(nucleo, np.ones((9, 9), np.uint8)) > 0) & (nucleo == 0) & (alfa > 250)
    # Mediana só onde os dois concordam, para óculos e barba não puxarem a cor.
    perto = np.abs(base.astype(int) - nova.astype(int)).max(axis=2) < 24
    usar = anel & perto if (anel & perto).sum() > 30 else anel
    desvio = np.median(base[usar].astype(np.int16) - nova[usar].astype(np.int16), axis=0)
    cor = np.clip(nova.astype(np.int16) + desvio, 0, 255).astype(np.uint8)
    suave = cv2.GaussianBlur(cv2.dilate(nucleo, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.6)
    a = np.clip(suave, 0, 1) * (alfa / 255.0) * 255
    if manter_contorno:
        # O desenho novo erra o queixo por poucos pixels e deixaria um traço falhado ao lado.
        junto = cv2.dilate(contorno(base, nucleo), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
        a *= 1 - cv2.GaussianBlur(junto.astype(np.float32), (0, 0), 1.0)
    ys, xs = np.where(a > 2)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    rgba = np.dstack([cor, a.astype(np.uint8)])[y0:y1, x0:x1]
    rgba[rgba[..., 3] == 0] = 0
    return Image.fromarray(rgba, "RGBA"), (int(x0), int(y0)), desvio


def dentro_do_contorno(imagem, canto, pontos):
    """Apaga da peça o que passa do contorno; `canto` é a posição dela no sprite."""
    x, y = canto
    escala = 4
    mascara = Image.new("L", (imagem.width * escala, imagem.height * escala))
    ImageDraw.Draw(mascara).polygon([((a - x) * escala, (b - y) * escala) for a, b in pontos], fill=255)
    mascara = mascara.resize(imagem.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    imagem.putalpha(ImageChops.multiply(imagem.getchannel("A"), mascara))
    caixa = imagem.getchannel("A").point(lambda v: 255 if v > 2 else 0).getbbox()
    return imagem.crop(caixa), (x + caixa[0], y + caixa[1])


def nome_da_peca(pose, qual):
    # Pasta e pose no nome: o Ren'Py declara imagens pelo nome do arquivo.
    partes = Path(pose).with_suffix("").parts[1:]
    return "images/rostos/" + "__".join(partes[-2:]) + "__" + qual + ".webp"


def processar(item, folha, ajuste):
    im = Image.open(JOGO / item["pose"]).convert("RGBA")
    x0, y0, x1, y1 = item["caixa"]
    lado = x1 - x0
    cabeca = im.crop((x0, y0, x1, y1))
    fundo = Image.new("RGBA", cabeca.size, (200, 204, 200, 255))
    base = np.array(Image.alpha_composite(fundo, cabeca).convert("RGB"))
    alfa = np.array(cabeca.getchannel("A"))
    ox, oy = item["origem"]
    # 3 px de margem deixam de fora a linha da grade.
    nova = folha.crop((ox + 3, oy + 3, ox + CELULA - 3, oy + CELULA - 3))
    m = 3 * lado / CELULA
    tela = Image.new("RGB", (lado, lado), (200, 204, 200))
    tela.paste(nova.resize((round(lado - 2 * m), round(lado - 2 * m)), Image.LANCZOS), (round(m), round(m)))
    nova, matriz, cc = alinhar(base, np.array(tela))
    dif = cv2.GaussianBlur(np.abs(base.astype(int) - nova.astype(int)).max(axis=2).astype(np.float32), (0, 0), 1.0)
    lista, rotulos, forte = manchas(dif, alfa)
    pecas, aviso = {}, []
    # Cabeça muito inclinada: só então aceita olhos em alturas diferentes.
    escolha = (escolher(lista, lado) or escolher(lista, lado, 0.9)) if lista else None
    for qual in ("olhos", "boca"):
        caixa = (ajuste or {}).get(qual)
        if caixa:
            # Caixa no sprite inteiro; vale o que mudou dentro dela.
            regiao = np.zeros_like(forte)
            a, b, c, d = caixa[0] - x0, caixa[1] - y0, caixa[2] - x0, caixa[3] - y0
            regiao[b:d, a:c] = forte[b:d, a:c]
        elif escolha:
            regiao = (np.isin(rotulos, [c["rotulo"] for c in escolha[qual]]) & (forte > 0)).astype(np.uint8)
        else:
            aviso.append("sem " + qual)
            continue
        if not regiao.any():
            aviso.append("sem " + qual)
            continue
        imagem, (px, py), desvio = peca(base, nova, alfa, regiao,
                                  qual == "boca" and item["pose"] in MANTER_CONTORNO)
        if qual == "boca" and item["pose"] in CONTORNO_DA_BOCA:
            imagem, canto = dentro_do_contorno(imagem, (px + x0, py + y0), CONTORNO_DA_BOCA[item["pose"]])
            px, py = canto[0] - x0, canto[1] - y0
        arquivo = nome_da_peca(item["pose"], qual)
        (JOGO / arquivo).parent.mkdir(parents=True, exist_ok=True)
        imagem.save(JOGO / arquivo, lossless=True, method=6)
        pecas[qual] = {"arquivo": arquivo, "pos": [px + x0, py + y0]}
        if max(abs(desvio)) > 14:
            aviso.append(f"cor de {qual} longe: {desvio}")
    desloc = float(np.hypot(matriz[0, 2], matriz[1, 2]))
    if cc < 0.95:
        aviso.append(f"alinhamento fraco ({cc:.3f})")
    print(f"{item['pose'][len('images/'):]:52s} cc {cc:.3f} desloc {desloc:4.1f} px", "; ".join(aviso) or "ok")
    return im, pecas, aviso


def conferencia(linhas, arquivo):
    """Original, olhos fechados, boca trocada e os dois, ampliados."""
    lado = 420
    folha = Image.new("RGB", (lado * 4, (lado + 26) * len(linhas)), (142, 168, 152))
    d = ImageDraw.Draw(folha)
    for n, (item, im, pecas, aviso) in enumerate(linhas):
        for c, mostra in enumerate(((), ("olhos",), ("boca",), ("olhos", "boca"))):
            quadro = im.copy()
            for qual in mostra:
                if qual in pecas:
                    quadro.alpha_composite(Image.open(JOGO / pecas[qual]["arquivo"]).convert("RGBA"), tuple(pecas[qual]["pos"]))
            quadro = quadro.crop(item["caixa"]).resize((lado, lado), Image.LANCZOS)
            folha.paste(quadro, (c * lado, n * (lado + 26) + 26), quadro)
        d.text((8, n * (lado + 26) + 6), item["pose"] + "   " + "; ".join(aviso), fill="black")
    folha.save(arquivo)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("staging", type=Path)
    p.add_argument("--ajustes", type=Path, help='{"<pose>": {"olhos": [x0, y0, x1, y1], "boca": [...]}}')
    a = p.parse_args()
    ajustes = json.loads(a.ajustes.read_text("utf-8")) if a.ajustes else {}
    registro = json.loads(REGISTRO.read_text("utf-8")) if REGISTRO.exists() else {}
    linhas = []
    for fid, itens in json.loads((a.staging / "folhas.json").read_text("utf-8")).items():
        pronta = a.staging / fid / "out.png"
        if not pronta.exists():
            print(fid, "ainda não gerada")
            continue
        folha = Image.open(pronta).convert("RGB")
        if folha.size != (1024, 1536):
            print(fid, "saiu em", folha.size, "- redimensionada")
            folha = folha.resize((1024, 1536), Image.LANCZOS)
        for item in itens:
            if item["pose"] in PARADOS:
                registro.pop(item["pose"], None)
                for qual in ("olhos", "boca"):
                    (JOGO / nome_da_peca(item["pose"], qual)).unlink(missing_ok=True)
                continue
            im, pecas, aviso = processar(item, folha, ajustes.get(item["pose"]))
            completo = {"olhos", "boca"}
            if item["pose"] in SEM_PISCAR:
                completo = {"boca"}
                if pecas.pop("olhos", None):
                    (JOGO / nome_da_peca(item["pose"], "olhos")).unlink(missing_ok=True)
            if completo <= set(pecas):
                registro[item["pose"]] = pecas
            linhas.append((item, im, pecas, aviso))
    REGISTRO.write_text(json.dumps(dict(sorted(registro.items())), indent=1) + "\n", encoding="utf-8")
    for n in range(0, len(linhas), 4):
        conferencia(linhas[n:n + 4], a.staging / f"conferencia-{n // 4 + 1:02d}.png")
    print(len(registro), "poses no registro;", sum(bool(x[3]) for x in linhas), "com aviso")


if __name__ == "__main__":
    main()
