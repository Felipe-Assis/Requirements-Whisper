"""py -3 tools/consistencia/confere.py [--capturas PASTA_DO_LOTE] — 1 se houver achados."""
import argparse
import ast
import json
from pathlib import Path
import re
import textwrap
import time
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parents[2]
GAME = RAIZ / "game"
FATOS = json.loads((RAIZ / "docs/evolucao-2026-12-28/achados/implementacao/fatos.json")
                   .read_text(encoding="utf-8"))
PESSOAS = FATOS["pessoas"]
LUGARES = FATOS["lugares"]
BAIRROS = FATOS["bairros"]
ENDERECOS = {l["nome"]: BAIRROS[l["bairro"]]["nome"] for l in LUGARES.values()}
ENDERECO = re.compile(r'\b(' + '|'.join(map(re.escape, ENDERECOS)) + r'),? (?:na|no|em) ('
                      + '|'.join(re.escape(b["nome"]) for b in BAIRROS.values()) + r')\b')
IDS = FATOS["chamados"].keys() | FATOS["gastos"].keys()
MIDIA = re.compile(r"""["']((?:images|gui|audio)/[\w .()/-]+\.(?:webp|png|jpg|svg|ogg|mp3|wav|opus))["']""")
NOMES = re.compile(r'\[NOME_(\w+)\b')
PREFIXOS = "|".join(sorted({k.split("-")[0] for k in FATOS["gastos"]}))
NUMEROS = re.compile(rf'\b(?:48\d{{3}}|(?:{PREFIXOS})-\d+)\b')
PRODUTOS = {p["nome"] for p in FATOS["produtos"].values()}
LOCAL = re.compile(r'\b(?:Praça das|República das|Torre do Grupo|Parque do|Orla de|Mercado das|'
                   r'Cineclube do|Academia Passo|Centro Comunitário) [A-ZÁÉÍÓÚÂÊÔÃÕÇ]\w+')
SAIDAS = re.compile(r'\b(?:Return|Hide|Jump|ShowMenu|MainMenu|Quit)\(|\b(?:use|timer) '
                    r'|action (?:[a-z_]\w*|Function\(\w*(?:fechar|voltar|sair))')


def previsao():
    # A mesma função pura usada pelo celular e pela suíte evo_tempo.
    texto = (GAME / "data/tempo.rpy").read_text(encoding="utf-8")
    dados, codigo = texto.split("init python:\n", 1)
    # O módulo também se liga aos labels do motor, e os dias válidos moram noutro arquivo.
    celular = (GAME / "scripts/mechanics/celular_home.rpy").read_text(encoding="utf-8")
    dias = re.search(r"^define CEL_DIAS = (\{.*?^\})", celular, re.M | re.S)
    ns = {"_": str, "config": SimpleNamespace(label_callbacks=[]), "CEL_DIAS": eval(dias[1], {"_": str})}
    exec(dados.replace("define ", "") + textwrap.dedent(codigo), ns)
    return ns["rw_tempo"]


tempo = previsao()


