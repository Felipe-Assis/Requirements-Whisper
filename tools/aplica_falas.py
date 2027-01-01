"""Aplica as revisões H10. Por padrão só confere e lista recusas e esperas.

    py -3 -B tools/aplica_falas.py
    py -3 -B tools/aplica_falas.py --arquivo rota_startup/st_05_entrevista.rpy
    py -3 -B tools/aplica_falas.py aplicar --grupo cidade --recibo X:/lote.json
    py -3 -B tools/aplica_falas.py desfazer --recibo X:/lote.json

--projeto aponta para a pasta que contém game/ (inclusive numa cópia sem Git).
Os dados e a base Git vêm sempre do checkout da ferramenta. Para um ensaio
parcial, --somente-prontas deixa as recusadas de fora. Revise as esperas e
traduções listadas no recibo antes de integrar o lote.
Desfaça os lotes do último para o primeiro, pois os índices são compartilhados.
"""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import md5, sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

if __package__:
    from .renpy_text import DOUBLE_QUOTED, cue_text
else:
    from renpy_text import DOUBLE_QUOTED, cue_text


RAIZ = Path(__file__).resolve().parents[1]
DADOS = RAIZ / "docs/evolucao-2026-12-28/achados"
BASE = "a651dc6c"
CHAT = "data/chat_roteiros.rpy"
# A 0B entrega D5. A revisão oral da R8 ainda indicava a posição antiga da energia.
D5 = {
    ("story/intermissoes/corporativo/s01.rpy", 19):
        "No mapa, a energia aparece ao lado do relógio. Quando você ajuda alguém ou estuda, ela diminui. Se descansar um pouco, você recupera.",
    ("story/intermissoes/saude/s01.rpy", 15):
        "No mapa, a energia aparece ao lado do relógio. Quando você ajuda alguém, gasta um pouco. Pra recuperar, é só descansar.",
    ("story/intermissoes/startup/s01.rpy", 18):
        "Ajudar alguém e observar gente usando o app cansam mais. No mapa, a energia aparece ao lado do relógio. Descansar também é escolha, viu?",
}
INDICES = ("emotes_cenas.json", "audio_voice_cues.json", "audio_sfx_cues.json")


@dataclass(frozen=True)
class Proposta:
    grupo: str
    arquivo: str
    linha: int
    locutor: str
    antes: str
    depois: str
    origem: str = "R8"
    so_texto: bool = False

    @property
    def chave(self):
        return f"{self.arquivo}:{self.linha}"


def ler_jsonl(path, so_texto):
    linhas = {}
    for raw in path.read_text("utf-8").splitlines():
        j = json.loads(raw)
        k = ("story/" + j["a"], j["n"])
        if k in linhas or not isinstance(j["depois"], str):
            raise ValueError(f"{path.name}: chave repetida ou texto inválido {k}")
        linhas[k] = j["depois"]
        if j.get("nota", "").startswith("só texto"):
            so_texto.add(k)
    return linhas


