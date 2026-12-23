"""Monta docs/catalogo/novidades.html: o que há de novo e como chegar lá.

    python tools/guia/novidades.py            rode de novo depois de cada junção

Lê tools/guia/novidades.json, os changelogs de docs/evolucao25d, a arte acrescentada desde
a base (git) e as pastas `entrega` em X:/dev-tmp/requirements-whisper (--fontes). As fotos
viram WebP menor em docs/catalogo/novidades/. Se uma pasta de entrega já foi apagada, ficam
as fotos importadas antes. As gravações grandes não são copiadas: a página aponta o arquivo.
"""

import argparse
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
CATALOGO = RAIZ / "docs/catalogo"
MIDIA = CATALOGO / "novidades"
CHANGELOGS = RAIZ / "docs/evolucao25d/changelog"
ROTAS = {"saude": "Saúde", "startup": "Startup", "corporativo": "Corporativo"}
DESENHOS = ("evolucao/portfolio/",)  # desenhos da autora: ficam só dentro do jogo
usados, avisos = set(), []


def git(*args):
    r = subprocess.run(["git", "-C", str(RAIZ), *args], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def t(texto):
    texto = escape(str(texto))
    texto = re.sub(r"`([^`]+)`", r"<code>\1</code>", texto)
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", texto)


def slug(texto):
    return re.sub(r"[^\w-]+", "-", texto).strip("-").lower()


def cenas_do_roteiro():
    texto = (CATALOGO / "timeline-data.js").read_text(encoding="utf-8")
    dados = json.loads(texto[texto.index("window.RW_TIMELINE = ") + 21:].rstrip().rstrip(";"))
    saida = {}
    for rota, info in dados["routes"].items():
        for c in info["scenes"]:
            nome = Path(c["source"]).stem
            if nome != "scene_1_quarto":
                saida[nome] = f"{ROTAS[rota]}, semana {c['week']}"
    return saida


def legenda(nome, cenas):
    base = re.sub(r"-antes-depois$|^antes_depois_|^antes-depois-", "", nome)
    for cena, onde in cenas.items():
        if base == cena or base.startswith(cena + "-"):
            return f"{onde} · {cena}"
    m = re.match(r"im_(saude|startup|corporativo)?_?s(\d)_(.+)", base)
    if m:
        return f"Tempo livre, semana {m[2]}: {m[3].replace('_', ' ')}"
    return re.sub(r"[_-]+", " ", base).strip().capitalize()


def salvar(origem, destino, largura, qualidade):
    """origem: caminho ou imagem pronta. Refaz só o que mudou."""
    usados.add(destino)
    if isinstance(origem, Path):
        if destino.exists() and destino.stat().st_mtime >= origem.stat().st_mtime:
            return
        im = Image.open(origem)
        if getattr(im, "n_frames", 1) > 1:
            im.seek(im.n_frames // 2)
    else:
        im = origem
    im = im.convert("RGBA")
    if im.getextrema()[3][0] == 255:
        im = im.convert("RGB")
    im.thumbnail((largura, 2400), Image.LANCZOS)
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, "WEBP", quality=qualidade, method=4)


def amostra(lista, maximo):
    if len(lista) <= maximo:
        return lista
    return [lista[round(i * (len(lista) - 1) / (maximo - 1))] for i in range(maximo)]


def achar(fontes, padroes):
    saida = []
    for padrao in padroes:
        saida += [p for p in sorted(fontes.glob(padrao)) if p.is_file() and "originais" not in p.parts and p not in saida]
    return saida


def pares(fontes, padrao):
    """Junta NN-antes e NN-depois de cada pasta: o primeiro par e o do meio."""
    saida = []
    for pasta in sorted(fontes.glob(padrao)):
        antes = sorted(pasta.glob("*-antes.jpg"))
        for i, a in enumerate(dict.fromkeys([antes[0], antes[len(antes) // 2]] if antes else [])):
            d = a.with_name(a.name.replace("-antes", "-depois"))
            if not d.exists():
                continue
            x, y = Image.open(a).convert("RGB"), Image.open(d).convert("RGB")
            junto = Image.new("RGB", (x.width + y.width + 8, max(x.height, y.height)), "white")
            junto.paste(x, (0, 0))
            junto.paste(y, (x.width + 8, 0))
            saida.append((f"{pasta.name}-{i + 1}", junto))
    return saida


def figura(arquivo, texto, classe=""):
    src = arquivo.relative_to(CATALOGO).as_posix()
    w, h = Image.open(arquivo).size
    return (f'<figure{classe}><a href="{src}" data-ampliar><img src="{src}" alt="{t(texto)}" width="{w}" height="{h}" '
            f'loading="lazy"></a><figcaption>{t(texto)}</figcaption></figure>')


def galeria_item(item, fontes, cenas):
    pasta, grande = MIDIA / item["id"], item.get("grande", False)
    largura, qualidade = (1400, 66) if grande else (800, 62)
    maximo = item.get("max", 12)
    if "pares" in item:
        novas = amostra(pares(fontes, item["pares"]), maximo)
    else:
        novas = [(p.stem if p.parent.name in ("entrega", "antes-depois", "antes_depois", "img", "fotos")
                  else f"{p.parent.name}-{p.stem}", p) for p in amostra(achar(fontes, item.get("fotos", [])), maximo)]
    if novas:
        feitas = []
        for nome, origem in novas:
            destino = pasta / f"{len(feitas) + 1:02d}-{slug(nome)}.webp"
            salvar(origem, destino, largura, qualidade)
            feitas.append(destino)
    else:  # pasta de entrega apagada: fica o que já foi importado
        feitas = sorted(pasta.glob("*.webp"))
        usados.update(feitas)
    def texto(f):
        nome = f.stem[3:]
        if item["id"] == "rostos":
            return "Antes e depois"
        if item["sec"] == "profundidade":
            return legenda(re.sub(r"-[12]$", "", nome.replace("-", "_") if nome.startswith("antes_depois") else nome), cenas)
        limpo = legenda(re.sub(r"^[\d_-]+|[-_]\d+$", "", nome), cenas)
        return limpo if len(limpo) > 3 else f"{item['titulo']}, foto {int(f.stem[:2])}"
    return "".join(figura(f, texto(f)) for f in feitas)


def gravacoes(item, fontes, cenas):
    achados = achar(fontes, item.get("videos", []))
    if not achados:
        return ""
    links = "".join(f'<li><a href="{p.resolve().as_uri()}">{t(legenda(p.stem, cenas))}</a></li>' for p in achados)
    return (f'<details class="gravacoes"><summary>Gravações do jogo ({len(achados)})</summary>'
            f'<p>Arquivos temporários neste computador; somem quando a pasta de entrega for apagada.</p><ul>{links}</ul></details>')


def juntado(arquivo, branch=None):
    """Entrou se o changelog está na árvore e a branch (se existir) não tem commit fora dela."""
    if not (CHANGELOGS / f"{arquivo}.md").exists():
        return False
    fora = git("log", "--oneline", f"HEAD..{branch or arquivo}")
    return not (fora or "").strip()


def tabela_md(texto, titulo):
    """A primeira tabela depois do título `## titulo`."""
    if not texto or f"## {titulo}" not in texto:
        return ""
    linhas, dentro = [], False
    for linha in texto.split(f"## {titulo}", 1)[1].splitlines():
        if linha.startswith("|"):
            dentro = True
            linhas.append([c.strip() for c in linha.strip("|").split("|")])
        elif dentro:
            break
    if len(linhas) < 3:
        return ""
    cabeca = "".join(f"<th>{t(c)}</th>" for c in linhas[0])
    corpo = "".join("<tr>" + "".join(f"<td>{t(c)}</td>" for c in l) + "</tr>" for l in linhas[2:])
    return f'<div class="tabela"><table><thead><tr>{cabeca}</tr></thead><tbody>{corpo}</tbody></table></div>'


def artigo(item, fontes, cenas):
    pendente = "branch" in item and not juntado(item["branch"])
    tabela = ""
    if "tabela" in item:
        caminho = f"docs/evolucao25d/changelog/{item['branch']}.md"
        arquivo = RAIZ / caminho
        texto = arquivo.read_text(encoding="utf-8") if arquivo.exists() and not pendente else git("show", f"{item['branch']}:{caminho}")
        tabela = tabela_md(texto, item["tabela"])
    fotos = galeria_item(item, fontes, cenas)
    if not fotos:
        avisos.append(f"{item['id']}: sem fotos")
        fotos = '<p class="vazio">Ainda sem fotos.</p>'
    selo = ' <span class="selo">pendente de junção</span>' if pendente else ""
    return (f'<article id="{item["id"]}"><header><h3>{t(item["titulo"])}{selo}</h3>'
            f'<p class="onde">{t(item["onde"])}</p></header><p>{t(item["texto"])}</p>'
            f'<p><strong>Como chegar:</strong> {t(item["como"])}</p>{tabela}'
            f'<div class="fotos{" grandes" if item.get("grande") else ""}">{fotos}</div>{gravacoes(item, fontes, cenas)}</article>')


def arte_nova(base):
    saida = git("diff", "--diff-filter=A", "--name-only", base, "HEAD", "--", "game/images")
    if saida is None:
        raise SystemExit(f"base {base} não encontrada")
    return [c.removeprefix("game/images/") for c in saida.splitlines()
            if c.endswith((".png", ".webp", ".jpg")) and not c.removeprefix("game/images/").startswith(DESENHOS)]


def poses(novas):
    nomes = {}
    mundo = json.loads((Path(__file__).parent / "mundo.json").read_text(encoding="utf-8"))
    for pid, dados in mundo["AMIGOS_DATA"].items():
        nomes[pid] = nomes[pid.removeprefix("favor_")] = dados["name"]
    nomes |= {"joice": "Joice", "amigo": nomes.get("npc_roommate", "Colega de república"),
              "figurantes_corp": "Figurantes da torre", "joaos": "Os Joões", "colega_optativa": "Colega da optativa"}
    grupos = {}
    for caminho in novas:
        m = re.match(r"characters/(?:([^/]+)/)?(.+)\.\w+$", caminho)
        if m and m[2] != "portrait":
            pid = m[1] or m[2]
            grupos.setdefault(nomes.get(pid, pid.replace("_", " ").title()), []).append((caminho, m[2]))
    blocos = []
    for nome, itens in sorted(grupos.items()):
        figs = []
        for caminho, pose in itens:
            destino = MIDIA / "poses" / (slug(caminho.rsplit(".", 1)[0]) + ".webp")
            origem = RAIZ / "game/images" / caminho
            usados.add(destino)
            if not destino.exists() or destino.stat().st_mtime < origem.stat().st_mtime:
                im = Image.open(origem).convert("RGBA")
                im = im.crop(im.getbbox())
                im.thumbnail((600, 440), Image.LANCZOS)
                salvar(im, destino, 600, 72)
            figs.append(figura(destino, pose.replace("_", " ")))
        blocos.append(f'<h3>{t(nome)} <small>{len(figs)}</small></h3><div class="poses">{"".join(figs)}</div>')
    return "".join(blocos), sum(map(len, grupos.values()))


def cenarios(novas):
    grupos = [("Ilustrações de tela inteira", r"cgs/|momentos/"), ("Fundos e planos", r"(bg|planos|planos_g2|favores/bg)/(?!pessoas)"),
              ("Cidade", r"cidade/"), ("Camadas na frente das pessoas", r"frente/"),
              ("Cenários do campus e do quarto", r"evolucao/(campus|quarto)/")]
    blocos, total = [], 0
    for titulo, padrao in grupos:
        lista = [c for c in novas if re.match(padrao, c)]
        figs = []
        for caminho in lista:
            destino = MIDIA / "cenarios" / (slug(caminho.rsplit(".", 1)[0]) + ".webp")
            salvar(RAIZ / "game/images" / caminho, destino, 420, 62)
            figs.append(figura(destino, Path(caminho).stem.replace("_", " ")))
        if figs:
            total += len(figs)
            blocos.append(f'<details><summary>{titulo} ({len(figs)})</summary><div class="fotos">{"".join(figs)}</div></details>')
    return "".join(blocos), total


def historico(usadas):
    total = (CHANGELOGS / "total.md").read_text(encoding="utf-8")
    partes = []
    linhas = [[c.strip() for c in l.strip("|").split("|")] for l in total.splitlines() if re.match(r"\| \d{4}-", l)]
    corpo = "".join(f"<tr><td>{t(d)}</td><td>{t(s)}</td><td>{t(o)}</td></tr>" for d, s, o in linhas)
    partes.append(f'<div class="tabela"><table><thead><tr><th>Dia</th><th>Commit</th><th>O que entrou</th></tr></thead><tbody>{corpo}</tbody></table></div>')
    # Changelogs da árvore: um arquivo novo aparece aqui sozinho depois da junção.
    itens = []
    for arq in sorted(CHANGELOGS.glob("*.md")):
        texto = arq.read_text(encoding="utf-8")
        titulo = texto.splitlines()[0].lstrip("# ")
        falta = []
        for secao in re.split(r"^## ", texto, flags=re.M)[1:]:
            nome, _, resto = secao.partition("\n")
            if re.search(r"(?i)sem verificar|não verificado|pendências", nome):
                falta += [l[2:] for l in re.sub(r"\n  +", " ", resto).splitlines() if l.startswith("- ")]
        lista = "".join(f"<li>{t(f)}</li>" for f in falta) or "<li>O arquivo não lista itens nesta parte.</li>"
        itens.append(f'<details><summary>{t(titulo)}</summary><p>Ficou sem verificar:</p><ul>{lista}</ul>'
                     f'<p><a href="../evolucao25d/changelog/{arq.name}">Changelog completo</a></p></details>')
    return "".join(partes), "".join(itens)


def pendentes(dados):
    saida = []
    for p in dados["pendentes"]:
        if not juntado(p["arquivo"], p.get("branch")):
            saida.append(f'<li><strong>{t(p["titulo"])}</strong> {t(p["nota"])}</li>')
    return saida


ESTILO = """
body{background:#dceeea}
main{max-width:88rem;margin:0 auto;padding:0 var(--lado) 4rem}
main>section{padding-top:3.5rem}
h1{font-size:clamp(2.5rem,6vw,4.5rem);color:#0d4a47;padding-top:2.5rem}
h2{font-size:clamp(2rem,4vw,3rem);color:#0d4a47}
article,.caixa{background:#f1f9f6;border:1px solid #9cc4bc;border-radius:var(--raio);padding:1.25rem;margin-top:1.5rem}
article>p,.caixa p{max-width:75ch;margin-top:.5rem}
.onde{font-weight:700;color:#8c2a17}
.selo{display:inline-block;background:#ffdc98;color:#3b2412;font:700 .875rem/1.4 Atkinson,sans-serif;padding:.15rem .6rem;border-radius:99px;vertical-align:middle}
.atalhos{display:grid;grid-template-columns:repeat(auto-fill,minmax(13rem,1fr));gap:.75rem;margin-top:1.5rem}
.atalhos a{display:block;background:#0f2e2b;color:#ffe2a0;border-radius:var(--raio);padding:1rem;text-decoration:none;height:100%}
.atalhos strong{display:block;font-size:1.25rem}
.fotos{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,17rem),1fr));gap:.75rem;margin-top:1rem;align-items:start}
.fotos.grandes{grid-template-columns:repeat(auto-fill,minmax(min(100%,32rem),1fr))}
.poses{display:flex;flex-wrap:wrap;gap:.75rem;margin:.75rem 0 1.5rem;align-items:end}
.poses img{height:13rem;width:auto}
figure{margin:0}
.fotos img{width:100%;height:auto;border-radius:4px}
figcaption{font-size:.875rem;line-height:1.4}
summary{cursor:pointer;font-weight:700;padding:.6rem 0}
.tabela{overflow-x:auto;margin-top:1rem}
table{border-collapse:collapse;font-size:1rem;width:100%}
th,td{border:1px solid #9cc4bc;padding:.35rem .6rem;text-align:left;vertical-align:top}
td:first-child{white-space:nowrap}
.gravacoes ul,.caixa ul{list-style:disc;padding-left:1.25rem}
.gravacoes ul{columns:18rem}
h3 small{font:400 1rem Atkinson,sans-serif}
dialog.ampliada img{max-width:92vw;max-height:80vh}
"""

SCRIPT = """
const d=document.querySelector('dialog');
document.addEventListener('click',e=>{const a=e.target.closest('a[data-ampliar]');
if(a&&!e.ctrlKey&&!e.metaKey){e.preventDefault();d.querySelector('img').src=a.href;
d.querySelector('img').alt=d.querySelector('p').textContent=a.querySelector('img').alt;d.showModal();}
else if(e.target===d||e.target.closest('.fechar'))d.close();});
const abrir=()=>{const x=location.hash&&document.getElementById(location.hash.slice(1));const c=x&&x.closest('details');if(c)c.open=true;};
addEventListener('hashchange',abrir);abrir();
"""


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--fontes", type=Path, default=Path("X:/dev-tmp/requirements-whisper"))
    a = p.parse_args()
    dados = json.loads((Path(__file__).parent / "novidades.json").read_text(encoding="utf-8"))
    cenas, novas = cenas_do_roteiro(), arte_nova(dados["base"])
    secoes, atalhos = [], []
    for sid, titulo, lide in dados["secoes"]:
        itens = [i for i in dados["itens"] if i["sec"] == sid]
        secoes.append(f'<section id="{sid}"><h2>{titulo}</h2><p>{t(lide)}</p>{"".join(artigo(i, a.fontes, cenas) for i in itens)}</section>')
        atalhos.append((sid, titulo, f"{len(itens)} " + ("item" if len(itens) == 1 else "itens")))
    html_poses, n_poses = poses(novas)
    html_cenarios, n_cenarios = cenarios(novas)
    secoes.append(f'<section id="poses"><h2>Poses e expressões novas</h2><p>Arte acrescentada ao elenco. O nome é o da pose no jogo.</p><div class="caixa">{html_poses}</div></section>')
    secoes.append(f'<section id="cenarios"><h2>Cenários e ilustrações novos</h2><p>Abra o grupo para ver.</p><div class="caixa">{html_cenarios}</div></section>')
    atalhos += [("poses", "Poses e expressões", f"{n_poses} imagens"), ("cenarios", "Cenários", f"{n_cenarios} imagens")]
    commits, registros = historico(dados)
    secoes.append(f'<section id="historico"><h2>Registro das junções</h2><div class="caixa">{commits}{registros}</div></section>')
    falta = pendentes(dados)
    lista = "".join(falta) or "<li>Nada pendente.</li>"
    secoes.append(f'<section id="pendentes"><h2>Ainda pendente</h2><div class="caixa"><ul>{lista}</ul></div></section>')
    atalhos += [("historico", "Registro", "commits e verificações"), ("pendentes", "Pendente", f"{len(falta)} frentes")]

    menu = "".join(f'<li><a href="#{i}">{n}</a></li>' for i, n, _ in [("topo", "O que há de novo", "")] + atalhos)
    cartoes = "".join(f'<li><a href="#{i}"><strong>{n}</strong>{q}</a></li>' for i, n, q in atalhos)
    aviso = (f'<p class="caixa"><span class="selo">pendente</span> Falta juntar: '
             f'{", ".join(re.sub("<.*?>", "", re.search("<strong>.*?</strong>", f)[0]) for f in falta)}. '
             f'<a href="#pendentes">Ver detalhes</a></p>') if falta else ""
    versao = (git("log", "-1", "--format=%h de %cd", "--date=format:%d/%m/%Y") or "").strip()
    pagina = f'''<!doctype html>
<!-- Gerado por tools/guia/novidades.py. Edite tools/guia/novidades.json e gere de novo. -->
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Requirements Whisperer: o que há de novo</title>
<link rel="icon" href="../../game/gui/window_icon.png">
<link rel="stylesheet" href="guia.css">
<style>{ESTILO}</style>
</head>
<body>
<header class="barra"><a class="marca" href="guia.html">Guia do jogo</a><nav aria-label="Seções"><ul>{menu}</ul></nav></header>
<main>
<section id="topo"><h1>O que há de novo</h1><p>{t(dados["intro"])} Base {t(dados["base"])}, versão {t(versao)}.</p>{aviso}<ul class="atalhos">{cartoes}</ul></section>
{"".join(secoes)}
</main>
<dialog class="ampliada" aria-label="Imagem ampliada"><button type="button" class="fechar">Fechar</button><img alt=""><p></p></dialog>
<script>{SCRIPT}</script>
</body>
</html>
'''
    (CATALOGO / "novidades.html").write_text(pagina, encoding="utf-8", newline="\n")
    for f in MIDIA.rglob("*.webp"):
        if f not in usados:
            f.unlink()
    peso = sum(f.stat().st_size for f in usados) / 2**20
    print(f"{len(pagina) // 1024} KB de HTML, {len(usados)} imagens, {peso:.1f} MB, pendentes: {len(falta)}")
    for aviso_ in avisos:
        print("AVISO", aviso_)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
