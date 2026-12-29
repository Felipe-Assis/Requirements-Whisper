import json,os,numpy as np,soundfile as sf,librosa,pyloudnorm as pl
from scipy.signal import butter,sosfilt
T="X:/dev-tmp/requirements-whisper/evolucao-r5-20261229/"; D="docs/evolucao-2026-12-28/vozes/rodada-5/"; os.makedirs(D,exist_ok=True); SR=44100
F=json.load(open("docs/evolucao-2026-12-28/achados/rodada-4/falas-amostra.json",encoding="utf8"))
ks=[f"{i:02d}_{f['id_personagem']}" for i,f in enumerate(F,1)]+["21_co_dev","22_co_legado","23_co_dev","24_co_legado","25_joice"]
A={k:f"cbx-{k}a.wav" for k in ks}; A["24_co_legado"]="cbx-24_co_legadob.wav"
B={k:f"rio-{k}.wav" for k in ks}; B["01_doutora_2"]="vox-01_doutora_2.wav"; B["07_st_ceo"]="vox-07_st_ceo.wav"
m=pl.Meter(SR); dur={}
def prep(p,k):
    x,_=librosa.load(T+"voz/"+p,sr=SR,mono=True); x,_=librosa.effects.trim(x,top_db=38)
    if k in("22_co_legado","24_co_legado"): x=sosfilt(butter(4,[330,3300],"band",fs=SR,output="sos"),x)
    n=int(.02*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    y=np.pad(x,(int(.06*SR),int(.12*SR))); y=y*10**((-17-m.integrated_loudness(np.pad(y,(0,max(0,SR-len(y))))))/20); q=np.abs(y).max()
    for _ in range(4):
        z=np.where(np.abs(y)>.6,np.sign(y)*(.6+.29*np.tanh((np.abs(y)-.6)/.29)),y); y=y*10**((-17-m.integrated_loudness(np.pad(z,(0,max(0,SR-len(z))))))/20)
    return np.where(np.abs(y)>.6,np.sign(y)*(.6+.29*np.tanh((np.abs(y)-.6)/.29)),y)
def grava(n,x): sf.write(D+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III"); dur[n]=round(len(x)/SR,1)
X={}
for k in ks:
    X[k]=prep(A[k],k); grava(k,X[k]); X[k+"b"]=prep(B[k],k); grava(k+"b",X[k+"b"])
C=dict(startup=ks[4:8],saude=ks[:4],corporativo=ks[8:12],ligacao=ks[12:16]); g=np.zeros(int(.55*SR))
for n,l in C.items():
    for s in("","b"):
        o=[]
        for k in l: o+=[X[k+s],g]
        grava(f"cena_{n}{s}",np.concatenate(o[:-1]))
json.dump(dur,open(D+"duracoes.json","w"),indent=0); print(dur); print(round(sum(os.path.getsize(D+f) for f in os.listdir(D))/1e6,1),"MB")
print({k:round(m.integrated_loudness(np.pad(X[k],(0,max(0,SR-len(X[k]))))),1) for k in X})

R="X:/audio-local/producao/requirements-whisper-20261111/referencias/vozes/"; t={f"{i:02d}_{f['id_personagem']}":f for i,f in enumerate(F,1)}; tx={k:json.loads(l)["texto"] for l in open(T+"cbx3.jsonl",encoding="utf8") for k in [json.loads(l)["id"][:-1]]}
with open(T+"fim.jsonl","w",encoding="utf8") as o:
    V=[json.loads(l) for l in open(T+"cbx.jsonl",encoding="utf8")]; tx.update({v["id"][4:-1]:v["texto"] for v in V})
    for k in ks:
        for s in("","b"): o.write(json.dumps(dict(id=k+s,arq=D+k+s+".mp3",texto=tx[k],ref=R+k[3:]+"/base_neutra.wav"),ensure_ascii=False)+"\n")
