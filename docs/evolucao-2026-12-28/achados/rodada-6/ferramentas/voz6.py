# Escreve vozes6.html (seção de voz da página) a partir de vozes/rodada-6/escolhas.json e das medidas. Rodar da raiz.
import json,sys,os,html,statistics as st; A="docs/evolucao-2026-12-28/"; FE=A+"achados/rodada-6/ferramentas/"; sys.path.insert(0,FE); from direcao import F
E=json.load(open(A+"vozes/rodada-6/escolhas.json",encoding="utf8")); M=json.load(open(sys.argv[1],encoding="utf8")) if len(sys.argv)>1 else json.load(open(FE+"medidas6.json",encoding="utf8"))
NO={"doutora_2":"Dra. Nathalia","doutora_1":"Dra. Michelle","st_ceo":"Vinícius","st_mentora":"Tainá","st_estudante":"Bia","co_supervisora":"Rosângela","co_solicitante":"Edson"}
VE=[("c","C"),("d","D"),("e","E"),("f","F")]; TX={k:" ".join(f[0] for f in fs) for k,_,fs in F}; e=html.escape
def b(rot,arq,quem): return f'<button type="button" class="ouvir" data-ouve="{arq}" aria-pressed="false" aria-label="Ouvir {rot}, {e(quem)}">{rot}</button>'
def bots(n,quem): return b("B de antes",f"../rodada-5/{n}b",quem)+"".join(b(L,f"../rodada-6/{n}{'_' if n.startswith('cena') else ''}{s}",quem) for s,L in VE if f"{n}{'_' if n.startswith('cena') else ''}{s}" in E["duracao"])
def figura(t,quem,cena,l):
    o=f'<figure><h3>{t}</h3><figcaption>{quem}</figcaption><p style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px"><b>Cena inteira</b> {bots(cena,t)}</p><ol>'
    for k in l:
        n=NO[k[3:]]; op="".join(f"<option>{L}</option>" for s,L in VE if k+s in E["duracao"])
        o+=f'<li><div><b>{n}</b>{e(TX[k])}</div><span>{bots(k,n)}<select data-fala="{n} {k[:2]}" aria-label="Qual versão da fala de {n}?"><option value="">Qual?</option>{op}<option>B de antes</option><option>Nenhuma</option></select></span></li>'
    return o+"</ol></figure>"
def med(pref):
    v=[]
    for k,c in E["escolha"].items():
        if k[-1]!=pref: continue
        c=c[-1] if isinstance(c,list) and c and c[0] in("suspiro","percepcao") else c
        v+=[M[x] for x in (c if isinstance(c,list) else [c])]
    return v
def linha(L,o,p):
    v=med(p); return "" if not v else f"<tr><th>{L}</th><td data-c='O que é'>{o}</td>"+"".join(f"<td data-c='{c}'>{x}</td>" for c,x in(("Parecida com a voz do elenco",f"{st.mean(a['sem'] for a in v):.2f}".replace(".",",")),("Palavras certas",f"{100*st.mean(a['igual'] for a in v):.0f}%"),("Sobe e desce do tom",f"{st.mean(a['tom'] for a in v):.1f}".replace(".",","))))+"</tr>"
tem=lambda s:any(k.endswith(s) and not k.startswith("cena") for k in E["duracao"])
h='<p>Você disse que a B era a melhor, mas ainda robótica, sem pausa e sem emoção. Escrevi uma direção para cada frase e testei quatro caminhos. São onze falas da rodada 5, para comparar. Na cena da Saúde, a B tem uma fala a mais, da Emily.</p><div class="rolar"><table><thead><tr><th>Versão</th><th>O que é</th><th>Parecida com a voz do elenco</th><th>Palavras certas</th><th>Sobe e desce do tom</th></tr></thead><tbody>'
h+=linha("C","VoxCPM2, a mesma da B, agora ouvindo também o texto da voz de referência. Sem direção: serve de base",'c')+linha("D","VoxCPM2 em dois passos: primeiro interpreta a emoção pedida, depois repete a interpretação com a voz do elenco",'d')+linha("E","MOSS, com as pausas marcadas no texto",'e')+linha("F","Higgs Audio v3, com emoção e pausa marcadas no texto",'f')+"</tbody></table></div>"
h+='<p>Na primeira coluna, quanto mais perto de 1, mais parecida. Na última, número maior é fala menos monótona. Nenhuma dessas medidas diz se a voz soa carioca ou humana. Isso só você ouvindo.</p>'
h+='<div class="vozes">'+figura("Startup: a reunião do “voltar a usar”","Vinícius, Tainá e Bia.","cena_startup",["05_st_ceo","06_st_mentora","07_st_ceo","08_st_estudante"])+figura("Saúde: a entrevista com as doutoras","Nathalia e Michelle.","cena_saude",["01_doutora_2","02_doutora_2","03_doutora_1"])+figura("Corporativo: a fila da central","Rosângela e Edson.","cena_corporativo",["09_co_supervisora","10_co_solicitante","11_co_supervisora","12_co_supervisora"])+"</div>"
h+="<h3>O que mudou no jeito de gerar</h3><ul><li><b>Interjeições do próprio jogo.</b> Em C, D e E, os suspiros e os “ah” são sons do próprio jogo, colados antes da fala. A pessoa que reage e a que fala passam a ser a mesma."+(" No Higgs, só há os dois suspiros, feitos pelo próprio modelo." if tem("f") else "")+"</li><li><b>Três tentativas por fala, ou mais quando uma palavra saía trocada.</b> Um programa transcreveu cada tomada, e fiquei com a melhor entre as que bateram com o texto. A exceção é o “Égua” da Bia na E, que ele não reconheceu. Vale ouvir essa com atenção.</li><li><b>Volume igual em todas</b>, para nenhuma parecer melhor só por ser mais alta.</li></ul>"
h+="<h3>Licença e custo</h3><ul><li><b>VoxCPM2 e MOSS:</b> licença Apache 2.0. Pode usar no jogo, inclusive se um dia for vendido.</li><li><b>Higgs Audio v3:</b> gratuito para pesquisa e uso sem fim comercial, que é o seu caso. Também permite publicar conteúdo criativo feito com ele, desde que o crédito à Boson AI fique bem visível. A licença não cita jogos. Se o jogo for vendido, seria preciso confirmar com a empresa antes.</li><li>Tudo roda no seu computador, sem pagar por fala.</li></ul>"
h+="<h3>O que não fiz</h3><p>Não treinei um modelo com a voz de cada personagem. As únicas gravações do elenco têm uns dez segundos e também foram geradas por computador. O treino só repetiria os mesmos defeitos. Para isso valer a pena, seria preciso gravar pessoas de verdade, com autorização por escrito.</p>"
open(FE+"vozes6.html","w",encoding="utf8",newline="\n").write(h); print(len(h),{s:sum(k.endswith(s) for k in E["duracao"]) for s in "cdef"})
