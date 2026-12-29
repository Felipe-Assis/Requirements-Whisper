# Escreve vozes8.html, ligvozes8.html e vo8.html (seções de voz da página). Rodar da raiz.
import json,os,html,sys,statistics as st; D="docs/evolucao-2026-12-28/"; FE8=D+"achados/rodada-8/ferramentas/"; sys.path[:0]=[D+"achados/rodada-7/ferramentas/",FE8]
from falas8 import F,L,texto
U=json.load(open(D+"vozes/rodada-8/escolhas.json",encoding="utf8"))["duracao"]; MD=json.load(open(FE8+"medidas8.json",encoding="utf8")); e=html.escape
NO={"doutora_2":"Dra. Nathalia","doutora_1":"Dra. Michelle","st_ceo":"Vinícius","st_mentora":"Tainá","st_estudante":"Bia","co_supervisora":"Rosângela","co_solicitante":"Edson","npc_roommate":"Rafa","st_mobile":"Davi","developer_test":"César"}
X={i:(q,texto(t).replace("vê pê ene","VPN").replace("vinte e dois por cento","22%")) for i,q,t in F+L}; vg=lambda n,c=1:f"{n:.{c}f}".replace(".",",")
def b(r,a,q): return f'<button type="button" class="ouvir" data-ouve="{a}" aria-pressed="false" aria-label="Ouvir {r}, {e(q)}">{r}</button>'
def lin(i,ops):
    n=NO[X[i][0]]; return f'<li><div><b>{n}</b>{e(X[i][1])}</div><span>{"".join(b(r,a,n) for r,a in ops)}<select data-fala="{n} {i}" aria-label="Qual versão da fala {i} de {n}?"><option value="">Qual?</option>{"".join(f"<option>{r}</option>" for r,_ in ops)}<option>Nenhuma</option></select></span></li>'
def ops(i):
    m=X[i][0]=="doutora_1"; o=[("H de antes",f"../rodada-7/{i}h")]
    return o+([("J, mais grave",f"../rodada-8/{i}j"),("K, voz nova",f"../rodada-8/{i}k")] if m else [("J",f"../rodada-8/{i}j"),("K",f"../rodada-8/{i}k")])
def fig(t,leg,l,cena=None):
    c=f'<p style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px"><b>Seguidas</b> {b("H de antes",f"../rodada-7/cena_{cena}_h",t)}{b("J",f"../rodada-8/cena_{cena}_j",t)}{b("K",f"../rodada-8/cena_{cena}_k",t)}</p>' if cena else ""
    return f"<figure><h3>{t}</h3><figcaption>{leg}</figcaption>{c}<ol>{''.join(lin(i,ops(i)) for i in l)}</ol></figure>"
med=lambda v,ks,c:st.mean(MD[k+v][c] for k in ks)
IM=["s1","s2","t3","t5","c3"]; PE=["t4","c3"]
LI=[("“Égua”, “Ué”, “Ih”, “Perdi tudo” e “Então”: quanto a voz sobe",*(vg(med(v,IM,"topo"))+" semitons" for v in "hjk")),("As mesmas: quanto ficam mais fortes que o resto",*(vg(med(v,IM,"forca"))+" dB" for v in "hjk")),("Final com “né?”: quanto a voz sobe",*(vg(med(v,PE,"fim"))+" semitons" for v in "hjk")),("Todas as falas: variação da entonação",*(vg(med(v,[i for i,q,_ in F if q!="doutora_1"],"var"))+" semitons" for v in "hjk"))]
S=json.load(open(FE8+"michelle.json",encoding="utf8"))
h="<p>A força se perdia porque uma direção só valia para a frase inteira. Agora cada pedaço tem a sua: “Égua!” sai alto, o resto volta ao normal, e o “né?” é dito como pergunta. São duas versões:</p><ul><li><b>J</b> é a mais equilibrada.</li><li><b>K</b> é a mais viva, com a palavra de impacto um pouco mais alta ainda.</li></ul>"
h+='<div class="rolar"><table><thead><tr><th>O que medi</th><th>H de antes</th><th>J</th><th>K</th></tr></thead><tbody>'+"".join(f"<tr><th>{a}</th><td data-c='H de antes'>{x}</td><td data-c='J'>{y}</td><td data-c='K'>{z}</td></tr>" for a,x,y,z in LI)+"</tbody></table></div>"
h+=f"<p>São medidas do computador. <b>Eu não consigo ouvir; quem decide é você.</b></p><h3>Michelle e Nathalia</h3><p>Você tinha razão: a semelhança medida entre as duas era de {S['antes']}%. Deixar a voz da Michelle mais grave muda pouco: {S['j']}%. Uma voz nova, mais madura, separa de verdade: {S['k']}%. <b>Eu ficaria com a voz nova</b>, que está na K. A Nathalia continua a mesma.</p>"
h+='<div class="vozes">'+fig("Saúde: a entrevista com as doutoras","Ouça seguidas: é onde dá para notar se as duas se confundem.",["s1","s2","s3","s4"],"saude")+fig("Startup: a Bia conta o caso","O “Égua!” está na terceira.",["t1","t2","t3"],"startup")+fig("Startup: o “voltar a usar”","Vinícius e Tainá.",["t4","t5","t6","t7"],"startup2")+fig("Corporativo: a fila da central","Rosângela e Edson. A última fala é de outra cena.",["c1","c2","c3","c4","c5","c6"],"corporativo")+"</div>"
h+=S["idade"]+"<p>Os detalhes e as fontes estão em <a href='achados/rodada-8/voz.md'>voz.md</a>. A licença do Higgs é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI.</p>"
open(FE8+"vozes8.html","w",encoding="utf8",newline="\n").write(h)
o=lambda i:[("J",f"../rodada-8/{i}j"),("K",f"../rodada-8/{i}k")]
open(FE8+"ligvozes8.html","w",encoding="utf8",newline="\n").write('<div class="vozes"><figure><h3>Trechos das ligações</h3><figcaption>Com som de telefone.</figcaption><ol>'+"".join(lin(i,o(i)) for i in("r1","r2","d1","v1","v2","z1"))+"</ol></figure></div>")
N=("Primeira","Segunda","Terceira"); I=S["vo"]
open(FE8+"vo8.html","w",encoding="utf8",newline="\n").write('<h3>As vozes</h3><p>Um programa que estima idade dizia que as três de antes soavam como '+S["vo_antes"]+' anos. Pedi vozes de mulher idosa, gerei trinta e fiquei com as três que melhor soam assim. É uma estimativa: serve para comparar, não para provar.</p><div class="vozes">'+"".join(f'<figure><h3>{n} voz</h3><figcaption>Soa como {x} anos, pela estimativa. Criada por descrição, não imita ninguém.</figcaption><p style="display:flex;flex-wrap:wrap;gap:8px">{b("O áudio do mamoeiro",f"../rodada-8/w{k}",n+" voz")}{b("Na ligação",f"../rodada-8/x{k}",n+" voz")}</p></figure>' for k,n,x in zip("abc",N,I))+"</div>")
