# mede7.py <prefixos>: transcrição, semelhança, ritmo (sílabas/s com e sem silêncio), pausas, variação de tom
import sys,json,glob,os,re,io,contextlib,numpy as np,librosa; T="X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/"; sys.path.insert(0,T); from falas7 import *
P="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/achados/rodada-5/ferramentas/"; X={i:(q,limpo(d)) for i,q,_,_,d in F}; L=[]
arq=T+"medidas7.json"; old=json.load(open(arq,encoding="utf8")) if os.path.exists(arq) else {}
for a in sorted(glob.glob(T+"voz/*.wav")):
    b=os.path.basename(a)[:-4]; v,i,s=b.split("-")
    if v in sys.argv[1].split(",") and i in X and b not in old: L.append(dict(id=b,arq=a,texto=X[i][1],ref=ref(X[i][0])[0],quem=X[i][0]))
def roda(f):
    o0=sys.stdin; sys.stdin=io.StringIO("\n".join(json.dumps(x) for x in L)); o=io.StringIO()
    with contextlib.redirect_stdout(o): exec(compile(open(P+f,encoding="utf8").read(),f,"exec"),{"__name__":"m"})
    sys.stdin=o0; return o.getvalue().strip().splitlines()
M={x["id"]:dict(x) for x in L}
if L:
    for l in roda("semelha.py"): a,b=l.rsplit(" ",1); M[a]["sem"]=float(b)
    for l in roda("confere.py"):
        d=json.loads(l); k=d.pop("id"); u=d["ouviu"]
        if u:  # o transcritor escreve número e sigla do jeito dele
            for a,b in(("22%","vinte e dois por cento"),("18%","dezoito por cento"),("40","quarenta"),("20 reais","vinte reais"),("R$ 20","vinte reais"),("R$20","vinte reais"),("VPN","vê pê ene"),("3 linhas","três linhas"),("3 dias","três dias"),("Pera aí","Peraí"),("5","cinco"),(" está em "," tá em "),(" estava "," tava "),(" para "," pra ")): u=u.replace(a,b)
            n=lambda s:re.sub(r"[^a-z0-9 ]","",__import__("unicodedata").normalize("NFD",s.lower())).split()
            d["igual"]=round(__import__("difflib").SequenceMatcher(None,n(M[k]["texto"]),n(u)).ratio(),3)
        M[k].update(d)
sil=lambda t:len(re.findall(r"[aeiouáéíóúâêôãõà]+",t.lower()))
for v in M.values():
    y,sr=librosa.load(v["arq"],sr=16000); y,_=librosa.effects.trim(y,top_db=40); f0,_,_=librosa.pyin(y,fmin=65,fmax=420,sr=sr,hop_length=320); f0=f0[~np.isnan(f0)]; v["tom"]=round(float(np.std(12*np.log2(f0/np.median(f0)))),1) if len(f0)>5 else 0
    iv=librosa.effects.split(y,top_db=35); v["pausas"]=[round((b[0]-a[1])/sr,2) for a,b in zip(iv,iv[1:]) if b[0]-a[1]>.15*sr]; v["dur"]=round(len(y)/sr,1); v["ritmo"]=round(sil(v["texto"])/v["dur"],1); v["fala"]=round(sil(v["texto"])/max(.1,v["dur"]-sum(v["pausas"])),1)
old.update(M); json.dump(old,open(arq,"w",encoding="utf8"),ensure_ascii=False,indent=0)
for k,v in sorted(M.items(),key=lambda x:(x[0].split("-")[1],x[0])): print(k,v["igual"],"sem",v["sem"],"dur",v["dur"],"ritmo",v["ritmo"],"tom",v["tom"],"p",v["pausas"],"" if v["igual"]>=.975 else v.get("ouviu",""))
