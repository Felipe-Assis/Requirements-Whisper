"""Folhas de contato das capturas, para escolher os quadros de cada cena.

    python tools/guia/folhas.py --capturas <pasta de capturar.py> --saida <pasta> [--percursos a,b]

Para cada arquivo de roteiro de cada percurso grava <arquivo>.txt (todas as falas, com o
número do quadro) e <arquivo>-N.jpg (composições visuais distintas, numeradas).
"""

import argparse
from collections import defaultdict
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

COL, LARG, ALT, POR_FOLHA = 4, 480, 270, 20


def ler(pasta):
    with open(pasta / "quadros.jsonl", encoding="utf-8") as f:
        return [json.loads(linha) for linha in f if linha.strip()]


def distinta(a, b):
    """Compara só a arte: a caixa de diálogo, embaixo, muda em toda fala."""
    corte = (0, 40, 480, 165)
    return max(ImageStat.Stat(ImageChops.difference(a.crop(corte), b.crop(corte))).mean) > 4


def folhas(percurso, saida):
    grupos = defaultdict(list)
    for q in ler(percurso):
        if q["fala"] is not None and not q["fala"].strip() and not q["menu"]:
            continue
        grupos[Path(q["arquivo"]).stem].append(q)
    destino = saida / percurso.name
    destino.mkdir(parents=True, exist_ok=True)
    fonte = ImageFont.truetype("arialbd.ttf", 20)
    for nome, quadros in grupos.items():
        with open(destino / (nome + ".txt"), "w", encoding="utf-8") as f:
            for q in quadros:
                extra = " | MENU: " + " / ".join(m or "" for m in q["menu"]) if q["menu"] else ""
                telas = [t for t in q["telas"] if not t.endswith(("_hud", "overlay", "_entrada", "_ambiente", "_consulta"))
                         and t not in ("say", "choice", "quick_menu", "hud_avisos", "inventory_button", "top_right_clock",
                                       "informacoes_cenarios", "im_resumo_epilogo")]
                f.write(f"{q['quadro'][:5]} L{q['linha']} {q['hora']} [{' + '.join(f'{k} {v}'.strip() for k, v in q['cena'].items())}]"
                        f"{' TELA ' + ','.join(telas) if telas else ''} {q['quem'] or ''}: {q['fala'] or ''}{extra}\n")
        escolhidos, anterior = [], None
        for q in quadros:
            im = Image.open(percurso / q["quadro"]).convert("RGB").resize((LARG, ALT), Image.BILINEAR)
            if anterior is None or q["menu"] or distinta(im, anterior):
                escolhidos.append((q, im))
                anterior = im
        for i in range(0, len(escolhidos), POR_FOLHA):
            lote = escolhidos[i:i + POR_FOLHA]
            linhas = (len(lote) + COL - 1) // COL
            folha = Image.new("RGB", (COL * LARG, linhas * ALT), "black")
            d = ImageDraw.Draw(folha)
            for n, (q, im) in enumerate(lote):
                x, y = (n % COL) * LARG, (n // COL) * ALT
                folha.paste(im, (x, y))
                d.rectangle((x + 200, y, x + 270, y + 24), fill="yellow")
                d.text((x + 206, y), q["quadro"][:5], fill="black", font=fonte)
            folha.save(destino / f"{nome}-{i // POR_FOLHA + 1}.jpg", quality=78)
    print(percurso.name, {k: len(v) for k, v in grupos.items()})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--capturas", type=Path, required=True)
    p.add_argument("--saida", type=Path, required=True)
    p.add_argument("--percursos")
    a = p.parse_args()
    nomes = a.percursos.split(",") if a.percursos else [d.name for d in sorted(a.capturas.iterdir()) if (d / "quadros.jsonl").exists()]
    for nome in nomes:
        folhas(a.capturas / nome, a.saida)


if __name__ == "__main__":
    main()
