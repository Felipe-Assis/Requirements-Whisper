# Gera falas no Higgs Audio v3 a partir de uma fila. uso: hig8.py <fila.json> <pasta de saída> [tentativas]
# fila: [{"id","ref":arquivo de áudio,"rt":texto da referência,"t":texto com marcas}]. Modelo carregado uma vez; arquivo que já existe é pulado. Rodar da raiz, com o Python do MOSS-TTS.
import sys,os,time,json
os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1")
import torch,soundfile as sf
from transformers import AutoModelForCausalLM,AutoTokenizer
from huggingface_hub import snapshot_download as sd
Q=json.load(open(sys.argv[1],encoding="utf8")); O=sys.argv[2].rstrip("/")+"/"; K=int(sys.argv[3]) if len(sys.argv)>3 else 6; os.makedirs(O,exist_ok=True)
N=sd("multimodalart/higgs-audio-v3-tts-4b-transformers",revision="30f01593ee6a12efa586c92455afe4b76e45095d")
tk=AutoTokenizer.from_pretrained(N); m=AutoModelForCausalLM.from_pretrained(N,trust_remote_code=True,dtype=torch.bfloat16).to("cuda").eval(); Z=sys.modules[type(m).__module__]; R={}
def refer(a):
    if a not in R: w,sr=sf.read(a,dtype="float32",always_2d=True); R[a]=Z.apply_delay_pattern(m._encode_reference(torch.from_numpy(w.mean(1)[None].copy()),sr).cpu())
    return R[a]
@torch.inference_mode()
def lote(texto,ref,rt,B,seed,mx):
    torch.manual_seed(seed); D=refer(ref); ids=m._build_prompt_ids(tk,texto,num_ref_tokens=D.shape[0],reference_text=rt)
    e=m._prefill_embeds(ids,D).expand(B,-1,-1); o=m.model(inputs_embeds=e,use_cache=True); pos=e.shape[1]; n=m.num_codebooks; S=[Z._SamplerState(num_codebooks=n) for _ in range(B)]; r=[[] for _ in range(B)]; ult=[None]*B
    for _ in range(mx):
        L=m.audio_head(o.last_hidden_state[:,-1,:]).to(torch.float32)
        for b in range(B):
            if S[b].generation_done: continue
            c=Z._sampler_step(L[b],S[b],temperature=.8,top_p=None,top_k=50)
            if not S[b].generation_done: r[b].append(c); ult[b]=c
        if all(x.generation_done for x in S): break
        x=m.audio_embedding(torch.stack(ult)).unsqueeze(1).to(e.dtype); o=m.model(inputs_embeds=x,past_key_values=o.past_key_values,use_cache=True,cache_position=torch.tensor([pos],device=e.device)); pos+=1
    return [m._decode_codes(Z.reverse_delay_pattern(torch.stack(q).cpu())) if S[b].generation_done and len(q)>n else None for b,q in enumerate(r)]
for x in Q:
    if os.path.exists(f"{O}{x['id']}-0.wav"): continue
    t=time.time(); A=lote(x["t"],x["ref"],x["rt"],K,x.get("seed",7),x.get("max",420))
    for n,a in enumerate(A):
        if a is not None: sf.write(f"{O}{x['id']}-{n}.wav",a.numpy(),m.config.sample_rate)
    print(x["id"],[round(len(a)/m.config.sample_rate,1) if a is not None else "sem fim" for a in A],round(time.time()-t,1),"s",flush=True)
