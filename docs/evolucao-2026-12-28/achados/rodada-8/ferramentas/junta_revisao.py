# Aplica <lote>-revisao.jsonl em <lote>.jsonl e gera falas-lado-a-lado.html (leitura humana). Rodar da raiz. Seguro repetir.
import json,glob,os,html,collections
F="docs/evolucao-2026-12-28/achados/rodada-8/falas/"
MEU={("rota_startup/st_11_inspecao.rpy",146):None, # a proposta já corrigia a contagem (são quatro requisitos e três defeitos)
("favores/20_plaquinha.rpy",250):"Foi essa pessoa aqui que cortou a minha lista até caber em três centímetros.",
("intermissoes/corporativo/mentoria.rpy",73):"Aí o 'ç' e o 'ã' viram dois rabiscos cada um, e o relatório parece escrito por um robô nervoso."}
LS=dict(saude="Saúde",**{"inter-saude":"Saúde, entre as cenas","startup-a":"Startup, primeira metade","startup-b":"Startup, segunda metade","inter-startup":"Startup, entre as cenas","corp-a":"Corporativo, primeira metade","corp-b":"Corporativo, segunda metade","inter-corporativo":"Corporativo, entre as cenas","favores-a":"Favores 1 a 9","favores-b":"Favores 10 a 22","cidade":"Cidade, Joice e epílogo"})
import re; NM={}
for a in ("game/data/characters.rpy","game/data/character_names.rpy"):
    s=open(a,encoding="utf8").read(); NM.update({"c:"+k:v for k,v in re.findall(r"define (\w+) = Character\((NOME_\w+)",s)}); NM.update(dict(re.findall(r'define (NOME_\w+) = _\("([^"]+)"\)',s)))
quem=lambda q:NM.get(NM.get("c:"+q,""),q); fig=lambda t:re.sub(r"\[(NOME_\w+)[^\]]*\]",lambda m:NM.get(m[1],m[1]),t).replace('\\"','"')
O=[];ap=0;tot=0
for l,n in LS.items():
    B=[]
    for x in open(F+l+".tsv",encoding="utf8"): a,k,q,t=x.rstrip("\n").split("\t"); B.append((a,int(k),q,t))
    J={(x["a"],x["n"]):x for x in map(json.loads,filter(str.strip,open(F+l+".jsonl",encoding="utf8")))}; T={(a,k):t for a,k,_,t in B}
    rv=F+l+"-revisao.jsonl"
    for x in map(json.loads,filter(str.strip,open(rv,encoding="utf8"))) if os.path.exists(rv) else []:
        k=(x["a"],x["n"])
        if k not in T: print("fora do lote",k); continue
        d=MEU.get(k,x["depois"]); 
        if d is None: continue
        ap+=1; y={"a":k[0],"n":k[1],"depois":d}
        if J.get(k,{}).get("nota"): y["nota"]=J[k]["nota"]
        if d==T[k]: J.pop(k,None)
        else: J[k]=y
    L=[J[(a,k)] for a,k,_,_ in B if (a,k) in J]; open(F+l+".jsonl","w",encoding="utf8",newline="\n").write("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in L)); tot+=len(L)
    G=collections.OrderedDict()
    for a,k,q,t in B:
        if (a,k) in J: G.setdefault(a,[]).append((k,q,t,J[(a,k)]))
    O.append(f"<h2 id='{l}'>{n} <small>{len(L)} de {len(B)} falas mudam</small></h2>"+"".join(f"<details><summary>{a} ({len(v)})</summary><table><tr><th>Quem</th><th>Hoje</th><th>Proposta</th></tr>"+"".join(f"<tr><td><b>{html.escape(quem(q))}</b><br><small>linha {k}</small></td><td>{html.escape(fig(t))}</td><td>{html.escape(fig(x['depois']))}{'<br><small>'+html.escape(x['nota'])+'</small>' if x.get('nota') else ''}</td></tr>" for k,q,t,x in v)+"</table></details>" for a,v in G.items()))
css="body{font:17px/1.5 system-ui,sans-serif;margin:0 auto;max-width:1180px;padding:24px;color:#16302b;background:#f4f8f6}input{font:inherit;width:100%;box-sizing:border-box;padding:12px;margin:8px 0 20px;border:2px solid #2c6e5b;border-radius:8px}summary{cursor:pointer;padding:10px 0;font-weight:600}table{border-collapse:collapse;width:100%;background:#fff}td,th{border-bottom:1px solid #cbdad4;padding:10px;text-align:left;vertical-align:top}td:nth-child(1){width:14%}td:nth-child(2){width:43%;color:#4a5f59}small{color:#4a5f59;font-weight:400}@media(max-width:640px){td,th{display:block;width:auto!important;border:0;padding:4px 10px}tr{display:block;border-bottom:1px solid #cbdad4;padding:8px 0}}"
js="const q=document.getElementById('q');q.oninput=()=>{const t=q.value.toLowerCase().trim();document.querySelectorAll('details').forEach(d=>{let n=0;d.querySelectorAll('tr').forEach((r,i)=>{if(!i)return;const o=!t||r.textContent.toLowerCase().includes(t);r.hidden=!o;n+=o});d.hidden=!n;d.open=!!t&&n>0})}"
open(F+"falas-lado-a-lado.html","w",encoding="utf8",newline="\n").write(f"<!DOCTYPE html><html lang='pt-BR'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Falas do jogo, hoje e proposta</title><style>{css}</style><h1>Falas do jogo, hoje e proposta</h1><p>{tot} falas mudam. Nada foi aplicado no jogo. <a href='../../../index.html#falas'>Voltar à página</a></p><label for='q'>Procurar por pessoa ou palavra</label><input id='q' type='search'>"+"".join(O)+f"<script>{js}</script></html>"); print("aplicadas",ap,"mudam",tot)
