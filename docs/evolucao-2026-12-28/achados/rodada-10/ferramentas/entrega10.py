# Leva as falas da rodada 10 para a página: mp3 das falas, das cenas e das vozes trocadas, e as medidas em medidas10.json. Rodar da raiz, Python do chatterbox, CPU.
# uso: entrega10.py <pasta de saída do gera.py> [arquivo.wav=nome.mp3 ...]
import sys,json,glob,os; os.environ["CUDA_VISIBLE_DEVICES"]=""; sys.path.insert(0,"docs/vozes")
import numpy as np,soundfile as sf,librosa,mede
from gera import entonacao
D="docs/evolucao-2026-12-28/"; O=D+"vozes/rodada-10/"; F=D+"achados/rodada-10/ferramentas/"; S=sys.argv[1].rstrip("/")+"/"; SR=44100; os.makedirs(O,exist_ok=True)
le=lambda a:librosa.load(a,sr=SR,mono=True)[0]; sil=lambda s:np.zeros(int(s*SR),dtype="float32"); grava=lambda n,x:sf.write(O+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III")
R={os.path.basename(a)[:-5]:json.load(open(a,encoding="utf8")) for a in glob.glob(S+"*.json")}; R={i:r for i,r in R.items() if "entrada" in r}; ok=[i for i,r in R.items() if r["estado"]!="revisar"]; X={i:le(S+i+".wav") for i in ok}
for i in ok: grava(i,X[i])
C=dict(saude=["s1","s2","s3","s4"],startup=["t1","t2","t3"],copa=[f"fc{k}" for k in range(1,12)],joice=["jo1","jo2","jo3","jo4"],neide=[f"tn{k}" for k in range(1,9)])
for c,l in C.items():
    falta=[k for k in l if k not in X]
    if falta: print("cena sem",c,falta)
    grava("cena_"+c,np.concatenate([y for k in l if k in X for y in(X[k],sil(.12))][:-1]))
for a in sys.argv[2:]: w,n=a.rsplit("=",1); grava(n,np.concatenate([sil(.05),le(w),sil(.1)]))
# antes e agora, na mesma régua: as falas em que o texto não mudou
A={x["id"]:" ".join(t[2] for t in x["trechos"]) for x in json.load(open(D+"achados/rodada-9/ferramentas/roteiro9.json",encoding="utf8"))}
def nota(a,t): m=mede.medir_firme(mede.le_para_medir(a),{"texto":t,"trechos":[["n","",t]]}); return dict(ent=entonacao(m["finais"]),var=m["var"],ritmo=m["ritmo"],finais=m["finais"])
M={i:dict(quem=r["quem"],estado=r["estado"],falado=r["texto_falado"],agora=nota(S+i+".wav",r["texto_falado"])) for i,r in R.items() if i in X}
for i in("s1","s2","s3","s4","t1","t2","t3"):
    if i in M: M[i]["antes"]=nota(D+f"vozes/rodada-9/{i}.mp3",A[i])
M["_copa_antes"]=[nota(D+f"vozes/rodada-9/fc{k}.mp3",A[f"fc{k}"])["ent"] for k in range(1,10)]
json.dump(M,open(F+"medidas10.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1)
for i,m in M.items():
    if i[0]!="_": print(i,m["estado"],"antes",m.get("antes",{}).get("ent"),"agora",m["agora"]["ent"],"var",m["agora"]["var"])
print(len(ok),"falas; revisar:",[i for i in R if i not in ok],round(sum(os.path.getsize(a) for a in glob.glob(O+"*.mp3"))/1e6,1),"MB")
