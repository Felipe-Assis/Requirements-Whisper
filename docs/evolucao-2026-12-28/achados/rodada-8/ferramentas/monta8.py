# Monta as falas da rodada 8. J = tomada equilibrada; K = outra tomada, a mais expressiva, com o trecho de impacto 2,5 dB acima. Rodar da raiz, Python do chatterbox.
import json,os,sys,glob,shutil,re,numpy as np,soundfile as sf,librosa
sys.path[:0]=["docs/evolucao-2026-12-28/achados/rodada-7/ferramentas","docs/evolucao-2026-12-28/achados/rodada-8/ferramentas"]
s=open("docs/evolucao-2026-12-28/achados/rodada-7/ferramentas/monta7.py",encoding="utf8").read(); T="X:/dev-tmp/requirements-whisper/evolucao-r8-20261229/"; SR=44100
import pyloudnorm as pl; from scipy.signal import butter,sosfilt; m=pl.Meter(SR); exec(s[s.index("def le(a)"):s.index("sil=lambda")])
from falas8 import F,L,texto,impacto
O="docs/evolucao-2026-12-28/vozes/rodada-8/"; os.makedirs(O,exist_ok=True); M={}
for a in glob.glob(T+"m4*.json")+glob.glob(T+"mw*.json")+[T+"m3.json",T+"m5.json"]: M.update(json.load(open(a,encoding="utf8")))
sil=lambda s:np.zeros(int(s*SR)); esc={}; dur={}; X={}; silab=lambda t:len(re.findall(r"[aeiouáéíóúâêôãõà]+",t.lower()))
def grava(n,x): sf.write(O+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III"); dur[n]=round(len(x)/SR,1)
tel=lambda x:nivel(sosfilt(butter(4,[320,3300],"band",fs=SR,output="sos"),x))
def expr(v,q): # quanto a tomada realça o que foi pedido: impacto, final de pergunta e variação
    f=v.get("fim"); f=0 if f is None else max(-3,min(5,f)); t=max(-3,min(9,v.get("topo") or 0)); return .02*t+.03*max(-3,min(5,v.get("forca") or 0))+(.03*f if q else 0)+.03*min(v["var"],6)
def realca(x,t,n):
    if not n: return x
    p=t.split(); q=silab(" ".join(p[:n]))/silab(t)*len(x); iv=librosa.effects.split(x,top_db=35); c=[(a[1]+b[0])/2 for a,b in zip(iv,iv[1:])]; z=int(min(c,key=lambda s:abs(s-q))) if c and min(abs(s-q) for s in c)<.6*SR else int(q)
    g=np.ones(len(x)); g[:z]=10**(2.5/20); r=int(.03*SR); g[z:z+r]=np.linspace(10**(2.5/20),1,len(g[z:z+r])); return x*g
for i,q,t in F+L:
    c=[(n,v) for n,v in M.items() if n.split("-")[0]==i]
    if not c: continue
    tx=texto(t); per=tx.rstrip().endswith("?"); mx=max(v["igual"] for _,v in c); ms=sorted(v["sem"] for _,v in c)[-3:][0]; c=[x for x in c if x[1]["igual"]>=mx-.001 and x[1]["sem"]>=ms-.06 and not(x[1].get("fim") is not None and x[1]["fim"]<-9)]
    j=max(c,key=lambda x:x[1]["sem"]+.5*expr(x[1],per)-.08*abs(x[1]["ritmo"]-5)); R=[x for x in c if x[0]!=j[0]] or [j]; k=max(R,key=lambda x:.3*x[1]["sem"]+expr(x[1],per))
    for v,n in(("j",j),("k",k)):
        x=le(T+f"voz/f/{n[0]}.wav"); x=nivel(realca(x,tx,impacto(t)) if v=="k" else x); x=tel(x) if any(i==l[0] for l in L) and i!="z1" or i=="z1" else x
        X[i+v]=np.concatenate([sil(.05),x,sil(.1)]); esc[i+v]=n[0]; grava(i+v,X[i+v])
for n in sys.argv[1:]: # escolhidas à mão: nome=pasta/tomada (Michelle, Vó e Jorge)
    o,a=n.split("="); x=nivel(le(T+f"voz/{a}.wav")); x=tel(x) if o[0] in "xq" else x; X[o]=np.concatenate([sil(.05),x,sil(.1)]); grava(o,X[o]); esc[o]=a.split("/")[1]
C=dict(saude=["s1","s2","s3","s4"],startup=["t1","t2","t3"],startup2=["t4","t5","t6","t7"],corporativo=["c1","c2","c3","c4","c5"])
for c,l in C.items():
    for v in "jk":
        if all(k+v in X for k in l): grava(f"cena_{c}_{v}",np.concatenate([y for k in l for y in(X[k+v],sil(.18))][:-1]))
json.dump(dict(duracao=dur,escolha=esc,medida={k:{y:M[n].get(y) for y in("igual","sem","idade","tom","var","ritmo","pausa","topo","forca","fim")} for k,n in esc.items() if n in M}),open(O+"escolhas.json","w",encoding="utf8"),ensure_ascii=False,indent=0)
for k,n in esc.items(): v=M.get(n,{}); print(k,n,*[f"{y}={v.get(y)}" for y in("igual","sem","var","ritmo","topo","forca","fim")])
print(round(sum(os.path.getsize(a) for a in glob.glob(O+"*.mp3"))/1e6,1),"MB")
