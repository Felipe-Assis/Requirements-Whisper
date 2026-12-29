# Monta as falas da rodada 6: aparas, pausas dirigidas, interjeição do próprio jogo, volume igual (-17 LUFS), MP3 e cenas.
# Rodar da raiz com o Python que tem librosa e pyloudnorm. Entradas em T/voz; escolhas por medida, impressas no fim.
import json,os,sys,glob,numpy as np,soundfile as sf,librosa,pyloudnorm as pl
T="X:/dev-tmp/requirements-whisper/evolucao-r6-20261229/"; sys.path.insert(0,T); from direcao import F,quem
O="docs/evolucao-2026-12-28/vozes/rodada-6/"; os.makedirs(O,exist_ok=True); SR=44100; m=pl.Meter(SR); M=json.load(open(T+"medidas.json",encoding="utf8"))
def nota(v): return v["sem"]+.03*min(v["tom"],4.5)-.4*max(0,1-v["vogais"])-1.5*(1-v["igual"])+.02*min(sum(p>.3 for p in v["pausas"]),2)
def le(a):
    x,_=librosa.load(a,sr=SR,mono=True); x,_=librosa.effects.trim(x,top_db=40); iv=librosa.effects.split(x,top_db=38); P=[]
    for i,(b,f) in enumerate(iv):  # silêncio interno acima de 1,1 s vira 0,9 s
        P.append(x[b:f]); v=iv[i+1][0]-f if i<len(iv)-1 else 0
        if v: P.append(x[f:f+v] if v<=1.1*SR else np.concatenate([x[f:f+int(.45*SR)],x[f+v-int(.45*SR):f+v]]))
    x=np.concatenate(P); n=int(.012*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
def lufs(x): return m.integrated_loudness(np.pad(x,(0,max(0,int(.6*SR)-len(x)))))
def nivel(x,a=-17):
    lim=lambda y:np.where(np.abs(y)>.6,np.sign(y)*(.6+.29*np.tanh((np.abs(y)-.6)/.29)),y); y=x*10**((a-lufs(x))/20)
    for _ in range(4): y=y*10**((a-lufs(lim(y)))/20)
    return lim(y)
sil=lambda s:np.zeros(int(s*SR)); esc={}; dur={}; X={}
def melhor(e,k):
    c=[(nota(v),n) for n,v in M.items() if n.startswith(f"{e}-{k}-") and v["igual"]>=.9 and v["dur"]<=1.7*min(w["dur"] for u,w in M.items() if u.startswith(f"{e}-{k}-"))]
    c=[x for x in c if M[x[1]]["igual"]>=.975] or c  # texto certo primeiro; só depois a nota
    return max(c) if c else (-9,None)
def grava(n,x): sf.write(O+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III"); dur[n]=round(len(x)/SR,1)
for k,ij,fs in F:
    # c: VoxCPM2 com a fala inteira. d: VoxCPM2 dirigido (frases gravadas à parte com pausas, ou a tomada interpretada como guia).
    q=[max([(nota(M[n]),n) for s in(7,21,42) if (n:=f"fr-{k}_{i}-{s}") in M and M[n]["igual"]>=.9] or [(-9,None)]) for i in range(len(fs))]
    op=[melhor("at",k)]
    if all(a for _,a in q): op.append((sum(a for a,_ in q)/len(q)+.02,"frases"))
    for s,(_,n) in(("c",melhor("hf",k)),("d",max(op)),("e",melhor("mo",k)),("f",melhor("hi",k))):
        if not n: continue
        if n=="frases": x=np.concatenate([y for (_,a),f in zip(q,fs) for y in(nivel(le(T+f"voz/{a}.wav"),-18),sil(f[1]))][:-1]); esc[k+s]=[a for _,a in q]
        else: x=le(T+f"voz/{n}.wav"); esc[k+s]=n
        if ij and s in "cde": x=np.concatenate([nivel(le(f"game/audio/local/voice/{quem(k)}/{ij}.wav"),-23),sil(.28),nivel(x)]); esc[k+s]=[ij,esc[k+s]]
        X[k+s]=x
for n in X: X[n]=np.concatenate([sil(.05),nivel(X[n]),sil(.12)]); grava(n,X[n])
C=dict(saude=["01_doutora_2","02_doutora_2","03_doutora_1"],startup=["05_st_ceo","06_st_mentora","07_st_ceo","08_st_estudante"],corporativo=["09_co_supervisora","10_co_solicitante","11_co_supervisora","12_co_supervisora"])
for c,l in C.items():
    for s in "cdef":
        if all(k+s in X for k in l): grava(f"cena_{c}_{s}",np.concatenate([y for k in l for y in(X[k+s],sil(.5))][:-1]))
json.dump(dict(duracao=dur,escolha=esc),open(O+"escolhas.json","w",encoding="utf8"),ensure_ascii=False,indent=0)
print(json.dumps(esc,ensure_ascii=False,indent=0)); print({n:round(float(lufs(x)),1) for n,x in X.items()}); print(round(sum(os.path.getsize(a) for a in glob.glob(O+"*.mp3"))/1e6,1),"MB")
