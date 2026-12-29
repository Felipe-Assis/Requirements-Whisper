# Mede os áudios prontos (F da rodada 6, G e H da rodada 7) do mesmo jeito e grava medidas-prontos.json. Rodar da raiz, com o Python do chatterbox.
import sys,json,os,re,numpy as np,librosa; D="docs/evolucao-2026-12-28/"; FE=D+"achados/rodada-7/ferramentas/"; sys.path[:0]=[FE,D+"achados/rodada-6/ferramentas/"]
from falas7 import F,limpo; from direcao import F as F6
AN=dict(s1="01_doutora_2",s2="02_doutora_2",s3="03_doutora_1",t3="08_st_estudante",t4="05_st_ceo",t5="06_st_mentora",t6="07_st_ceo",c2="09_co_supervisora",c3="10_co_solicitante",c4="11_co_supervisora",c6="12_co_supervisora")
silabas=lambda t:len(re.findall(r"[aeiouáéíóúâêôãõà]+",t.lower())); L={}
T6={k:" ".join(f[0] for f in fs).replace("VPN","vê pê ene") for k,_,fs in F6}
for i,a in AN.items():
    L[a+"f"]=(f"{D}vozes/rodada-6/{a}f.mp3",T6[a]); d=next(x[4] for x in F if x[0]==i)
    for s in "gh": L[i+s]=(f"{D}vozes/rodada-7/{i}{s}.mp3",limpo(d))
R={}
for k,(a,t) in L.items():
    if not os.path.exists(a): continue
    y,sr=librosa.load(a,sr=16000); y,_=librosa.effects.trim(y,top_db=40); f,_,_=librosa.pyin(y,fmin=65,fmax=420,sr=sr,hop_length=320); f=f[~np.isnan(f)]; iv=librosa.effects.split(y,top_db=35)
    R[k]=dict(ritmo=round(silabas(t)/(len(y)/sr),2),pausa=round(max([(b[0]-c[1])/sr for c,b in zip(iv,iv[1:])] or [0]),2),tom=round(float(np.std(12*np.log2(f/np.median(f)))),2))
json.dump(R,open(FE+"medidas-prontos.json","w",encoding="utf8"),indent=0); print(R)