def minutos(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


CEU = {k: minutos(v) for k, v in FATOS["horario"]["ceu"].items() if k != "fonte"}


def ceu_incompativel(fundo, instante):
    if "poente" in fundo.split("_"):
        return not CEU["inicio_tarde_dourada"] <= instante < CEU["inicio_anoitecer"]
    if "noite" in fundo.split("_"):
        return FATOS["horario"]["dia"][0] * 60 <= instante < CEU["fim_anoitecer"]
    return False


def blocos(texto):
    for m in re.finditer(r'^screen (\w+)[^\n]*:\n((?:[ \t].*(?:\n|$)|\n)*)', texto, re.M):
        corpo = re.sub(r'(?m)^\s*#.*$', '', m[2])
        if 'modal True' in corpo and not SAIDAS.search(corpo):
            yield texto.count("\n", 0, m.start()) + 1, "voltar", f"{m[1]} sem saída explícita"
    for m in re.finditer(r'"agenda":\s*(\{[^{}]*\})', texto):
        try:
            agenda = ast.literal_eval(m[1])
        except (SyntaxError, ValueError):
            continue
        onde = {}
        for sala, grupo in agenda.items():
            for pessoa in grupo:
                if onde.setdefault(pessoa, sala) != sala:
                    yield texto.count("\n", 0, m.start()) + 1, "presenca", (
                        f"{pessoa} em {onde[pessoa]} e {sala}")


def conferir(arquivo, texto, fundos=(), sons=(), poses=()):
    yield from blocos(texto)
    instante = None
    presentes = set()
    semana = re.search(r'_sem([1-8])\.rpy$', arquivo)
    rota = next((r for r in FATOS["semanas"] if "rota_" + r in arquivo), "saude")
    for i, linha in enumerate(texto.splitlines(), 1):
        t = linha.strip()
        if not t or t.startswith("#"):
            continue
        # Frame aceita uma lista de alternativas e usa a primeira que existe.
        fallback = re.search(r'Frame\(\s*\[([^\]]+)\]', t)
        if fallback and any((GAME / a).is_file() for a in MIDIA.findall(fallback[1])):
            t = t.replace(fallback[0], "")
        for caminho in MIDIA.findall(t):
            if not (GAME / caminho).is_file():
                yield i, "som" if caminho.startswith("audio/") else "imagem", caminho
        m = re.match(r'play (?:music|sound) (\w+)(?:$| )', t)
        if m and sons and m[1] not in sons:
            yield i, "som", m[1]
        for nome in NOMES.findall(t):
            if nome.lower() not in PESSOAS and nome != "INSTITUTO_SAUDE":
                yield i, "nome", nome
        m = re.match(r'define NOME_(\w+)\s*=\s*_\("([^"]+)"', t)
        if m and m[1].lower() in PESSOAS:
            esperado = PESSOAS[m[1].lower()]["nome"]
            if m[2] != esperado:
                yield i, "nome", f"{m[2]} em vez de {esperado}"
        m = re.match(r'((?:st|co|developer|doutora|saude_npc|favor|copa)_\w+) "', t)
        if m and m[1] not in PESSOAS:
            yield i, "nome", m[1]
        if arquivo.endswith("celular_home.rpy"):
            m = re.match(r'"(\w+)": \(_\("([^"]+)"\), "([^"]+)", "(#[0-9a-fA-F]+)"', t)
            if m and m[1] in FATOS["icones"]:
                ficha = FATOS["icones"][m[1]]
                if (m[2], m[3], m[4].lower()) != (ficha["nome"], ficha["icone"], ficha["cor"]):
                    yield i, "app", f"nome, ícone ou cor de {m[1]} diverge de {ficha['fonte']}"
        for trecho in re.findall(r'"([^"]*)"', t):
            for local, bairro in ENDERECO.findall(trecho):
                if bairro != ENDERECOS[local]:
                    yield i, "bairro", f"{local} em {bairro}, mapa indica {ENDERECOS[local]}"
            for produto in re.findall(r'\b(?:Grana[A-Z]\w*|ByeBye\w+|Compas[so]\w*)\b', trecho):
                if produto not in PRODUTOS:
                    yield i, "produto", produto
            for numero in NUMEROS.findall(trecho):
                if numero not in IDS:
                    yield i, "numero", numero
            for lugar in LOCAL.findall(trecho):
                if not any(lugar == v["nome"] for v in LUGARES.values()):
                    yield i, "lugar", lugar
        m = re.search(r'(?:"id": |id=)"([^"]+)".*?(?:"valor": |valor=)(\d+)', t)
        if m and m[1] in FATOS["gastos"] and int(m[2]) != FATOS["gastos"][m[1]]["centavos"]:
            yield i, "valor", f"{m[1]} com {m[2]} centavos"
        m = re.search(r'RN-07.{0,80}?\b(\d+) (?:horas|h)\b', t)
        if m and int(m[1]) != FATOS["numeros"]["RN-07"]["horas"]:
            yield i, "prazo", m[0]
        m = re.search(r'\b(\d+) (?:inscrições no protótipo|pessoas já deixaram o telefone|telefones)', t)
        if not m and "st_16b_duas_noites" in arquivo:
            m = re.search(r'\b(\d{3}) pessoas', t)
        if m and int(m[1]) != FATOS["numeros"]["telefones"]["valor"]:
            yield i, "telefones", m[0]
        if arquivo.endswith("st_18_lancamento.rpy") and t.startswith('"{i}'):
            if re.search(r'Na terça.*exclusão nova chega à metade', t):
                yield i, "liberacao", "J01 mantém 1 a cada 10 até o plantão de quarta"
        m = re.match(r'"(\w+)": \{"nome": _\("([^"]+)"', t)
        if m and '"pos":' in t and m[1] in BAIRROS and m[2] != BAIRROS[m[1]]["nome"]:
            yield i, "bairro", f"{m[1]} aparece como {m[2]}"
        if m and m[1] in LUGARES and (bairro := re.search(r'"bairro": "(\w+)"', t)):
            if bairro[1] != LUGARES[m[1]]["bairro"]:
                yield i, "bairro", f"{m[1]} em {bairro[1]}"
        if m and '"pos":' not in t and m[1] in LUGARES and m[2] != LUGARES[m[1]]["nome"]:
            yield i, "lugar", f"{m[1]} aparece como {m[2]}"
        for lugar in re.findall(r'"lugar": "(\w+)"', t):
            if lugar not in LUGARES:
                yield i, "lugar", lugar
        m = re.match(r'([1-8]): \{"dia": _\("([^"]+)"\), "inicio": \((\d+), (\d+)\), "bloco": (\d+)', t)
        if m and Path(arquivo).stem.startswith("intermissoes_"):
            r = Path(arquivo).stem.removeprefix("intermissoes_")
            if r in FATOS["semanas"]:
                ref = FATOS["semanas"][r][int(m[1]) - 1]
                if (m[2], f"{int(m[3]):02}:{int(m[4]):02}", int(m[5])) != (
                        ref["dia"], ref["inicio"], ref["minutos"]):
                    yield i, "agenda", f"{r}, semana {m[1]} mudou de dia, hora ou duração"

        # Esquecer ao mudar de ramo ou chamar outra cena. Não combinar caminhos exclusivos.
        if t.startswith(("label ", "if ", "elif ", "else:", "call ", "jump ", "return",
                         "menu", "while ", "$ time_at_least")) or t.endswith(":"):
            presentes.clear()
            instante = None
        m = re.match(r'\$ set_time\((\d+),\s*(\d+)\)', t)
        if t.startswith("$ set_time"):
            instante = int(m[1]) * 60 + int(m[2]) if m else None
        if t.startswith("$ advance_minutes"):
            m = re.match(r'\$ advance_minutes\((\d+)\)', t)
            instante = (instante + int(m[1])) % 1440 if m and instante is not None else None
        if t.startswith("scene "):
            presentes.clear()
        m = re.match(r'scene bg (\w+)', t)
        if m and fundos and m[1] not in fundos:
            yield i, "imagem", "bg " + m[1]
        if m and instante is not None:
            hora, minuto = divmod(instante, 60)
            noite = hora < FATOS["horario"]["dia"][0] or instante >= CEU["fim_anoitecer"]
            local, _, periodo = m[1].rpartition("_")
            luz = FATOS["horario"]["luz"]
            # A arte da tarde desses lugares mostra o sol baixo (sol_baixo).
            sol_baixo = instante >= minutos(luz["tarde"])
            troca = local in luz["locais"] and (
                sol_baixo if periodo in ("manha", "dia") else periodo == "tarde" and not sol_baixo)
            if (ceu_incompativel(m[1], instante) or (periodo in ("manha", "tarde", "dia") and noite)
                    or troca):
                yield i, "hora", f"{hora:02}h{minuto:02} com {m[1]}"
            if semana and m[1] == "transito_noite" and not tempo(rota, int(semana[1]), "livre", hora)["chove"]:
                yield i, "chuva", f"semana {semana[1]}, tempo seco com {m[1]} pintado com chuva"
        m = re.match(r'show (\w+) (\w+)', t)
        if (m and poses and m[1] in PESSOAS and m[2] not in {"at", "as", "behind", "with", "onlayer", "zorder"}
                and m.groups() not in poses):
            yield i, "imagem", f"{m[1]} {m[2]}"
        m = re.match(r'(show|hide) (\w+)\b', t)
        if m and m[2] in PESSOAS:
            if m[1] == "hide" or re.search(r'\b(?:portrait|retrato_remoto)\b', t):
                presentes.discard(m[2])
            else:
                presentes.add(m[2])
        m = re.match(r'(\w+) "\(mensagem\)', t) or re.search(
            r'conversa_entregar\("(\w+)",\s*"[^"]+",\s*"\1"', t)
        if m and m[1] in presentes:
            yield i, "mensagem", f"{m[1]} também em cena"


def conferir_quadro(q):
    """Hora herdada de outra cena só pode ser provada pelo percurso."""
    t = q["fala"] or ""
    hora = q["hora"]
    if t.startswith("(mensagem)"):
        for cid, pose in q["cena"].items():
            if PESSOAS.get(cid, {}).get("nome") == q["quem"] and "portrait" not in pose and pose:
                yield "mensagem", f"{q['quem']} em cena com pose {pose}"
    # clock_screen.rpy mantém a tag mesmo em cenas com o relógio oculto.
    if (not t or not q.get("relogio", True) or "top_right_clock" not in q["telas"]
            or {"im_transicao", "im_mapa"}.intersection(q["telas"])):
        return
    fundo = q["cena"].get("bg", "")
    if q.get("relogio") and ceu_incompativel(fundo, minutos(hora)):
        yield "ceu", f"{hora} com {fundo}"
    elif fundo == "quarto_noite" and "casa_sem" in q["arquivo"] and ceu_incompativel(fundo, minutos(hora)):
        yield "hora", f"{hora} com janela noturna na volta para casa"
    m = re.search(r'Passo seis: às (\d+)h(\d+), o Compasso é ligado', t)
    if m and hora != f"{int(m[1]):02}:{int(m[2]):02}":
        yield "hora", f"relógio {hora}, ativação às {m[1]}h{m[2]}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capturas", type=Path)
    args = parser.parse_args()
    inicio = time.monotonic()
    n = erros = 0
    fontes = {}
    for p in sorted(GAME.rglob("*.rpy")):
        if {"tests", "tl", "saves", "cache"} & set(p.relative_to(GAME).parts):
            continue
        arq = p.relative_to(RAIZ).as_posix()
        fontes[arq] = p.read_text(encoding="utf-8-sig")
    tudo = "\n".join(fontes.values())
    fundos = set(re.findall(r'^image bg (\w+)', tudo, re.M))
    # Estes são registrados por Python. A suíte conferir_fundos garante que cada nome tem imagem no jogo.
    fundos.update(json.loads((GAME / "data/vida_lugares.json").read_text(encoding="utf-8")))
    if 'renpy.image("bg laboratorio_" + _cn_luz + "_ativo"' in tudo:
        fundos.update(("laboratorio_dia_ativo", "laboratorio_noite_ativo"))
    sons = set(re.findall(r'^define (?:audio\.)?(\w+)', tudo, re.M))
    poses = set(re.findall(r'^image (\w+) (\w+)', tudo, re.M))
    copa = re.search(r'COPA_POSES = (\{[^{}]*\})', tudo)
    if copa:
        for pessoa, nomes in ast.literal_eval(copa[1]).items():
            poses.update((pessoa, nome) for nome in nomes
                         if (GAME / f"images/characters/{pessoa}/{nome}.png").is_file())
    for arq, texto in fontes.items():
        n += 1
        for linha, codigo, msg in conferir(arq, texto, fundos, sons, poses):
            erros += 1
            print(f"{arq}:{linha} [{codigo}] {msg}")
    quadros = 0
    if args.capturas:
        for arq in sorted(args.capturas.glob("*/quadros.jsonl")):
            ceus = set()
            with arq.open(encoding="utf-8") as f:
                for item in f:
                    q = json.loads(item)
                    quadros += 1
                    for codigo, msg in conferir_quadro(q):
                        if codigo in ("ceu", "hora"):
                            chave = q["arquivo"], msg
                            if chave in ceus:
                                continue
                            ceus.add(chave)
                        erros += 1
                        print(f"{q['arquivo']}:{q['linha']} [{codigo}] {msg} ({arq.parent.name}/{q['quadro']})")
        if not quadros:
            parser.error("Lote sem quadros.jsonl nos percursos")
    print(f"{n} fontes, {quadros} capturas, {erros} achados, {time.monotonic() - inicio:.2f} s")
    return int(bool(erros))


if __name__ == "__main__":
    raise SystemExit(main())