def carregar():
    pasta = DADOS / "rodada-8/falas"
    pares = sorted(pasta.glob("*.tsv"))
    fontes = {p for p in pasta.glob("*.jsonl") if not p.name.endswith("-revisao.jsonl")}
    if len(pares) != 11 or fontes != {p.with_suffix(".jsonl") for p in pares}:
        raise ValueError("Esperados os 11 pares TSV/JSONL da R8")
    base, revisoes = {}, {}
    so_texto = set()
    for p in pares:
        for raw in p.read_text("utf-8").splitlines():
            a, n, quem, texto = raw.split("\t")
            k = ("story/" + a, int(n))
            if k in base:
                raise ValueError(f"TSV repetido: {k}")
            base[k] = (p.stem, quem, texto)
        for k, texto in ler_jsonl(p.with_suffix(".jsonl"), so_texto).items():
            if k not in base or base[k][0] != p.stem:
                raise ValueError(f"{p.stem}: chave fora do lote {k}")
            revisoes[k] = (texto, "R8")
    if len(revisoes) != 4554:
        raise ValueError(f"R8: {len(revisoes)} chaves em vez de 4554")

    copa = ler_jsonl(DADOS / "rodada-11/copa-e-periferia.jsonl", so_texto)
    if len(copa) != 301 or copa.keys() - base.keys():
        raise ValueError("R11: esperadas 301 chaves presentes nos TSVs")
    for k, texto in copa.items():
        revisoes[k] = (texto, "R11" if k in revisoes else "R11 extra")

    rafa = (DADOS / "rodada-10/rafa-tom.md").read_text("utf-8")
    falas = re.findall(r"^\|\x60([^:]+):(\d+)\x60\|([^|]+)\|([^|]+)\|$", rafa, re.M)
    chat = re.findall(r"^\|(\d+)(?:, continuação)?\|([^|]+)\|([^|]+)\|$", rafa, re.M)
    if len(falas) != 15 or [n for n, *_ in chat] != ["38", "581"]:
        raise ValueError("R10: esperadas 15 falas do Rafa e duas mensagens")
    for a, n, r8, novo in falas:
        k = ("story/" + a, int(n))
        if revisoes.get(k) != (r8, "R8") or base[k][1] != "npc_roommate":
            raise ValueError(f"Rafa: divergência da R8 em {k}")
        revisoes[k] = (novo, "R10")
    saida = [Proposta("chat", CHAT, int(n), "npc_roommate", t, novo, "R10") for n, t, novo in chat]
    for (a, n), (novo, origem) in revisoes.items():
        grupo, quem, t = base[a, n]
        saida.append(Proposta(grupo, a, n, quem, t, D5.get((a, n), novo), origem, (a, n) in so_texto))
    return sorted(saida, key=lambda p: (p.arquivo, p.linha))


def originais():
    dados = subprocess.check_output(
        ["git", "archive", "--format=zip", BASE, "game/story", "game/" + CHAT], cwd=RAIZ)
    with ZipFile(BytesIO(dados)) as z:
        return {a[5:]: z.read(a).decode("utf-8-sig") for a in z.namelist() if a.endswith(".rpy")}


def validar(antes, depois, so_texto=False):
    if not depois.strip() or re.search(r'[\x00-\x1f\x85\u2028\u2029]', depois):
        return "texto vazio ou controle"
    if not re.fullmatch(r'(?:[^"\\%]|\\["\\n%]|%%)*', depois):
        return "aspas, percentual ou escape inválido"
    if depois.count("[player_name]") > antes.count("[player_name]"):
        return "nome de quem joga acrescentado"
    a, b = (Counter(re.findall(r"\[[^][]+\]", s)) for s in (antes, depois))
    if so_texto and a["[player_name]"] and not b["[player_name]"]:
        return "remoção de [player_name] em fala só texto"
    a.pop("[player_name]", None)
    b.pop("[player_name]", None)
    if a != b:
        return "interpolação alterada"
    if re.findall(r"\{[^{}]+\}", antes) != re.findall(r"\{[^{}]+\}", depois):
        return "marca alterada"
    if re.search(r"[\[\]{}]", re.sub(r"\[[^][]+\]|\{[^{}]+\}", "", depois)):
        return "marca ou interpolação incompleta"


# Subconjunto dos literais dos TSVs. Uma opção de menu termina em dois-pontos,
# não é Say e nunca recebe id. Os textos não são avaliados como Python.
FALA = re.compile(rf'(?:(\w+)\s+)?({DOUBLE_QUOTED})(?:\s+id\s+([\w.]+))?(?:\s+with\s+(.+?))?\s*(?:#.*)?$')
OPCAO = re.compile(rf'({DOUBLE_QUOTED})(?:\s+if\s+.*?)?:\s*(?:#.*)?$')
MENSAGEM = re.compile(rf'_\(({DOUBLE_QUOTED})\)')
LITERAL = DOUBLE_QUOTED + r"|'(?:[^'\\]|\\.)*'"


