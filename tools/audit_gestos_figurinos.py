#!/usr/bin/env python3
"""Auditoria de gestos por par (personagem, roupa).

Critério do pedido: cada par precisa de pelo menos 3 gestos distintos na MESMA
roupa (base + 2). Gesto distinto = pose, objeto, contexto, movimento ou
expressão facial legível. Três roupas diferentes não são três gestos, aliases
de arquivo igual não contam, e SHA-256 diferente é só triagem: a contagem
confirmada vem de revisão visual lado a lado registrada em REVISAO_VISUAL.

Uso (da raiz do repositório, sem Ren'Py, sem rede):
    python tools/audit_gestos_figurinos.py --saida docs/arte/figurinos-gestos-inventario.json
    python tools/audit_gestos_figurinos.py --saida ... --metricas      # exige Pillow
    python tools/audit_gestos_figurinos.py --validar docs/arte/figurinos-gestos-inventario.json
    python tools/audit_gestos_figurinos.py --folhas X:/dev-tmp/.../folhas  # exige Pillow

O núcleo usa só a biblioteca padrão. Lê o repositório e escreve somente o
arquivo de --saida (ou as folhas de --folhas). Não importa Ren'Py, não altera
código, imagens, HTML, contratos nem áudio.
"""
import argparse
import ast
import hashlib
import json
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"
SCHEMA = "rw.figurinos-gestos-inventario/1"
DATA_AUDITORIA = "2026-11-11"
GESTOS_MINIMOS = 3

CRITERIO = {
    "meta": "Cada par (personagem, roupa) deve ter pelo menos 3 gestos distintos na mesma roupa (base + 2).",
    "gesto_distinto": "Pose, objeto, contexto, movimento ou expressão facial legível. Expressão facial clara vale, conforme o pedido; "
                      "quando faltar, preferir pose/objeto útil ao contexto.",
    "nao_contam": [
        "alias de arquivo igual (vários atributos para o mesmo PNG contam uma vez)",
        "retrato (portrait): recorte do busto, não é pose de corpo inteiro",
        "três roupas diferentes não são três gestos",
        "base duplicada ou mera troca de cor",
        "arte histórica ou de conceito não ativada não pontua o score do jogo",
    ],
    "triagem_hash": "SHA-256 distinto indica arquivo distinto, não prova gesto distinto: toda contagem por hash exige revisão visual.",
    "gestos_confirmados": "Só os registrados em REVISAO_VISUAL (inspeção lado a lado de PNGs, vinculada ao SHA-256 do arquivo). "
                          "Se o arquivo mudar, a revisão fica obsoleta e o par volta a 'revisao_visual_necessaria'.",
    "deficit": "max(0, 3 - gestos_confirmados). Sem revisão registrada, o déficit vem do número de hashes distintos e fica "
               "marcado como provisório.",
    "triagem_metricas": "triagem_pares (--metricas: IoU de silhueta e diferença de cinza, cabeça vs corpo) é ruidosa: cada PNG é uma "
                        "geração própria e mesmo 'mesma pose' difere alguns níveis de cinza. Não separa pose de expressão; serve só para ordenar "
                        "quem olhar primeiro. Vale a revisão visual.",
    "aviso": "A contagem automática não é afirmação de qualidade profissional; serve para planejar produção e revisão.",
}

# --------------------------------------------------------------------------
# Leitura do repositório
# --------------------------------------------------------------------------
RE_IMAGE = re.compile(r'^image\s+(\w+)\s+([\w ]+?)\s*=\s*"(images/[^"]+\.png)"\s*$')
RE_LABEL = re.compile(r'^label\s+(\w+)')
OUTFIT_PREFIXES = ("retorno", "campo", "pesquisa", "arquivo", "campus", "casa", "passeio", "chuva", "celebracao", "casual_preto", "praia")
TAGS_IGNORADAS = {"bg", "item", "favor_animal", "favor_pessoa", "favor_banco"}
PREFIXOS_ARTE = ("images/characters/", "images/evolucao/figurinos/", "images/evolucao/harmonizacao/")
DIRS_USO = ("story", "logic", "scripts", "data", "ui")
NOMES = {
    "developer_ai": "Rafa", "developer_coding": "Mauro", "developer_management": "Lucas",
    "developer_project": "Bruno", "developer_quality": "Diego", "developer_requirements": "Emily",
    "developer_security": "César", "developer_test": "Leo", "doutora_1": "Doutora 1", "doutora_2": "Doutora 2",
    "npc_roommate": "Colega de república", "st_mentora": "Mentora (Trocado)", "st_techlead": "Tech lead (Trocado)",
    "st_mobile": "Mobile (Trocado)", "st_qualidade": "Lorena", "st_ceo": "CEO (Trocado)", "st_estudante": "Bia",
    "co_mentora": "Mentora (Vértice)", "co_legado": "Jorge", "co_dev": "Dev (Vértice)",
    "co_qualidade": "Qualidade (Vértice)", "co_supervisora": "Supervisora (Vértice)",
    "co_solicitante": "Solicitante (Vértice)", "saude_npc_recepcao": "Recepção (saúde)",
    "saude_npc_ivo": "Ivo", "saude_npc_celia": "Célia", "st_npc_joana": "Joana", "st_npc_rayane": "Rayane",
    "st_npc_italo": "Ítalo", "joice": "Joice", "helena": "Helena", "nara": "Nara", "sergio": "Sérgio",
    "malu": "Antônio", "aline": "Aline", "bento": "Bento",
}
ROTA_POR_PREFIXO = (("developer_", "saude"), ("doutora_", "saude"), ("saude_", "saude"), ("st_", "startup"), ("co_", "corporativo"))


def rel(p):
    return Path(p).resolve().relative_to(ROOT).as_posix()


def ler(p):
    return Path(p).read_text(encoding="utf-8-sig")


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def info_png(p):
    """Dimensões, tipo de cor e presença de alfa lendo só os cabeçalhos dos chunks."""
    dados = Path(p).read_bytes()
    if dados[:8] != b"\x89PNG\r\n\x1a\n":
        return {"png_valido": False}
    largura, altura, prof, cor = struct.unpack(">IIBB", dados[16:26])
    trns, pos = False, 8
    while pos + 8 <= len(dados):
        tam, tipo = struct.unpack(">I4s", dados[pos:pos + 8])
        if tipo == b"tRNS":
            trns = True
        if tipo == b"IDAT":
            break
        pos += 12 + tam
    modo = {0: "L", 2: "RGB", 3: "P", 4: "LA", 6: "RGBA"}.get(cor, str(cor))
    return {"png_valido": True, "largura": largura, "altura": altura, "modo": modo,
            "alfa": cor in (4, 6) or trns, "tamanho_bytes": len(dados)}


def git_rastreados():
    try:
        saida = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
        return set(saida.decode("utf-8", "replace").split("\0"))
    except Exception:
        return None


def dividir_atributo(attr):
    """(roupa, estado) a partir do atributo. 'retorno' sozinho é a pose neutra do retorno."""
    if attr == "portrait":
        return "retrato", "portrait"
    for p in OUTFIT_PREFIXES:
        if attr == p:
            return p, "neutral"
        if attr.startswith(p + "_"):
            return p, attr[len(p) + 1:]
    if attr.startswith("base_"):
        return "base", attr[5:]
    return "base", attr


def rota_do_tag(tag):
    for prefixo, rota in ROTA_POR_PREFIXO:
        if tag.startswith(prefixo):
            return rota
    return "comum"


def rota_do_arquivo(caminho):
    c = caminho.replace("\\", "/")
    for chave, rota in (("rota_startup", "startup"), ("intermissoes/startup", "startup"), ("rota_corporativo", "corporativo"),
                        ("intermissoes/corporativo", "corporativo"), ("intermissoes/saude", "saude"), ("/act", "saude")):
        if chave in c:
            return rota
    return "comum"


def declaracoes():
    """tag -> atributo -> caminho (relativo a game/), de todos os 'image TAG ATTR = "png"' de data/."""
    saida = {}
    for arq in sorted((GAME / "data").glob("*.rpy")):
        for linha in ler(arq).splitlines():
            m = RE_IMAGE.match(linha)
            if not m or m.group(1) in TAGS_IGNORADAS or not m.group(3).startswith(PREFIXOS_ARTE):
                continue
            saida.setdefault(m.group(1), {})[m.group(2).strip()] = {"png": m.group(3), "decl": rel(arq)}
    for look, estados in joice_looks_novos().items():
        for estado in estados:
            png = "images/evolucao/figurinos/joice_%s_%s.png" % (look, estado)
            if (GAME / png).exists():
                saida.setdefault("joice", {})["%s_%s" % (look, estado)] = {"png": png, "decl": "registrado por joice_look_arquivo (game/data/joice.rpy, init 6)"}
    return saida


def _literal(nome, arquivo="data/joice.rpy"):
    m = re.search(r"^\s+%s = (\{.*\})\s*$" % nome, ler(GAME / arquivo), re.M)
    return ast.literal_eval(m.group(1)) if m else {}


def joice_looks_novos():
    return _literal("JOICE_LOOKS_NOVOS")


def joice_override():
    """(semana, poi) -> look novo, lido de JOICE_ROUPA_ENCONTRO."""
    return _literal("JOICE_ROUPA_ENCONTRO")


def joice_estado_no_look():
    return _literal("JOICE_ESTADO_NO_LOOK")


def favores_pessoas():
    """Pessoas dos favores carregadas por caminho (sem 'image'): dir -> favores que as mostram."""
    texto = ler(GAME / "data" / "favores_mundo.rpy")
    saida = {}
    for m in re.finditer(r'"favor_(\w+)":\s*\{[^}]*?"favores":\s*\(([^)]*)\)', texto):
        saida[m.group(1)] = [x.strip().strip('"') for x in m.group(2).split(",") if x.strip()]
    return saida


def casos_encontro():
    """RW_FIGURINOS_CASOS: id, label real, arquivo, ocasião das roupas alternativas."""
    texto = ler(GAME / "tests" / "figurinos.rpy")
    m = re.search(r"RW_FIGURINOS_CASOS = (\[.*?\n    \])", texto, re.S)
    return {c["id"]: c for c in ast.literal_eval(m.group(1))} if m else {}


def npc_encontros():
    texto = ler(GAME / "logic" / "retornos_pessoas.rpy")
    m = re.search(r"NPC_ENCONTROS = (\{.*?\n    \})", texto, re.S)
    return ast.literal_eval(m.group(1)) if m else {}


def joice_rotina():
    saida = {}
    for m in re.finditer(r'^\s+(\d): \{"poi": "(\w+)", "roupa": "(\w+)"', ler(GAME / "data" / "joice.rpy"), re.M):
        saida[int(m.group(1))] = {"poi": m.group(2), "roupa": m.group(3)}
    return saida


