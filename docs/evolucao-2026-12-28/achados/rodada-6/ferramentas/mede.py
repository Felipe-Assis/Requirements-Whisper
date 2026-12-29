# medidas de todas as tomadas, um processo só: semelhança, transcrição, fonemas, variação de tom, pausas
import sys,json,glob,os,re,numpy as np,librosa; T="X:/dev-tmp/requirements-whisper/evolucao-r6-20261229/"; sys.path.insert(0,T); from direcao import *
import io,contextlib; D="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/"; P=D+"achados/rodada-5/ferramentas/"
X={k:fs for k,_,fs in F}; L=[]; pref=sys.argv[1].split(",")
for a in sorted(glob.glob(T+"voz/*.wav")):
    b=os.path.basename(a)[:-4]; e,k,s=b.split("-")
    if e not in pref: continue
    i=None
    if e=="fr": k,i=k.rsplit("_",1)
    L.append(dict(id=b,arq=a,texto=X[k][int(i)][0] if i else " ".join(f[0] for f in X[k]),ref=ref(k)[0]))
def roda(f):
    old=sys.stdin; sys.stdin=io.StringIO("\n".join(json.dumps(x) for x in L)); o=io.StringIO()
    with contextlib.redirect_stdout(o): exec(compile(open(P+f,encoding="utf8").read(),f,"exec"),{"__name__":"m"})
    sys.stdin=old; return o.getvalue().strip().splitlines()
M={x["id"]:dict(x) for x in L}
for l in roda("semelha.py"): a,b=l.rsplit(" ",1); M[a]["sem"]=float(b)
for f in("confere.py","sotaque.py"):
    for l in roda(f): d=json.loads(l); M[d.pop("id")].update(d)
for v in M.values():
    y,sr=librosa.load(v["arq"],sr=16000); f0,_,_=librosa.pyin(y,fmin=65,fmax=420,sr=sr,hop_length=320); f0=f0[~np.isnan(f0)]; v["tom"]=round(float(np.std(12*np.log2(f0/np.median(f0)))),1) if len(f0)>5 else 0
    iv=librosa.effects.split(y,top_db=35); v["pausas"]=[round((b[0]-a[1])/sr,2) for a,b in zip(iv,iv[1:]) if b[0]-a[1]>.15*sr]; v["dur"]=round(len(y)/sr,1)
old=json.load(open(T+"medidas.json",encoding="utf8")) if os.path.exists(T+"medidas.json") else {}
old.update(M); json.dump(old,open(T+"medidas.json","w",encoding="utf8"),ensure_ascii=False,indent=0)
for e in pref:
    G=[v for k,v in M.items() if k.startswith(e+"-")]
    if G: print(e,len(G),{c:round(float(np.mean([v.get(c,0) for v in G])),2) for c in("sem","igual","vogais","neutras","tom","dur")})
