# Compara a matriz de cada pessoa com as de quem divide cena com ela e grava pares9.json. Acima de 0,85 as vozes se confundem. Rodar da raiz, Python do chatterbox, CPU.
import os,json,glob,itertools; os.environ["CUDA_VISIBLE_DEVICES"]="-1"
import numpy as np,librosa; from safetensors.torch import load_file; from chatterbox.models.voice_encoder import VoiceEncoder
D="docs/evolucao-2026-12-28/"; B=D+"vozes/blueprint/"; E=json.load(open(B+"elenco.json",encoding="utf8"))["vozes"]; F=json.load(open(D+"achados/rodada-9/fichas-de-voz.json",encoding="utf8"))["fichas"]
ve=VoiceEncoder(); ve.load_state_dict(load_file(glob.glob("X:/audio-local/cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/ve.safetensors")[0])); ve.eval(); V={}
for q,v in E.items(): e=ve.embeds_from_wavs([librosa.load(B+v["matriz"],sr=16000)[0]],sample_rate=16000,as_spk=True); V[q]=e/np.linalg.norm(e)
junto=lambda a,b: any(c["id"]==b for c in F.get(a,{}).get("conversa_com",[])) or any(c["id"]==a for c in F.get(b,{}).get("conversa_com",[]))
P=sorted(((round(float(V[a]@V[b]),3),a,b,junto(a,b)) for a,b in itertools.combinations(V,2)),reverse=True)
json.dump([dict(sem=s,a=a,b=b,dividem_cena=j) for s,a,b,j in P if s>=.8],open(D+"achados/rodada-9/ferramentas/pares9.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=0)
print("dividem cena, 0,80 ou mais:"); [print(" ",s,a,b) for s,a,b,j in P if j and s>=.8]; print("não dividem, 0,88 ou mais:"); [print(" ",s,a,b) for s,a,b,j in P if not j and s>=.88]
