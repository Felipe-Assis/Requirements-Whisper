# Monta as falas da rodada 7: escolhe a tomada pela medida, apara, encurta silêncio longo, iguala volume, junta as cenas. Rodar da raiz do repositório.
import json,os,sys,glob,re,numpy as np,soundfile as sf,librosa,pyloudnorm as pl
from scipy.signal import butter,sosfilt
T="X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/"; sys.path.insert(0,T); from falas7 import F
O="docs/evolucao-2026-12-28/vozes/rodada-7/"; os.makedirs(O,exist_ok=True); SR=44100; m=pl.Meter(SR); M=json.load(open(T+"medidas7.json",encoding="utf8"))
def nota(v): return v["sem"]+.03*min(v["tom"],5)-1.5*(1-v["igual"])-.06*abs(v["ritmo"]-5.3)-.15*sum(max(0,p-.55) for p in v["pausas"])
def le(a):
    x,_=librosa.load(a,sr=SR,mono=True); x,_=librosa.effects.trim(x,top_db=40); iv=librosa.effects.split(x,top_db=38); P=[]
    for i,(b,f) in enumerate(iv):  # silêncio interno acima de 0,6 s vira 0,45 s
        P.append(x[b:f]); v=iv[i+1][0]-f if i<len(iv)-1 else 0
        if v: P.append(x[f:f+v] if v<=.6*SR else np.concatenate([x[f:f+int(.225*SR)],x[f+v-int(.225*SR):f+v]]))
    x=np.concatenate(P); n=int(.012*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
def lufs(x): return m.integrated_loudness(np.pad(x,(0,max(0,int(.6*SR)-len(x)))))
def nivel(x,a=-17):
    lim=lambda y:np.where(np.abs(y)>.6,np.sign(y)*(.6+.29*np.tanh((np.abs(y)-.6)/.29)),y); y=x*10**((a-lufs(x))/20)
    for _ in range(4): y=y*10**((a-lufs(lim(y)))/20)
    return lim(y)
sil=lambda s:np.zeros(int(s*SR)); esc={}; dur={}; X={}
def grava(n,x): sf.write(O+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III"); dur[n]=round(len(x)/SR,1)
for i,q,*_ in F:
    for v in "gh":
        c=[(nota(x),n) for n,x in M.items() if n.startswith(f"{v}-{i}-")]; b=[x for x in c if M[x[1]]["igual"]>=.97] or c
        if not b: continue
        n=max(b)[1]; x=nivel(le(T+f"voz/{n}.wav"))
        if i[0]=="x": x=nivel(sosfilt(butter(4,[320,3300],"band",fs=SR,output="sos"),x))  # ligação
        X[i+v]=np.concatenate([sil(.05),x,sil(.1)]); esc[i+v]=n; grava(i+v,X[i+v])
C=dict(saude=["s1","s2","s3","s4"],startup=["t1","t2","t3"],startup2=["t4","t5","t6","t7"],corporativo=["c1","c2","c3","c4","c5"])
for c,l in C.items():
    for v in "gh":
        if all(k+v in X for k in l): grava(f"cena_{c}_{v}",np.concatenate([y for k in l for y in(X[k+v],sil(.18))][:-1]))
json.dump(dict(duracao=dur,escolha=esc),open(O+"escolhas.json","w",encoding="utf8"),ensure_ascii=False,indent=0)
for k,n in esc.items(): v=M[n]; print(k,n,v["igual"],"sem",v["sem"],"ritmo",v["ritmo"],"tom",v["tom"],"maior pausa",max(v["pausas"] or [0]),"" if v["igual"]>=.97 else v["ouviu"])
print(round(sum(os.path.getsize(a) for a in glob.glob(O+"*.mp3"))/1e6,1),"MB")
