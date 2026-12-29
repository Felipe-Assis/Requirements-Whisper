# Joseph, rodada 11: a voz desenhada lê um texto vivo do jogo no Higgs, e a tomada escolhida vira a matriz. Rodar da raiz.
# uso: matriz11.py fila <pasta das vozes> <saida.json> nome ...      |  matriz11.py monta <fila> <pasta das tomadas> <medidas.json> <nome>:<tomada> [nome alternativo:tomada ...]
import json,sys,os,hashlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from desenha11 import D as DS,X
sys.path.insert(0,"docs/vozes"); from fala import dirige; B="docs/vozes/"; E=json.load(open(B+"elenco.json",encoding="utf8")); R="docs/evolucao-2026-12-28/vozes/rodada-11/"
TX=[["determination","Cuidado com o relógio, que o prazo não perdoa!"],["neutral","Três da manhã não tem ninguém mexendo em nada."],["determination","Por que é que cai?"],["neutral","Anota o gráfico, a rotina e o horário."],["determination","Se não dá pra conferir, não tá pronto!"]]
if sys.argv[1]=="fila":
    d=dirige(TX,E["tags"]); F=[dict(id=n,t=" ".join(x["enviado"] for x in d),texto=" ".join(x["texto"] for x in d),rt=X,ref=os.path.abspath(sys.argv[2]+"/"+n+".wav").replace("\\","/"),semente=11,max=700) for n in sys.argv[4:]]
    json.dump(dict(caminhos=E["caminhos"],motor=E["motor"],falas=F),open(sys.argv[3],"w",encoding="utf8"),ensure_ascii=False,indent=0); print(len(F),F[0]["t"])
else:
    import numpy as np,soundfile as sf,librosa,pyloudnorm as pl
    FI={q["id"]:q for q in json.load(open(sys.argv[2],encoding="utf8"))["falas"]}; O=sys.argv[3].rstrip("/")+"/"; M=json.load(open(sys.argv[4],encoding="utf8")); os.makedirs(R+"referencias",exist_ok=True)
    def ajusta(a):
        y,sr=sf.read(a,always_2d=True); y=y.mean(1); c=librosa.effects.trim(y,top_db=50)[1]; y=y[max(0,c[0]-int(.05*sr)):c[1]+int(.12*sr)]; y=pl.normalize.loudness(y,pl.Meter(sr).integrated_loudness(y),-20.); return y*min(1,.98/np.abs(y).max()),sr
    for k,a in enumerate(sys.argv[5:]):
        n,t=a.split(":"); f=FI[n]; y,sr=ajusta(f"{O}{n}-{t}.wav"); r,rs=sf.read(f["ref"]); sf.write(R+"referencias/"+n+".flac",r,rs,subtype="PCM_24")
        if k: sf.write(R+"referencias/"+n+"_matriz.flac",y,sr,subtype="PCM_24"); continue     # opção guardada, fora do elenco
        arq=B+"matrizes/developer_coding.flac"; sf.write(arq,y,sr,subtype="PCM_24"); _,d,s=n.split("-"); m=M[f"{n}-{t}"]; v=E["vozes"]["developer_coding"]
        v.update(sha256=hashlib.sha256(open(arq,"rb").read()).hexdigest(),texto_matriz=f["texto"],origem=dict(descricao=DS[int(d)],modelo="openbmb/VoxCPM2",semente=int(s),registro=f"achados/rodada-11/ferramentas/desenha11.py, descrição {d}, semente {s}; CFG 2.0, 10 passos.",matriz=dict(motor="Higgs Audio v3",tomada=f"{n}-{t}",semente=f["semente"],marcas=f["t"],referencia=f"vozes/rodada-11/referencias/{n}.flac",texto_da_referencia=X)),idade_aparente=55,tom_hz=[round(m["tom"]*.74),round(m["tom"]*1.42)])
        json.dump(E,open(B+"elenco.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=2); print(n,t,"tom",m["tom"],v["tom_hz"])
