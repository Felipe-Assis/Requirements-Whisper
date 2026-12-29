# Gera a página da rodada 9 (index.html) e a versão em texto. Rodar da raiz do repositório.
import re,json,os,html
D="docs/evolucao-2026-12-28/"; A=D+"achados/rodada-9/"; FE=A+"ferramentas/"
src=open(D+"rodada-8.html",encoding="utf8").read(); css=src[src.index("<style>")+7:src.index("</style>")]; js=src[src.rindex("<script>document"):src.rindex("</body>")]
g=open(D+"achados/rodada-5/ferramentas/pagina5.py",encoding="utf8").read()
exec(g[g.index("voto_n=[]"):g.index("VV=json")]); exec(g[g.index("def md(b):"):g.index('open(D+"propostas-rodada-5.md"')])
le=lambda n:open(FE+n,encoding="utf8").read()
def esc(v,t,leg,ops,ph="Outra ideia? (opcional)"):
    voto_n.append(v); c="".join(f'<label><input type="radio" name="v-{v}" value="{o}"> {o}</label>' for o in ops)
    return f'<fieldset class="voto" data-v="{v}" data-t="{t}"><legend>{leg}</legend>{c}<textarea rows="2" aria-label="Comentário sobre {t}" placeholder="{ph}"></textarea></fieldset>'
def viva(i,t,x): return f'<div class="cena"><h3>{t}</h3><p>{x}</p><div data-vivo7="{i}"></div></div>'
NAV=[("",[("inicio","Suas perguntas, respondidas")]),("Voz",[("voz","Uma voz por pessoa"),("michelle","A Michelle"),("elenco","O elenco inteiro"),("favores","Os favores, com voz"),("vo","A Vó e as ligações"),("receita","Como recriar as vozes")]),("Celular",[("jogos","Dois jogos novos"),("recordes","Os recordes contam história")]),
("Decidir",[("duvidas","Dúvidas para você"),("decidi","O que resolvi sem perguntar"),("aprovado","Tudo o que já está aprovado"),("plano","O plano da implementação"),("comecar","Posso começar?"),("fim","Suas respostas")])]
exec(le("textos9.py"))
# lista de aprovados, tirada do registro
reg=open(D+"decisoes.md",encoding="utf8").read(); onde={}
for n in(8,7,6,5,4,3):
    p=open(D+f"rodada-{n}.html",encoding="utf8").read()
    for mm in re.finditer(r'data-(?:proto|vivo[567]?)="([\w-]+)"',p): 
        ids=re.findall(r'<(?:section|header)[^>]* id="([^"]+)"',p[:mm.start()]); onde.setdefault(mm[1],f"rodada-{n}.html#{ids[-1] if ids else ''}")
GR={"J":"Jogar e aprender","C":"Celular, notebook e aplicativos","T":"Telas e identidade","M":"Movimento","V":"Voz","H":"História e texto","D":"Defeitos","E":"Entrega"}; novo={"V02":"#voz","V05":"#receita","C17":"#jogos","H04":"#vo","H12":"#vo"}; L={}; cont=0; semlink=[]
FX={k:f"rodada-{v}" for k,v in dict(x.split("=",1) for x in "C09=8.html#celular C14=8.html#camera C15=8.html#joguinho C16=8.html#celular H10=8.html#falas H13=8.html#historia C07=7.html#teste M05=7.html#telas T05=7.html#parei H03=7.html#pausa H11=7.html#ficha M02=6.html#chegadas H05=6.html#curta J01=3.html#plantao J02=3.html#balcao J03=3.html#sabado J04=3.html#empresas J05=3.html#leitura J06=3.html#bia J07=3.html#limite J08=3.html#limite J09=3.html#comece J10=3.html#toque J11=3.html#porque J15=4.html#ajustes C02=4.html#celular4 C06=3.html#celular C11=5.html#perguntas C12=5.html#rede C13=3.html#aonde T02=3.html#cara T04=3.html#volta M01=4.html#vivas M03=4.html#momentos M04=5.html#onde M06=5.html#onde M07=5.html#onde V01=3.html#voz V03=4.html#ligacao4 V04=4.html#voz H02=5.html#ias H08=5.html#volta H09=5.html#volta D00=3.html#defeitos E01=4.html#versoes E02=5.html#fechado E03=4.html#kit E04=5.html#fechado".split()).items()}
for u in FX.values():
    a,b=u.split("#"); assert f'id="{b}"' in open(D+a,encoding="utf8").read(),u