def codigo(texto):
    # Lexer.string, Say.get_code e translation.encode_say_string do SDK 8.5.3.
    texto = re.sub(r" +", " ", texto)
    escapes = {"n": "\n", "%": "%%", "[": "[[", "{": "{{"}
    texto = re.sub(r"\\(u([0-9a-fA-F]{1,4})|.)",
                   lambda m: chr(int(m[2], 16)) if m[2] else escapes.get(m[1], m[1]), texto)
    texto = texto.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')
    return '"' + re.sub("(?<= ) ", r"\\ ", texto) + '"'


@dataclass(frozen=True)
class Trecho:
    linha: int
    ramo: tuple
    locutor: str
    texto: str
    inicio: int
    id: str | None = None
    explicito: bool = False

    @property
    def chave(self):
        return self.ramo, self.locutor, self.texto


def ler_roteiro(raw, chat=False):
    linhas = raw.removeprefix("\ufeff").splitlines()
    usados = {m[3] for l in linhas if (m := FALA.fullmatch(l.strip())) and m[3]}
    label = global_ = ""
    pilha = []
    trechos = []
    for n, linha in enumerate(linhas, 1):
        s = linha.lstrip()
        if not s or s.startswith("#"):
            continue
        ind = len(linha) - len(s)
        if chat:
            if s.startswith('"npc_roommate":'):
                for i, m in enumerate(MENSAGEM.finditer(linha)):
                    trechos.append(Trecho(n, (i,), "npc_roommate", m[1][1:-1], m.start(1) + 1))
            continue
        if m := re.match(r"label\s+([\w.]+)", s):
            label = m[1]
            if label.startswith("."):
                label = global_ + label
            else:
                global_ = label
            pilha = []
            continue
        if not ind:
            label = ""
        if not label or s.startswith("return "):
            continue
        while pilha and pilha[-1][0] >= ind:
            pilha.pop()
        ramo = (label, *(r for _, r in pilha))
        if m := OPCAO.fullmatch(s):
            trechos.append(Trecho(n, ramo, "menu", m[1][1:-1], ind + 1))
        if re.search(r":\s*(?:#.*)?$", s):
            pilha.append((ind, s.strip()))
            continue
        if not (m := FALA.fullmatch(s)):
            continue
        quem, literal, explicito, transicao = m.groups()
        texto = literal[1:-1]
        code = ((quem + " ") if quem else "") + codigo(texto)
        # parse_menu: uma pergunta sem locutor é string, com locutor é Say sem interação.
        if pilha and re.match(r"menu\b", pilha[-1][1]):
            if not quem:
                trechos.append(Trecho(n, ramo, "menu", texto, ind + 1))
                continue
            code += " nointeract"
        if explicito:
            code += " id " + explicito
        if transicao:
            code += " with " + transicao
        # Restructurer.create_translate reserva também o id alternativo de um Say explícito.
        digest = md5((code + "\r\n").encode()).hexdigest()[:8]
        prefixo = (label.replace(".", "_") + "_" if label else "") + digest
        ident = prefixo
        i = 0
        while ident in usados:
            i += 1
            ident = f"{prefixo}_{i}"
        usados.add(ident)
        trechos.append(Trecho(n, ramo, quem or "", texto, ind + m.start(2) + 1,
                              explicito or ident, bool(explicito)))
    return trechos


