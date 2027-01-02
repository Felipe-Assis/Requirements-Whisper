"""Monta docs/catalogo/guia.html, o guia visual do jogo.

    python tools/guia/montar.py --capturas <pasta de capturar.py>   importa os prints escolhidos
    python tools/guia/montar.py                                     remonta o HTML
    python tools/guia/montar.py --check                             confere sem gravar

A curadoria (tools/guia/curadoria/*.json) diz quais quadros contam cada cena e com que
texto. Os fatos de cada print (hora, fundo, quem aparece, linha do roteiro) vêm da captura
e ficam em quadros.json. Nomes, lugares, salas e favores vêm de mundo.json, exportado
pelo próprio motor. A arte sai de game/images, em WebP menor.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
from pathlib import Path
import re
import shutil
import sys

from elenco import GRUPOS, ROUPA, poses

RAIZ = Path(__file__).resolve().parents[2]
AQUI = Path(__file__).parent
CATALOGO = RAIZ / "docs/catalogo"
MIDIA = CATALOGO / "guia"
IMAGENS = RAIZ / "game/images"
ITCH = "https://felipe-assis.itch.io/requirement-whisper"

ROTAS = {
    "saude": {"nome": "Saúde", "produto": "ByeByeFumo", "marca": "byebyefumo_icon", "cg": "s1"},
    "startup": {"nome": "Startup", "produto": "GranaGo", "marca": "granago_icon", "cg": "u1"},
    "corporativo": {"nome": "Corporativo", "produto": "Compasso", "marca": "compasso_icon", "cg": "c1"},
}
LUZ = {"manha": "Manhã", "tarde": "Tarde", "noite": "Noite"}
MAPAS = {"manha": "cidade_base", "tarde": "cidade_tarde", "noite": "cidade_noite"}
BAIRROS = {"laranjeiras": "Laranjeiras", "botafogo": "Botafogo", "aterro": "Aterro", "centro": "Centro",
           "cais_mare": "Cais da Maré", "cidade_universitaria": "Cidade Universitária", "caju": "Caju"}
KIT = {"notebook": "notebook_aberto", "celular": "celular", "bloco_de_notas": "bloco_de_notas",
       "caneta": "caneta", "garrafinha": "garrafinha"}
CAPITULOS = [("abertura", "O começo"), ("campanha", "A história"), ("cidade", "A cidade"), ("movimento", "O que se move"), ("elenco", "O elenco"),
             ("joice", "Joice"), ("favores", "Favores"), ("objetos", "Objetos"), ("atividades", "Atividades"), ("final", "O final")]

erros, usados = [], set()
fila, tarefas = ThreadPoolExecutor(4), {}
CONFERIR = False
MUNDO = QUADROS = CURADORIA = LINHA = FUNDOS = None


def t(valor):
    valor = re.sub(r'"([^"]+)"', r"“\1”", str(valor))
    return escape(re.sub(r"(?<!\w)'([^']+)'(?!\w)", r"“\1”", valor), quote=True)


def ler_json(caminho, padrao=None):
    return json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else padrao


def paragrafos(lista):
    return "".join(f"<p>{t(p)}</p>" for p in lista)


# ------------------------------------------------------------------ imagens

def webp(origem, destino, largura, qualidade=80, altura=None):
    """Converte e devolve o caminho relativo ao catálogo; refaz só se a origem for mais nova."""
    alvo = MIDIA / destino
    usados.add(alvo)
    if not origem.exists():
        erros.append(f"imagem ausente: {origem}")
    elif not CONFERIR and alvo not in tarefas and (not alvo.exists() or alvo.stat().st_mtime < origem.stat().st_mtime):
        tarefas[alvo] = fila.submit(converter, origem, alvo, largura, qualidade, altura)
    return alvo.relative_to(CATALOGO).as_posix()


def converter(origem, alvo, largura, qualidade, altura=None):
    from PIL import Image
    im = Image.open(origem).convert("RGBA")
    dados = MUNDO["CGS"].get(origem.stem, {}) if MUNDO and origem.parent.name == "cgs" else {}
    if dados.get("monitor"):  # a tela acesa desta ilustração é posta pelo jogo
        x, y, l, a, base_l, base_a = dados["monitor"]
        ex, ey = im.width / base_l, im.height / base_a
        tela = Image.open(RAIZ / "game" / dados["artefato"]).convert("RGBA").resize((round(l * ex), round(a * ey)), Image.LANCZOS)
        im.paste(tela, (round(x * ex), round(y * ey)), tela)
    if im.getextrema()[3][0] == 255:
        im = im.convert("RGB")
    if altura:
        im = im.crop(im.getbbox())
    im.thumbnail((largura, altura or 4000), Image.LANCZOS)
    alvo.parent.mkdir(parents=True, exist_ok=True)
    im.save(alvo, quality=qualidade, method=4)


def cg(nome):
    return webp(IMAGENS / "cgs" / (nome + ".png"), f"cgs/{nome}.webp", 1280)


def marca(rota):
    nome = ROTAS[rota]["marca"]
    return webp(IMAGENS / "brands" / (nome + ".png"), f"marcas/{nome}.webp", 96)


def objeto(arte):
    """arte: caminho dentro de game/images, sem extensão."""
    return webp(IMAGENS / (arte + ".png"), "objetos/" + arte.replace("/", "-") + ".webp", 360)


# Lugar montado em camadas pelo jogo: não há um arquivo de fundo, então vale o print.
FOTOGRAFADOS = {"favor_ladeira_largo": "atividade-ladeira-4"}


def fundo(nome, mini=False):
    """nome de um `image bg`; os declarados em laço (biblioteca, praia) são achados pelo arquivo."""
    if nome in FOTOGRAFADOS:
        return f"guia/cenas/{FOTOGRAFADOS[nome]}.webp"
    pastas = ("bg", "evolucao/campus", "evolucao/cidade", "evolucao/interiores")
    origem = FUNDOS.get(nome) or next((p for p in (IMAGENS / pasta / f"{nome}.png" for pasta in pastas) if p.exists()), IMAGENS / nome)
    base = nome.replace("/", "-") + ".webp"
    return webp(origem, "fundos-mini/" + base, 640, 74) if mini else webp(origem, "fundos/" + base, 1536)


def retrato(pid):
    return webp(RAIZ / "game" / pessoa(pid)["portrait"], f"rostos/{pid}.webp", 240)


def ler_fundos():
    """nome do bg -> arquivo, lido das declarações `image bg`."""
    mapa = {}
    for arq in sorted([*(RAIZ / "game/data").glob("*.rpy"), *(RAIZ / "game/ui/styles").glob("*.rpy")]):
        for nome, caminho in re.findall(r'^\s*image bg (\w+) = .*?"(images/[^"]+)"', arq.read_text(encoding="utf-8"), re.M):
            mapa[nome] = RAIZ / "game" / caminho
    # A porta e o atendente da padaria entram por código, sobre este fundo.
    mapa["gente_padaria_salao_dia"] = mapa["gente_padaria_tarde"]
    return mapa


# ------------------------------------------------------------------ fatos da captura

def pessoa(pid):
    return MUNDO["AMIGOS_DATA"][pid]


def quem_esta(cena):
    """Tags em cena -> ids do elenco. favor_pessoa traz a pessoa nos atributos."""
    ids = []
    for tag, atributos in cena.items():
        partes = atributos.split()
        for c in [tag] + partes + ["favor_" + a for a in partes]:
            if c in MUNDO["AMIGOS_DATA"]:
                if c not in ids:
                    ids.append(c)
                break
    return ids


def luz_de(fato):
    for luz in LUZ:
        if luz in fato["cena"].get("bg", ""):
            return luz
    hora = int(fato["hora"][:2])
    return "manha" if 5 <= hora < 12 else "tarde" if 12 <= hora < 18 else "noite"


def importar(capturas):
    """Copia da pasta de capturas só os quadros escolhidos na curadoria."""
    antigos = ler_json(AQUI / "quadros.json", {})
    fatos, indices, copias = {}, {}, []
    for arquivo in sorted((AQUI / "curadoria").glob("*.json")):
        for bloco in ler_json(arquivo).get("cenas", []):
            for n, q in enumerate(bloco["quadros"], 1):
                nome = f"{bloco['id']}-{n}"
                if "." in q["quadro"]:  # print que já estava no catálogo, ou tirado por uma suíte e posto em <capturas>/suites
                    origem = capturas / q["quadro"] if q["quadro"].startswith("suites/") else CATALOGO / q["quadro"]
                    if not origem.exists() and nome in antigos:
                        fatos[nome] = antigos[nome]
                        continue
                    fatos[nome] = {"arquivo": q.get("roteiro", ""), "hora": q.get("hora", ""), "quem": None, "fala": None, "cena": {}}
                else:
                    percurso, _, numero = q["quadro"].rpartition("/")
                    percurso = percurso or arquivo.stem
                    if not (capturas / percurso).exists() and nome in antigos:  # captura só de parte dos percursos
                        fatos[nome] = antigos[nome]
                        continue
                    if percurso not in indices:
                        linhas = (capturas / percurso / "quadros.jsonl").read_text(encoding="utf-8").splitlines()
                        indices[percurso] = {f["quadro"][:5]: f for f in map(json.loads, filter(str.strip, linhas))}
                    fato = indices[percurso].get(numero.zfill(5))
                    if not fato:
                        raise SystemExit(f"{nome}: quadro {q['quadro']} não existe em {percurso}")
                    origem = capturas / percurso / fato["quadro"]
                    fatos[nome] = {k: fato[k] for k in ("arquivo", "linha", "hora", "quem", "fala", "cena")} | {"percurso": percurso}
                copias += [fila.submit(converter, origem, MIDIA / pasta / f"{nome}.webp", largura, qualidade)
                           for pasta, largura, qualidade in (("cenas", 1280, 80), ("minis", 256, 70))]
    for copia in copias:
        copia.result()
    (AQUI / "quadros.json").write_text(json.dumps(fatos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    for mundo in list(capturas.glob("*/mundo.json"))[:1]:  # só com as suítes, ficam os fatos de antes
        shutil.copy2(mundo, AQUI / "mundo.json")
    print(f"{len(fatos)} prints importados")


def quadros_de(chave, lista):
    """Junta a legenda da curadoria com os fatos da captura."""
    saida = []
    for n, q in enumerate(lista, 1):
        nome = f"{chave}-{n}"
        fato = QUADROS.get(nome)
        if not fato:
            erros.append(f"{nome}: quadro ainda não importado")
            continue
        nomes = ", ".join(pessoa(i)["name"] for i in quem_esta(fato["cena"]))
        alt = f"Print do jogo com {nomes}." if nomes else "Print do jogo."
        if fato["quem"] and fato["fala"]:
            alt += f" {fato['quem']} diz: “{fato['fala']}”"
        elif fato["fala"]:
            alt += f" O texto diz: “{fato['fala']}”"
        for pasta in ("cenas", "minis"):
            arquivo = MIDIA / pasta / f"{nome}.webp"
            usados.add(arquivo)
            if not arquivo.exists():
                erros.append(f"print ausente: {nome} em {pasta}")
        saida.append({"src": f"guia/cenas/{nome}.webp", "mini": f"guia/minis/{nome}.webp",
                      "legenda": q["legenda"], "alt": alt, "fato": fato})
    return saida


# ------------------------------------------------------------------ peças de HTML

def img(src, alt="", carregar="lazy", extra=""):
    return f'<img src="{src}" alt="{t(alt)}" loading="{carregar}" decoding="async"{extra}>'


def ampliavel(src, mini, alt, legenda):
    return f'<a href="{src}" data-ampliar data-legenda="{t(legenda)}">{img(mini, alt)}</a>'


def palco(quadros, ident, titulo):
    """O print grande e a tira de quadros. Sem JavaScript, cada miniatura abre a imagem."""
    if not quadros:
        erros.append(f"{ident}: sem quadros")
        return ""
    # Abre no primeiro quadro com alguém falando em cena; a tira mantém a ordem da história.
    inicio = next((n for n, q in enumerate(quadros) if q["fato"]["fala"] and quem_esta(q["fato"]["cena"])), 0)
    primeiro, tira = quadros[inicio], ""
    if len(quadros) > 1:
        itens = []
        for n, q in enumerate(quadros, 1):
            atual = ' aria-current="true"' if n == inicio + 1 else ""
            itens.append(f'<li><a href="{q["src"]}" data-legenda="{t(q["legenda"])}" data-alt="{t(q["alt"])}"{atual}>'
                         f'{img(q["mini"])}<span class="so-leitor">Quadro {n}: {t(q["legenda"])}</span></a></li>')
        tira = f'<ol class="tira" aria-label="Quadros de {t(titulo)}">{"".join(itens)}</ol>'
    grande = img(primeiro["src"], primeiro["alt"], extra=' width="1280" height="720"')
    return (f'<figure class="palco"><a class="tela" href="{primeiro["src"]}">{grande}</a>'
            f'<figcaption><span class="contador">{inicio + 1}/{len(quadros)}</span> '
            f'<span class="legenda" aria-live="polite">{t(primeiro["legenda"])}</span></figcaption>{tira}</figure>')


def rostos(ids, titulo="Em cena"):
    if not ids:
        return ""
    itens = "".join(f'<li><a href="#pessoa-{i}">{img(retrato(i))}<span>{t(pessoa(i)["name"])}</span></a></li>' for i in ids)
    return f'<div class="em-cena"><h4>{titulo}</h4><ul class="rostos">{itens}</ul></div>'


def coisas(lista):
    if not lista:
        return ""
    itens = "".join(f'<li>{img(objeto(o["arte"]))}<span>{t(o["nome"])}</span></li>' for o in lista)
    return f'<div class="na-cena"><h4>Objetos da cena</h4><ul class="coisas">{itens}</ul></div>'


def escolha(dados, ident):
    if not dados:
        return ""
    itens = "".join(f'<details name="escolha-{ident}"><summary>{t(o["texto"])}</summary><p>{t(o["efeito"])}</p></details>'
                    for o in dados["opcoes"])
    return f'<div class="escolha"><h4>E você, o que faria?</h4><p>{t(dados["pergunta"])}</p>{itens}</div>'


def prateleira(itens):
    """itens: (arte, nome, texto)"""
    linhas = "".join(f"<li>{img(objeto(arte))}<strong>{t(nome)}</strong><span>{t(texto)}</span></li>" for arte, nome, texto in itens)
    return f'<ul class="prateleira">{linhas}</ul>'


def capitulo(ident, luz, titulo, lide, corpo):
    return (f'<section class="capitulo" id="{ident}" data-luz="{luz}"><h2>{titulo}</h2>'
            f'<p class="lide">{t(lide)}</p>{corpo}</section>')


# ------------------------------------------------------------------ capítulos

def cena(c):
    qs = quadros_de(c["id"], c["quadros"])
    if not qs:
        return ""
    fato = qs[0]["fato"]
    ids = c.get("elenco") or list(dict.fromkeys(i for q in qs for i in quem_esta(q["fato"]["cena"])))
    onde = t(c.get("sala", ""))
    if c.get("lugar"):
        onde = f'<a href="#lugar-{c["lugar"]}">{onde or t(MUNDO["MAPA_LUGARES"][c["lugar"]]["nome"])}</a>'
    return f'''<article class="cena" id="{c['id']}" data-luz="{c.get('luz') or luz_de(fato)}">
<div class="cena-palco">{palco(qs, c['id'], c['titulo'])}</div>
<div class="cena-texto"><p class="relogio"><time>{fato['hora']}</time> {onde}</p>
<h3>{t(c['titulo'])}</h3>
{paragrafos(c['texto'])}
{escolha(c.get('escolha'), c['id'])}{jogos_da(c['id'])}{rostos(ids)}{coisas(c.get('objetos'))}
<p class="fonte"><a href="../../{fato['arquivo']}">Roteiro desta cena</a></p></div>
</article>'''


def abertura():
    d, itens = CURADORIA["abertura"], []
    for item, arte in KIT.items():
        texto = re.search(r"\{i\}(.*?)\{/i\}", MUNDO["ITENS_DESC"][item], re.S)[1]
        itens.append(("items/" + arte, MUNDO["ITENS_NOME"][item], texto))
    cartoes = []
    for rid, r in ROTAS.items():
        vaga = d["vagas"][rid]
        equipe = "".join(img(retrato(i), pessoa(i)["name"]) for i in MUNDO["ROUTES"][rid]["team"])
        cartoes.append(f'''<li class="vaga" data-rota="{rid}"><a href="#rota-{rid}">{img(cg(r['cg']))}
<div><p class="vaga-marca">{img(marca(rid))}{r['produto']}</p><h3>{r['nome']}</h3>{paragrafos(vaga)}
<div class="vaga-equipe">{equipe}</div><span class="vaga-ir">Ler esta história</span></div></a></li>''')
    capa = f'''<section id="abertura"><header class="semana-capa">{img(cg("t1"))}<div class="sem-numero"><h2>{t(d["titulo"])}</h2><p>{t(d["lide"])}</p></div></header></section>'''
    return (capa
            + "".join(map(cena, d["cenas"]))
            + f'<section class="capitulo" data-luz="manha"><h3>O kit do primeiro dia</h3>{prateleira(itens)}</section>'
            + capitulo("vagas", "tarde", "Três vagas, três histórias", d["lide_vagas"], f'<ul class="vagas">{"".join(cartoes)}</ul>'))


def rota(rid):
    d, r, partes = CURADORIA[rid], ROTAS[rid], []
    for n, titulo in enumerate(LINHA["routes"][rid]["weeks"], 1):
        cenas = [c for c in d["cenas"] if c["semana"] == n]
        if not cenas:
            erros.append(f"{rid}: semana {n} sem cenas")
        capa = d["semanas"][n - 1]
        partes.append(f'''<section class="semana" id="{rid}-semana-{n}">
<header class="semana-capa">{img(fundo(capa['fundo']))}<div><strong aria-hidden="true">{n}</strong><h3><span>Semana {n}</span> {t(titulo)}</h3><p>{t(capa['frase'])}</p></div></header>
{"".join(map(cena, cenas))}</section>''')
    pulos = "".join(f'<li><a href="#{rid}-semana-{n}"><span class="so-leitor">Semana </span>{n}</a></li>' for n in range(1, 9))
    return f'''<div class="rota" id="rota-{rid}" data-rota="{rid}">
<nav class="semanas" aria-label="Semanas da história {r['nome']}"><span>{img(marca(rid))}{r['produto']}</span><ol>{pulos}</ol></nav>
{"".join(partes)}</div>'''


def campanha():
    abas = "".join(f'<li data-rota="{rid}"><a href="#rota-{rid}">{img(marca(rid))}<strong>{r["nome"]}</strong> {r["produto"]}</a></li>'
                   for rid, r in ROTAS.items())
    cabeca = capitulo("historia", "tarde", "Oito semanas de estágio", CURADORIA["textos"]["campanha"],
                      f'<nav aria-label="Escolher a história"><ul class="abas">{abas}</ul></nav>')
    return f'<section id="campanha" class="campanha">{cabeca}{"".join(map(rota, ROTAS))}</section>'


def cidade():
    d, pinos, fichas, salas = CURADORIA["lugares"], [], [], {}
    for rid in ROTAS:
        for p in MUNDO["ROUTES"][rid]["mapa"]["pois"]:
            salas.setdefault(p["lugar"], {}).setdefault(p["bg"], p)
    for lid, lugar in MUNDO["MAPA_LUGARES"].items():
        info, (x, y) = d["lugares"][lid], lugar["ancora"]
        sprite = webp(IMAGENS / f"mapa/lugares/{lid}.png", f"mapa/{lid}.webp", 420)
        estilo = f"--x:{x / 25.6:.2f}%;--y:{100 - y / 14.4:.2f}%;--l:{lugar['largura'] / 25.6:.2f}%"
        nome = t(lugar.get("rotulo") or lugar["nome"])
        pinos.append(f'<li style="{estilo}"><a href="#lugar-{lid}">{img(sprite)}<span>{nome}</span></a></li>')
        vistas = [(nome_bg, legenda) for nome_bg, legenda in info.get("vistas", {}).items()]
        for nome_bg, p in salas.get(lid, {}).items():
            sala = p["nome"].split(" · ")[-1]
            desde = f" · a partir da semana {p['abre']}" if p.get("abre", 1) > 1 else ""
            vistas.append((nome_bg, sala[0].upper() + sala[1:] + desde))
        figuras = "".join(f'<li>{ampliavel(fundo(v), fundo(v, mini=True), "", lugar["nome"] + ": " + leg)}<span>{t(leg)}</span></li>'
                          for v, leg in vistas)
        fichas.append(f'''<article class="lugar" id="lugar-{lid}"><div><p class="relogio">{BAIRROS[lugar['bairro']]}</p><h3>{t(lugar['nome'])}</h3>
<p>{t(info['texto'])}</p>{rostos(info.get('gente', []), 'Quem você encontra')}</div><ul class="vistas">{figuras}</ul></article>''')
    bases = "".join(f'<img class="base" data-hora="{luz}" src="{webp(IMAGENS / f"mapa/{arq}.png", f"mapa/{arq}.webp", 1920, 82)}" alt="" loading="lazy">'
                    for luz, arq in MAPAS.items())
    marcada = ' checked'
    horas = "".join(f'<label><input type="radio" name="hora-mapa" value="{k}"{marcada if k == "manha" else ""}>{v}</label>' for k, v in LUZ.items())
    return capitulo("cidade", "tarde", "A cidade entre as semanas", d["lide"], f'''
<div class="mapa"><fieldset class="horas"><legend class="so-leitor">Hora do mapa</legend>{horas}</fieldset>{bases}<ul>{"".join(pinos)}</ul></div>
<div class="lugares">{"".join(fichas)}</div>''')


def movimento():
    """Clipes mudos. A página só pede a capa; o vídeo é buscado quando a pessoa toca nele."""
    d, partes = CURADORIA["movimento"], []
    for b in d["blocos"]:
        itens = []
        for n, c in enumerate(b["clipes"], 1):
            video, capa = (MIDIA / f"clipes/{b['id']}-{n}.{ext}" for ext in ("mp4", "webp"))
            usados.update((video, capa))
            caminho, segundos = video.relative_to(CATALOGO).as_posix(), f"{c['gravar']['segundos']:g}".replace(".", ",")
            itens.append(f'''<li><figure><a class="clipe" href="{caminho}">{img(capa.relative_to(CATALOGO).as_posix(), c["alt"], extra=' width="960" height="540"')}
<span class="tocar"><span class="so-leitor">{t(c["titulo"])}: </span>Ver clipe, {segundos} s</span></a>
<figcaption><strong>{t(c["titulo"])}</strong> {t(c["texto"])} <a class="na-historia" href="#{c["cena"]}">{t(c["onde"])}</a></figcaption></figure></li>''')
        partes.append(f'<section class="grupo" id="{b["id"]}"><h3>{t(b["titulo"])}</h3>{paragrafos(b["texto"])}<ul class="clipes">{"".join(itens)}</ul></section>')
    return capitulo("movimento", "noite", "O que se move", d["lide"], "".join(partes))


def elenco():
    blocos = []
    for titulo, rid, ids in GRUPOS:
        pessoas = []
        for pid in ids:
            p, variantes = pessoa(pid), []
            for roupa, arquivo in poses(pid):
                nome = arquivo.stem if arquivo.stem.startswith(pid) else f"{pid}-{arquivo.stem}"
                variantes.append({"src": webp(arquivo, f"elenco/{nome}.webp", 700, 82, altura=760), "roupa": ROUPA[roupa]})
            if not variantes:  # só fala pelo celular: fica o retrato
                variantes.append({"src": retrato(pid), "roupa": "No celular"})
            pessoas.append(f'''<li id="pessoa-{pid}"><a href="{variantes[0]['src']}" data-poses="{escape(json.dumps(variantes, ensure_ascii=False), quote=True)}">
{img(variantes[0]['src'])}<strong>{t(p['name'])}</strong><span>{t(p['desc'])}</span></a></li>''')
        blocos.append(f'<section class="grupo" data-rota="{rid}"><h3>{titulo}</h3><ul class="fila">{"".join(pessoas)}</ul></section>')
    return capitulo("elenco", "manha", "Quem você conhece", CURADORIA["textos"]["elenco"], "".join(blocos))


def joice():
    d = CURADORIA["joice"]
    marcos = "".join(f'<li>{ampliavel(cg(m["cg"]), cg(m["cg"]), m["alt"], m["texto"])}<p><strong>{t(m["quando"])}</strong> {t(m["texto"])}</p></li>'
                     for m in d["marcos"])
    corpo = "".join(f'<article class="atividade" id="{c["id"]}">{palco(quadros_de(c["id"], c["quadros"]), c["id"], c["titulo"])}'
                    f'<div><h3>{t(c["titulo"])}</h3>{paragrafos(c["texto"])}{onde_e_fica(c)}{jogos_da(c["id"])}</div></article>' for c in d["cenas"])
    return capitulo("joice", "tarde", "Joice", d["lide"], f'<ol class="marcos">{marcos}</ol>{corpo}')


def favor(fid, dados):
    c = next((c for c in CURADORIA["favores"]["cenas"] if c["id"] == "favor-" + fid), None)
    if not c:
        erros.append(f"favor {fid} sem curadoria")
        return ""
    qs, passos = quadros_de(c["id"], c["quadros"]), []
    for p in MUNDO["FAVORES_HISTORIAS"].get(fid, {"etapas": ()})["etapas"]:
        a, b = p["semana_min"], p["semana_max"]
        quando = f"Semana {a}" if a == b else f"Semanas {a} a {b}"
        passos.append(f'<li><strong>{t(p["titulo"])}</strong> <span>{quando}, {p["minutos"]} min, {t(MUNDO["MAPA_LUGARES"][p["lugar"]]["nome"])}</span></li>')
    ids = list(dict.fromkeys(i for q in qs for i in quem_esta(q["fato"]["cena"])))
    capa = cg(c["cg"]) if "cg" in c else f"guia/cenas/{c['id']}-1.webp"  # favor sem ilustração: o primeiro print
    return f'''<details class="cartaz" id="{c['id']}" name="cartaz"><summary>{img(capa)}<span class="cartaz-nome">{t(dados['titulo'])}</span>
<span class="cartaz-resumo">{t(dados['resumo'])}</span></summary>
<div class="cartaz-dentro">{palco(qs, c['id'], dados['titulo'])}<div class="cena-texto">{paragrafos(c['texto'])}
{escolha(c.get('escolha'), c['id'])}{jogos_da(c['id'])}{rostos(ids)}{coisas(c.get('objetos'))}</div>{f'<div class="passos"><h4>Etapas</h4><ol>{"".join(passos)}</ol></div>' if passos else ""}</div></details>'''


def favores():
    cartazes = "".join(favor(fid, dados) for fid, dados in MUNDO["FAVORES"].items())
    return capitulo("favores", "noite", f"{len(MUNDO['FAVORES_HISTORIAS'])} favores e um convite", CURADORIA["textos"]["favores"], f'<div class="cartazes">{cartazes}</div>')


def objetos():
    corpo = "".join(f'<h3>{t(g["titulo"])}</h3><p>{t(g["texto"])}</p>' + prateleira([(o["arte"], o["nome"], o["texto"]) for o in g["itens"]])
                    for g in CURADORIA["objetos"]["grupos"])
    return capitulo("objetos", "manha", "Objetos com história", CURADORIA["textos"]["objetos"], corpo)


def onde_e_fica(a):
    """Em que parte da história a atividade está e o que ela deixa."""
    linhas = []
    for campo, nome in (("onde", "Onde"), ("veja", "Veja")):
        if a.get(campo):
            linhas.append(f"<strong>{nome}</strong> " + "; ".join(f'<a href="#{alvo}">{t(texto)}</a>' for texto, alvo in a[campo]))
    if a.get("fica"):
        linhas.append("<strong>O que fica</strong> " + t(a["fica"]))
    return "".join(f'<p class="onde">{linha}</p>' for linha in linhas)


def jogos_da(ident):
    """Na cena ou no favor, o caminho para a atividade que acontece ali."""
    jogos = [a for a in CURADORIA["atividades"]["cenas"] if any(alvo == ident for _, alvo in a.get("onde", ()))]
    if not jogos:
        return ""
    return '<p class="jogos-da-cena"><strong>Mãos na massa</strong> ' + "; ".join(f'<a href="#{a["id"]}">{t(a["titulo"])}</a>' for a in jogos) + "</p>"


def atividades():
    itens = []
    for a in CURADORIA["atividades"]["cenas"]:
        fotos = quadros_de(a["id"], a["quadros"])
        itens.append(f'<article class="atividade" id="{a["id"]}">{palco(fotos, a["id"], a["titulo"])}<div><h3>{t(a["titulo"])}</h3>{paragrafos(a["texto"])}{onde_e_fica(a)}</div></article>')
    itens.append('<p><a href="interacoes.html">Ver todas as interações e cada estado capturado</a></p>')
    return capitulo("atividades", "tarde", "Mãos na massa", CURADORIA["textos"]["atividades"], "".join(itens))


def final():
    d, conquistas = CURADORIA["final"], []
    artes = "".join(f'<li>{ampliavel(cg(a["cg"]), cg(a["cg"]), "", a["texto"])}<span>{t(a["texto"])}</span></li>' for a in d["artes"])
    for rid, r in ROTAS.items():
        itens = "".join(f'<li><strong>{t(c["title"])}</strong> {t(c["desc"])}</li>' for c in MUNDO["ROUTES"][rid]["achievements"])
        conquistas.append(f'<div data-rota="{rid}"><h4>{r["nome"]}</h4><ul>{itens}</ul></div>')
    por_rota = {rid: {c["id"]: c for c in MUNDO["ROUTES"][rid]["conquistas_extra"]} for rid in ROTAS}
    comuns = set.intersection(*map(set, por_rota.values()))
    grupos = [("Nas três histórias", "", [por_rota["saude"][i] for i in por_rota["saude"] if i in comuns])]
    grupos += [(ROTAS[rid]["nome"], rid, [c for i, c in extras.items() if i not in comuns]) for rid, extras in por_rota.items()]
    extras = "".join(f'<div data-rota="{rid}"><h4>{nome}</h4><ul>' + "".join(f'<li><strong>{t(c["title"])}</strong> {t(c["desc"])}</li>' for c in lista) + "</ul></div>"
                     for nome, rid, lista in grupos)
    desfechos = "".join(f'<div><h4>{t(g["titulo"])}</h4><p>{t(g["texto"])}</p><ul>' + "".join(f'<li><strong>{t(a)}</strong> {t(b)}</li>' for a, b in g["itens"]) + "</ul></div>"
                        for g in d["desfechos"])
    corpo = "".join(map(cena, d["cenas"]))
    return capitulo("final", "noite", "A luz do quarto", d["lide"], f'''<details class="spoiler"><summary>Ver como cada estágio termina e todas as conquistas (spoiler)</summary>
<ul class="finais">{artes}</ul><div class="conquistas">{desfechos}</div>
<h3>Conquistas do projeto</h3><div class="conquistas">{"".join(conquistas)}</div>
<h3>Conquistas de cenas e tempo livre</h3><div class="conquistas">{extras}</div></details>''') + corpo


def pagina():
    textos = CURADORIA["textos"]
    capa = webp(RAIZ / "docs/arte/capa-joice-2027.png", "capa.webp", 1920, 84)
    menu = "".join(f'<li><a href="#{i}">{n}</a></li>' for i, n in CAPITULOS)
    corpo = abertura() + campanha() + cidade() + movimento() + elenco() + joice() + favores() + objetos() + atividades() + final()
    return f'''<!doctype html>
<!-- Gerado por tools/guia/montar.py. Edite tools/guia/curadoria e gere de novo. -->
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Requirements Whisperer: guia visual do jogo</title>
<meta name="description" content="A história cena a cena, com prints do jogo, personagens, lugares, objetos e escolhas.">
<link rel="icon" href="../../game/gui/window_icon.png">
<link rel="stylesheet" href="guia.css">
<script defer src="guia.js"></script>
</head>
<body>
<a class="pular" href="#abertura">Pular para a história</a>
<header class="barra"><a class="marca" href="#topo">The Requirements Whisperer</a><nav aria-label="Capítulos"><ul>{menu}</ul></nav></header>
<main>
<section class="capa" id="topo">{img(capa, "Joice sentada numa mureta florida, com a baía, o Pão de Açúcar e o sol do fim da tarde ao fundo", carregar="eager")}
<div><h1>The Requirements <span>Whisperer</span></h1><p>{t(textos['capa'])}</p>
<p class="acoes"><a class="botao" href="#abertura">Começar a história</a> <a class="botao claro" href="{ITCH}">Jogar no navegador</a></p></div></section>
{corpo}
</main>
<footer class="rodape"><p>{t(textos['rodape'])}</p><ul><li><a href="integral.html">Atlas completo</a></li><li><a href="interacoes.html">Interações</a></li>
<li><a href="sidequests.html">Favores em detalhe</a></li><li><a href="audio.html">Audioteca</a></li><li><a href="../README.md">Documentação</a></li></ul></footer>
<dialog class="ampliada" aria-label="Imagem ampliada"><button type="button" class="fechar">Fechar</button><img alt=""><p></p></dialog>
<dialog class="ficha" aria-labelledby="ficha-nome"><button type="button" class="fechar">Fechar</button><div class="ficha-corpo"><img alt=""><div>
<h2 id="ficha-nome"></h2><p class="ficha-desc"></p><div class="ficha-roupas"></div></div></div></dialog>
</body>
</html>
'''


def conferir(html):
    ids = re.findall(r'\bid="([^"]+)"', html)
    erros.extend(f"id repetido: {i}" for i in {i for i in ids if ids.count(i) > 1})
    for alvo in sorted(set(re.findall(r'(?:href|src)="([^"]+)"', html))):
        if alvo.startswith("#"):
            if alvo[1:] not in ids:
                erros.append(f"âncora sem destino: {alvo}")
        elif not alvo.startswith("http") and not (CATALOGO / alvo).exists():
            erros.append(f"arquivo ausente: {alvo}")
    # As outras páginas do catálogo também usam as imagens do guia.
    for pagina in ("integral.html", "interacoes-data.js"):
        for alvo in sorted(set(re.findall(r'guia/[\w./-]+\.webp', (CATALOGO / pagina).read_text(encoding="utf-8")))):
            if not (CATALOGO / alvo).exists():
                erros.append(f"{pagina}: imagem ausente: {alvo}")
    # Toda cena do roteiro precisa aparecer no guia. "cobre" lista as que entram junto de outra.
    for rid in ROTAS:
        contadas = {"scene_1_quarto"}
        for c in CURADORIA[rid]["cenas"]:
            contadas.update(c.get("cobre", []))
            contadas.update(Path(QUADROS[f"{c['id']}-{n}"]["arquivo"]).stem for n in range(1, len(c["quadros"]) + 1) if f"{c['id']}-{n}" in QUADROS)
        faltam = {Path(c["source"]).stem for c in LINHA["routes"][rid]["scenes"]} - contadas
        if faltam:
            erros.append(f"{rid}: cenas do roteiro fora do guia: {', '.join(sorted(faltam))}")


def main():
    global CONFERIR, MUNDO, QUADROS, CURADORIA, LINHA, FUNDOS
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--capturas", type=Path)
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    CONFERIR = a.check
    if a.capturas:
        importar(a.capturas)
    MUNDO = ler_json(AQUI / "mundo.json")
    MUNDO["AMIGOS_DATA"] |= ler_json(AQUI / "curadoria/gente.json")  # quem aparece na história e não é contato do celular
    QUADROS = ler_json(AQUI / "quadros.json", {})
    CURADORIA = {f.stem: ler_json(f) for f in (AQUI / "curadoria").glob("*.json")}
    linha = (CATALOGO / "timeline-data.js").read_text(encoding="utf-8")
    LINHA = json.loads(linha[linha.index("window.RW_TIMELINE = ") + 21:].rstrip().rstrip(";"))
    FUNDOS = ler_fundos()
    html, destino = pagina(), CATALOGO / "guia.html"
    for tarefa in tarefas.values():
        tarefa.result()
    if not a.check:
        destino.write_text(html, encoding="utf-8", newline="\n")
    elif not destino.exists() or destino.read_text(encoding="utf-8") != html:
        erros.append("guia.html difere da curadoria; rode montar.py")
    conferir(html)
    for f in sorted([*MIDIA.rglob("*.webp"), *MIDIA.rglob("*.mp4")]):
        if f not in usados:
            if a.check:
                erros.append(f"arquivo sem uso: {f.relative_to(RAIZ).as_posix()}")
            else:
                f.unlink()
    peso = sum(f.stat().st_size for f in usados if f.exists()) / 2**20
    print(f"{len(html) // 1024} KB de HTML, {len(usados)} arquivos de mídia, {peso:.0f} MB")
    for erro in erros:
        print("ERRO", erro)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
