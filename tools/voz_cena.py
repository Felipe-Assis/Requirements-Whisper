"""Escreve game/data/voz_cena.json e a tabela de docs/vozes/quem-fala.md a partir dos lotes e do roteiro.

    py -3 -B tools/voz_cena.py

O texto vem sempre do roteiro. Os lotes terminados em -espera trazem falas que ainda estão
em outra branch: cada uma entra sozinha quando o identificador dela aparecer no roteiro.
"""

from collections import Counter
from hashlib import md5
import json
from pathlib import Path
import re
import sys

if __package__:
    from .aplica_falas import Trecho, codigo, ler_roteiro
else:
    from aplica_falas import Trecho, codigo, ler_roteiro

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "game/data/voz_cena.json"
LOTES = RAIZ / "docs/vozes/lotes"
QUEM_FALA = RAIZ / "docs/vozes/quem-fala.md"
MARCO = "<!-- Daqui para baixo quem escreve é tools/voz_cena.py. -->\n"
NOMES = dict(re.findall(r'^define (NOME_\w+) = _\("([^"]+)"\)', "\n".join(
    p.read_text("utf-8") for p in sorted((RAIZ / "game/data").glob("*.rpy"))), re.M))
# Quem aparece no roteiro com outro Character e fala com a voz da pessoa do elenco.
VOZ_DE = {"abertura_vo": "vo", "abertura_porta": "npc_roommate", "ladeira_edson": "co_solicitante",
          "ladeira_ademar": "favor_ademar", "ladeira_rayane": "st_npc_rayane", '"Neusa"': "neusa"}
NOME_FIXO = re.compile(r'\s+("Neusa") "((?:[^"\\]|\\.)*)"(?: id (\w+))?\s*$')


def neusa(texto):
    """A Neusa fala com o nome entre aspas, e aplica_falas só lê locutor que é variável."""
    label = ""
    for n, linha in enumerate(texto.splitlines(), 1):
        if m := re.match(r"label (\w+)", linha):
            label = m[1]
        elif m := NOME_FIXO.fullmatch(linha):
            digest = md5(f"{m[1]} {codigo(m[2])}\r\n".encode()).hexdigest()[:8]
            yield Trecho(n, (label,), m[1], m[2], linha.index(m[2]), m[3] or f"{label}_{digest}", bool(m[3]))


def roteiro():
    """Identificador de tradução -> fala, com o arquivo de onde ela veio."""
    falas = {}
    for caminho in sorted((RAIZ / "game").rglob("*.rpy")):
        partes = caminho.relative_to(RAIZ / "game").parts
        if partes[0] not in ("tl", "tests"):
            texto = caminho.read_text("utf-8")
            falas |= {t.id: (caminho.relative_to(RAIZ / "game").as_posix(), t)
                      for t in (*ler_roteiro(texto), *neusa(texto)) if t.id}
    return falas


def tela(texto):
    """O que aparece na caixa de fala. Sobra colchete quando o texto é montado na hora."""
    texto = re.sub(r"\[(NOME_\w+)\]", lambda m: NOMES[m[1]], texto)
    texto = re.sub(r"\{[^}]*\}", "", texto).replace("%%", "%").replace('\\"', '"').replace("\\n", "\n")
    return re.sub(" +", " ", texto).strip()


def pessoa(locutor):
    return VOZ_DE.get(locutor, locutor)


def lotes():
    return {p.stem: json.loads(p.read_text("utf-8")) for p in sorted(LOTES.glob("*.json"))}


def grupo(lote):
    return lote.split("-")[0] if lote.startswith(("apresentacao", "presenca")) else "cena"


def monta():
    falas, saida = roteiro(), {}
    for lote, itens in lotes().items():
        for item in itens:
            if item["id"] not in falas:
                if lote.endswith("-espera"):
                    continue
                raise ValueError(f"{lote}: {item['id']} não está no roteiro. A fala mudou depois do lote.")
            quem = item["quem"]
            saida[item["id"]] = {"quem": quem, "texto": tela(falas[item["id"]][1].texto),
                                 "arquivo": f"audio/voz/{quem}/{item['id']}.ogg", "grupo": grupo(lote)}
    return "{\n" + ",\n".join(f" {json.dumps(i)}: {json.dumps(v, ensure_ascii=False)}" for i, v in saida.items()) + "\n}\n"


def rota(arquivo):
    for pedaco, nome in (("startup", "Startup"), ("corporativo", "Corporativo"), ("saude", "Saúde"), ("story/act", "Saúde")):
        if pedaco in arquivo and "scene_1_quarto" not in arquivo:
            return nome
    return "Todas"


def quem_fala():
    """A tabela por pessoa. O texto de cima, até o marco, é escrito à mão."""
    fichas = json.loads((RAIZ / "docs/vozes/fichas.json").read_text("utf-8"))["fichas"]
    falas, onde, espera = roteiro(), {}, Counter()
    for itens in lotes().values():
        for item in itens:
            onde.setdefault(item["quem"], Counter())
            if item["id"] in falas:
                onde[item["quem"]][falas[item["id"]][0]] += 1
            else:
                espera[item["quem"]] += 1
    linhas = ["| Pessoa | Prontas | Esperam texto | Rotas | Onde, e quantas em cada arquivo |", "|---|---|---|---|---|"]
    for quem in sorted(onde, key=lambda q: fichas[q]["nome"]):
        arquivos = onde[quem]
        rotas = ", ".join(sorted({rota(a) for a in arquivos}))
        lugares = ", ".join(f"`{a.removeprefix('story/')}` {n}" for a, n in sorted(arquivos.items()))
        linhas.append(f"| {fichas[quem]['nome']} (`{quem}`) | {arquivos.total()} | {espera[quem] or ''} | {rotas} | {lugares} |")
    return QUEM_FALA.read_text("utf-8").split(MARCO)[0] + MARCO + "\n" + "\n".join(linhas) + "\n"


if __name__ == "__main__":
    try:
        SAIDA.write_text(monta(), encoding="utf-8", newline="\n")
        QUEM_FALA.write_text(quem_fala(), encoding="utf-8", newline="\n")
    except ValueError as erro:
        sys.exit(str(erro))
