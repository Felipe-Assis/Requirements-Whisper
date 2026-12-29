import sys,os,json; T="X:/dev-tmp/requirements-whisper/evolucao-r6-20261229/"; sys.path.insert(0,T)
os.environ["HF_HOME"]="X:/audio-local/cache/huggingface"; os.environ["HF_HUB_OFFLINE"]="1"
import torch,soundfile as sf; from direcao import *; from voxcpm import VoxCPM
M=json.load(open(T+"medidas.json",encoding="utf8")); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate; X={k:" ".join(f[0] for f in fs) for k,_,fs in F}
def g(n,s,**k):
    torch.manual_seed(s); w=m.generate(text=X[n.split("-")[1]],cfg_value=2.0,inference_timesteps=12,**k); sf.write(f"{T}voz/{n}-{s}.wav",w,sr); print(n,s,round(len(w)/sr,1),flush=True)
k="07_st_ceo"; r,rt=ref(k)
for s in (101,102,103,104,105,106): g("hf-"+k,s,prompt_wav_path=r,prompt_text=rt,reference_wav_path=r)
for k in ("01_doutora_2","07_st_ceo"):
    r,rt=ref(k); G=sorted([(v["igual"],v["tom"],n) for n,v in M.items() if n.startswith(f"in-{k}-") or n.startswith(f"hi-{k}-") and 0],reverse=True)[:2]; print(k,G,flush=True)
    for j,(q,_,n) in enumerate(G):
        for s in (201+10*j,202+10*j,203+10*j): g("at-"+k,s,prompt_wav_path=M[n]["arq"],prompt_text=X[k],reference_wav_path=r)
