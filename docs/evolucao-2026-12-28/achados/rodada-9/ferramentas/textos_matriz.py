# Escolhe, para cada pessoa, falas aprovadas dela para a gravação matriz: 26 a 38 palavras, sem número, sigla, nome interpolado nem marca, com a maior variedade de sons. uso: textos_matriz.py <saida.json>. Rodar da raiz.
import glob,json,re,sys,collections,itertools
D="docs/evolucao-2026-12-28/achados/rodada-8/falas/"; N={}; F=collections.defaultdict(list)
for a in sorted(glob.glob(D+"*.jsonl"),key=lambda x:"revisao" in x):
    for l in open(a,encoding="utf8"):
        if l.strip():
            d=json.loads(l)
            if d.get("depois"): N[(d["a"],str(d["n"]))]=d["depois"]
for a in sorted(glob.glob(D+"*.tsv")):
    for l in open(a,encoding="utf8"):
        p=l.rstrip("\n").split("\t"); F[p[2]].append((p[0],p[1],N.get((p[0],p[1]),p[3])))
boa=lambda t:not re.search(r"[\[\]{}()\\\d%\"'‘’“”/]|R\$|\.\.\.|\b(deploy|framework|web|script|log|bug|beta|sprint|backlog|app|online|feedback|commit|branch|release|pitch|dashboard|open|finance|serverless|timestamp|\w*token\w*|prompt)\w*\b",t,re.I) and 9<=len(t.split())<=32
def sons(t):
    t=re.sub(r"[^a-zà-ú ]","",t.lower()); return {t[i:i+2] for i in range(len(t)-1)}
R={}
for q,L in F.items():
    L=[x for x in L if boa(x[2]) and not re.search(r"\b[A-Z]{2,}\b",x[2])][:140]; best=None
    for a,b in itertools.combinations(L,2):
        n=len((a[2]+" "+b[2]).split())
        if 26<=n<=38:
            s=len(sons(a[2]+" "+b[2]))+3*(("?" in a[2]+b[2])+("!" in a[2]+b[2]))
            if best is None or s>best[0]: best=(s,a,b)
    if best: R[q]=dict(texto=best[1][2]+" "+best[2][2],fontes=[f"{x[0]}:{x[1]}" for x in best[1:]])
    else: print("sem texto:",q,len(L))
json.dump(R,open(sys.argv[1],"w",encoding="utf8"),ensure_ascii=False,indent=0)
for q,v in R.items(): print(q,"|",v["texto"])
