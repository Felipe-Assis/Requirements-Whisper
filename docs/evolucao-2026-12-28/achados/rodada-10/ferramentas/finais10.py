# Mede o desenho de cada frase e a semelhança com a matriz, por tomada, em CPU. uso: finais10.py <fila.json> <pasta das tomadas> <saida.json>   Python do chatterbox, da raiz
import sys,json,glob,os,re; os.environ["CUDA_VISIBLE_DEVICES"]=""; sys.path.insert(0,"docs/vozes")
from concurrent.futures import ProcessPoolExecutor
import mede
def um(x):
    a,t=x; m=mede.medir_tom(mede.le_para_medir(a),{"texto":t,"trechos":[["n","",t]]}); return os.path.basename(a)[:-4],m
if __name__=="__main__":
    import librosa
    F={f["id"]:f for f in json.load(open(sys.argv[1],encoding="utf8"))["falas"]}; T={i:re.sub(r"([!?])\1+",r"\1",re.sub(r"<\|[^|]*\|>","",f["t"])) for i,f in F.items()}
    A=[a for a in sorted(glob.glob(sys.argv[2]+"/*.wav")) if os.path.basename(a)[:-4].rsplit("-",1)[0] in F]
    with ProcessPoolExecutor(8) as p: R=dict(p.map(um,[(a,T[os.path.basename(a)[:-4].rsplit("-",1)[0]]) for a in A],chunksize=4))
    E=json.load(open("docs/vozes/elenco.json",encoding="utf8")); v=mede.codificador(E["caminhos"],E["medidor"]); M={}
    for a in A:
        n=os.path.basename(a)[:-4]; r=F[n.rsplit("-",1)[0]]["ref"]
        if r not in M: M[r]=v(librosa.load(r,sr=16000)[0])
        R[n]["sem"]=mede.semelhanca(M[r],v(mede.le_para_medir(a)))
    json.dump(R,open(sys.argv[3],"w"),ensure_ascii=False); print(len(R))
