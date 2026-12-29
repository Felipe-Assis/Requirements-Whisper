# Conta as falas em que a vírgula atrapalha a voz. Lê as falas aprovadas da rodada 8 (texto atual + reescrita). Rodar da raiz. uso: virgulas.py [saida.jsonl]
import csv,json,glob,os,re,sys,collections
D="docs/evolucao-2026-12-28/achados/rodada-8/falas/"
def falas():
    for a in sorted(glob.glob(D+"*.tsv")):
        n=os.path.basename(a)[:-4]; J={}
        for s in("","-revisao"):
            if os.path.exists(D+n+s+".jsonl"):
                for l in open(D+n+s+".jsonl",encoding="utf8"):
                    if l.strip(): x=json.loads(l); J[x["a"],int(x["n"])]=x["depois"]
        for r in csv.reader(open(a,encoding="utf8"),delimiter="\t",quoting=csv.QUOTE_NONE):
            if len(r)>=4 and r[1].isdigit(): yield n,r[0],int(r[1]),r[2],J.get((r[0],int(r[1])),r[3]).replace('\\"','"')
limpa=lambda t: re.sub(r"\{[^}]*\}","",re.sub(r"\[player_name\],? ?","",t)).strip()
def sinais(t):
    S=set()
    for f in re.split(r"(?<=[.!?…:;])\s+",limpa(t)):
        p=[x.strip() for x in re.sub(r"(\d),(\d)",r"\1 \2",f).split(",")]
        if len(p)>=4: S.add("muitas")                                   # três vírgulas ou mais na mesma frase
        if any(len(x.split())<=2 for x in p[1:-1]): S.add("ilhada")      # termo curto entre duas vírgulas
        if len(p)>1 and len(p[-1].split())<=2: S.add("rabicho")          # termo curto depois da última vírgula: "né?", nome, "viu"
        if len(p)>1 and len(p[0].split())==1: S.add("abre")              # uma palavra e vírgula: "Olha,", "Tá,"
    return S
if __name__=="__main__":
    C=collections.Counter(); L=[]; tot=0
    for lote,a,n,q,t in falas():
        if t.startswith("("): C["escrita"]+=1; continue
        tot+=1; s=sinais(t); C["com vírgula"]+="," in limpa(t); [C.update([k]) for k in s]
        if s&{"muitas","ilhada"}: C["muitas ou ilhada"]+=1; L.append(dict(lote=lote,a=a,n=n,quem=q,texto=t,sinais=sorted(s)))
    print(tot,"falas ditas",dict(C)); print(collections.Counter(x["lote"] for x in L))
    if len(sys.argv)>1: open(sys.argv[1],"w",encoding="utf8",newline="\n").write("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in L))
    import random; random.seed(1); [print(x["quem"],x["sinais"],x["texto"]) for x in random.sample(L,14)]
