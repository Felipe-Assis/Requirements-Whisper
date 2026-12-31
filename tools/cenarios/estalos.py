"""Acha quem entra ou sai de cena de estalo: show ou hide de uma pessoa e uma fala, sem passagem no meio.

  python tools/cenarios/estalos.py [arquivo.rpy ...]   # sem arquivo, lê toda a história

Cada ramo de menu ou de if parte da cena de antes dele. Quem chega por jump ou por rótulo local pode encontrar a
pessoa já em cena: nesse caso, quem apareceu antes no arquivo conta como presente. Não segue `call`.
Quem vem correndo para a foto (foto_vem) ou entra no quadro da ligação já tem movimento próprio.
O retrato_remoto é invisível: a pessoa está do outro lado do telefone, fora da cena.
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PESSOA = re.compile(r"(developer_\w+|doutora_\d|st_(mentora|techlead|mobile|qualidade|ceo|estudante)|npc_\w+|joice"
                    r"|co_(mentora|legado|dev|qualidade|supervisora|solicitante|neusa|paulo)|favor_(?!folha)\w+|copa_\w+)$")
RAMO = re.compile(r"""(if|elif|else|while|for|menu)\b.*:$|(\w+ )?".*:$""")
IRMAO = re.compile(r"""(elif|else)\b|(\w+ )?".*:$""")
PASSA = re.compile(r"with (?!None)\w|\$ (cg_mostrar|cg_retirar|renpy\.scene|corp_plano|cidade_mostrar\w*|cena_dia)\(|call (tempo_passa|fecha_semana)\b")
MOVIMENTO = re.compile(r"foto_vem|ligacao_chega|retrato_remoto")


def pulos(textos):
    return {alvo for texto in textos for alvo in re.findall(r"\bjump (\.?\w+(?:\.\w+)?)", texto)}


def estalos(texto, alvos=()):
    """[(linha do último show ou hide, [("entra" ou "sai", pessoa)])]"""
    linhas = [(len(l) - len(l.lstrip()), l.strip()) for l in texto.splitlines()]
    achados, vistos, cena, lote, pilha = [], set(), set(), [], []

    def fecha(guarda=True):
        entra, sai = ({p for _n, t, p in lote if t == tipo} for tipo in ("entra", "sai"))
        if guarda and entra != sai:  # hide e show da mesma pessoa é só troca de pose
            achados.append((lote[-1][0], [(t, p) for _n, t, p in lote]))
        lote.clear()

    def depois(n, recuo):
        """O que a tela mostra primeiro depois do ramo e dos irmãos dele."""
        for r, s in linhas[n:]:
            if s and not re.match(r"#|play |\$ (?!cena_dia)", s) and (r < recuo or r == recuo and not IRMAO.match(s)):
                return s
        return "return"

    for n, (recuo, s) in enumerate(linhas):
        if not s or s[0] == "#":
            continue
        while pilha and recuo <= pilha[-1][0]:
            topo = pilha[-1]
            topo[2] |= cena
            if lote:
                fecha(all(t == "sai" for _n, t, _p in lote)
                      and not re.match(r"scene|show|hide|with|jump|return|call|label|\$ cena_dia", depois(n, topo[0])))
            if recuo == topo[0] and IRMAO.match(s):
                cena = set(topo[1])
                break
            pilha.pop()
            # De um menu, ou de um if com else, só se sai por um dos ramos.
            cena = topo[2] if topo[3] else topo[1] | topo[2]
        if s.startswith(("label ", "init", "screen ", "transform ")):
            nome = s[6:].split("(")[0].rstrip(":")
            cena = set(vistos) if recuo or "." in nome or nome in alvos else set()
            lote.clear()
            pilha.clear()
        elif RAMO.match(s):
            if s.startswith("menu") and lote:
                fecha()
            if not (pilha and pilha[-1][0] == recuo):
                pilha.append([recuo, set(cena), set(), False])
            if s.startswith(("menu", "else")) or '"' in s.split(" if ")[0] and not re.match(r"(if|elif|while|for)\b", s):
                pilha[-1][3] = True
        elif s.startswith("scene ") or re.match(r"(jump|return)\b", s):
            cena = set()
            lote.clear()
        elif m := re.match(r"(show|hide) (\w+)", s):
            pessoa = m[2]
            if PESSOA.match(pessoa) and not MOVIMENTO.search(s):
                vistos.add(pessoa)
                if (m[1] == "show") != (pessoa in cena):
                    lote.append((n + 1, "entra" if m[1] == "show" else "sai", pessoa))
                (cena.add if m[1] == "show" else cena.discard)(pessoa)
            elif PESSOA.match(pessoa) and "retrato_remoto" not in s:
                cena.add(pessoa)
            if re.search(r" with (?!None)\w", s):
                lote.clear()
        elif PASSA.match(s):
            lote.clear()
        elif re.match(r'(\w+ )*"', s) and lote:
            fecha()
    return achados


def main():
    historia = sorted((RAIZ / "game/story").rglob("*.rpy"))
    alvos = pulos(f.read_text(encoding="utf-8-sig") for f in historia)
    total = 0
    for arquivo in [Path(a) for a in sys.argv[1:]] or historia:
        for n, quem in estalos(arquivo.read_text(encoding="utf-8-sig"), alvos):
            total += 1
            print(f"{arquivo.resolve().relative_to(RAIZ).as_posix()}:{n}: " + ", ".join(" ".join(q) for q in quem))
    print(f"{total} estalo(s)")


if __name__ == "__main__":
    main()