def localizar(propostas, base, atual, game=None):
    """Usa a linha apenas na base. Duas ocorrências no mesmo ramo exigem vizinhas."""
    por_linha = {(t.linha, t.locutor, t.texto): i for i, t in enumerate(base)}
    contagem = Counter(t.chave for t in base)
    posicoes = defaultdict(list)
    for i, t in enumerate(atual):
        posicoes[t.chave].append(i)
    for p in propostas:
        j = por_linha.get((p.linha, p.locutor, p.antes))
        if j is None:
            raise ValueError(f"{p.chave}: TSV ou mensagem diverge de {BASE}")
        original = base[j]
        opcoes = list(posicoes[original.chave])
        if p.antes != p.depois:
            opcoes.extend(posicoes[original.ramo, p.locutor, p.depois])
        repetida = contagem[original.chave] > 1
        antes = p.antes
        if (p.chave == "story/rota_startup/st_05_entrevista.rpy:123" and game is not None
                and antes.replace(" Bia ", " [NOME_ST_ESTUDANTE] ") == p.depois):
            nomes = game / "data/character_names.rpy"
            if nomes.is_file() and re.search(r'(?m)^define NOME_ST_ESTUDANTE = _\("Bia"\)\s*(?:#.*)?$',
                                             nomes.read_text("utf-8-sig")):
                antes = p.depois
        motivo = validar(antes, p.depois, p.so_texto)
        if (p.arquivo, p.linha) in D5 and not any(atual[i].texto == p.depois for i in opcoes):
            motivo = "D5 reservado à 0B"
        elif not opcoes:
            motivo = "texto, locutor ou ramo divergente"
        elif len(opcoes) != contagem[original.chave]:
            motivo = "repetição ambígua"
        elif repetida:
            # Não deixe uma ocorrência sobrevivente assumir a chave da que sumiu.
            def vizinhas(lista, idx):
                return tuple(lista[k].chave if 0 <= k < len(lista) else None
                             for k in (idx - 1, idx + 1))

            opcoes = [i for i in opcoes if vizinhas(atual, i) == vizinhas(base, j)]
            if len(opcoes) != 1 or sum(vizinhas(base, i) == vizinhas(base, j)
                                      for i, t in enumerate(base) if t.chave == original.chave) != 1:
                motivo = "repetição ambígua"
        yield p, None if motivo else atual[opcoes[0]], motivo


def trocar(linha, trecho, proposta, traduzidos):
    fim = trecho.inicio + len(trecho.texto)
    fixar = trecho.id in traduzidos and not trecho.explicito
    sufixo = (" id " + trecho.id) if fixar else ""
    return linha[:trecho.inicio] + proposta.depois + '"' + sufixo + linha[fim + 1:]


def traducoes(game, strings, mudancas):
    ids = set()
    chaves = set()
    removidas = set()
    for path in sorted((game / "tl/english").rglob("*.rpy")):
        raw = path.read_bytes().decode()
        ids.update(re.findall(r"(?m)^\s*translate english (\w+):", raw))
        if not strings:
            continue
        # As opções e _() são strings globais. Conserve a tradução humana.
        linhas = raw.splitlines(True)
        for i, linha in enumerate(linhas):
            m = re.fullmatch(rf"\s*old\s+({DOUBLE_QUOTED})\s*", linha)
            if not m:
                continue
            antes = m[1][1:-1]
            novo = '"' + strings.get(antes, antes) + '"'
            if novo in chaves:
                raise ValueError(f"{path}: tradução já existe para {novo}")
            chaves.add(novo)
            if antes not in strings:
                continue
            removidas.add(antes)
            if i + 1 == len(linhas) or not re.match(r"\s*new\s+", linhas[i + 1]):
                raise ValueError(f"{path}:{i+1}: old sem new")
            linhas[i] = linha.replace(m[1], novo)
            if linhas[i + 1].strip() == "new " + m[1]:
                linhas[i + 1] = linhas[i + 1].replace(m[1], novo)
        if linhas != raw.splitlines(True):
            mudancas[path] = raw, "".join(linhas)
    return ids, removidas