for l in reg.splitlines():
    r=re.match(r"\| ([A-Z]\d\d) \| (.*?) \| (.*?) \| (.*?) \|(.*)",l)
    if not r: continue
    c,nome,sit,vale,resto=r.groups(); cont+=1; ids=re.findall(r"`([\w-]+)`",resto); u=novo.get(c) or FX.get(c) or next((onde[i] for i in ids if i in onde),None)
    if not u:
        rr=re.findall(r"R([2-8])",sit); u=f"rodada-{rr[-1]}.html" if rr else ""; semlink.append(c)
    s="para votar nesta página" if c in novo else re.sub(r"\*\*","",sit)
    L.setdefault(c[0],[]).append(f'<li><a href="{u}">{html.escape(nome)}</a> <small>{c}, {html.escape(s)}</small></li>' if u else f'<li>{html.escape(nome)} <small>{c}, {html.escape(s)}</small></li>')
print(cont,"itens no registro; sem âncora exata:",semlink)
B.append('<section class="faixa" id="aprovado"><h2>Tudo o que já está aprovado</h2><p>Nada das rodadas anteriores se perdeu. Cada item abre a página em que você votou. O texto do que vale hoje está no <a href="decisoes.md">registro de decisões</a>, e seus votos, com as suas palavras, em <a href="votos.md">votos.md</a>.</p>'+"".join(f'<details><summary>{GR[k]} ({len(v)})</summary><ul>{"".join(v)}</ul></details>' for k,v in L.items())+'</section>')
exec(le("textos9b.py"))
nav='<nav class="lado" aria-label="Nesta página"><details class="navm" open><summary>Nesta página</summary>'+"".join((f"<p>{t}</p>" if t else "")+"<ul>"+"".join(f'<li><a href="#{a}">{b}</a></li>' for a,b in l)+"</ul>" for t,l in NAV)+"</details></nav>"
js=js.replace("evolucao-r8","evolucao-r9"); assert "evolucao-r9" in js
ss="".join(f'<script src="prototipos/{x}.js"></script>' for x in("kit","kit4","vivo","vivo7","ligacoes8","jogos9")); cc="".join(f'<link rel="stylesheet" href="prototipos/{x}.css">' for x in("kit","kit4","kit5","ideias5"))
X=".miolo .palco section{margin:0}#aprovado details{margin:8px 0}#aprovado summary{cursor:pointer;font-weight:700;padding:6px 0}#aprovado ul{columns:2 320px;margin:6px 0 14px}#aprovado li{break-inside:avoid;margin:0 0 6px}#duvidas h3{margin-top:28px}#duvidas .voto{margin-top:8px}"
H=f'<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rodada 9: uma voz por pessoa e dois jogos novos</title>{cc}<style>{css}{X}</style></head><body><div class="pag">{nav}<main>\n'+"".join(B)+f"\n</main></div><script>window.FORCA_LUZ=1.5</script>{ss}{js}</body></html>"
for q in re.findall(r'(?:href|src)=["\']([^"\']+)["\']',H):
    if q.startswith("#"): assert f'id="{q[1:]}"' in H,q
    elif not q.startswith("http") and not os.path.exists(D+q.split("#")[0]): print("FALTA",q)
open(D+"index.html","w",encoding="utf8",newline="\n").write(H); print(len(H),len(voto_n),"votos")
t="".join(B[:-1]); t=re.sub(r'<div class="vozes">.*?</div><!--v-->',"<p>As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.</p>",t,flags=re.S); t=md(t); t=re.sub(r"</?details>|</?summary>|</?small>|<!--v-->","",t)
open(D+"propostas-rodada-9.md","w",encoding="utf8",newline="\n").write("# Propostas da nona rodada, 29/12/2026\n\nMesmo conteúdo da [página](index.html), em texto. Nada foi implementado no jogo.\n"+t.rstrip()+"\n")
