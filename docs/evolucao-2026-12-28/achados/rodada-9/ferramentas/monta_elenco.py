# Escolhe a matriz de cada pessoa entre as tomadas do Higgs e preenche o elenco.json do blueprint. Rodar da raiz, Python do chatterbox.
# uso: monta_elenco.py <fila das matrizes.json> <pasta das tomadas> <medidas.json> <textos.json> [id=tomada ...]   (id=tomada força a escolha)
import json,sys,os,hashlib,numpy as np,soundfile as sf,librosa,pyloudnorm as pl
D="docs/evolucao-2026-12-28/"; B=D+"vozes/blueprint/"; le=lambda a:json.load(open(a,encoding="utf8"))
Q={q["id"]:q for q in le(sys.argv[1])}; O=sys.argv[2].rstrip("/")+"/"; M=le(sys.argv[3]); X=le(sys.argv[4]); F=le(D+"achados/rodada-9/fichas-de-voz.json")["fichas"]; forca=dict(a.split("=") for a in sys.argv[5:])
OR=le(D+"achados/rodada-9/ferramentas/origens.json"); E=le(B+"elenco.json"); velha=E["vozes"]; E["vozes"]={}; T={}
# quem é mais velho na história ganha pontos pela idade estimada: o Higgs costuma rejuvenescer a referência
VELHOS={"favor_nair","neusa","favor_dora","favor_celina","favor_ademar","saude_npc_ivo","saude_npc_celia","st_techlead","co_legado","vo"}
def nota(v): return v["sem"]+.02*min(v["var"],5)-.03*max(0,v["var"]-6)-.06*abs(v["ritmo"]-5.2)-.2*max(0,(v["pausa"] or 0)-.45)
for q in X:
    c=[(n,v) for n,v in M.items() if n.startswith(f"mz_{q}_")]
    if not c: print("sem tomada:",q); continue
    mx=max(v["igual"] for _,v in c); c=[x for x in c if x[1]["igual"]>=mx-.035]; n,v=(forca[q],M[forca[q]]) if q in forca else max(c,key=lambda x:nota(x[1])+.8*(x[1]["igual"]-mx)+(.006*x[1]["idade"] if q in VELHOS else 0))
    y,sr=sf.read(O+n+".wav",always_2d=True); y=y.mean(1); i=librosa.effects.trim(y,top_db=40)[1]; y=y[max(0,i[0]-int(.05*sr)):i[1]+int(.12*sr)]; y=pl.normalize.loudness(y,pl.Meter(sr).integrated_loudness(y),-20.); y=y*min(1,.98/np.abs(y).max())
    a=f"{B}matrizes/{q}.flac"; os.makedirs(B+"matrizes",exist_ok=True); sf.write(a,y,sr,subtype="PCM_24"); f=F.get(q) or dict(F[q[:-2]],nome=F[q[:-2]]["nome"]+" (segunda opção)"); o=OR.get(q); ref=Q[n.rsplit("-",1)[0]]["ref"].split("evolucao-2026-12-28/")[-1]
    if o is None: o={"descricao":f"Voz do elenco escolhida no casting do projeto. {f['referencia'].get('direcao') or f['voz']}","gravacao_casting":ref}
    o=dict(o,matriz={"motor":"Higgs Audio v3","tomada":n,"semente":Q[n.rsplit("-",1)[0]].get("seed",7),"referencia":ref,"texto_da_referencia":Q[n.rsplit("-",1)[0]]["rt"]}); id_=f["idade"]; an=id_.get("anos") or round(sum(id_["faixa"])/2)
    E["vozes"][q]=dict(nome=f["nome"],matriz=f"matrizes/{q}.flac",sha256=hashlib.sha256(open(a,"rb").read()).hexdigest(),texto_matriz=X[q]["texto"],origem=o,idade_aparente=an,tom_hz=[round(v["tom"]*.74),round(v["tom"]*1.42)],semelhanca_min=.87,direcao=f["jeito_de_falar"]+" Evite: "+f["evitar"][0].lower()+f["evitar"][1:],emocoes_evitar=velha.get(q,{}).get("emocoes_evitar",[])); T[q]=(n,v)
json.dump(E,open(B+"elenco.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=2); json.dump({q:dict(tomada=n,**v) for q,(n,v) in T.items()},open(D+"achados/rodada-9/ferramentas/matrizes-medidas.json","w",encoding="utf8"),ensure_ascii=False,indent=0)
for q,(n,v) in T.items(): print(f"{q:24}{n:28} sem {v['sem']:.2f} igual {v['igual']:.2f} tom {v['tom']} var {v['var']} ritmo {v['ritmo']} idade {v['idade']}")