# --------------------------------------------------------------------------
# Uso nas cenas
# --------------------------------------------------------------------------
def varrer_usos(attrs_por_tag, rotina_joice, npcs, dirs_pessoas, override=None, estado_no_look=None):
    """Lista de usos reais: show, npc_sprite, joice_sprite, favor_historia_pessoa e caminho literal."""
    override = override or {}
    estado_no_look = estado_no_look or {}
    usos = []
    re_show = re.compile(r"^\s*show\s+(\w+)\s+([\w ]+?)(?:\s+(?:at|as|with|behind|onlayer|zorder)\b.*)?:?\s*$")
    re_expr = re.compile(r'^\s*show\s+expression\s+"(\w+) (\w+)"')
    re_npc = re.compile(r'npc_sprite\(\s*"(\w+)"\s*,\s*"(\w+)"')
    re_joice = re.compile(r'(joice_sprite|favor_joice_imagem)\(\s*"(\w+)"')
    re_favor = re.compile(r'favor_historia_pessoa\(\s*"(\w+)"(.*)$')
    re_literal = re.compile(r'"images/characters/(\w+)/(\w+)\.png"')
    for sub in DIRS_USO:
        for arq in sorted((GAME / sub).rglob("*.rpy")):
            nome = rel(arq)
            label, semana_joice = None, None
            for n, linha in enumerate(ler(arq).splitlines(), 1):
                if linha.lstrip().startswith("#"):
                    continue
                m = RE_LABEL.match(linha)
                if m:
                    label = m.group(1)
                    mj = re.match(r"joice_semana_(\d)$", label)
                    semana_joice = int(mj.group(1)) if mj else None
                base = {"arquivo": nome, "linha": n, "label": label}
                m = re_show.match(linha)
                if m and m.group(1) in attrs_por_tag:
                    for attr in m.group(2).split():
                        if attr in attrs_por_tag[m.group(1)]:
                            usos.append(dict(base, tag=m.group(1), atributo=attr, via="show", condicional=None))
                m = re_expr.match(linha)
                if m and m.group(1) in attrs_por_tag and m.group(2) in attrs_por_tag[m.group(1)]:
                    usos.append(dict(base, tag=m.group(1), atributo=m.group(2), via="show", condicional=None))
                m = re_npc.search(linha)
                if m and m.group(1) in attrs_por_tag:
                    for prefixo, cond in (("", "primeiro encontro: o label registra a pessoa e ela aparece de roupa original"),
                                          ("retorno_", "encontro posterior: pessoa já registrada em semana anterior (roupa de retorno)")):
                        if prefixo == "" and "_retorno_" in (label or ""):
                            continue
                        attr = prefixo + m.group(2)
                        if attr in attrs_por_tag[m.group(1)]:
                            usos.append(dict(base, tag=m.group(1), atributo=attr, via="npc_sprite", condicional=cond))
                m = re_joice.search(linha)
                if m:
                    roupas = [rotina_joice[semana_joice]["roupa"]] if semana_joice in rotina_joice else sorted({v["roupa"] for v in rotina_joice.values()})
                    if m.group(1) == "joice_sprite" and semana_joice in rotina_joice:
                        # joice_roupa(): no (semana, local) do mapa o look novo substitui a roupa da rotina; fora dele, vale o campus.
                        novos = sorted({l for (sem, _poi), l in override.items() if sem == semana_joice and "%s_%s" % (l, estado_no_look.get(l, {}).get(m.group(2), m.group(2))) in attrs_por_tag.get("joice", {})})
                        if novos:
                            roupas = novos + ["campus"]
                    for roupa in roupas:
                        estado = estado_no_look.get(roupa, {}).get(m.group(2), m.group(2)) if m.group(1) == "joice_sprite" else m.group(2)
                        attr = roupa + "_" + estado
                        if attr in attrs_por_tag.get("joice", {}):
                            cond = None if semana_joice in rotina_joice else "roupa decidida em execução por joice_roupa()/favor_joice_roupa()"
                            usos.append(dict(base, tag="joice", atributo=attr, via=m.group(1), condicional=cond))
                m = re_favor.search(linha)
                if m and m.group(1) in dirs_pessoas:
                    for lit in re.findall(r'"(\w+)"', m.group(2)):
                        if lit in dirs_pessoas[m.group(1)]["arquivos"]:
                            usos.append(dict(base, tag=m.group(1), atributo=lit, via="favor_historia_pessoa", condicional=None))
                    if "retorno_" in m.group(2) and 'retorno_' + 'neutral' not in m.group(2):
                        pass
                for m in re_literal.finditer(linha):
                    if m.group(1) in dirs_pessoas and not RE_IMAGE.match(linha):
                        usos.append(dict(base, tag=m.group(1), atributo=m.group(2), via="caminho_literal", condicional=None))
    return usos


# --------------------------------------------------------------------------
# Inventário
# --------------------------------------------------------------------------
def montar_arquivos():
    """Todos os PNGs de corpo inteiro conhecidos: tag -> lista de registros (um por atributo)."""
    decl = declaracoes()
    dirs_pessoas = {}
    favores = favores_pessoas()
    for pasta in sorted((GAME / "images" / "characters").iterdir()):
        if pasta.is_dir() and pasta.name in favores:
            arqs = {p.stem: p for p in sorted(pasta.glob("*.png"))}
            dirs_pessoas[pasta.name] = {"arquivos": arqs, "favores": favores[pasta.name]}
    for tag, d in dirs_pessoas.items():
        decl[tag] = {attr: {"png": "images/characters/%s/%s.png" % (tag, attr), "decl": "carregado por caminho (favor_historia_pessoa / FAVORES_PESSOAS)"}
                     for attr in d["arquivos"]}
    return decl, dirs_pessoas


def construir():
    decl, dirs_pessoas = montar_arquivos()
    rastreados = git_rastreados()
    attrs_por_tag = {tag: set(a) for tag, a in decl.items()}
    rotina = joice_rotina()
    npcs = npc_encontros()
    usos = varrer_usos(attrs_por_tag, rotina, npcs, dirs_pessoas, joice_override(), joice_estado_no_look())
    casos = casos_encontro()

    # arquivos por hash, global (detecta base duplicada entre roupas e entre pessoas)
    hash_global = {}
    registros = {}
    for tag, atributos in sorted(decl.items()):
        for attr, d in sorted(atributos.items()):
            arquivo = GAME / d["png"]
            if not arquivo.exists():
                registros.setdefault(tag, []).append({"atributo": attr, "arquivo": "game/" + d["png"], "ausente": True})
                continue
            h = sha256(arquivo)
            roupa, estado = dividir_atributo(attr)
            reg = {"atributo": attr, "roupa": roupa, "estado": estado, "arquivo": "game/" + d["png"], "sha256": h,
                   "declaracao": d["decl"], "rastreado_git": None if rastreados is None else ("game/" + d["png"]) in rastreados}
            registros.setdefault(tag, []).append(reg)
            hash_global.setdefault(h, set()).add((tag, roupa, "game/" + d["png"]))

    usos_por_chave = {}
    for u in usos:
        d = decl[u["tag"]][u["atributo"]]
        roupa, estado = dividir_atributo(u["atributo"])
        u["roupa"] = roupa
        u["estado"] = estado
        u["arquivo_png"] = "game/" + d["png"]
        usos_por_chave.setdefault((u["tag"], roupa), []).append(u)

    pares = []
    for tag, regs in sorted(registros.items()):
        por_roupa = {}
        for r in regs:
            por_roupa.setdefault(r.get("roupa", "base"), []).append(r)
        for roupa, rs in sorted(por_roupa.items()):
            if roupa == "retrato":
                continue
            pares.append(par(tag, roupa, rs, regs, usos_por_chave.get((tag, roupa), []), hash_global, dirs_pessoas, rotina, npcs, casos))
    retratos = {tag: [r for r in regs if r.get("roupa") == "retrato"] for tag, regs in registros.items()}
    return pares, retratos, usos, decl, dirs_pessoas


def par(tag, roupa, rs, todos, usos, hash_global, dirs_pessoas, rotina, npcs, casos):
    existentes = [r for r in rs if not r.get("ausente")]
    arquivos = {}
    for r in existentes:
        a = arquivos.setdefault(r["sha256"], {"arquivo": r["arquivo"], "sha256": r["sha256"], "atributos": [], "estados": [],
                                              "rastreado_git": r["rastreado_git"], "usos": 0, "arquivos_com_mesmo_hash": []})
        a["atributos"].append(r["atributo"])
        if r["estado"] not in a["estados"]:
            a["estados"].append(r["estado"])
        if r["arquivo"] != a["arquivo"] and r["arquivo"] not in a["arquivos_com_mesmo_hash"]:
            a["arquivos_com_mesmo_hash"].append(r["arquivo"])
    for a in arquivos.values():
        a["uso"] = {"tipos": [], "n_labels": 0, "labels": []}
    for u in usos:
        for a in arquivos.values():
            if u["atributo"] in a["atributos"]:
                a["usos"] += 1
                t = tipo_de_uso(u["via"], u["condicional"])
                if t not in a["uso"]["tipos"]:
                    a["uso"]["tipos"].append(t)
                if u["label"] and u["label"] not in a["uso"]["labels"]:
                    a["uso"]["labels"].append(u["label"])
    for a in arquivos.values():
        a["uso"]["tipos"].sort()
        a["uso"]["n_labels"] = len(a["uso"]["labels"])
        a["uso"]["labels"] = sorted(a["uso"]["labels"])[:6]
        a["uso"]["em_cena"] = any(t in ("direto", "regra") for t in a["uso"]["tipos"])
    lista = sorted(arquivos.values(), key=lambda a: (a["arquivo"]))
    for a in lista:
        p = ROOT / a["arquivo"]
        a.update(info_png(p))
        a["aliases"] = sorted(a["atributos"])[1:] if len(a["atributos"]) > 1 else []
        a["id8"] = a["sha256"][:8]
    # hash repetido em outra roupa ou outra pessoa = base duplicada
    duplicadas = []
    for a in lista:
        outros = sorted(x[2] for x in hash_global[a["sha256"]] if (x[0], x[1]) != (tag, roupa))
        if outros:
            duplicadas.append({"id8": a["id8"], "tambem_em": outros})
    ativos = bool(usos)
    escopo = "ativo_em_jogo" if ativos else "arte_produzida_nao_ativada"
    sem_uso = [a["id8"] for a in lista if a["usos"] == 0]
    return {
        "chave": "%s::%s" % (tag, roupa), "personagem": tag, "nome": NOMES.get(tag, tag), "roupa": roupa,
        "rota": rotas_do_par(tag, usos), "escopo": escopo,
        "arquivos": lista, "aliases_ignorados": sum(len(a["aliases"]) for a in lista),
        "hashes_distintos": len(lista), "arquivos_sem_uso": sem_uso, "duplicatas_entre_roupas": duplicadas,
        "gates": gates(tag, roupa, usos, dirs_pessoas, rotina, npcs, casos),
        "usos": resumir_usos(usos),
    }


def rotas_do_par(tag, usos):
    rotas = sorted({rota_do_arquivo(u["arquivo"]) for u in usos if u["arquivo"].startswith("game/story")})
    base = rota_do_tag(tag)
    if base != "comum":
        return [base]
    return rotas or ["comum"]


def tipo_de_uso(via, condicional):
    """direto: a cena nomeia o atributo. regra: a cena pede o estado e a roupa sai de regra conhecida
    (npc_roupa_retorno; semana de joice_semana_N). possivel: a roupa é decidida em execução, sem prova estática.
    mapa: só o balão do mapa, que não é atuação em cena."""
    if via == "caminho_literal":
        return "mapa"
    if via in ("show", "favor_historia_pessoa"):
        return "direto"
    if via == "npc_sprite":
        return "regra"
    return "regra" if condicional is None else "possivel"


def resumir_usos(usos):
    """Um registro por (label, arquivo, via, condição): atributos usados, primeira linha e número de ocorrências."""
    agregados = {}
    for u in usos:
        k = (u["label"], u["arquivo"], u["via"], u["condicional"])
        r = agregados.setdefault(k, {"label": u["label"], "arquivo": u["arquivo"], "linha": u["linha"], "via": u["via"],
                                     "tipo": tipo_de_uso(u["via"], u["condicional"]),
                                     "condicional": u["condicional"], "atributos": [], "ocorrencias": 0})
        r["linha"] = min(r["linha"], u["linha"])
        if u["atributo"] not in r["atributos"]:
            r["atributos"].append(u["atributo"])
        r["ocorrencias"] += 1
    for r in agregados.values():
        r["atributos"].sort()
    return sorted(agregados.values(), key=lambda x: (x["arquivo"], x["linha"], x["via"]))


def gates(tag, roupa, usos, dirs_pessoas, rotina, npcs, casos):
    g = []
    if tag in casos and roupa != "base":
        c = casos[tag]
        g.append({"tipo": "encontro_de_roupa_alternativa", "label": c["label"], "arquivo": c["path"], "ocasiao": c["occasion"], "rota": c["route"]})
    if tag in npcs:
        e = npcs[tag]
        g.append({"tipo": "npc_encontro", "rota": e["rota"], "mentoria_minima": e["mentoria"], "espera_semanas": e["espera"],
                  "regra": "roupa de retorno só a partir de retorno_a_partir (npc_roupa_retorno); antes disso, roupa original"
                  if roupa == "retorno" else "roupa original até o retorno"})
    if tag == "joice" and roupa in joice_looks_novos():
        locais = sorted((sem, poi) for (sem, poi), look in joice_override().items() if look == roupa)
        g.append({"tipo": "joice_look_novo", "semanas": [x[0] for x in locais], "locais": [x[1] for x in locais],
                  "regra": "JOICE_ROUPA_ENCONTRO troca só a roupa do sprite no (semana, local) do mapa; custo, agenda, presença e convite não mudam; "
                           "favor_joice_roupa não consulta o mapa, então as CGs J2, J3 e J5 ficam como estão"})
    elif tag == "joice":
        semanas = sorted(s for s, v in rotina.items() if v["roupa"] == roupa)
        g.append({"tipo": "joice_rotina", "semanas": semanas,
                  "regra": "JOICE_ROTINA escolhe a roupa por semana; joice_campus usa campus/celebracao fora da rotina; "
                           "casa só com visita por convite; favor_joice_roupa troca casa por campus fora da casa de Joice"})
    if tag in dirs_pessoas:
        g.append({"tipo": "favor_pessoa", "favores": dirs_pessoas[tag]["favores"],
                  "regra": "mostrada por favor_historia_pessoa na etapa do favor; retorno_* nas etapas retorno/continuidade"})
    return g


