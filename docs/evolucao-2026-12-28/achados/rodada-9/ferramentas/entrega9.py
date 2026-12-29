# Leva as falas prontas do blueprint para a página: mp3 de cada fala, das cenas e da matriz de cada pessoa, e as medidas em medidas9.json. Rodar da raiz, Python do chatterbox, CPU.
# uso: entrega9.py <pasta de saída do gera.py>
import sys,json,glob,os,itertools; os.environ["CUDA_VISIBLE_DEVICES"]="-1"
import numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
from safetensors.torch import load_file
from chatterbox.models.voice_encoder import VoiceEncoder
D="docs/evolucao-2026-12-28/"; O=D+"vozes/rodada-9/"; V8=D+"vozes/rodada-8/"; B=D+"vozes/blueprint/"; S=sys.argv[1].rstrip("/")+"/"; SR=44100
le=lambda a:librosa.load(a,sr=SR,mono=True)[0]; sil=lambda s:np.zeros(int(s*SR),dtype="float32"); grava=lambda n,x:sf.write(O+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III")
R={os.path.basename(a)[:-5]:json.load(open(a,encoding="utf8")) for a in glob.glob(S+"*.json")}; R={i:r for i,r in R.items() if "entrada" in r}; ok=[i for i,r in R.items() if r["estado"]!="revisar"]; X={i:le(S+i+".wav") for i in ok}
for i in ok: grava(i,X[i])
C=dict(saude=["s1","s2","s3","s4"],startup=["t1","t2","t3"],startup2=["t4","t5","t6","t7"],corporativo=["c1","c2","c3","c4","c5"],jantar=[f"fj{k}" for k in range(1,9)],copa=[f"fc{k}" for k in range(1,10)],cineclube=[f"fi{k}" for k in range(1,5)])
for c,l in C.items():
    falta=[k for k in l if k not in X]
    if falta: print("cena sem",c,falta); continue
    grava("cena_"+c,np.concatenate([y for k in l for y in(X[k],sil(.18))][:-1]))
E=json.load(open(B+"elenco.json",encoding="utf8"))["vozes"]
for q,v in E.items(): grava("elenco_"+q,np.concatenate([sil(.05),le(B+v["matriz"]),sil(.1)]))
ve=VoiceEncoder(); ve.load_state_dict(load_file(glob.glob("X:/audio-local/cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/ve.safetensors")[0])); ve.eval()
def vet(a,tel=False):
    y=librosa.effects.trim(librosa.load(a,sr=16000)[0],top_db=40)[0]
    if tel: y=sosfilt(butter(4,[300,3400],btype="band",fs=16000,output="sos"),y).astype("float32")
    e=ve.embeds_from_wavs([y],sample_rate=16000,as_spk=True); return e/np.linalg.norm(e)
def par(l): V=[vet(a) for a in l]; p=[float(a@b) for a,b in itertools.combinations(V,2)]; return round(float(np.mean(p)),3),round(min(p),3)
G=[("Nathalia",["s1","s2"]),("Bia",["t1","t2","t3"]),("Vinícius, na sala",["t4","t6","t7"]),("Rosângela",["c1","c2","c4","c6"]),("Edson",["c3","c5"])]
M=dict(consistencia=[]); velho=lambda i:V8+("c5j" if i=="c5" else i+"k")+".mp3"
for n,l in G:
    if all(i in X for i in l) and all(os.path.exists(velho(i)) for i in l): a,b=par([velho(i) for i in l]),par([S+i+".wav" for i in l]); M["consistencia"].append([n,*a,*b]); print(n,"antes",a,"agora",b)
# sala x ligação: a fala da sala passa pelo filtro de telefone antes, senão a medida compara o filtro
sala,lig=("t4","t6","t7"),("v1","v2"); q=lambda f:[float(vet(f(a),True)@vet(f(b))) for a in sala for b in lig]; a,b=q(velho),q(lambda i:S+i+".wav"); M["consistencia"].append(["Vinícius, sala e telefone",*[round(float(f(x)),3) for x in(a,b) for f in(np.mean,min)]]); print(M["consistencia"][-1])
nat=[vet(S+i+".wav") for i in("s1","s2") if i in X]
for k,l in(("a",["s3","s4"]),("b",["s3b","s4b"])):
    if all(i in X for i in l) and nat: V=[vet(S+i+".wav") for i in l]; M["michelle_"+k]=dict(nathalia=round(float(np.mean([a@b for a in V for b in nat])),3)); print("Michelle",k,M["michelle_"+k])
M["falas"]=ok; M["estados"]={i:r["estado"] for i,r in R.items()}; json.dump(M,open(D+"achados/rodada-9/ferramentas/medidas9.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1)
print(len(ok),"falas; revisar:",[i for i in R if i not in ok],"ouvir:",[i for i in ok if R[i]["estado"]=="ouvir"],round(sum(os.path.getsize(a) for a in glob.glob(O+"*.mp3"))/1e6,1),"MB")
