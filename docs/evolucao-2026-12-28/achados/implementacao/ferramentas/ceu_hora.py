"""Acha quadro em que o céu não combina com o relógio.

    python ceu_hora.py <pasta de tools/guia/capturar.py>

Lê os quadros.jsonl e compara o nome do fundo com a hora. Cena com o relógio escondido (dias depois,
lembranças) aparece na lista e é normal: abra a foto antes de concluir.
"""
import collections, glob, json, os, sys

casos = collections.OrderedDict()
total = 0
for arquivo in sorted(glob.glob(os.path.join(sys.argv[1], "*", "quadros.jsonl"))):
    for linha in open(arquivo, encoding="utf-8"):
        q = json.loads(linha)
        bg, hora = (q.get("cena") or {}).get("bg"), q.get("hora")
        if not bg or not hora:
            continue
        total += 1
        h, m = map(int, hora.split(":"))
        noite, minuto = "noite" in bg, h * 60 + m
        if (minuto >= 19 * 60 or minuto < 5 * 60) and not noite and any(x in bg for x in ("_tarde", "_dia", "_manha", "_poente")):
            tipo = "claro à noite"
        elif 5 * 60 <= minuto < 18 * 60 + 45 and noite:
            tipo = "noite de dia"
        else:
            continue
        casos.setdefault((tipo, bg, q["arquivo"].split("/")[-1], q["linha"], hora), []).append(
            os.path.basename(os.path.dirname(arquivo)) + "/" + q["quadro"])
print(total, "quadros,", len(casos), "casos")
for caso, quadros in casos.items():
    print(*caso, quadros[0], len(quadros))