def verificar_usos(game, removidas, mudancas):
    if not removidas:
        return
    # Leia a versão que ficará no disco, inclusive quando dois usos mudam juntos.
    chamadas = re.compile(rf"\b_{{1,2}}\s*\(\s*({LITERAL})\s*\)|{LITERAL}|#.*")
    for path in sorted(game.rglob("*.rpy")):
        if path.relative_to(game).parts[0] in ("tl", "tests"):
            continue
        raw = mudancas[path][1] if path in mudancas else path.read_text("utf-8-sig")
        if not any(texto in raw for texto in removidas):
            continue
        for t in ler_roteiro(raw):
            if t.locutor == "menu" and t.texto in removidas:
                raise ValueError(f'{path}:{t.linha}: tradução de "{t.texto}" ainda usada no menu')
        for m in chamadas.finditer(raw):
            if m[1] and m[1][1:-1] in removidas:
                linha = raw.count("\n", 0, m.start()) + 1
                raise ValueError(f"{path}:{linha}: tradução de {m[1]} ainda usada em _()")


def chave_indice(arq, trecho):
    return "game/" + arq, trecho.locutor, cue_text('"' + trecho.texto + '"')


def indices(game, prontas, repetidas, recusadas, mudancas):
    por_texto = defaultdict(list)
    for p, t in prontas:
        if t.id:
            por_texto[chave_indice(p.arquivo, t)].append((p, t))
    resultado = Counter()
    ambiguas = set()
    for nome in INDICES:
        path = game / "data" / nome
        raw = path.read_bytes().decode()
        dados = json.loads(raw)
        for item in dados if isinstance(dados, list) else dados["momentos"]:
            arq, _ = item["source"].rsplit(":", 1)
            quem = item.get("speaker", item.get("character")) or ""
            chave = arq, quem, item["text"]
            candidatos = por_texto[chave]
            if not candidatos:
                continue
            # Os índices não distinguem ramos. A linha citada pode já ter mudado.
            if chave in repetidas:
                ambiguas.update(candidatos)
                continue
            p, t = candidatos[0]
            item.update(source=f"{arq}:{t.linha}", text=cue_text('"' + p.depois + '"'))
            resultado[nome] += 1
        if resultado[nome]:
            novo = json.dumps(dados, ensure_ascii=False, indent=1 if isinstance(dados, dict) else 2)
            mudancas[path] = raw, novo.replace("\n", "\r\n" if "\r\n" in raw else "\n") + raw[len(raw.rstrip()):]
    if ambiguas:
        recusadas["referência ambígua no índice"].extend(p for p, t in prontas if (p, t) in ambiguas)
        prontas[:] = [par for par in prontas if par not in ambiguas]
    return resultado


def esperas(game, prontas):
    candidatas = []
    for p, _ in prontas:
        antes, depois = (cue_text('"' + s + '"') for s in (p.antes, p.depois))
        candidatas.append((p, antes, depois))
    testes = sorted((game / "tests").rglob("*.rpy")) + sorted((game.parent / "tools").glob("test_*.py"))
    for path in testes:
        nome = path.relative_to(game if path.is_relative_to(game) else game.parent).as_posix()
        for n, linha in enumerate(path.read_text("utf-8-sig").splitlines(), 1):
            if linha.lstrip().startswith("#"):
                continue
            for m in re.finditer(LITERAL, linha):
                literal = m[0]
                trecho = literal[1:-1].replace(r'\"', '"').replace(r"\'", "'")
                direta = re.search(r'\b(?:until|click|assert|text)\s+$', linha[:m.start()])
                if not direta and len(trecho) < 24 and len(trecho.split()) < 2:
                    continue
                # Os testes podem esperar só o começo de uma palavra.
                chaves = [p.chave for p, a, b in candidatas if trecho in a and trecho not in b]
                if chaves:
                    yield f"{nome}:{n} {literal} <- {', '.join(chaves)}"


