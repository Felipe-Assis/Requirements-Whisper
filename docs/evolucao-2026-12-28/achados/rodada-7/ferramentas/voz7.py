# Escreve vozes7.html (seção de voz da página) a partir de vozes/rodada-7/escolhas.json. Rodar da raiz do repositório.
import json,sys,os,html,statistics as st; D="docs/evolucao-2026-12-28/"; FE=D+"achados/rodada-7/ferramentas/"; sys.path.insert(0,FE); from falas7 import F
E=json.load(open(D+"vozes/rodada-7/escolhas.json",encoding="utf8")); U=E["duracao"];
NO={"doutora_2":"Dra. Nathalia","doutora_1":"Dra. Michelle","st_ceo":"Vinícius","st_mentora":"Tainá","st_estudante":"Bia","co_supervisora":"Rosângela","co_solicitante":"Edson"}
AN=dict(s1="01_doutora_2",s2="02_doutora_2",s3="03_doutora_1",t3="08_st_estudante",t4="05_st_ceo",t5="06_st_mentora",t6="07_st_ceo",c2="09_co_supervisora",c3="10_co_solicitante",c4="11_co_supervisora",c6="12_co_supervisora")
X={f[0]:f for f in F}; e=html.escape; VE=[("g","G"),("h","H")]; vg=lambda n,c=1:f"{n:.{c}f}".replace(".",",")
def b(r,a,q): return f'<button type="button" class="ouvir" data-ouve="{a}" aria-pressed="false" aria-label="Ouvir {r}, {e(q)}">{r}</button>'
def fig(t,leg,l,cena=None):
    c=f'<p style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px"><b>Seguidas</b> {"".join(b(L,f"../rodada-7/cena_{cena}_{s}",t) for s,L in VE if f"cena_{cena}_{s}" in U)}</p>' if cena else ""
    o=f"<figure><h3>{t}</h3><figcaption>{leg}</figcaption>{c}<ol>"
    for i in l:
        n=NO[X[i][1]]; bs=(b("F de antes",f"../rodada-6/{AN[i]}f",n) if i in AN else "")+(b("C de antes",f"../rodada-6/{AN[i]}c",n) if i in("s3","c3") else "")+"".join(b(L,f"../rodada-7/{i}{s}",n) for s,L in VE if i+s in U)
        o+=f'<li><div><b>{n}</b>{e(X[i][3])}</div><span>{bs}<select data-fala="{n} {i}" aria-label="Qual versão da fala {i} de {n}?"><option value="">Qual?</option><option>G</option><option>H</option>{"<option>F de antes</option>" if i in AN else ""}{"<option>C de antes</option>" if i in("s3","c3") else ""}<option>Nenhuma</option></select></span></li>'
    return o+"</ol></figure>"
PR=json.load(open(FE+"medidas-prontos.json",encoding="utf8")); K=[i for i in AN if i+"g" in PR and i+"h" in PR]
med=lambda ks:{c:st.mean(PR[k][c] for k in ks) for c in("ritmo","pausa","tom")}
R=[("F de antes",med([AN[i]+"f" for i in K])),("G",med([i+"g" for i in K])),("H",med([i+"h" for i in K]))]
TT={"F de antes":"A que você preferiu, com pausa escrita entre as frases","G":"Texto novo, frases ligadas, sem pausa escrita, com a gravação de referência do elenco","H":"Igual à G, mas a referência é a melhor frase que a própria pessoa disse nesta rodada"}
h='<p>Você tinha razão nas duas coisas: a F parava demais, e parte da culpa era do texto. Li as instruções do fabricante do Higgs e refiz os dois.</p>'
h+='<div class="rolar"><table><thead><tr><th>Versão</th><th>O que é</th><th>Sílabas por segundo</th><th>Maior silêncio dentro da fala</th><th>Entonação (maior varia mais)</th></tr></thead><tbody>'+"".join(f"<tr><th>{L}</th><td data-c='O que é'>{TT[L]}</td><td data-c='Sílabas por segundo'>{vg(m['ritmo'])}</td><td data-c='Maior silêncio'>{vg(m['pausa'],2)} s</td><td data-c='Tom'>{vg(m['tom'])}</td></tr>" for L,m in R)+"</tbody></table></div>"
h+=f'<p>Média das {len(K)} falas que existem nas três versões. São medidas do computador: mostram que ficou mais rápido e com menos silêncio, mas não dizem se soa humano. <b>Eu não consigo ouvir; quem decide é você.</b></p><p><b>Ouça estas com mais atenção:</b></p><ul><li>A segunda fala da Dra. Nathalia e a primeira da Dra. Michelle ficaram mais rápidas, mas a entonação medida caiu.</li><li>Na fala dos 22%, do Vinícius, e na da descrição, da Rosângela, o programa que transcreve ficou em dúvida em uma palavra.</li><li>Na primeira da Dra. Michelle e na primeira do Edson você tinha preferido a C. Ela está ali do lado para comparar.</li></ul>'
h+='<div class="vozes">'+fig("Saúde: a entrevista com as doutoras","As duas que você achou lentas.",["s1","s2","s3","s4"],"saude")+fig("Startup: a Bia conta o caso","A sua preferida, agora com a história inteira.",["t1","t2","t3"],"startup")+fig("Startup: o “voltar a usar”","Vinícius e Tainá.",["t4","t5","t6","t7"],"startup2")+fig("Corporativo: a fila da central","Rosângela e Edson. A última fala é de outra cena.",["c1","c2","c3","c4","c5","c6"],"corporativo")+"</div>"
h+=open(FE+"voz-notas.html",encoding="utf8").read()
open(FE+"vozes7.html","w",encoding="utf8",newline="\n").write(h)
def vo():
    r='<div class="vozes">'
    for k,n in zip("abc",("Primeira","Segunda","Terceira")):
        r+=f'<figure><h3>{n} voz</h3><figcaption>Criada do zero, a partir de uma descrição por escrito. Não imita ninguém.</figcaption><p style="display:flex;flex-wrap:wrap;gap:8px">{b("O áudio do mamoeiro",f"../rodada-7/w{k}h",n+" voz")}{b("Na ligação",f"../rodada-7/x{k}h",n+" voz")}</p></figure>'
    return r+"</div>"
open(FE+"vo7.html","w",encoding="utf8",newline="\n").write(vo()); print([(L,{k:round(v,2) for k,v in m.items()}) for L,m in R])
