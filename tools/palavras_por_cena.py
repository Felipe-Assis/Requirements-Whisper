"""Mostra as cenas que ficaram mais curtas entre duas revisões.

  python tools/palavras_por_cena.py main minha-branch game/story

Conta as palavras que uma pessoa lê em cada label, com a média das alternativas de cada menu.
Escolha nova aumenta o arquivo e pode encurtar o que se lê; a contagem simples de falas não vê isso.
"""
import subprocess,re,sys
def arqs(r,p): return [x for x in subprocess.run(["git","ls-tree","-r","--name-only",r,p],capture_output=True,text=True,encoding="utf-8").stdout.split("\n") if x.endswith(".rpy")]
FALA=re.compile(r'^(?:[a-z_0-9]+ )?"((?:[^"\\]|\\.)*)"'); OPC=re.compile(r'^"((?:[^"\\]|\\.)*)".*:\s*(?:#.*)?$')
def bloco(L,i,ind):
    tot=0.0
    while i<len(L):
        n,t=L[i]
        if n<ind: break
        if n>ind: i+=1; continue
        if t.startswith("menu"):
            j=i+1; ops=[]
            while j<len(L) and L[j][0]>ind:
                m=L[j][0]
                if OPC.match(L[j][1]): 
                    v,j=bloco(L,j+1,m+4); ops.append(v)
                else:
                    f=FALA.match(L[j][1]); tot+=len(f[1].split()) if f else 0; j+=1
            tot+=sum(ops)/len(ops) if ops else 0; i=j; continue
        if re.match(r"(if|elif|else)\b.*:$",t):
            ops=[]
            while i<len(L) and L[i][0]==ind and re.match(r"(if|elif|else)\b.*:$",L[i][1]) and not (ops and L[i][1].startswith("if")):
                v,i=bloco(L,i+1,ind+4); ops.append(v)
            tot+=max(ops); continue
        f=FALA.match(t); tot+=len(f[1].split()) if f else 0; i+=1
    return tot,i
def conta(r,pastas):
    R={}
    for p in pastas:
        for a in arqs(r,p):
            s=subprocess.run(["git","show",f"{r}:{a}"],capture_output=True,text=True,encoding="utf-8").stdout
            for m in re.finditer(r"^label ([\w.]+).*?:[^\n]*\n(.*?)(?=^\S|\Z)",s,re.S|re.M):
                L=[(len(x)-len(x.lstrip()),x.strip()) for x in m[2].split("\n") if x.strip() and not x.strip().startswith("#")]
                R[m[1]]=(bloco(L,0,4)[0],a)
    return R
if __name__=="__main__":
    A,B=(conta(r,sys.argv[3:]) for r in sys.argv[1:3])
    print("total",round(sum(v[0] for v in A.values())),"->",round(sum(v[0] for v in B.values())))
    for k,(v,a) in sorted(A.items(),key=lambda x:(B.get(x[0],(0,))[0]-x[1][0])):
        w=B.get(k,(0,))[0]
        if w<v-6 : print(f"{v:6.0f} -> {w:5.0f} {100*(w-v)/v:+5.0f}%  {k}  {a.split('story/')[-1]}")
    print("sem par:",[k for k in A if k not in B][:20])
