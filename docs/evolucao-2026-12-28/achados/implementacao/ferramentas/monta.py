"""Monta docs/evolucao-2026-12-28/antes-e-depois.html. Uso: monta.py <pasta docs/evolucao...>"""
import csv,os,re,shutil,sys
E="X:/dev-tmp/requirements-whisper/evolucao/"; D=sys.argv[1].replace("\\","/").rstrip("/")+"/"; R=D+"r25/"; os.makedirs(R,exist_ok=True)
css=re.search(r"<style>(:root.*?)\*\{box",open(D+"sinais-em-movimento.html",encoding="utf-8").read(),re.S).group(1)
falta=[]
def leva(o,n):
    if not os.path.exists(E+o): falta.append(o); return None
    shutil.copyfile(E+o,R+n); return "r25/"+n
def par(nome,a,d,texto,perto=None):
    if not(a and d): return ""
    z=f' style="--x:{perto[0]}%;--y:{perto[1]}%;--z:{perto[2]}"' if perto else ""
    b='<button type="button" aria-pressed="false">Ver de perto</button>' if perto else ""
    return f'<article><div class="topo"><h3>{nome}</h3>{b}</div><p>{texto}</p><div class="par"{z}><figure><span class="q"><img loading="lazy" src="{a}" alt="{nome}, antes"></span><figcaption>Antes</figcaption></figure><figure><span class="q"><img loading="lazy" src="{d}" alt="{nome}, depois"></span><figcaption>Depois</figcaption></figure></div></article>'
salas=[("sala_servidores_neide","Sala dos servidores","As luzes dos equipamentos voltaram a piscar, cada uma no seu ritmo. É a falta que você notou no teste.",(62,55,2.4)),
("quarto_manha_cabeceira","Quarto de manhã","Nuvem e copa passam na janela, a cortina respira e a mancha de sol acompanha.",(66,25,2.2)),
("cozinha_noite","Cozinha à noite","Um fio de vapor no fogão e o brilho da luz no inox.",(22,60,2.6)),
("bandejao_universitario_tarde_ocupado","Bandejão","As folhas se mexem lá fora, e a sombra delas se mexe no piso.",(38,30,2)),
("campus_sala_dia","Sala do campus","A folhagem atrás do vidro e a luz que entra por ela.",(22,25,2.2)),
("casarao_reuniao_dia","Reunião no casarão","O sol passa no piso e as nuvens andam devagar. A árvore ainda está quase parada: é uma das 63 janelas que estou corrigindo agora.",(92,22,2.2)),
("torre_reuniao_ilha","Reunião na torre","Nuvens sobre a cidade, a copa das árvores na janela e o sol que passa no carpete.",(80,28,2)),
("sala_reunioes_mesa_noite","Sala de reunião à noite","Luzes dos prédios vizinhos acendem e apagam, e a cortina se mexe.",(17,38,2.6))]
lad=[("chegada","Chegada","Nuvens, pipa puxada pela linha, roupa no varal e toldo no mesmo vento."),
("largo_dourada","Largo no fim da tarde","A sombra das folhas passa no muro, e o morro ganha vida ao fundo."),
("escada_dia","Escada e barraca","Folhas, sombra e toldo se mexem atrás das crianças."),
("balcao_dourada","Balcão no fim da tarde","Antes era uma imagem parada. Agora a luz passa no vidro e nas folhas."),
("balcao_noite","Balcão à noite","As lâmpadas respiram, e o reflexo acompanha no azulejo e no chão."),
("pipa","Pipa de perto","Céu com nuvens e a rabiola solta no vento.")]
luz=[("laboratorio_noite_ativo","Laboratório à noite","A luz fria do teto chega também às pessoas."),
("ladeira_escada_dourada","Ladeira no fim da tarde","O laranja do sol entra na roupa e na pele, com a sombra no chão."),
("favor_galeria_artistas_g3_9","Galeria","O sol que entra pelo vidro pega na mesa e em quem está nela."),
("cozinha_noite","Cozinha à noite","O tom quente da lâmpada, sem escurecer o rosto."),
("cafe_esquina_noite","Café da esquina à noite","Três tons de pele na mesma luz baixa, todos legíveis.")]
H=[]
at="".join(f'<figure class="larga"><img loading="lazy" src="{s}" alt="Aterro {t}: antes à esquerda, depois à direita"><figcaption>{t.capitalize()}. Antes à esquerda e depois à direita; embaixo, o morro de perto.</figcaption></figure>' for t,s in(("à tarde",leva("abertos/filmes/aterro-tarde-antes-depois.webp","aterro-tarde.webp")),("à noite",leva("abertos/filmes/aterro-noite-antes-depois.webp","aterro-noite.webp"))) if s)
H.append(("aterro","Aterro: o bondinho anda","Duas cabines no cabo: uma sobe enquanto a outra desce, e param nas estações. Mar, barca, nuvens e árvores agora se mexem juntos. Antes, um efeito desligava o outro.",at))
def col(l,f,z=False):
    return "".join(par(x[1],leva(*f(x[0],"antes")),leva(*f(x[0],"depois")),x[2],x[3] if z else None) for x in l)
