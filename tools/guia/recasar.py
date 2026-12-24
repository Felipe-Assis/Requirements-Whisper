"""Aponta a curadoria para os quadros de uma captura nova, sem escolher tudo de novo.

    python tools/guia/recasar.py --capturas <pasta de capturar.py> --folha <pasta> [--grava]

Procura cada print já escolhido (quadros.json) pela fala, no mesmo percurso e arquivo de roteiro.
Quem não tem fala é achado pela imagem, entre os quadros parecidos em hora, cena e linha. A folha mostra o print de hoje ao lado
do novo, com os duvidosos primeiro: olhe antes de gravar e rode montar.py --capturas depois.
"""

import argparse
from difflib import SequenceMatcher
import json
from pathlib import Path
import re

from PIL import Image, ImageChops, ImageDraw, ImageStat

AQUI = Path(__file__).parent
MIDIA = AQUI.parents[1] / "docs/catalogo/guia"


def parecido(a, b):
    return SequenceMatcher(None, a or "", b or "").ratio()


def imagem(caminho):
    return Image.open(caminho).convert("RGB").resize((96, 54))


def achar(nome_print, fato, quadros, pasta, usados):
    """(quadro, nota de 0 a 1): 1 é a mesma fala no mesmo arquivo."""
    nome = Path(fato["arquivo"]).name
    def contexto(q):
        cena = len(set(q["cena"].items()) & set(fato["cena"].items())) / max(1, len(set(q["cena"]) | set(fato["cena"])))
        return cena + (q["hora"] == fato["hora"]) - min(1, abs(q["linha"] - fato.get("linha", 0)) / 200)
    mesmos = [q for q in quadros if Path(q["arquivo"]).name == nome]
    if not (fato["fala"] or "").strip():
        mudos = [q for q in mesmos if not (q["fala"] or "").strip() and q["quadro"] not in usados]
        if not mudos:
            return None, 0
        antigo = imagem(MIDIA / "minis" / f"{nome_print}.webp")
        def semelhanca(q):
            return 1 - sum(ImageStat.Stat(ImageChops.difference(antigo, imagem(pasta / q["quadro"]))).mean) / 3 / 40
        nota, _, i = max((semelhanca(q) + contexto(q) / 10, contexto(q), i)
                         for i, q in enumerate(sorted(mudos, key=contexto, reverse=True)[:40]))
        return sorted(mudos, key=contexto, reverse=True)[i], min(0.94, nota)
    notas = [(parecido(fato["fala"], q["fala"]), contexto(q), i) for i, q in enumerate(mesmos)]
    if not notas or max(notas)[0] < 0.55:  # a fala mudou de arquivo
        mesmos = quadros
        notas = [(parecido(fato["fala"], q["fala"]) - 0.02, contexto(q), i) for i, q in enumerate(quadros)]
    nota, _, i = max(notas)
    return (mesmos[i], nota) if nota >= 0.55 else (None, nota)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--capturas", type=Path, required=True)
    p.add_argument("--folha", type=Path, required=True)
    p.add_argument("--grava", action="store_true")
    a = p.parse_args()
    fatos = json.loads((AQUI / "quadros.json").read_text(encoding="utf-8"))
    capturas = {d.name: [json.loads(l) for l in open(d / "quadros.jsonl", encoding="utf-8") if l.strip()]
                for d in a.capturas.iterdir() if (d / "quadros.jsonl").exists()}
    linhas = []
    for arquivo in sorted((AQUI / "curadoria").glob("*.json")):
        texto = arquivo.read_text(encoding="utf-8")
        novos = []
        for bloco in json.loads(texto).get("cenas", []):
            usados = set()
            for n, q in enumerate(bloco["quadros"], 1):
                fato, novo = fatos.get(f"{bloco['id']}-{n}"), q["quadro"]
                if fato and fato.get("percurso") in capturas:
                    achado, nota = achar(f"{bloco['id']}-{n}", fato, capturas[fato["percurso"]],
                                         a.capturas / fato["percurso"], usados)
                    if achado:
                        usados.add(achado["quadro"])
                        novo = f"{fato['percurso']}/{achado['quadro'][:5]}"
                    linhas.append((nota, f"{bloco['id']}-{n}", fato, achado))
                novos.append(novo)
        trocas = iter(novos)
        if a.grava and novos:
            texto = re.sub(r'("quadro": )"[^"]*"', lambda m: m[1] + json.dumps(next(trocas)), texto)
            arquivo.write_text(texto, encoding="utf-8", newline="\n")
    linhas.sort(key=lambda l: l[0])
    a.folha.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(linhas), 24):
        folha = Image.new("RGB", (4 * 480, 6 * 290), "black")
        d = ImageDraw.Draw(folha)
        for k, (nota, nome, fato, novo) in enumerate(linhas[i:i + 24]):
            x, y = (k % 2) * 960, (k // 2) * 145
            folha.paste(Image.open(MIDIA / "minis" / f"{nome}.webp").convert("RGB").resize((232, 131)), (x, y))
            if novo:
                folha.paste(Image.open(a.capturas / fato["percurso"] / novo["quadro"]).convert("RGB").resize((232, 131)), (x + 236, y))
            d.multiline_text((x + 474, y), f"{nota:.2f} {nome}\n" + "\n".join(
                re.sub(r"(.{74})", r"\1\n", str(f and f["fala"] or "-")) for f in (fato, novo)), fill="white")
        folha.crop((0, 0, 1920, 12 * 145)).save(a.folha / f"{i // 24 + 1:02d}.jpg", quality=80)
    print(f"{len(linhas)} prints, {sum(l[0] < 0.95 for l in linhas)} para olhar, {sum(l[3] is None for l in linhas)} sem par")


if __name__ == "__main__":
    main()