# --------------------------------------------------------------------------
# Referências históricas (não pontuam)
# --------------------------------------------------------------------------
PASTAS_HISTORICAS = (
    "docs/arte/harmonizacao-elenco-a-2026-11-10/originais", "docs/arte/harmonizacao-elenco-b-2026-11-10/originais",
    "docs/arte/harmonizacao-joice-2026-11-10/originais", "docs/arte/referencias-2026-11-10",
    "docs/arte/referencias-rayane-pele-2026-11-10", "docs/arte/sidequests/npcs/referencias-anteriores-2026-11-10",
    "docs/arte/sidequests/npcs/referencias-helena-cabeca-2026-11-10", "docs/arte/sidequests/joice/revisao-anterior",
    "docs/arte/favores-gerados/historico",
)
PREFIXO_ARQUIVO_TAG = {"lorena_": "st_qualidade", "bia_": "st_estudante", "emily_": "developer_requirements", "jorge_": "co_legado"}


def historicos(tags, hash_ativo):
    saida = []
    for pasta in PASTAS_HISTORICAS:
        base = ROOT / pasta
        if not base.exists():
            continue
        for png in sorted(base.rglob("*.png")):
            partes = rel(png).split("/")
            tag = next((p for p in partes if p in tags), None)
            if tag is None and "joice" in partes:
                tag = "joice"
            if tag is None:
                tag = next((t for pref, t in PREFIXO_ARQUIVO_TAG.items() if png.name.startswith(pref)), None)
            h = sha256(png)
            saida.append({"arquivo": rel(png), "sha256": h, "personagem_provavel": tag,
                          "mesma_arte_que_ativo": sorted(hash_ativo.get(h, [])), "pontua": False})
    return saida


# --------------------------------------------------------------------------
# Métricas e folhas (Pillow opcional)
# --------------------------------------------------------------------------
def carregar_pillow():
    try:
        from PIL import Image
        return Image
    except ImportError:
        return None


def assinatura(Image, caminho):
    im = Image.open(caminho).convert("RGBA")
    alfa = im.getchannel("A")
    bbox = alfa.point(lambda v: 255 if v > 127 else 0).getbbox()
    fundo = Image.new("RGBA", im.size, (255, 255, 255, 255))
    fundo.alpha_composite(im)
    cinza = list(fundo.convert("L").resize((64, 96), Image.BOX).getdata())
    mascara = [1 if v > 127 else 0 for v in alfa.resize((64, 96), Image.BOX).getdata()]
    return {"bbox": bbox, "cinza": cinza, "mascara": mascara}


def comparar(a, b):
    """Triagem entre duas imagens da mesma roupa: silhueta, diferença de cinza, cabeça vs corpo."""
    x0, y0, x1, y1 = a["bbox"] or (0, 0, 1024, 1536)
    corte_cabeca = int((y0 + (y1 - y0) * 0.23) / 16)
    inter = uni = 0
    dc = db = nc = nb = 0
    for i in range(64 * 96):
        ma, mb = a["mascara"][i], b["mascara"][i]
        inter += ma & mb
        uni += ma | mb
        if ma | mb:
            d = abs(a["cinza"][i] - b["cinza"][i])
            if i // 64 < corte_cabeca:
                dc += d
                nc += 1
            else:
                db += d
                nb += 1
    iou = inter / uni if uni else 1.0
    dif_cab = dc / nc if nc else 0.0
    dif_corpo = db / nb if nb else 0.0
    if iou >= 0.995 and dif_corpo < 2.0 and dif_cab < 4.0:
        triagem = "quase_igual"
    elif dif_corpo < 4.0 and iou >= 0.98:
        triagem = "so_cabeca_ou_detalhe"
    else:
        triagem = "pose_ou_objeto_diferente"
    return {"iou_silhueta": round(iou, 4), "dif_cinza_cabeca": round(dif_cab, 2), "dif_cinza_corpo": round(dif_corpo, 2), "triagem": triagem}


def aplicar_metricas(pares, Image):
    for p in pares:
        sigs = {}
        for a in p["arquivos"]:
            s = assinatura(Image, ROOT / a["arquivo"])
            sigs[a["id8"]] = s
            a["caixa_alfa"] = list(s["bbox"]) if s["bbox"] else None
        comp = []
        ids = [a["id8"] for a in p["arquivos"]]
        for i, x in enumerate(ids):
            for y in ids[i + 1:]:
                comp.append(dict(a=x, b=y, **comparar(sigs[x], sigs[y])))
        p["triagem_pares"] = comp


def gerar_folhas(pares, destino, Image, por_folha=4, altura=330, cabecas=False):
    from PIL import ImageDraw
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    linhas = []
    for p in pares:
        if not p["arquivos"]:
            continue
        imgs = []
        for a in p["arquivos"]:
            im = Image.open(ROOT / a["arquivo"]).convert("RGBA")
            if cabecas:
                bbox = im.getchannel("A").point(lambda v: 255 if v > 127 else 0).getbbox() or (0, 0, im.width, im.height)
                topo = bbox[1]
                im = im.crop((bbox[0], topo, bbox[2], topo + int((bbox[3] - topo) * 0.24)))
            esc = altura / im.height
            im = im.resize((max(1, int(im.width * esc)), altura))
            fundo = Image.new("RGBA", im.size, (240, 236, 226, 255))
            fundo.alpha_composite(im)
            imgs.append((fundo, "%s | %s" % (a["id8"], ",".join(a["atributos"][:2]))))
        largura = sum(i.width for i, _ in imgs) + 10 * (len(imgs) + 1)
        linha = Image.new("RGB", (largura, altura + 34), (255, 255, 255))
        d = ImageDraw.Draw(linha)
        d.text((6, 2), p["chave"], fill=(0, 0, 0))
        x = 10
        for im, rotulo in imgs:
            linha.paste(im.convert("RGB"), (x, 22))
            d.text((x, altura + 22), rotulo, fill=(60, 60, 60))
            x += im.width + 10
        linhas.append(linha)
    n = 0
    for i in range(0, len(linhas), por_folha):
        grupo = linhas[i:i + por_folha]
        folha = Image.new("RGB", (max(l.width for l in grupo), sum(l.height for l in grupo)), (255, 255, 255))
        y = 0
        for l in grupo:
            folha.paste(l, (0, y))
            y += l.height
        n += 1
        folha.save(destino / ("%s%02d.png" % ("cabecas" if cabecas else "folha", n)))
    return n


