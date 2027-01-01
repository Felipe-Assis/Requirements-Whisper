"""Arquivo de game/ ou tools/ que, num commit, voltou a ser igual a uma versao mais velha. Aponta regressao por copia antiga."""
import subprocess as sp,sys
g=lambda *a: sp.run(("git",)+a,capture_output=True,text=True,encoding="utf8",errors="replace").stdout
faixa=sys.argv[1]; vistos={}; 
for l in g("ls-tree","-r",faixa.split("..")[0],"--","game","tools").splitlines():
    m,f=l.split("\t"); vistos[f]=[m.split()[2]]
fim={l.split("\t")[1]:l.split()[2] for l in g("ls-tree","-r",faixa.split("..")[1],"--","game","tools").splitlines()}
ach=[]; c=""
for l in g("log","--reverse","--topo-order","--no-merges","--raw","--no-abbrev","--no-renames","--format=@%h %s",faixa,"--","game","tools").splitlines():
    if l.startswith("@"): c=l[1:]; continue
    if not l.startswith(":"): continue
    p,f=l.split("\t")[0].split(),l.split("\t")[1]; novo=p[3]
    h=vistos.setdefault(f,[])
    if novo in h and set(novo)!={"0"}: ach.append((f,novo,c))
    h.append(novo)
print(len(ach),"voltas a uma versao velha")
for f,n,c in ach: print(("FICOU " if fim.get(f)==n else "depois mudou ")+f+" | "+c)
sumiu=[f for f in vistos if f not in fim]; print("arquivos que existiram e nao existem mais:",len(sumiu)); print("\n".join(sumiu))
