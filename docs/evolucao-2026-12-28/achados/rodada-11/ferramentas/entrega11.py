# Leva as falas da rodada 11 para a página (mp3 de falas e cenas) e mede antes e agora na mesma régua. Rodar da raiz, Python do chatterbox, sem o Higgs na GPU.
# uso: entrega11.py <pasta de saída do gera.py>
import sys,json,glob,os; sys.path.insert(0,"docs/vozes"); os.environ.update(HF_HUB_OFFLINE="1")
from concurrent.futures import ProcessPoolExecutor
import mede; from fala import dirige; from gera import entonacao,animo,nota_da_frase
D="docs/evolucao-2026-12-28/"; O=D+"vozes/rodada-11/"; F=D+"achados/rodada-11/ferramentas/"
def um(x): y=mede.le_para_medir(x[1]); return x[0],y,mede.medir_firme(y,x[2])
if __name__=="__main__":
    import numpy as np,soundfile as sf,librosa
    S=sys.argv[1].rstrip("/")+"/"; SR=44100; os.makedirs(O,exist_ok=True); E=json.load(open("docs/vozes/elenco.json",encoding="utf8")); RO=json.load(open(F+"roteiro11.json",encoding="utf8"))
    le=lambda a:librosa.load(a,sr=SR,mono=True)[0]; grava=lambda n,x:sf.write(O+n+".mp3",x,SR,format="MP3",subtype="MPEG_LAYER_III")
    R={x["id"]:json.load(open(S+x["id"]+".json",encoding="utf8")) for x in RO if os.path.exists(S+x["id"]+".json")}; X={i:le(S+i+".wav") for i,r in R.items() if r["estado"]!="revisar"}
    for i,y in X.items(): grava(i,y)
    C=dict(saude=["s1","s2","s3","s4"],startup=["t1","t2","t3"],copa=[f"fc{k}" for k in range(1,12)],bento=[f"bt{k}" for k in range(1,6)],joice=["jo1","jo2","jo3","jo4"],neide=[f"tn{k}" for k in range(1,11)])
    for c,l in C.items():
        if any(k not in X for k in l): print("cena sem",c,[k for k in l if k not in X])
        p=[y for k in l if k in X for y in(X[k],np.zeros(int(.15*SR),dtype="float32"))][:-1]
        if p: grava("cena_"+c,np.concatenate(p))
    J=[]
    for x in RO:
        fr=[dict(texto=f["texto"],sinal=f["sinal"]) for f in dirige(x["trechos"],E["tags"])]; f=dict(texto=" ".join(y["texto"] for y in fr),frases=fr)
        if x["id"] in X: J.append(((x["id"],"agora"),S+x["id"]+".wav",f))
        for r in(9,10):       # só onde o texto é o mesmo
            a=D+f"vozes/rodada-{r}/{x['id']}.mp3"
            if x["id"] in "s1 s2 s3 s4 t1 t2 t3 jo1 jo2 jo3 rb1 rb2 dv1 dv2 rf1 rf2 rf3 jp1 jp3".split() and os.path.exists(a): J.append(((x["id"],f"r{r}"),a,f))
    en=mede.medidor_de_energia(E["caminhos"],E["medidor"]); M={}
    with ProcessPoolExecutor(7) as p:
        for (i,q),y,m in p.map(um,J,chunksize=2):
            fi=m.get("finais",[])
            for z in fi: a,b=z.pop("corte"); z["energia"]=en(y[a:b])
            M.setdefault(i,dict(quem=R[i]["quem"] if i in R else "",estado=R[i]["estado"] if i in R else ""))[q]=dict(ent=entonacao(fi),animo=animo(fi),frases=[(z["sinal"],round(nota_da_frase(z),2)) for z in fi])
    def media(q,s,I): v=[n for i in I for t,n in M[i][q]["frases"] if t in s]; return sum(v)/len(v) if v else 0
    I=[i for i in M if all(q in M[i] for q in("r9","r10","agora"))]; res={n:{q:round(media(q,s,I),2) for q in("r9","r10","agora")} for n,s in(("exclamacao","!i"),("pergunta","?q"),("ponto","."))}
    Z=[i for i in M if "agora" in M[i]]; tot=dict(falas=len(Z),comuns=I,**{n:round(media("agora",s,Z),2) for n,s in(("exclamacao","!i"),("pergunta","?q"))})
    json.dump(dict(falas=M,resumo=res,total=tot,nota=""),open(F+"medidas11.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1); print(res,tot)
    print("estados",{e:[i for i,r in R.items() if r["estado"]==e] for e in("ouvir","revisar")}); print("sem recibo",[x["id"] for x in RO if x["id"] not in R]); print(round(sum(os.path.getsize(a) for a in glob.glob(O+"*.mp3"))/1e6,1),"MB")