# --------------------------------------------------------------------------
# Revisão visual registrada (vinculada ao SHA-256) e briefs de produção
# --------------------------------------------------------------------------
# Revisão feita em 2026-11-11 sobre folhas lado a lado geradas por --folhas (corpo inteiro, fundo claro) e, para os
# pares em que só o rosto muda, recortes de cabeça (--cabecas). Formato: chave do par -> {id8 do arquivo:
# (atributo, pose, descrição, confiança)}. Mesma `pose` = mesmo corpo/gesto (só a expressão muda). "media" =
# diferença sutil vista em miniatura; conta como gesto, mas pede conferência no motor.
METODO_REVISAO = "folha lado a lado de PNGs sobre fundo claro (--folhas); recortes de cabeça para pares só de expressão (--cabecas)"
REVISAO_VISUAL = {
    'joice::campus': {
        'c7b1aeb5': ('campus_neutral', 'A', 'braço relaxado, livro verde junto ao corpo, olhar ao interlocutor', 'alta'),
        'abc78a59': ('campus_caring', 'B', 'mão no peito segurando o livro, olhar acolhedor', 'alta'),
        '6e80f7bd': ('campus_laugh', 'C', 'mão cobrindo a boca num riso', 'alta'),
        '8050e8dd': ('campus_positive', 'D', 'livro ao peito, gesto curto com a mão livre e sorriso', 'alta'),
        '1bc143a1': ('campus_thinking', 'E', 'mão no queixo, olhar de dúvida', 'alta'),
    },
    'joice::casa': {
        'd8e9c03d': ('casa_neutral', 'A', 'mãos juntas ao peito sobre o cardigã', 'alta'),
        '8c42aa65': ('casa_positive', 'B', 'palma aberta para o lado, riso', 'alta'),
        'efd4a6fd': ('casa_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'joice::celebracao': {
        '96057858': ('celebracao_neutral', 'A', 'mãos unidas à frente, vestido de festa', 'alta'),
        '02e0b56a': ('celebracao_positive', 'B', 'palma aberta, riso', 'alta'),
        'ff289727': ('celebracao_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'joice::chuva': {
        '846a3e1a': ('chuva_neutral', 'A', 'guarda-chuva fechado na mão, braço relaxado', 'alta'),
        '935f381e': ('chuva_positive', 'B', 'palma aberta com o guarda-chuva na outra mão, riso', 'alta'),
        'b73748ab': ('chuva_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'joice::passeio': {
        'cec74601': ('passeio_neutral', 'A', 'mão na cintura, postura calma', 'alta'),
        '78fd54a8': ('passeio_positive', 'B', 'palma aberta, riso', 'alta'),
        '17d21d16': ('passeio_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'npc_roommate::base': {
        '38255334': ('neutral', 'A', 'boceja com a mão na boca, caneca na outra', 'alta'),
        '22dc123e': ('base_positive', 'B', 'palma aberta, sorriso de lado', 'alta'),
        '14966258': ('base_thinking', 'C', 'mão no queixo, caneca na outra', 'alta'),
    },
    'npc_roommate::retorno': {
        '41fb72e1': ('retorno', 'A', 'boceja com a mão na boca, caneca na outra', 'alta'),
        'c4de6be3': ('retorno_positive', 'B', 'palma aberta, sorriso de lado', 'alta'),
        '2a182dce': ('retorno_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'developer_ai::base': {
        '383b0b53': ('concentrated', 'A', 'anota no caderninho com a caneta', 'alta'),
        '650e695c': ('positive', 'B', 'aponta com o indicador enquanto fala', 'alta'),
        '1a8fe512': ('thinking', 'C', 'mão no queixo', 'alta'),
    },
    'developer_coding::base': {
        'b1fabdfa': ('neutral', 'A', 'palma aberta, caneca na outra mão', 'alta'),
        '265cface': ('serious', 'B', 'braços cruzados com a caneca', 'alta'),
        '8c790a2e': ('thinking', 'C', 'mão no queixo, caneca na outra', 'alta'),
    },
    'developer_management::base': {
        '1ad3161f': ('serious', 'A', 'braços cruzados abraçando a prancheta', 'alta'),
        '7a88eb1f': ('thinking', 'B', 'mão no queixo, prancheta no braço', 'alta'),
        '5cf84d87': ('base_positive', 'C', 'braços cruzados com uma palma aberta, sorriso leve', 'alta'),
    },
    'developer_project::base': {
        '5e4933ea': ('confident', 'A', 'celular na mão, notebook sob o braço', 'alta'),
        '2e7b57aa': ('serious', 'B', 'braços cruzados com o notebook', 'alta'),
        '330d65fe': ('thinking', 'C', 'mão no queixo, notebook sob o braço', 'alta'),
    },
    'developer_quality::base': {
        'a8dca212': ('positive', 'A', 'celular erguido e caderno laranja, sorriso', 'alta'),
        '244674b0': ('serious', 'B', 'braços cruzados', 'alta'),
        'e5d343a1': ('thinking', 'C', 'mão no queixo, caderno no braço', 'alta'),
    },
    'developer_requirements::base': {
        '59568f0f': ('enthusiastic', 'A', 'duas palmas abertas, empolgada', 'alta'),
        '70b239b9': ('neutral', 'B', 'uma palma aberta, mão no bolso', 'alta'),
        '9748c58e': ('serious', 'C', 'braços cruzados', 'alta'),
        'e5f5a853': ('thinking', 'D', 'mão no queixo, outra na cintura', 'alta'),
    },
    'developer_security::base': {
        '91fca18b': ('serious', 'A', 'braços cruzados', 'alta'),
        '8ced56e8': ('thinking', 'B', 'mão no queixo', 'alta'),
        'b75092de': ('base_positive', 'C', 'braços cruzados com uma palma aberta', 'alta'),
    },
    'developer_test::base': {
        'fad790a2': ('confident', 'A', 'celular na mão, outra no bolso', 'alta'),
        '74147a4a': ('enthusiastic', 'B', 'acena com a mão livre segurando o celular', 'alta'),
        '99cbef64': ('serious', 'C', 'braços cruzados', 'alta'),
        '9b576a42': ('thinking', 'D', 'mão no queixo', 'alta'),
    },
    'doutora_1::base': {
        'b581d167': ('neutral', 'A', 'mão no bolso do jaleco, prancheta no braço', 'alta'),
        'd9c3d004': ('positive', 'B', 'palma aberta, prancheta', 'alta'),
        '43531449': ('serious', 'C', 'braços cruzados com a prancheta', 'alta'),
        'a69c7a35': ('thinking', 'D', 'mão no queixo', 'alta'),
    },
    'doutora_2::base': {
        '8846b1f4': ('neutral', 'A', 'tablet junto ao peito, postura aberta', 'alta'),
        'ae918013': ('positive', 'B', 'palma aberta, olhos fechados num sorriso', 'alta'),
        'cc7b1f0a': ('serious', 'C', 'braços cruzados com o tablet', 'alta'),
        'fbcc3701': ('thinking', 'D', 'mão no queixo', 'alta'),
    },
    'saude_npc_celia::base': {
        '98e14764': ('neutral', 'A', 'tablet nas duas mãos, rosto sereno', 'alta'),
        'dec0f643': ('positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '76369d05': ('thinking', 'A', 'mesma pose, sobrancelhas franzidas, olhar de lado', 'alta'),
    },
    'saude_npc_ivo::base': {
        '4b0f62c7': ('neutral', 'A', 'boné na mão ao lado do corpo, sorriso discreto', 'alta'),
        '282dd2dc': ('positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '84c5021a': ('thinking', 'A', 'mesma pose, sobrancelhas erguidas, expressão cética', 'alta'),
    },
    'saude_npc_recepcao::base': {
        '274f3140': ('neutral', 'A', 'cartão na mão junto ao peito, sorriso discreto', 'alta'),
        'fe9f0f41': ('positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        'ebcf0523': ('thinking', 'A', 'mesma pose, expressão apreensiva', 'alta'),
    },
    'developer_ai::retorno': {
        'b5af0f5f': ('retorno', 'A', 'aponta para o lado com o indicador', 'alta'),
        'd03bff01': ('retorno_positive', 'B', 'indicador levantado, ideia', 'alta'),
        '3d96d263': ('retorno_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'developer_coding::retorno': {
        '9492e8f1': ('retorno', 'A', 'palma aberta, caneca na outra mão', 'alta'),
        '23e238cd': ('retorno_positive', 'A', 'mesma pose, sorriso', 'alta'),
        '851bc637': ('retorno_thinking', 'B', 'mão no queixo, caneca na outra', 'alta'),
    },
    'developer_management::retorno': {
        '1d1bd551': ('retorno', 'A', 'braços cruzados com a prancheta', 'alta'),
        'e30de9b2': ('retorno_positive', 'B', 'palma aberta, sorriso', 'alta'),
        '22d3a35e': ('retorno_thinking', 'C', 'mão no queixo, prancheta no braço', 'alta'),
    },
    'developer_project::retorno': {
        '3bf7848d': ('retorno', 'A', 'celular erguido, notebook sob o braço', 'alta'),
        '5ad64124': ('retorno_positive', 'A', 'mesma pose, sorriso', 'media'),
        'b08afec1': ('retorno_thinking', 'B', 'celular perto do rosto, olhar na tela', 'media'),
    },
    'developer_quality::retorno': {
        '20880656': ('retorno', 'A', 'celular erguido e caderno no braço, sorriso', 'alta'),
        '530634d1': ('retorno_positive', 'A', 'mesma pose, piscada/riso', 'alta'),
        '0fd9735d': ('retorno_thinking', 'A', 'mesma pose, óculos e olhar de dúvida', 'media'),
    },
    'developer_requirements::campo': {
        '036640e3': ('campo_neutral', 'A', 'palma aberta, outra mão no bolso', 'alta'),
        'ba314722': ('campo_positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        'c3a1181b': ('campo_thinking', 'B', 'mão no queixo, outra na cintura', 'alta'),
    },
    'developer_security::retorno': {
        '0bae30a6': ('retorno', 'A', 'braços cruzados', 'alta'),
        'b186f74c': ('retorno_positive', 'B', 'palma aberta', 'alta'),
        'fa9dac4e': ('retorno_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'developer_test::retorno': {
        'ad1b57af': ('retorno', 'A', 'celular na mão, outra no bolso', 'alta'),
        'cd9bafd9': ('retorno_positive', 'B', 'indicador levantado, celular na outra', 'alta'),
        'a29aa4f9': ('retorno_thinking', 'A', 'mesma pose, olhar para baixo/dúvida', 'media'),
    },
    'doutora_1::retorno': {
        'bd87cf40': ('retorno', 'A', 'mão no bolso, prancheta no braço', 'alta'),
        '46bd0e98': ('retorno_positive', 'B', 'palma aberta com prancheta', 'alta'),
        '3f4e3c36': ('retorno_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'doutora_2::retorno': {
        '210e9c47': ('retorno', 'A', 'tablet junto ao peito', 'alta'),
        'ae304e8c': ('retorno_positive', 'B', 'palma aberta', 'alta'),
        '107d8e0d': ('retorno_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'saude_npc_celia::retorno': {
        'd5707392': ('retorno_neutral', 'A', 'tablet nas duas mãos, rosto sereno', 'alta'),
        'e8525731': ('retorno_positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '22133e54': ('retorno_thinking', 'A', 'mesma pose, sobrancelhas franzidas', 'alta'),
    },
    'saude_npc_ivo::retorno': {
        '6fe6c081': ('retorno_neutral', 'A', 'boné na mão, sorriso discreto', 'alta'),
        '12b09a16': ('retorno_positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '53a27232': ('retorno_thinking', 'A', 'mesma pose, expressão cética', 'alta'),
    },
    'saude_npc_recepcao::retorno': {
        '594e81b8': ('retorno_neutral', 'A', 'cartão junto ao peito, sorriso discreto', 'alta'),
        '34a6f925': ('retorno_positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '660a1c37': ('retorno_thinking', 'A', 'mesma pose, expressão apreensiva', 'alta'),
    },
    'co_dev::base': {
        '37fcb470': ('concentrated', 'A', 'polegar para cima, notebook com adesivos sob o braço', 'alta'),
        'aa0a7243': ('serious', 'B', 'mãos nos bolsos do moletom', 'alta'),
        '69edad16': ('thinking', 'C', 'mão no queixo com o notebook aberto no braço', 'alta'),
    },
    'co_legado::base': {
        '7e9035bc': ('concentrated', 'A', 'caneca nas duas mãos, óculos no cordão', 'alta'),
        'a0d8a6be': ('serious', 'B', 'braços cruzados com a caneca', 'alta'),
        '42df9ea7': ('thinking', 'C', 'mão na nuca', 'alta'),
    },
    'co_mentora::base': {
        '9ae5e7fb': ('concentrated', 'A', 'palma aberta, livro vinho no outro braço', 'alta'),
        '40a440a9': ('serious', 'B', 'braços cruzados abraçando o livro', 'alta'),
        '6d49e347': ('thinking', 'C', 'mão no queixo', 'alta'),
    },
    'co_qualidade::base': {
        '9449efe9': ('concentrated', 'A', 'tablet com checklist, caneta na mão', 'alta'),
        '0ea1d7da': ('serious', 'B', 'braços cruzados com o tablet', 'alta'),
        '9037aefd': ('thinking', 'C', 'mão na têmpora, tablet sob o braço', 'alta'),
    },
    'co_solicitante::base': {
        '185031ad': ('concentrated', 'A', 'celular erguido, capacete sob o braço', 'alta'),
        'ba2d6e4d': ('serious', 'B', 'mão na cintura, capacete pendurado', 'alta'),
        'f0798532': ('base_positive', 'A', 'mesma pose do celular, sorriso largo', 'alta'),
    },
    'co_supervisora::base': {
        '123491b0': ('concentrated', 'A', 'mão na cintura, pasta no braço', 'alta'),
        '6baf2540': ('serious', 'B', 'confere o relógio de pulso, papéis na outra mão', 'alta'),
        '2416b444': ('base_positive', 'C', 'palma aberta, pasta no braço', 'alta'),
    },
    'co_dev::retorno': {
        '5f1e1578': ('retorno', 'A', 'polegar para cima, notebook sob o braço', 'alta'),
        'b8594def': ('retorno_positive', 'B', 'palma aberta, piscada', 'alta'),
        'af4b1449': ('retorno_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'co_legado::arquivo': {
        '39677584': ('arquivo_neutral', 'A', 'caneca nas duas mãos', 'alta'),
        'fe5cb09f': ('arquivo_positive', 'B', 'caneca numa mão, gesto com a outra, sorriso', 'alta'),
        '55e02f25': ('arquivo_thinking', 'C', 'mão na nuca', 'alta'),
    },
    'co_mentora::retorno': {
        '679ddd17': ('retorno', 'A', 'palma aberta, livro no braço', 'alta'),
        '6d1fb3a3': ('retorno_positive', 'A', 'mesma pose, sorriso', 'alta'),
        'f3e8a6cf': ('retorno_thinking', 'B', 'mão no queixo', 'alta'),
    },
    'co_qualidade::retorno': {
        'a670310a': ('retorno', 'A', 'tablet com checklist exibido, caneta na mão', 'alta'),
        '69656e0d': ('retorno_positive', 'B', 'aponta o tablet com a caneta', 'media'),
        'ffda93b3': ('retorno_thinking', 'A', 'mesma pose, olhar de lado e cenho franzido', 'media'),
    },
    'co_solicitante::retorno': {
        '9f4ee250': ('retorno', 'A', 'celular erguido junto ao rosto, capacete sob o braço', 'alta'),
        '1a340bb9': ('retorno_positive', 'B', 'celular estendido na direção do interlocutor', 'media'),
        '92019f92': ('retorno_thinking', 'C', 'olha para o celular com o rosto abaixado', 'media'),
    },
    'co_supervisora::retorno': {
        'a19294ea': ('retorno', 'A', 'mão na cintura, pasta no braço', 'alta'),
        'a54aa43a': ('retorno_positive', 'B', 'palma aberta', 'alta'),
        '381856fb': ('retorno_thinking', 'C', 'mão junto ao peito, expressão séria', 'media'),
    },
    'st_ceo::base': {
        '7bc2d586': ('concentrated', 'A', 'braços abertos, expressão calma', 'alta'),
        '3e1390f9': ('serious', 'B', 'mão no queixo, braço cruzado', 'alta'),
        '0e4d94ef': ('base_positive', 'A', 'mesma pose de braços abertos, sorriso largo', 'alta'),
    },
    'st_estudante::base': {
        'f3631606': ('concentrated', 'A', 'celular erguido, mochila no ombro', 'alta'),
        '4bfd6638': ('base_positive', 'B', 'celular na mão e palma aberta, sorriso', 'alta'),
        '72c1483f': ('serious', 'C', 'celular baixo, mão no queixo', 'alta'),
    },
    'st_mentora::base': {
        '65c7ca03': ('concentrated', 'A', 'palma aberta, caderno laranja no braço', 'alta'),
        '554e82b4': ('serious', 'B', 'braços cruzados com o caderno', 'alta'),
        'a136078c': ('thinking', 'C', 'mão no queixo, caderno aberto', 'alta'),
    },
    'st_mobile::base': {
        'bbe72116': ('concentrated', 'A', 'acena com uma mão, celular na outra', 'alta'),
        '6fdadb80': ('serious', 'B', 'mãos no bolso do moletom', 'alta'),
        '06907396': ('thinking', 'C', 'celular nas duas mãos, sorriso de lado', 'alta'),
    },
    'st_qualidade::base': {
        '0e826d1f': ('concentrated', 'A', 'polegar para cima, tablet laranja no braço', 'alta'),
        '9843346c': ('positive', 'B', 'palma aberta, tablet no braço', 'alta'),
        '9792178a': ('serious', 'C', 'mão baixa junto ao corpo, tablet no braço', 'media'),
        'dd9c86e2': ('thinking', 'D', 'mão no queixo', 'alta'),
    },
    'st_techlead::base': {
        '576a6844': ('concentrated', 'A', 'caneca erguida, outra mão no bolso', 'alta'),
        'a61a4daa': ('serious', 'B', 'mãos atrás das costas', 'alta'),
        'ed5c48db': ('thinking', 'C', 'toca a armação dos óculos, caneca na outra', 'alta'),
    },
    'st_npc_italo::base': {
        '9a70f8a6': ('neutral', 'A', 'mão na alça da mochila, expressão neutra', 'alta'),
        '6f2ac81a': ('positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '9b32b4bd': ('thinking', 'A', 'mesma pose, olhar de lado e cenho franzido', 'alta'),
    },
    'st_npc_joana::base': {
        '907a8f37': ('neutral', 'A', 'celular na mão, bolsa a tiracolo, expressão neutra', 'alta'),
        'fae707a9': ('positive', 'A', 'mesma pose, sorriso', 'alta'),
        '753d329e': ('thinking', 'A', 'mesma pose, sobrancelha arqueada, olhar de lado', 'alta'),
    },
    'st_npc_rayane::base': {
        'cfb78fef': ('neutral', 'A', 'mão na cintura, celular na outra, sorriso discreto', 'alta'),
        'fceda187': ('positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        '9f086a22': ('thinking', 'A', 'mesma pose, cenho franzido, olhar de lado', 'alta'),
    },
    'st_ceo::retorno': {
        '74c6041d': ('retorno', 'A', 'braços abertos, expressão calma', 'alta'),
        '490ce02d': ('retorno_positive', 'A', 'mesma pose, sorriso largo', 'alta'),
        'e08c6fc0': ('retorno_thinking', 'B', 'mão no queixo', 'alta'),
    },
    'st_estudante::retorno': {
        '11673cf9': ('retorno', 'A', 'celular erguido, mochila no ombro', 'alta'),
        '634e5265': ('retorno_positive', 'B', 'celular na mão e palma aberta', 'alta'),
        '26201cfb': ('retorno_thinking', 'C', 'celular baixo, mão no queixo', 'alta'),
    },
    'st_mentora::retorno': {
        '70c2ed00': ('retorno', 'A', 'palma aberta, caderno no braço', 'alta'),
        'dd461b8e': ('retorno_positive', 'A', 'mesma pose, riso de olhos fechados', 'alta'),
        '3bdb2a4d': ('retorno_thinking', 'B', 'braços cruzados com o caderno', 'alta'),
    },
    'st_mobile::retorno': {
        '443d1aad': ('retorno', 'A', 'acena com uma mão, celular na outra', 'alta'),
        '1b2dca1e': ('retorno_positive', 'B', 'polegar para cima e piscada, celular na outra', 'alta'),
        '45a5a9fe': ('retorno_thinking', 'C', 'mão no queixo, celular na outra', 'alta'),
    },
    'st_npc_italo::retorno': {
        'c2b97f56': ('retorno_neutral', 'A', 'mão na alça da mochila, expressão neutra', 'alta'),
        '9b012173': ('retorno_positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        'efcf096f': ('retorno_thinking', 'A', 'mesma pose, olhar de lado, dúvida', 'alta'),
    },
    'st_npc_joana::retorno': {
        '917e29c5': ('retorno_neutral', 'A', 'celular na mão, bolsa a tiracolo', 'alta'),
        '2ae08c95': ('retorno_positive', 'A', 'mesma pose, sorriso', 'alta'),
        '13ed0554': ('retorno_thinking', 'A', 'mesma pose, sobrancelha arqueada', 'alta'),
    },
    'st_npc_rayane::retorno': {
        '93d6c72c': ('retorno_neutral', 'A', 'mão na cintura, celular na outra', 'alta'),
        '5e7c5fa7': ('retorno_positive', 'A', 'mesma pose, sorriso aberto', 'alta'),
        'f91c3296': ('retorno_thinking', 'A', 'mesma pose, cenho franzido', 'alta'),
    },
    'st_qualidade::pesquisa': {
        '3d6dc45e': ('pesquisa_neutral', 'A', 'polegar para cima, tablet no braço', 'alta'),
        'dd0f4152': ('pesquisa_positive', 'B', 'palma aberta, tablet no braço', 'alta'),
        '42ae8b7a': ('pesquisa_thinking', 'C', 'mão no queixo', 'alta'),
    },
    'st_techlead::retorno': {
        '98b5c039': ('retorno', 'A', 'caneca erguida, outra mão no bolso', 'alta'),
        '3c1af1ec': ('retorno_positive', 'A', 'mesma pose, sorriso e caneca levemente adiante', 'media'),
        '5962543a': ('retorno_thinking', 'B', 'mão no queixo, caneca na outra', 'alta'),
    },
    'aline::base': {
        'b7fe634a': ('neutral', 'A', 'cartões de disponibilidade nas mãos, aponta um com o dedo', 'alta'),
        '72d53bd7': ('positive', 'A', 'mesma pose, sorriso', 'alta'),
        '77f53297': ('thinking', 'A', 'mesma pose, cenho franzido, olhar baixo', 'alta'),
    },
    'aline::retorno': {
        '9db3eea8': ('retorno_neutral', 'A', 'bloco amarelo na mão, aponta com o dedo, avental com bilhetes', 'alta'),
        '64d15225': ('retorno_positive', 'A', 'mesma pose, sorriso', 'alta'),
        '56922faa': ('retorno_thinking', 'A', 'mesma pose, cenho franzido, olhar baixo', 'alta'),
    },
    'bento::base': {
        '8d14ff59': ('neutral', 'A', 'folheto na mão, palma aberta, bolsa a tiracolo', 'alta'),
        '613a7973': ('positive', 'A', 'mesma pose, sorriso discreto', 'alta'),
        '7f1c05a2': ('thinking', 'A', 'mesma pose, olhar baixo por cima dos óculos', 'alta'),
    },
    'bento::retorno': {
        '513f6ddb': ('retorno_neutral', 'A', 'palma aberta, trela na outra mão, boné', 'alta'),
        '8dcbafb4': ('retorno_positive', 'A', 'mesma pose, sorriso discreto', 'alta'),
        '77a5470e': ('retorno_thinking', 'A', 'mesma pose, olhar baixo e sobrancelha erguida', 'alta'),
    },
    'helena::base': {
        '1e15a06f': ('neutral', 'A', 'caneta erguida, livro aberto na outra mão', 'alta'),
        '8d3113f2': ('positive', 'A', 'mesma pose, riso de olhos semicerrados', 'alta'),
        'd5f639c9': ('thinking', 'B', 'caneta junto ao queixo, olhar para o livro', 'alta'),
    },
    'helena::retorno': {
        '12db8592': ('retorno_neutral', 'A', 'caneta erguida, livro aberto, cardigã amarelo', 'alta'),
        '0585900f': ('retorno_positive', 'A', 'mesma pose, riso', 'alta'),
        'ebbc49c1': ('retorno_thinking', 'B', 'caneta junto ao queixo', 'alta'),
    },
    'malu::base': {
        '0b6c387b': ('neutral', 'A', 'palma aberta, rolo de papel na outra mão', 'alta'),
        '5e99e3e0': ('positive', 'A', 'mesma pose, riso aberto de olhos fechados', 'alta'),
        'c01eb01f': ('thinking', 'B', 'mão no queixo, rolo de papel na outra', 'alta'),
    },
    'malu::retorno': {
        '6bd81119': ('retorno_neutral', 'A', 'sentada, colher e marmita no colo, sorriso', 'alta'),
        '00177ba9': ('retorno_positive', 'A', 'mesma pose, riso aberto', 'alta'),
        '6ef66b11': ('retorno_thinking', 'A', 'mesma pose, olhar para o lado, sobrancelha erguida', 'alta'),
    },
    'nara::base': {
        '3388835c': ('neutral', 'A', 'mão no peito, catálogo aberto na outra', 'alta'),
        '0e24e305': ('positive', 'B', 'mão cobrindo a boca num riso, catálogo', 'alta'),
        '74615508': ('thinking', 'A', 'mesma pose da neutral, olhar baixo e sobrancelha franzida', 'alta'),
    },
    'nara::retorno': {
        '61c6ce21': ('retorno_neutral', 'A', 'mão no peito, catálogo aberto, cachecol roxo', 'alta'),
        'b154eb84': ('retorno_positive', 'A', 'mesma pose, riso de olhos fechados', 'alta'),
        'f404e9e6': ('retorno_thinking', 'A', 'mesma pose, olhar baixo e cenho franzido', 'alta'),
    },
    'sergio::base': {
        '00b37600': ('neutral', 'A', 'moldura de madeira na mão, outra no bolso do avental', 'alta'),
        'a02fc8a0': ('positive', 'A', 'mesma pose, sorriso largo', 'alta'),
        'c5af7a2b': ('thinking', 'A', 'mesma pose, olhar baixo, expressão preocupada', 'alta'),
    },
    'sergio::retorno': {
        'ebcc65c6': ('retorno_neutral', 'A', 'moldura na mão, outra no bolso, colete', 'alta'),
        '8334d3a9': ('retorno_positive', 'A', 'mesma pose, sorriso largo', 'alta'),
        '0c2803ab': ('retorno_thinking', 'A', 'mesma pose, olhar baixo, expressão preocupada', 'alta'),
    },
    'joice::casual_preto': {
        '9b0f3a59': ("casual_preto_neutral", "A", "mão na cintura, olhar confiante, vestido preto assimétrico", "alta"),
        '043a234b': ("casual_preto_chiclete", "A", "mesma pose, bolha de chiclete rosa (objeto + expressão)", "alta"),
        'c9148080': ("casual_preto_positive", "B", "palma aberta convidando, outra mão relaxada, riso de olhos semicerrados; conferido na QA do produtor sobre branco, cinza e preto", "alta"),
    },
    'joice::praia': {
        '63d4597a': ("praia_neutral", "A", "mão na cintura, camisa listrada aberta, chinelos de dedo", "alta"),
        'b9c5fd02': ("praia_positive", "B", "aceno com a mão aberta na altura do ombro, riso; peso na outra perna", "alta"),
        '0e75795e': ("praia_thinking", "C", "mão no queixo e braço cruzado, olhar de lado", "alta"),
    },
}

def _g(id, pose, objeto, movimento, expressao, uso, roupas=None):
    return {"id": id, "pose": pose, "objeto": objeto, "movimento": movimento, "expressao": expressao, "uso": uso, "roupas": roupas}


# Variações propostas por pessoa. Objetos e contextos vêm das cenas reais (cada `uso` cita o que a cena já diz);
# nenhum objeto pessoal ou projeto novo foi inventado. `roupas` limita a proposta a uma roupa quando depende de uma peça.
GESTOS_NOVOS = {
    "joice": [
        _g("positive", "palma aberta voltada para o lado, peso numa perna", "nenhum", "gesto de convite, mesmo desenho dos outros looks de Joice",
           "riso aberto de olhos semicerrados", "completa o trio neutral/positive/thinking já usado nos outros looks", ("casual_preto", "praia")),
        _g("thinking", "mão no queixo, cotovelo apoiado na outra mão", "nenhum", "pausa curta, olhar para o lado",
           "sobrancelha levemente franzida", "completa o trio neutral/positive/thinking já usado nos outros looks", ("casual_preto", "praia")),
        _g("laugh", "mão cobrindo a boca, ombros levemente curvados", "nenhum", "riso contido", "olhos fechados, riso", "equivale a campus_laugh", ("casual_preto", "praia")),
    ],
    "saude_npc_recepcao": [
        _g("atende_telefone", "corpo de três quartos, uma mão no ouvido/telefone do balcão, outra segurando o cartão", "telefone do balcão (cena: 'atende o telefone')",
           "para de escrever para atender", "atenção dividida, sorriso curto", "im_saude_mentoria_3: recepção atende o telefone e confere a carteirinha"),
        _g("confere_carteirinha", "cartão nas duas mãos à altura do peito, cabeça levemente inclinada", "carteirinha/cartão que já está no sprite",
           "lê o cartão", "concentrada", "im_saude_mentoria_3: 'confere uma carteirinha'"),
        _g("indica_o_corredor", "braço estendido para o lado com a palma aberta, cartão na outra mão", "cartão no sprite", "aponta o caminho", "sorriso atencioso",
           "im_saude_mentoria_3 e im_saude_s2_observar_ambulatorio: indica agenda e cadastro"),
    ],
    "saude_npc_ivo": [
        _g("estende_a_mao", "braço direito estendido num aperto de mão, boné na esquerda", "boné (já no sprite)", "cumprimenta antes de o jogador se apresentar", "sorriso aberto",
           "im_saude_mentoria_2: 'ele aperta sua mão antes que você se apresente'"),
        _g("conta_nos_dedos", "mão levantada com os dedos à mostra, boné na outra", "boné (já no sprite)", "conta a queda de cigarros por dia", "olhar para os dedos, meio sorriso",
           "im_saude_mentoria_2: fichas com vinte, oito e três cigarros por dia"),
        _g("poe_o_bone", "ajusta o boné na cabeça com as duas mãos", "boné (já no sprite)", "despede-se", "sorriso discreto", "im_saude_retorno_ivo: retorno e despedida"),
    ],
    "saude_npc_celia": [
        _g("tablet_longe_do_rosto", "braços estendidos à frente segurando o tablet afastado do rosto", "tablet (já no sprite)", "hesita antes de tocar a tela", "olhar desconfiado",
           "im_saude_mentoria_5: 'segura o tablet com as duas mãos, longe do rosto'"),
        _g("toca_a_tela_com_um_dedo", "tablet numa mão, indicador da outra tocando a tela", "tablet (já no sprite)", "toque lento", "concentrada, lábios apertados",
           "im_saude_mentoria_5: primeira vez num tablet, escala HAD"),
        _g("ajusta_os_oculos", "uma mão sobe aos óculos, a outra segura o tablet junto ao corpo", "óculos e tablet (já no sprite)", "ajusta para ler", "testa franzida",
           "im_saude_mentoria_5: 'ajeita os óculos' antes de responder"),
    ],
    "st_npc_joana": [
        _g("celular_perto_do_rosto", "celular aproximado do rosto com as duas mãos, bolsa a tiracolo", "celular (já no sprite)", "lê a tela de perto, sem exagero e sem caricatura",
           "concentrada", "im_startup_mentoria_1: 'Tenho baixa visão, então uso leitor de tela e fonte gigante'"),
        _g("explica_o_leitor_de_tela", "uma mão aberta explicando, a outra com o celular junto ao peito", "celular (já no sprite)", "explica enquanto fala", "sorriso de quem já explicou isso várias vezes",
           "im_startup_mentoria_1 e im_startup_s6_conversar_st_estudante"),
        _g("mostra_a_tela", "braço erguido mostrando a tela do celular ao interlocutor", "celular (já no sprite)", "mostra o app aberto", "sobrancelha arqueada",
           "im_startup_s6_observar_cafe"),
    ],
    "st_npc_rayane": [
        _g("mostra_o_icone_sem_abrir", "celular com a tela voltada ao interlocutor, polegar parado", "celular (já no sprite)", "mostra o app que nem abre", "sorriso de lado, sem graça",
           "im_startup_s4_observar_bandejao: 'a quarta é a Rayane. Ela nem abre'"),
        _g("apresenta_o_primo", "braço aberto na direção de quem chega, celular na outra mão", "celular (já no sprite)", "apresenta alguém", "sorriso largo",
           "im_startup_mentoria_4: 'esse é o Ítalo, meu primo'"),
        _g("da_de_ombros", "ombros levantados, mãos abertas na altura da cintura, celular preso numa delas", "celular (já no sprite)", "dá de ombros", "careta de dúvida",
           "im_startup_s6_observar_cafe"),
    ],
    "st_npc_italo": [
        _g("anota_no_caderno", "caderno pequeno aberto numa mão, caneta na outra", "caderno (cena: 'eu anoto num caderno')", "escreve quando lembra", "concentrado, boca meio aberta",
           "im_startup_mentoria_4: 'Eu anoto num caderno. Quando lembro.'"),
        _g("olha_a_vista", "mão em pala sobre os olhos, mochila no ombro", "mochila (já no sprite)", "olha ao longe como quem lê um mapa", "curiosidade",
           "im_startup_mentoria_4: terraço, 'olhando a vista como se fosse um mapa'"),
        _g("segura_a_bandeja", "bandeja nas duas mãos à frente do corpo", "bandeja (cena: 'segurando a bandeja com as duas mãos')", "espera na fila", "tímido, olhar para os lados",
           "im_startup_mentoria_4: bandejão"),
    ],
    "aline": [
        _g("entrega_um_cartao", "braço estendido oferecendo um cartão de disponibilidade", "cartões de disponibilidade (já no sprite)", "entrega um cartão", "sorriso acolhedor",
           "favor_historia_voluntariado: cartões de disponibilidade", ("base",)),
        _g("ergue_o_cartao_contra_a_luz", "cartão erguido na altura dos olhos, cabeça inclinada", "cartões de disponibilidade (já no sprite)", "confere o horário", "concentrada",
           "favor_historia_voluntariado", ("base",)),
        _g("cola_um_bilhete_no_avental", "uma mão cola um bilhete amarelo no avental, bloco na outra", "bloco amarelo e avental com bilhetes (já no sprite)", "organiza os recados", "satisfeita",
           "favor_historia_voluntariado (etapas de retorno)", ("retorno",)),
        _g("mostra_o_bloco", "bloco amarelo virado para o interlocutor", "bloco amarelo (já no sprite)", "mostra a lista", "sorriso",
           "favor_historia_voluntariado (etapas de retorno)", ("retorno",)),
    ],
    "bento": [
        _g("entrega_o_folheto", "braço estendido oferecendo o folheto", "folheto (já no sprite)", "entrega o folheto", "sorriso aberto", "favor_historia_animais_cena", ("base",)),
        _g("agacha_para_o_pingo", "meio agachado, mão estendida para baixo", "nenhum (o cachorro Pingo aparece como favor_animal)", "chama o cachorro", "sorriso carinhoso",
           "favor_historia_animais_cena: favor_animal pingo_*", ("base",)),
        _g("segura_a_trela_curta", "trela recolhida na mão, braço junto ao corpo", "trela (já no sprite)", "segura o cachorro", "atento", "favor_historia_animais_cena", ("retorno",)),
        _g("chama_o_pingo", "braço estendido para baixo, trela esticada", "trela (já no sprite)", "chama o cachorro", "sorriso carinhoso", "favor_historia_animais_cena", ("retorno",)),
    ],
    "sergio": [
        _g("ergue_a_moldura", "moldura de madeira erguida à altura do rosto", "moldura (já no sprite)", "mostra o acabamento", "orgulho discreto", "favor_historia_catalogo"),
        _g("mede_com_as_maos", "duas mãos afastadas medindo um espaço, moldura sob o braço", "moldura (já no sprite)", "mede o vão", "olhar de cálculo", "favor_historia_catalogo"),
        _g("aponta_o_cartao", "dedo apontando para o lado, moldura na outra mão", "moldura (já no sprite)", "indica algo fora do quadro", "sorriso", "favor_historia_catalogo"),
    ],
    "malu": [
        _g("desenrola_o_papel", "rolo de papel aberto com as duas mãos como um cartaz", "rolo de papel (já no sprite)", "mostra o cartaz do mural", "animada", "favor_historia_academia", ("base",)),
        _g("aponta_com_o_rolo", "usa o rolo de papel como ponteiro", "rolo de papel (já no sprite)", "explica", "sorriso confiante", "favor_historia_academia", ("base",)),
        _g("gesticula_com_a_colher", "sentada, colher no ar enquanto fala, marmita no colo", "colher e marmita (já no sprite)", "explica com a colher", "sorriso", "favor_historia_academia", ("retorno",)),
        _g("fecha_a_marmita", "sentada, tampa da marmita numa mão", "marmita (já no sprite)", "termina o almoço", "satisfeito", "favor_historia_academia", ("retorno",)),
    ],
    "nara": [
        _g("vira_a_pagina", "mão virando a página do catálogo, a outra segura o livro", "catálogo (já no sprite)", "folheia", "interessada", "favor_historia_portfolio"),
        _g("ergue_o_catalogo", "catálogo erguido na direção do interlocutor", "catálogo (já no sprite)", "mostra uma página", "orgulho discreto", "favor_historia_portfolio"),
        _g("ajeita_o_cabelo", "mão ajeitando a mecha atrás da orelha, catálogo no braço", "catálogo (já no sprite)", "gesto tímido", "sorriso curto", "favor_historia_portfolio"),
    ],
    "developer_quality": [
        _g("mostra_um_link_no_celular", "celular virado para o interlocutor, caderno laranja no outro braço", "celular e caderno (já no sprite)", "mostra o que está na tela",
           "sorriso de quem compartilha", "im_saude_fio_developer_quality_2 (descrição do personagem: 'o que mais compartilha links úteis')", ("retorno",)),
        _g("abre_o_caderno_para_explicar", "caderno laranja aberto numa mão, a outra aponta uma linha", "caderno (já no sprite)", "explica com o caderno",
           "paciência, sobrancelhas levantadas", "im_saude_fio_developer_quality_2", ("retorno",)),
    ],
    "helena": [
        _g("escreve_no_caderno", "livro apoiado no antebraço, caneta escrevendo", "livro e caneta (já no sprite)", "anota", "concentrada", "favor_historia_mostra"),
        _g("corrige_a_folha", "caneta sobre uma folha de prova corrigida", "folha de prova (artefato folha_prova_corrigida do favor)", "corrige", "sobrancelha erguida", "favor_historia_prova"),
    ],
}


# Prova do motor (SDK) por par. Só entra aqui o que foi executado e conferido; o resto fica "nao_executado".
# Formato: chave -> {"estado": "executado"|"falhou", "data", "teste", "atributos_vistos", "captura"}.
EVIDENCIA_ARQUIVO = ROOT / "docs/arte/figurinos-gestos-evidencia-motor.json"
PREFIXOS_EVIDENCIA = ("images/characters/", "images/evolucao/figurinos/", "images/evolucao/harmonizacao/")

# Janelas descartadas como evidência (não entram em nenhuma conta).
JANELAS_DESCARTADAS = [
    "janela com sobreposição (outro renpy.py ativo no início): relatório sobrescrito pela janela seguinte",
    "janela seguinte: isolamento conferido só no início; relatório e capturas preservados como intermediários",
    "suíte gestos_figurinos da janela j4: capturas sem personagem (a CG T1 do quarto, na camada cg, cobria a cena)",
]

# Leitura visual das capturas j5 (sete retornos): o que se vê no motor, em fonte maior e sem movimento.
OBSERVACOES_VISUAIS = {
    "developer_quality::retorno": "thinking difere de retorno só no rosto (olhar e óculos); positive sorri e pisca. Legível, diferença sutil.",
    "developer_project::retorno": "thinking leva o celular junto ao rosto, claro; positive difere de retorno só no sorriso. Legível, diferença sutil.",
    "developer_test::retorno": "positive levanta o dedo, claro; thinking difere de retorno só no rosto. Legível, diferença sutil.",
    "st_techlead::retorno": "thinking põe a mão no queixo, claro; positive traz a caneca à frente com sorriso. Legível, diferença sutil.",
    "co_qualidade::retorno": "as três mostram o tablet; a diferença é do rosto e da caneta. Legível, diferença sutil.",
    "co_supervisora::retorno": "mão na cintura, mão no peito e palma aberta: claros.",
    "co_solicitante::retorno": "celular junto ao rosto, olhando para baixo e celular estendido: legíveis.",
}


# Janelas rodadas antes da ativação dos looks novos de Joice (joice_roupa/joice_sprite mudaram depois). Para os pares de
# Joice só valem as janelas posteriores; para as demais pessoas, a mudança não as afeta.
JANELAS_ANTES_DA_ATIVACAO_DE_JOICE = {"j4", "j5", "k1", "k2", "k3", "k4", "k5", "k6", "k7", "k8", "k9", "k10"}


def carregar_evidencia():
    if EVIDENCIA_ARQUIVO.exists():
        return json.loads(EVIDENCIA_ARQUIVO.read_text(encoding="utf-8"))
    return {"schema": "rw.figurinos-gestos-evidencia-motor/1", "janelas": {}, "execucoes": []}


def importar_evidencia(pasta, janela, isolamento, extras=()):
    """Consolida os JSON gravados pelos testes (game/tests/gestos_figurinos.rpy) no arquivo de evidência."""
    ev = carregar_evidencia()
    ev["janelas"][janela] = {"data": DATA_AUDITORIA, "isolamento": isolamento}
    existentes = {(e["teste"], e["janela"]): e for e in ev["execucoes"]}
    arquivos = sorted(Path(pasta).glob("*.json")) + [Path(x) for x in extras]
    for f in arquivos:
        d = json.loads(f.read_text(encoding="utf-8"))
        arqs = {}
        for png, locais in d["arquivos"].items():
            if png.startswith(PREFIXOS_EVIDENCIA):
                arqs[png] = locais[:2]
        nomes = [n for n in d.get("nomes", []) if n.startswith("joice ")]
        nome = d["teste"] + (" (%s)" % f.stem.replace("espiao_", "rota ") if str(f) in [str(Path(x)) for x in extras] else "")
        contextos = {png: c for png, c in (d.get("contextos") or {}).items() if png in arqs}
        existentes[(nome, janela)] = {"teste": nome, "janela": janela, "tipo": d["tipo"], "arquivos": arqs, "contextos": contextos,
                                            "nomes_joice": nomes, "extra": d.get("extra")}
    ev["execucoes"] = sorted(existentes.values(), key=lambda e: (e["janela"], e["teste"]))
    EVIDENCIA_ARQUIVO.write_text(json.dumps(ev, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return len(arquivos)


def categoria_de_teste(teste):
    """Que tipo de cena e de gate o teste exercitou."""
    if teste.startswith("percurso avulso"):
        return "percurso real da rota até o epílogo (autopiloto)"
    if teste.startswith("joice_oito_encontros"):
        return "oito encontros de Joice pelo mapa, convite à casa e rotina reais"
    if teste.startswith("favor_"):
        return "percurso real das etapas do favor"
    if teste.startswith(("retorno_", "npc_", "conversa_", "cena_")):
        return "label real do roteiro com o estado de gate preparado pelo teste"
    return "outro teste"


def natureza_do_teste(teste):
    """jornada_natural: o jogador chegou lá pelo mapa e pelas etapas, sem estado preparado. etapas_reais: encontros
    ou etapas de favor chamados por um driver, com gates reais mas ponto de partida preparado. label: label chamado
    direto, com o estado de gate preparado pelo teste."""
    if teste.startswith(("percurso avulso", "campanha_favores")):
        return "jornada_natural"
    if teste.startswith(("favor_", "joice_oito_encontros")):
        return "etapas_reais"
    return "label"


def prova_de(p, ev):
    """Prova do motor por par: arquivos do par vistos em cena real (gestos confirmados), com posição de script."""
    gestos = {g["id8"] for g in p["gestos_confirmados"]}
    por_arquivo = {a["arquivo"][len("game/"):]: a["id8"] for a in p["arquivos"]}
    vistos, testes, locais, janelas = set(), set(), [], set()
    por_natureza = {"jornada_natural": set(), "etapas_reais": set(), "label": set()}
    cadeias = {}
    for ex in ev["execucoes"]:
        if ex["tipo"] != "cena_real":
            continue
        if p["personagem"] == "joice" and ex["janela"] in JANELAS_ANTES_DA_ATIVACAO_DE_JOICE:
            continue
        for png, locs in ex["arquivos"].items():
            id8 = por_arquivo.get(png)
            if id8 is None or id8 not in gestos:
                continue
            vistos.add(id8)
            por_natureza[natureza_do_teste(ex["teste"])].add(id8)
            if natureza_do_teste(ex["teste"]) == "jornada_natural" and id8 not in cadeias and png in ex.get("contextos", {}):
                ctx = dict(ex["contextos"][png], teste=ex["teste"])
                # A última escolha do mapa só vale se a pilha passou por uma ação de mapa; senão é cena da campanha principal.
                if any("_im_executar_acao" in x for x in ctx.get("pilha", [])):
                    ctx["origem"] = "ação do mapa"
                else:
                    ctx["acao_do_mapa"] = None
                    ctx["origem"] = "cena da campanha principal"
                cadeias[id8] = ctx
            testes.add(ex["teste"])
            janelas.add(ex["janela"])
            for l in locs:
                if l not in locais and len(locais) < 4:
                    locais.append(l)
    mecanismo = [ex for ex in ev["execucoes"] if ex["tipo"] == "fixture" and p["chave"] in ((ex.get("extra") or {}).get("mecanismo") or {})]
    if len(vistos) >= GESTOS_MINIMOS:
        estado = "executado"
    elif vistos:
        estado = "parcial"
    elif mecanismo:
        estado = "mecanismo_provado_arte_pendente"
    else:
        estado = "nao_executado"
    prova = {"estado": estado, "gestos_vistos": len(vistos), "de_gestos_confirmados": len(gestos),
             "gestos_nao_vistos": sorted(gestos - vistos)}
    prova["gestos_por_natureza"] = {k: len(v) for k, v in por_natureza.items()}
    prova["jornada_natural"] = "executado" if len(por_natureza["jornada_natural"]) >= GESTOS_MINIMOS else (
        "parcial" if por_natureza["jornada_natural"] else "nao_executado")
    if cadeias:
        prova["cadeia_de_acesso_natural"] = {k: cadeias[k] for k in sorted(cadeias)}
    if testes:
        prova["como_foi_provado"] = sorted({categoria_de_teste(t) for t in testes})
        prova["testes"] = sorted(testes)[:6]
        prova["n_testes"] = len(testes)
        prova["janelas"] = sorted(janelas)
        prova["locais_de_cena"] = locais
    if mecanismo:
        prova["mecanismo"] = [{"teste": ex["teste"], "janela": ex["janela"], **ex["extra"]["mecanismo"][p["chave"]]} for ex in mecanismo]
    if p["chave"] in OBSERVACOES_VISUAIS:
        prova["observacao"] = OBSERVACOES_VISUAIS[p["chave"]]
    return prova

# Pares cujo uso em cena depende de arquivo com outro dono neste momento.
BLOQUEIOS_DE_USO = {"bento": "game/story/favores/14_animais.rpy tem outra frente (Pingo); aplicar a mesma troca de expressão quando for liberado"}

# Proposta (sem edição) para dar uso em cena aos looks de Joice que hoje só existem como arte.
JOICE_ATIVACAO = {
    "estado": "ativada com a arte real: casual_preto no café da semana 2 e praia na praça da semana 7",
    "regra": "o look novo muda só o sprite. Não muda custo, agenda, presença, deslocamento nem flags; não cria viagem nem POI.",
    "separacao_das_cgs": "favor_joice_roupa()/favor_joice_imagem() leem JOICE_ROTINA e ficam como estão; as CGs J2 passeio, J3 passeio e "
                         "J5 celebração continuam coerentes. Só joice_roupa()/joice_sprite() (encontros joice_semana_N e exploração) "
                         "consultam o mapa JOICE_ROUPA_ENCONTRO.",
    "gestos_por_look": {"casual_preto": ["neutral", "positive", "chiclete"], "praia": ["neutral", "positive", "thinking"]},
    "estado_da_cena": "a cena pede thinking; o casual preto não tem esse gesto, então ali entra o chiclete (JOICE_ESTADO_NO_LOOK), um arquivo próprio do look",
    "casos_alcancaveis": [
        {"look": "casual_preto", "label": "joice_semana_2", "condicao": "im_semana_atual == 2 e im_local == 'joice_cafe'",
         "estados_na_cena": {"neutral": "sempre (joice_encontro abre com ele)", "chiclete": "sempre (no lugar do thinking, depois do café)",
                             "positive": "sempre (fecho da cena)"}},
        {"look": "praia", "label": "joice_semana_7", "condicao": "im_semana_atual == 7 e im_local == 'joice_passeio'",
         "estados_na_cena": {"neutral": "sempre (joice_encontro abre com ele)", "thinking": "sempre", "positive": "sempre (fecho da cena)"}},
    ],
    "arquivos": ["game/images/evolucao/figurinos/joice_casual_preto_positive.png (produtor)", "game/images/evolucao/figurinos/joice_praia_positive.png (produtor)",
                 "game/images/evolucao/figurinos/joice_praia_thinking.png (produtor)",
                 "game/images/evolucao/figurinos/joice_casual_preto_neutral.png (cópia exata de docs/arte/sidequests/joice/casual-preto.png)",
                 "game/images/evolucao/figurinos/joice_casual_preto_chiclete.png (cópia exata de docs/arte/sidequests/joice/casual-preto-chiclete.png)",
                 "game/images/evolucao/figurinos/joice_praia_neutral.png (cópia exata de docs/arte/sidequests/joice/praia.png)"],
    "referencias_preservadas": ["docs/arte/sidequests/joice/ (originais e revisão anterior)", "docs/arte/joice-gestos-extras.json", "docs/arte/qa/joice-gestos-extras-*.png"],
    "efeito_no_passeio": "no café da semana 2 e na praça da semana 7 o passeio deixa de aparecer nos encontros; segue nos favores (favor_joice_roupa) dessas semanas",
}


def aplicar_revisao(p):
    rev = REVISAO_VISUAL.get(p["chave"])
    p["revisao_visual"] = None
    p["gestos_candidatos"] = p["hashes_distintos"]
    p["poses_distintas"] = None
    p["confirmacao_no_motor_recomendada"] = False
    p["reforco_pose"] = None
    if not rev:
        p["gestos_confirmados"] = []
        p["revisao_visual_necessaria"] = True
        p["deficit_estado"] = "provisorio"
        p["deficit"] = max(0, GESTOS_MINIMOS - p["hashes_distintos"])
        return
    ids = [a["id8"] for a in p["arquivos"]]
    obsoleta = sorted(k for k in rev if k not in ids)
    gestos = []
    for id8 in ids:
        if id8 not in rev:
            continue
        atributo, pose, descricao, confianca = rev[id8]
        gestos.append({"gesto": atributo, "id8": id8, "pose": pose, "descricao": descricao, "confianca": confianca,
                       "tipo": "expressao_facial" if descricao.startswith("mesma pose") else "pose_ou_objeto"})
    nao_revisados = sorted(set(ids) - set(rev))
    p["revisao_visual"] = {"data": DATA_AUDITORIA, "metodo": METODO_REVISAO, "obsoleta_para": obsoleta, "arquivos_nao_revisados": nao_revisados}
    p["gestos_confirmados"] = gestos
    por_id = {a["id8"]: a for a in p["arquivos"]}
    for g in gestos:
        g["em_cena"] = bool(por_id[g["id8"]].get("uso", {}).get("em_cena"))
    p["poses_distintas"] = len({g["pose"] for g in gestos})
    p["revisao_visual_necessaria"] = bool(obsoleta or nao_revisados)
    p["confirmacao_no_motor_recomendada"] = any(g["confianca"] != "alta" for g in gestos)
    p["deficit_estado"] = "confirmado" if not p["revisao_visual_necessaria"] else "parcial"
    p["deficit"] = max(0, GESTOS_MINIMOS - len(gestos))
    if p["deficit"] == 0 and p["poses_distintas"] == 1:
        p["reforco_pose"] = {"nivel": "recomendado", "variacoes_sugeridas": 2,
                             "motivo": "os 3 gestos são só expressão facial sobre um único corpo; vale pelo pedido, mas falta pose/objeto para o contexto"}
    elif p["deficit"] == 0 and p["poses_distintas"] == 2:
        p["reforco_pose"] = {"nivel": "opcional", "variacoes_sugeridas": 1,
                             "motivo": "duas poses; o terceiro gesto é só expressão facial"}


def camadas(p, ev):
    """Três camadas: arte existe, atributo registrado, mostrado em label real; mais a prova do motor."""
    arte = len(p["gestos_confirmados"])
    em_cena = [g for g in p["gestos_confirmados"] if g.get("em_cena")]
    so_possivel = [g for g in p["gestos_confirmados"] if not g.get("em_cena") and
                   any(t == "possivel" for t in next(a for a in p["arquivos"] if a["id8"] == g["id8"]).get("uso", {}).get("tipos", []))]
    p["camadas"] = {
        "arte_existe": arte,
        "atributo_registrado": len(p["arquivos"]),
        "mostrado_em_label_real": len(em_cena),
        "so_roupa_decidida_em_execucao": len(so_possivel),
        "prova_motor": prova_de(p, ev)["estado"],
    }
    p["deficit_uso"] = max(0, GESTOS_MINIMOS - len(em_cena))
    p["prova_motor"] = prova_de(p, ev)
    sem_cena = [g for g in p["gestos_confirmados"] if not g.get("em_cena")]
    onde = []
    for u in p["usos"]:
        if u["label"] and u["tipo"] in ("direto", "regra") and u["label"] not in onde:
            onde.append(u["label"])
    p["extensao_de_uso"] = ({"gestos_sem_uso_em_cena": [g["gesto"] for g in sem_cena], "onde_encaixar_mesma_roupa": onde[:4],
                             "bloqueio": BLOQUEIOS_DE_USO.get(p["personagem"])} if sem_cena else None)


def descricao_primeira(p):
    if p["gestos_confirmados"]:
        g = p["gestos_confirmados"][0]
        arq = next(a["arquivo"] for a in p["arquivos"] if a["id8"] == g["id8"])
        return "%s (%s): %s" % (g["gesto"], arq, g["descricao"])
    a = p["arquivos"][0] if p["arquivos"] else None
    return ("(sem revisão visual registrada) primeiro arquivo: %s" % a["arquivo"]) if a else ""


def briefs(p, retratos):
    """Variações novas na MESMA roupa, com contexto de label real. Obrigatórias cobrem o déficit; reforços são opcionais."""
    if p["deficit"] > 0:
        n, natureza = p["deficit"], "obrigatoria"
    elif p["reforco_pose"]:
        n, natureza = p["reforco_pose"]["variacoes_sugeridas"], "reforco_" + p["reforco_pose"]["nivel"]
    else:
        return []
    candidatos = [g for g in GESTOS_NOVOS.get(p["personagem"], []) if not g["roupas"] or p["roupa"] in g["roupas"]]
    contexto = next((u for u in p["usos"] if u["label"] and u["via"] != "caminho_literal"), None)
    primeira = p["gestos_confirmados"][0]["id8"] if p["gestos_confirmados"] else (p["arquivos"][0]["id8"] if p["arquivos"] else None)
    ancora = next((a["arquivo"] for a in p["arquivos"] if a["id8"] == primeira), None)
    identidade = retratos.get(p["personagem"]) or ancora
    saida = []
    for g in candidatos[:n]:
        stem = "%s_%s_%s" % (p["personagem"], p["roupa"], g["id"])
        saida.append({
            "natureza": natureza, "gesto": g["id"],
            "atributo_proposto": "%s_%s" % (p["roupa"], g["id"]),
            "arquivo_proposto": "game/images/evolucao/figurinos/%s.png" % stem,
            "pose": g["pose"], "mao_objeto": g["objeto"], "movimento": g["movimento"], "expressao": g["expressao"],
            "contexto_real": ({"label": contexto["label"], "arquivo": contexto["arquivo"]} if contexto else None),
            "uso_na_cena": g["uso"],
            "referencias_imagegen": {"ancora_de_pose_e_roupa": ancora, "identidade": identidade,
                                     "estilo": "docs/arte/referencias/estilo-c-emily.png",
                                     "modelo_de_prompt": "docs/arte/figurinos-expressoes-proveniencia.json (campo prompt das chamadas aprovadas)"},
            "restricoes": ["mesma roupa, rosto, proporções, paleta e acessórios da âncora", "1024x1536 RGBA, alfa real, sem fundo/sombra/texto",
                           "pose, objeto ou movimento diferente de todos os arquivos já existentes do par",
                           "só objetos já presentes no sprite ou na cena citada; nenhum objeto pessoal ou projeto novo"],
        })
    if len(saida) < n and natureza != "reforco_opcional":
        saida.append({"natureza": natureza, "brief_pendente": "catálogo GESTOS_NOVOS tem só %d proposta(s) para %s/%s; faltam %d" %
                      (len(saida), p["personagem"], p["roupa"], n - len(saida))})
    return saida



# --------------------------------------------------------------------------
# Saída
# --------------------------------------------------------------------------
FONTES = ("game/data/characters.rpy", "game/data/figurinos_integracao.rpy", "game/data/figurinos_expressoes.rpy",
          "game/data/joice.rpy", "game/data/favores_mundo.rpy", "game/logic/retornos_pessoas.rpy", "game/logic/joice.rpy",
          "game/tests/figurinos.rpy")


def prioridade(p):
    if p["escopo"] != "ativo_em_jogo":
        return 3
    if p["personagem"] == "joice":
        return 0
    if p["roupa"] == "base" and p["rota"] != ["comum"]:
        return 1
    return 2


def gerar(metricas=False):
    pares, retratos, usos, decl, dirs = construir()
    hash_ativo = {}
    for p in pares:
        for a in p["arquivos"]:
            hash_ativo.setdefault(a["sha256"], []).append(a["arquivo"])
    Image = carregar_pillow() if metricas else None
    if metricas and Image is None:
        sys.exit("--metricas exige Pillow (pip install pillow)")
    if metricas:
        aplicar_metricas(pares, Image)
    ret_path = {t: (r[0]["arquivo"] if r else None) for t, r in retratos.items()}
    evidencia = carregar_evidencia()
    for p in pares:
        aplicar_revisao(p)
        camadas(p, evidencia)
        p["prioridade"] = prioridade(p)
        p["descricao_da_primeira"] = descricao_primeira(p)
        p["variacoes_novas"] = briefs(p, ret_path)
    pares.sort(key=lambda p: (p["prioridade"], p["rota"], p["personagem"], p["roupa"]))
    hist = historicos(set(decl) | {"joice"}, hash_ativo)
    for p in pares:
        p["referencias_historicas_nao_pontuam"] = [h["arquivo"] for h in hist
                                                   if h["personagem_provavel"] == p["personagem"] and p["escopo"] != "conceito_historico"]
    return {
        "schema": SCHEMA, "data_auditoria": DATA_AUDITORIA, "gerador": "tools/audit_gestos_figurinos.py",
        "metricas_pillow": Image is not None, "criterio": CRITERIO,
        "fontes_lidas": {f: sha256(ROOT / f) for f in FONTES if (ROOT / f).exists()},
        "totais": totais(pares, hist), "sdk_janelas": {"validas": evidencia["janelas"], "descartadas": JANELAS_DESCARTADAS}, "joice_ativacao_proposta": JOICE_ATIVACAO, "duvidosos": duvidosos(pares), "pares": pares, "retratos_excluidos": {t: [r["arquivo"] for r in rs] for t, rs in sorted(retratos.items()) if rs},
        "historico_nao_pontua": hist,
    }


def duvidosos(pares):
    """Pares que pedem olho humano antes de produzir ou integrar."""
    saida = []
    for p in pares:
        motivos = []
        media = [g["gesto"] for g in p["gestos_confirmados"] if g["confianca"] != "alta"]
        if media:
            motivos.append("diferença sutil em miniatura (conta como gesto, confirmar no motor): " + ", ".join(media))
        if p["reforco_pose"] and p["reforco_pose"]["nivel"] == "recomendado":
            motivos.append("três gestos só de expressão facial sobre um único corpo")
        if p["escopo"] != "ativo_em_jogo":
            motivos.append("arte não ativada: decidir ativação antes de produzir")
        if p["arquivos_sem_uso"] and p["escopo"] == "ativo_em_jogo":
            motivos.append("arquivos declarados sem uso encontrado: " + ", ".join(p["arquivos_sem_uso"]))
        if motivos:
            saida.append({"chave": p["chave"], "motivos": motivos})
    return saida


def totais(pares, hist):
    ativos = [p for p in pares if p["escopo"] == "ativo_em_jogo"]
    nao = [p for p in pares if p["escopo"] == "arte_produzida_nao_ativada"]

    def resumo(lista):
        rec = [p for p in lista if p["reforco_pose"] and p["reforco_pose"]["nivel"] == "recomendado"]
        opc = [p for p in lista if p["reforco_pose"] and p["reforco_pose"]["nivel"] == "opcional"]
        return {"pares": len(lista), "pares_com_deficit": sum(1 for p in lista if p["deficit"] > 0),
                "deficit_2": sum(1 for p in lista if p["deficit"] == 2), "deficit_1": sum(1 for p in lista if p["deficit"] == 1),
                "deficit_0": sum(1 for p in lista if p["deficit"] == 0),
                "assets_minimos_a_gerar": sum(p["deficit"] for p in lista),
                "reforco_pose_recomendado": {"pares": len(rec), "assets": sum(p["reforco_pose"]["variacoes_sugeridas"] for p in rec)},
                "reforco_pose_opcional": {"pares": len(opc), "assets": sum(p["reforco_pose"]["variacoes_sugeridas"] for p in opc)},
                "pares_so_expressao_em_um_corpo": len(rec),
                "com_confirmacao_no_motor_recomendada": sum(1 for p in lista if p["confirmacao_no_motor_recomendada"]),
                "com_revisao_visual_necessaria": sum(1 for p in lista if p["revisao_visual_necessaria"]),
                "arte_3_ou_mais": sum(1 for p in lista if p["camadas"]["arte_existe"] >= GESTOS_MINIMOS),
                "uso_em_cena_3_ou_mais": sum(1 for p in lista if p["camadas"]["mostrado_em_label_real"] >= GESTOS_MINIMOS),
                "deficit_de_uso": {"pares": sum(1 for p in lista if p["deficit_uso"] > 0), "gestos_sem_uso": sum(p["deficit_uso"] for p in lista)},
                "jornada_natural": {e: sum(1 for p in lista if p["prova_motor"].get("jornada_natural") == e)
                                    for e in ("executado", "parcial", "nao_executado")},
                "prova_motor": {e: sum(1 for p in lista if p["prova_motor"]["estado"] == e)
                                for e in ("executado", "parcial", "mecanismo_provado_arte_pendente", "nao_executado")},
                "deficit_confirmado": sum(1 for p in lista if p["deficit_estado"] == "confirmado"),
                "deficit_provisorio_ou_parcial": sum(1 for p in lista if p["deficit_estado"] != "confirmado")}
    rotas = {}
    for p in ativos:
        rotas.setdefault(p["rota"][0] if len(p["rota"]) == 1 else "+".join(p["rota"]), []).append(p)
    return {"ativo_em_jogo": resumo(ativos), "arte_produzida_nao_ativada": resumo(nao), "todos": resumo(pares),
            "ativo_por_rota": {r: len(l) for r, l in sorted(rotas.items())},
            "historico_arquivos_ignorados": len(hist), "limiar_gestos": GESTOS_MINIMOS}


def labels_reais():
    achados = set()
    for sub in DIRS_USO:
        for arq in (GAME / sub).rglob("*.rpy"):
            for linha in ler(arq).splitlines():
                m = RE_LABEL.match(linha)
                if m:
                    achados.add(m.group(1))
    return achados


def validar(caminho):
    """Confere esquema, coerência dos números, labels citados e se os hashes ainda batem com o repositório."""
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    erros = []
    if dados.get("schema") != SCHEMA:
        erros.append("schema inesperado")
    chaves = [p["chave"] for p in dados["pares"]]
    if len(chaves) != len(set(chaves)):
        erros.append("chaves de par repetidas")
    labels = labels_reais()
    for p in dados["pares"]:
        for campo in ("personagem", "roupa", "escopo", "arquivos", "deficit", "deficit_estado", "gestos_confirmados", "usos", "gates", "variacoes_novas"):
            if campo not in p:
                erros.append("%s sem %s" % (p.get("chave"), campo))
        if p["escopo"] not in ("ativo_em_jogo", "arte_produzida_nao_ativada"):
            erros.append("%s escopo inválido" % p["chave"])
        contados = len(p["gestos_confirmados"]) if p["revisao_visual"] else p["hashes_distintos"]
        if p["deficit"] != max(0, GESTOS_MINIMOS - contados):
            erros.append("%s déficit incoerente" % p["chave"])
        if p["deficit_uso"] != max(0, GESTOS_MINIMOS - p["camadas"]["mostrado_em_label_real"]):
            erros.append("%s déficit de uso incoerente" % p["chave"])
        if p["camadas"]["mostrado_em_label_real"] > p["camadas"]["arte_existe"]:
            erros.append("%s mais usos que artes" % p["chave"])
        if p["prova_motor"]["estado"] not in ("nao_executado", "executado", "parcial", "mecanismo_provado_arte_pendente"):
            erros.append("%s estado de prova inválido" % p["chave"])
        esperadas = p["deficit"] or (p["reforco_pose"]["variacoes_sugeridas"] if p["reforco_pose"] else 0)
        reais = [v for v in p["variacoes_novas"] if "brief_pendente" not in v]
        if len(reais) > esperadas:
            erros.append("%s mais variações que o necessário" % p["chave"])
        for v in reais:
            if v["contexto_real"] and v["contexto_real"]["label"] not in labels:
                erros.append("%s cita label inexistente %s" % (p["chave"], v["contexto_real"]["label"]))
            for token in re.findall(r"(im_\w+|favor_historia_\w+)", v["uso_na_cena"]):
                if token not in labels:
                    erros.append("%s cita label inexistente %s" % (p["chave"], token))
        for a in p["arquivos"]:
            arq = ROOT / a["arquivo"]
            if not arq.exists():
                erros.append("arquivo ausente: " + a["arquivo"])
            elif sha256(arq) != a["sha256"]:
                erros.append("hash mudou (inventário obsoleto): " + a["arquivo"])
    for h in dados["historico_nao_pontua"]:
        if h["pontua"]:
            erros.append("histórico pontuando: " + h["arquivo"])
    if dados["totais"] != totais(dados["pares"], dados["historico_nao_pontua"]):
        erros.append("totais não batem com os pares")
    return erros


def serializar(dados):
    """JSON legível: chaves de topo indentadas e um par por linha (diff por par, arquivo menor)."""
    nl = chr(10)
    partes = []
    for chave, valor in dados.items():
        if chave in ("pares", "historico_nao_pontua"):
            itens = ("," + nl).join("  " + json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in valor)
            corpo = "[" + nl + itens + nl + " ]"
        else:
            corpo = json.dumps(valor, ensure_ascii=False, indent=1).replace(nl, nl + " ")
        partes.append(" %s: %s" % (json.dumps(chave), corpo))
    return "{" + nl + ("," + nl).join(partes) + nl + "}" + nl


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida", help="grava o inventário JSON neste caminho")
    ap.add_argument("--metricas", action="store_true", help="inclui triagem por silhueta/cinza (exige Pillow)")
    ap.add_argument("--validar", help="valida um inventário existente contra o repositório")
    ap.add_argument("--folhas", help="pasta de saída das folhas lado a lado (exige Pillow)")
    ap.add_argument("--cabecas", action="store_true", help="com --folhas, recorta só a cabeça")
    ap.add_argument("--por-folha", type=int, default=4)
    ap.add_argument("--importar-evidencia", help="pasta com os JSON gravados pelos testes do motor; consolida em docs/arte/figurinos-gestos-evidencia-motor.json")
    ap.add_argument("--janela", help="id da janela do SDK (com --importar-evidencia)")
    ap.add_argument("--isolamento", help="como o isolamento da janela foi provado (com --importar-evidencia)")
    ap.add_argument("--extra", action="append", default=[], help="JSON avulso a importar junto (por exemplo, percurso de uma rota)")
    ap.add_argument("--so", help="com --folhas, só os pares cuja chave contém um destes trechos (separados por vírgula)")
    a = ap.parse_args()
    if a.importar_evidencia:
        if not (a.janela and a.isolamento):
            sys.exit("--importar-evidencia exige --janela e --isolamento")
        print("importados", importar_evidencia(a.importar_evidencia, a.janela, a.isolamento, a.extra))
        return
    if a.validar:
        erros = validar(a.validar)
        print("\n".join(erros) if erros else "inventário válido")
        sys.exit(1 if erros else 0)
    dados = gerar(metricas=a.metricas)
    if a.folhas:
        Image = carregar_pillow()
        if Image is None:
            sys.exit("--folhas exige Pillow")
        pares = dados["pares"]
        if a.so:
            trechos = a.so.split(",")
            pares = [p for p in pares if any(t in p["chave"] for t in trechos)]
        n = gerar_folhas(pares, a.folhas, Image, a.por_folha, cabecas=a.cabecas)
        print("%d folhas em %s" % (n, a.folhas))
    if a.saida:
        Path(a.saida).write_text(serializar(dados), encoding="utf-8")
        print("gravado", a.saida)
    elif not a.folhas:
        print(json.dumps(dados["totais"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
