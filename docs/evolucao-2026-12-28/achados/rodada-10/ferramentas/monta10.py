# Põe no elenco as matrizes escolhidas na rodada 10. Rodar da raiz, Python do chatterbox. Uma vez só: confere pelo registro para não aplicar duas vezes.
# uso: monta10.py <fila mz.json> <pasta das tomadas> <medidas.json> pessoa[=id da fila]:tomada ...      ex.: copa_renato=copa_renato.a:3
import json,sys,hashlib,numpy as np,soundfile as sf,librosa,pyloudnorm as pl
sys.path.insert(0,"docs/evolucao-2026-12-28/achados/rodada-10/ferramentas"); from desenha10 import Q as DQ
B="docs/vozes/"; le=lambda a:json.load(open(a,encoding="utf8")); FI={q["id"]:q for q in le(sys.argv[1])["falas"]}; O=sys.argv[2].rstrip("/")+"/"; M=le(sys.argv[3]); E=le(B+"elenco.json"); V=E["vozes"]; FX=le(B+"fichas.json")["fichas"]
if "doutora_1_b" in V:                                      # Michelle: a voz de médica escolhida na R9 passa a ser a oficial
    velha=dict(V["doutora_1"],nome="Dra. Michelle (anterior)"); V["doutora_1"]=dict(V["doutora_1_b"],nome="Dra. Michelle"); del V["doutora_1_b"]
    import os; os.replace(B+"matrizes/doutora_1.flac",B+"matrizes/doutora_1_anterior.flac"); os.replace(B+"matrizes/doutora_1_b.flac",B+"matrizes/doutora_1.flac"); V["doutora_1"]["matriz"]="matrizes/doutora_1.flac"; E.setdefault("guardadas",{})["doutora_1_anterior"]=dict(velha,matriz="matrizes/doutora_1_anterior.flac")
for a in sys.argv[4:]:
    p,k=a.split(":"); q,_,i=p.partition("="); i=i or q; f=FI["mz_"+i]; n=f"mz_{i}-{k}"; m=M[n]
    y,sr=sf.read(O+n+".wav",always_2d=True); y=y.mean(1); c=librosa.effects.trim(y,top_db=50)[1]; y=y[max(0,c[0]-int(.05*sr)):c[1]+int(.12*sr)]; y=pl.normalize.loudness(y,pl.Meter(sr).integrated_loudness(y),-20.); y*=min(1,.98/np.abs(y).max())
    arq=f"{B}matrizes/{q}.flac"; antes=V[q]; o={k:x for k,x in antes["origem"].items() if k!="matriz"}; w=f["ref"].replace("\\","/").split("/")[-1][:-4]
    if w=="st_mobile_rapido": ref="a matriz da rodada 9 (commit 07ff3c8e) tocada 1,18 vez mais rápido, com acelera10.py"
    elif "/novas/" in f["ref"].replace("\\","/"):
        s=w.rsplit("-",2); o=dict(descricao=DQ[s[0]][1][int(s[1])],modelo="openbmb/VoxCPM2",semente=int(s[2]),registro=f"achados/rodada-10/ferramentas/desenha10.py, pessoa {s[0]}, descrição {s[1]}, semente {s[2]}; CFG 2.0, 10 passos."); ref=f"vozes/rodada-10/referencias/{w}.flac"
    else: ref="a matriz anterior desta pessoa, no commit 07ff3c8e, em docs/evolucao-2026-12-28/vozes/blueprint/matrizes/"+w+".flac"
    sf.write(arq,y,sr,subtype="PCM_24"); g=FX[q]["idade"]; an=g.get("anos") or round(sum(g["faixa"])/2)
    V[q]=dict(antes,sha256=hashlib.sha256(open(arq,"rb").read()).hexdigest(),texto_matriz=f["t"].split("|>")[-1],origem=dict(o,matriz=dict(motor="Higgs Audio v3",tomada=n,semente=f["semente"],marcas=f["t"][:f["t"].rfind("|>")+2] if "|>" in f["t"] else "",referencia=ref,texto_da_referencia=f["rt"])),idade_aparente=an,tom_hz=[round(m["tom"]*.74),round(m["tom"]*1.42)],direcao=FX[q]["jeito_de_falar"]+" Evite: "+FX[q]["evitar"][0].lower()+FX[q]["evitar"][1:])
    print(q,n,"tom",m["tom"],V[q]["tom_hz"])
E["versao"]=2; json.dump(E,open(B+"elenco.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=2)
