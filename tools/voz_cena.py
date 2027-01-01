"""Escreve game/data/voz_cena.json e a tabela de docs/vozes/quem-fala.md a partir dos lotes e do roteiro.

    py -3 -B tools/voz_cena.py

O texto vem sempre do roteiro. Lote terminado em -espera fica fora do jogo e da gravação, até o texto
ou a aprovação dele fechar. Para entrar, as falas passam para um lote sem -espera.
Antes de escrever, confere os lotes: as palavras são as da tela, e trecho neutro só em fala com "leitura": true.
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
sys.path.insert(0, str(RAIZ / "docs/vozes"))
from fala import limpa, sem_marcas  # noqa: E402

SAIDA = RAIZ / "game/data/voz_cena.json"
LOTES = RAIZ / "docs/vozes/lotes"
ROBO = "presenca-robo"            # Yasmin e Samuel: quem dirige é a coordenação
# Voz feita fora do Higgs: toda fala dela no roteiro entra no jogo, sem lote nem gravação de referência no elenco.
FORA_DO_HIGGS = {"st_claire": "Claire"}
AGENDA = "logic/agenda_semanal.rpy"
TIRAS = "data/robo_tiras.rpy"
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


def agenda():
    """A fala de quem orienta em "Onde eu parei". A chave sai do texto, e o tocador faz a mesma conta."""
    orienta = {"saude": "developer_requirements", "startup": "st_mentora", "corporativo": "co_mentora"}
    quem, dentro = "", False
    for n, linha in enumerate((RAIZ / "game" / AGENDA).read_text("utf-8").splitlines(), 1):
        if m := re.match(r"    AGENDA_FALAS_(\w+) = \{", linha):
            dentro = m[1] in ("SEMANA", "VOLTA", "FATO")
        if m := re.match(r'\s+"(\w+)": [{(_]', linha):
            quem = orienta.get(m[1], "")
        if dentro and (m := re.search(r'_\("([^"]+)"\)', linha)):
            yield Trecho(n, (), quem, m[1], m.start(1), "semana_" + md5(m[1].encode()).hexdigest()[:8], False)


def tiras():
    """As falas de "O robô sou eu" são dado, não linha de roteiro. A chave sai do texto, como em agenda()."""
    pessoas = {"yasmin": "yasmin", "samuel": "samuel", "aline": "favor_aline", "bento": "favor_bento"}
    nomes = {f"{{{n}}}": NOMES[f"NOME_FAVOR_{n.upper()}"] for n in ("aline", "bento")}
    for n, linha in enumerate((RAIZ / "game" / TIRAS).read_text("utf-8").splitlines(), 1):
        # Fala em par: a segunda é a de depois do expediente do Bento.
        for m in re.finditer(r'\("(yasmin|samuel|aline|bento)", \(?((?:_\("[^"]+"\)(?:, )?)+)', linha):
            for t in re.finditer(r'_\("([^"]+)"\)', m[2]):
                dito = re.sub(r"\{\w+\}", lambda x: nomes.get(x[0], x[0]), t[1])
                yield Trecho(n, (), pessoas[m[1]], dito, m.start(2) + t.start(1), "robo_tira_" + md5(t[1].encode()).hexdigest()[:8], False)


def papo():
    """As mensagens de áudio do celular: o roteiro já diz o arquivo, então não entram no voz_cena.json."""
    return {m[4]: (p.relative_to(RAIZ / "game").as_posix(), Trecho(n, (), m[1], m[2], m.start(2), m[4], False))
            for p in sorted((RAIZ / "game/story").rglob("*.rpy"))
            for n, linha in enumerate(p.read_text("utf-8").splitlines(), 1)
            if (m := re.search(r'conversa_entregar\(.*"(\w+)", __\("([^"]+)"\).* audio="audio/voz/(\w+)/(papo_\w+)\.ogg"', linha))}


def roteiro():
    """Identificador de tradução -> fala, com o arquivo de onde ela veio."""
    falas = {}
    for caminho in sorted((RAIZ / "game").rglob("*.rpy")):
        partes = caminho.relative_to(RAIZ / "game").parts
        if partes[0] not in ("tl", "tests"):
            texto = caminho.read_text("utf-8")
            falas |= {t.id: (caminho.relative_to(RAIZ / "game").as_posix(), t)
                      for t in (*ler_roteiro(texto), *neusa(texto)) if t.id}
    return falas | {t.id: (AGENDA, t) for t in agenda()} | {t.id: (TIRAS, t) for t in tiras()}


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
    return lote.split("-")[0] if lote.startswith(("apresentacao", "presenca", "retomada")) else "cena"


# Como cada número e sigla é dito. Forma nova só entra aqui, junto com o README das vozes.
POR_EXTENSO = {
    "R$ 20": "vinte reais", "22%": "vinte e dois por cento", "4h20": "quatro e vinte", "18h30": "dezoito e trinta",
    "20": "vinte", "25": "vinte e cinco", "30": "trinta", "40": "quarenta", "82": "oitenta e dois", "1999": "mil novecentos e noventa e nove",
    "2008": "dois mil e oito", "2015": "dois mil e quinze", "2018": "dois mil e dezoito",
    "AUDIT": "áudit", "NETT": "nét", "ByeByeFumo": "Bye Bye Fumo", "Daiana": "Daiâna", "Dra.": "doutora",
    "API": "á pê í", "CAB": "cê á bê", "CEO": "ci í ôu", "CPF": "cê pê éfe", "CTO": "cê tê ó", "IA": "í á",
    "MVP": "eme vê pê", "PDF": "pê dê éfe", "PR": "pê érre", "QA": "quiú ei", "SGC": "ésse gê cê", "TI": "tê í",
    "VPN": "vê pê ene",
}


def palavras(texto):
    return re.findall(r"[\w$%]+", sem_marcas(texto).lower())


def mesmas_palavras(texto, pedido):
    if palavras(texto) == palavras(pedido):
        return True
    if "[riso]" not in pedido:
        return False
    # A risada escrita precisa cair no mesmo lugar que o efeito da voz.
    escrito = re.sub(r"\b(?:haha(?:ha)?|hihi)\b", "haha", texto, flags=re.I)
    return palavras(escrito) == palavras(pedido.replace("[riso]", " haha "))


def problemas(pedidos=None):
    """A pontuação do pedido é livre; as palavras são as da tela. Neutro só em "leitura"."""
    falas, saida = roteiro() | papo(), []
    for lote, itens in (pedidos or lotes()).items():
        for item in itens:
            if lote != ROBO and item.get("leitura") is not True and any(e == "neutral" for e, _ in item["trechos"]):
                saida.append(f"{lote}: {item['id']} tem trecho sem emoção, e não é leitura em voz alta.")
            if item["id"] not in falas:
                continue                        # texto que ainda está em outra branch
            fala = falas[item["id"]][1]
            texto = limpa(tela(fala.texto))
            for escrito, dito in POR_EXTENSO.items():
                texto = re.sub(rf"(?<!\w){re.escape(escrito)}(?!\w)", dito, texto)
            if pessoa(fala.locutor) != item["quem"] or not mesmas_palavras(texto, " ".join(t for _, t in item["trechos"])):
                saida.append(f"{lote}: {item['id']} não diz as palavras da tela, ou é de outra pessoa.")
    return saida


def de_fora(falas):
    return {ident: (arquivo, t) for ident, (arquivo, t) in falas.items() if t.locutor in FORA_DO_HIGGS}


def monta():
    falas, saida = roteiro(), {}
    for lote, itens in lotes().items():
        if lote.endswith("-espera") or lote.startswith("papo"):
            continue
        for item in itens:
            if item["id"] not in falas:
                raise ValueError(f"{lote}: {item['id']} não está no roteiro. A fala mudou depois do lote.")
            quem = item["quem"]
            saida[item["id"]] = {"quem": quem, "texto": tela(falas[item["id"]][1].texto),
                                 "arquivo": f"audio/voz/{quem}/{item['id']}.ogg", "grupo": grupo(lote)}
    for ident, (_, t) in de_fora(falas).items():
        saida[ident] = {"quem": t.locutor, "texto": tela(t.texto),
                        "arquivo": f"audio/voz/{t.locutor}/{ident}.ogg", "grupo": "fora-do-higgs"}
    return "{\n" + ",\n".join(f" {json.dumps(i)}: {json.dumps(v, ensure_ascii=False)}" for i, v in saida.items()) + "\n}\n"


def rota(arquivo, quem):
    if arquivo == AGENDA:
        return {"developer_requirements": "Saúde", "st_mentora": "Startup", "co_mentora": "Corporativo"}[quem]
    for pedaco, nome in (("startup", "Startup"), ("corporativo", "Corporativo"), ("saude", "Saúde"), ("story/act", "Saúde")):
        if pedaco in arquivo and "scene_1_quarto" not in arquivo:
            return nome
    return "Todas"


def quem_fala():
    """A tabela por pessoa. O texto de cima, até o marco, é escrito à mão."""
    fichas = json.loads((RAIZ / "docs/vozes/fichas.json").read_text("utf-8"))["fichas"]
    falas, onde, espera = roteiro() | papo(), {}, Counter()
    for lote, itens in lotes().items():
        for item in itens:
            onde.setdefault(item["quem"], Counter())
            if not lote.endswith("-espera"):
                onde[item["quem"]][falas[item["id"]][0]] += 1
            else:
                espera[item["quem"]] += 1
    for arquivo, t in de_fora(falas).values():
        onde.setdefault(t.locutor, Counter())[arquivo] += 1
    nomes = {q: f["nome"] for q, f in fichas.items()} | FORA_DO_HIGGS
    linhas = ["| Pessoa | Prontas | Em espera | Rotas | Onde, e quantas em cada arquivo |", "|---|---|---|---|---|"]
    for quem in sorted(onde, key=nomes.get):
        arquivos = onde[quem]
        rotas = ", ".join(sorted({rota(a, quem) for a in arquivos}))
        lugares = ", ".join(f"`{a.removeprefix('story/')}` {n}" for a, n in sorted(arquivos.items()))
        linhas.append(f"| {nomes[quem]} (`{quem}`) | {arquivos.total()} | {espera[quem] or ''} | {rotas} | {lugares} |")
    return QUEM_FALA.read_text("utf-8").split(MARCO)[0] + MARCO + "\n" + "\n".join(linhas) + "\n"


if __name__ == "__main__":
    if erros := problemas():
        sys.exit("\n".join(erros))
    try:
        SAIDA.write_text(monta(), encoding="utf-8", newline="\n")
        QUEM_FALA.write_text(quem_fala(), encoding="utf-8", newline="\n")
    except ValueError as erro:
        sys.exit(str(erro))