def conferir(game, propostas, fontes):
    lotes = defaultdict(list)
    for p in propostas:
        lotes[p.arquivo].append(p)
    prontas, iguais, recusadas, brutos = [], [], defaultdict(list), {}
    repetidas = set()
    for arq, lote in lotes.items():
        path = game / arq
        brutos[path] = path.read_bytes().decode() if path.is_file() else ""
        base = ler_roteiro(fontes[arq], arq == CHAT)
        atual = ler_roteiro(brutos[path], arq == CHAT)
        for versao in (base, atual):
            contagens = Counter(chave_indice(arq, t) for t in versao if t.id)
            repetidas.update(chave for chave, n in contagens.items() if n > 1)
        for p, t, motivo in localizar(lote, base, atual, game):
            if motivo:
                recusadas[motivo].append(p)
            elif t.texto == p.depois:
                iguais.append(p)
            else:
                prontas.append((p, t))
    mudancas = {}
    contagens = indices(game, prontas, repetidas, recusadas, mudancas)
    strings = {}
    for p, t in prontas:
        if not t.id and strings.setdefault(p.antes, p.depois) != p.depois:
            raise ValueError(f"{p.chave}: duas revisões para a mesma string global")
    ids, removidas = traducoes(game, strings, mudancas)
    linhas = {path: raw.splitlines(True) for path, raw in brutos.items()}
    for p, t in prontas:
        alvo = linhas[game / p.arquivo]
        alvo[t.linha - 1] = trocar(alvo[t.linha - 1], t, p, ids)
    for path, lista in linhas.items():
        novo = "".join(lista)
        if novo != brutos[path]:
            mudancas[path] = brutos[path], novo
    verificar_usos(game, removidas, mudancas)
    lista = list(esperas(game, prontas))

    def fonte(p):
        if p.arquivo == CHAT:
            return "chat R10"
        return "extras R11" if p.origem == "R11 extra" else "base R8"

    por_fonte = Counter(map(fonte, propostas))
    prontas_fonte = Counter(fonte(p) for p, _ in prontas)
    iguais_fonte = Counter(map(fonte, iguais))
    for nome, total in [("Total", len(propostas)), *sorted(por_fonte.items())]:
        a, b = (len(prontas), len(iguais)) if nome == "Total" else (prontas_fonte[nome], iguais_fonte[nome])
        print(f"{nome}: {total} chaves | {a} prontas | {b} já iguais | {total-a-b} recusadas")
    print("Índices:", {nome: contagens[nome] for nome in INDICES})
    print("IDs com tradução:", sum(t.id in ids for _, t in prontas))
    for motivo, grupo in sorted(recusadas.items()):
        print(f"{motivo} ({len(grupo)})")
        por_arquivo = defaultdict(list)
        for p in grupo:
            por_arquivo[p.arquivo].append(str(p.linha))
        for arquivo, numeros in por_arquivo.items():
            print(f"  {arquivo}:{', '.join(numeros)}")
        print(f"  Exemplo {grupo[0].chave}: {grupo[0].antes} -> {grupo[0].depois}")
    print(f"Esperas e citações candidatas ({len(lista)}), revisar manualmente:")
    for linha in lista:
        print(linha)
    detalhes = [{"chave": p.chave, "linha": t.linha, "origem": p.origem, "id": t.id,
                 "traduzida": t.id in ids, "antes": p.antes, "depois": p.depois} for p, t in prontas]
    return mudancas, recusadas, {"falas": detalhes, "esperas": lista}


def gravar(path, esperado, texto):
    tmp = NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(texto.encode())
        if path.read_bytes() != esperado.encode():
            raise ValueError(f"{path}: mudou após a conferência")
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def aplicar(mudancas):
    escritos = []
    try:
        for path, (antes, depois) in mudancas.items():
            gravar(path, antes, depois)
            escritos.append(path)
    except BaseException as erro:
        falhas = []
        for path in reversed(escritos):
            antes, depois = mudancas[path]
            try:
                gravar(path, depois, antes)
            except (OSError, ValueError) as falha:
                falhas.append(f"{path}: {falha}")
        if falhas:
            raise OSError(f"{erro}. Retorno incompleto. Confira os arquivos e use desfazer --recibo "
                          f"com o recibo do lote. Pendências: {', '.join(falhas)}") from erro
        raise


