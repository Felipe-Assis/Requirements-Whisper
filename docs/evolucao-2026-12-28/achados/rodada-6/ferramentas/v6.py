# VoxCPM2: variantes. uso: v6.py etapa   etapa: hf | fr | at
import sys,os,json,time,glob; T="X:/dev-tmp/requirements-whisper/evolucao-r6-20261229/"; sys.path.insert(0,T)
os.environ["HF_HOME"]="X:/audio-local/cache/huggingface"; os.environ["HF_HUB_OFFLINE"]="1"
import torch,soundfile as sf; from direcao import *; from voxcpm import VoxCPM
et=sys.argv[1]; m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate; O=T+"voz/"; esc=json.load(open(T+"escolha_fr.json")) if et=="at" else {}
def g(arq,texto,seed,**k):
    if os.path.exists(arq): return
    torch.manual_seed(seed); t=time.time(); w=m.generate(text=texto,cfg_value=k.pop("cfg",2.0),inference_timesteps=k.pop("passos",12),**k); sf.write(arq,w,sr); print(os.path.basename(arq),round(len(w)/sr,1),round(time.time()-t,1),flush=True)
for k,ij,fs in F:
    r,rt=ref(k); todo=" ".join(f[0] for f in fs)
    if et=="hf":
        for s in (7,21,42): g(f"{O}hf-{k}-{s}.wav",todo,s,prompt_wav_path=r,prompt_text=rt,reference_wav_path=r)
    if et=="fr":
        for s in (7,21,42):
            if s!=42: g(f"{O}in-{k}-{s}.wav","("+B+", "+"; then ".join(f[2] for f in fs)+")"+todo,s,reference_wav_path=r)
            for i,f in enumerate(fs): g(f"{O}fr-{k}_{i}-{s}.wav","("+B+", "+f[2]+")"+f[0],s,reference_wav_path=r)
    if et=="at":  # a melhor tomada interpretada da própria pessoa vira a referência com transcrição
        p=esc[k]
        for s in (7,21,42): g(f"{O}at-{k}-{s}.wav",todo,s,prompt_wav_path=p["arq"],prompt_text=p["texto"],reference_wav_path=r)