H.append(("ladeira","Rua da ladeira","A mesma composição que você aprovou, agora com um vento só para tudo o que é leve.",col(lad,lambda n,k:(f"ar-ladeira/filmes/{n}-{k}.webp",f"ladeira-{n}-{k}.webp"))))
H.append(("salas","Salas e janelas","Os 111 ambientes internos receberam o mesmo cuidado. Estes oito mostram o que mudou. O movimento é discreto de propósito: quem para e olha percebe, quem lê não se distrai.",col(salas,lambda n,k:(f"acabamento/filmes/{n}-{k}.webp",f"sala-{n}-{k}.webp"),True)))
def im(n,k):
    for x in("jpg","png"):
        if os.path.exists(f"{E}luz-gente/pagina/{n}-{k}.{x}"): return f"luz-gente/pagina/{n}-{k}.{x}",f"luz-{n}-{k}.{x}"
    return f"luz-gente/pagina/{n}-{k}.jpg",""
H.append(("luz","Luz nas pessoas","Cada pessoa recebe a luz do lugar onde está. Aqui não há movimento, só cor e sombra.",col(luz,im)))
H=[h for h in H if h[3]]
nav="".join(f'<a href="#{i}">{t}</a>' for i,t,_,_ in H)
corpo="".join(f'<section id="{i}"><h2>{t}</h2><p>{p}</p>{c}</section>' for i,t,p,c in H)
css+='''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}body{margin:0;background:var(--nevoa);color:var(--tinta);font:18px/1.6 "Segoe UI Variable Text","Segoe UI",system-ui,sans-serif}
h1,h2,h3{font-family:Bahnschrift,"DIN Alternate","Segoe UI",sans-serif;line-height:1.14;margin:0;text-wrap:balance}h1{font-size:clamp(2rem,4vw,3.1rem)}h2{font-size:clamp(1.6rem,3vw,2.2rem);margin-bottom:12px}h3{font-size:1.3rem}p{margin:0 0 1em;max-width:68ch}
main{max-width:1400px;margin:auto;padding:44px clamp(18px,4vw,56px) 80px}section{margin-top:64px}article{margin-top:40px}article p{margin:6px 0 12px}
nav{position:sticky;top:0;z-index:2;background:var(--tinta);display:flex;gap:6px 26px;flex-wrap:wrap;padding:12px clamp(18px,4vw,56px)}nav a{color:#fff;text-underline-offset:4px}
img{width:100%;height:auto;display:block}figure{margin:0}.par{display:grid;grid-template-columns:1fr 1fr;gap:clamp(8px,1.4vw,20px)}.q,.larga img{display:block;overflow:hidden;border-radius:12px}.larga{margin-top:28px}
figcaption{margin-top:6px;color:var(--suave);font-size:.95rem}.q img{transition:transform .35s;transform-origin:var(--x,50%) var(--y,50%)}.par.perto .q img{transform:scale(var(--z))}
.topo{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}button{font:inherit;font-size:.95rem;cursor:pointer;background:var(--papel);color:var(--tinta);border:2px solid var(--mata);border-radius:10px;padding:5px 14px}button[aria-pressed=true]{background:var(--mata);color:#fff}:focus-visible{outline:3px solid var(--caju);outline-offset:3px}
@media(max-width:640px){.par{grid-template-columns:1fr}}@media(prefers-reduced-motion:reduce){.q img{transition:none}html{scroll-behavior:auto}}'''
js="document.querySelectorAll('article button').forEach(b=>b.onclick=()=>{const p=b.closest('article').querySelector('.par').classList.toggle('perto');b.setAttribute('aria-pressed',p);b.textContent=p?'Ver a cena inteira':'Ver de perto'})"
open(D+"antes-e-depois.html","w",encoding="utf-8",newline="\n").write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Antes e depois das cenas</title><style>{css}</style></head><body><nav aria-label="Partes da página">{nav}</nav><main><h1>As cenas antes e depois</h1><p>Nada foi refeito do zero: as composições são as que você aprovou. O que mudou foi o céu, o vento, a luz e os pequenos movimentos. Tudo foi gravado do jogo.</p>{corpo}</main><script>{js}</script></body></html>')
print("faltam",len(falta),falta[:12]); print("MB",round(sum(os.path.getsize(R+f) for f in os.listdir(R))/1e6,1),len(H),"partes")

# Reserve o espaço de cada imagem, para a página não pular enquanto carrega.
import re
from PIL import Image
def _medida(m):
    w,h=Image.open(D+m[1]).size
    return f'src="{m[1]}" width="{w}" height="{h}"'
_p=D+"antes-e-depois.html"; _t=open(_p,encoding="utf-8").read()
open(_p,"w",encoding="utf-8",newline="\n").write(re.sub(r'src="(r25/[^"]+)"',_medida,_t))