def registrar(game, recibo, mudancas, detalhes):
    arquivos = {p.relative_to(game).as_posix(): {"antes": a, "sha256": sha256(b.encode()).hexdigest()}
                for p, (a, b) in mudancas.items()}
    if recibo.resolve().is_relative_to(game):
        raise ValueError("Guarde o recibo fora de game/")
    with recibo.open("x", encoding="utf-8") as saida:
        json.dump(dict(base=BASE, arquivos=arquivos, **detalhes), saida, ensure_ascii=False, indent=2)


def desfazer(game, recibo):
    mudancas = {}
    try:
        arquivos = json.loads(recibo.read_text("utf-8"))["arquivos"]
    except (ValueError, KeyError, TypeError) as erro:
        raise ValueError(f"Recibo inválido: {recibo}") from erro
    if not isinstance(arquivos, dict) or not arquivos:
        raise ValueError(f"Recibo inválido: {recibo} sem arquivos")
    for arq, item in arquivos.items():
        path = (game / arq).resolve()
        if not path.is_relative_to(game) or path.relative_to(game).as_posix() != arq or not (
            arq == CHAT or arq in {"data/" + n for n in INDICES}
            or arq.startswith(("story/", "tl/english/")) and arq.endswith(".rpy")
        ):
            raise ValueError(f"Caminho inválido no recibo: {arq}")
        if (not isinstance(item, dict) or not isinstance(item.get("antes"), str)
                or not isinstance(item.get("sha256"), str) or not re.fullmatch("[0-9a-f]{64}", item["sha256"])):
            raise ValueError(f"Recibo inválido: confira antes e sha256 de {arq}")
        raw = path.read_bytes()
        if raw == item["antes"].encode():
            continue
        if sha256(raw).hexdigest() != item["sha256"]:
            raise ValueError(f"{arq}: houve outra edição depois do lote")
        mudancas[path] = raw.decode(), item["antes"]
    aplicar(mudancas)
    print("1 arquivo restaurado" if len(mudancas) == 1 else f"{len(mudancas)} arquivos restaurados")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("acao", nargs="?", default="conferir", choices=["conferir", "aplicar", "desfazer"])
    parser.add_argument("--projeto", type=Path, default=RAIZ)
    parser.add_argument("--recibo", type=Path)
    filtro = parser.add_mutually_exclusive_group()
    filtro.add_argument("--arquivo", help="caminho relativo a game/ ou a game/story/")
    filtro.add_argument("--grupo", help="nome do TSV sem extensão ou chat")
    parser.add_argument("--somente-prontas", action="store_true", help="aplica mesmo se houver recusas, pulando-as")
    args = parser.parse_args()
    game = (args.projeto / "game").resolve()
    if args.acao != "conferir" and not args.recibo:
        parser.error("informe --recibo para aplicar ou desfazer")
    if args.acao == "desfazer":
        if args.arquivo or args.grupo or args.somente_prontas:
            parser.error("desfazer usa o recibo inteiro")
        desfazer(game, args.recibo)
        return
    propostas = carregar()
    if args.arquivo:
        arq = args.arquivo.replace("\\", "/").removeprefix("game/")
        propostas = [p for p in propostas if p.arquivo in (arq, "story/" + arq)]
    if args.grupo:
        propostas = [p for p in propostas if p.grupo == args.grupo]
    if not propostas:
        parser.error("nenhuma chave para a seleção")
    mudancas, recusadas, detalhes = conferir(game, propostas, originais())
    if args.acao == "aplicar":
        if not (args.grupo or args.arquivo):
            parser.error("selecione --grupo ou --arquivo")
        if recusadas and not args.somente_prontas:
            parser.error("lote com recusadas, nada escrito")
        if mudancas:
            registrar(game, args.recibo, mudancas, detalhes)
            aplicar(mudancas)
            print(f"{len(mudancas)} arquivos alterados. Recibo em {args.recibo}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as erro:
        sys.exit(str(erro))
