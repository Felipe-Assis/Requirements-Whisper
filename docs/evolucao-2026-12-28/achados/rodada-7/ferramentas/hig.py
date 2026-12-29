# As tentativas de uma fala saem juntas, em lote (mesmo texto, sorteios diferentes).
# uso: hig.py <var> <quantas> <modo: neutra|viva> [ids]. neutra = referência aprovada do elenco; viva = tomada já escolhida da mesma pessoa, em vivas.json {quem:[wav,texto]}
import sys,os,time,json; T="X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/"; sys.path.insert(0,T)
os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1")
import torch,soundfile as sf; from falas7 import F,ref
from transformers import AutoModelForCausalLM,AutoTokenizer
from huggingface_hub import snapshot_download as sd
N=sd("multimodalart/higgs-audio-v3-tts-4b-transformers",revision="30f01593ee6a12efa586c92455afe4b76e45095d")
v,seeds,modo=sys.argv[1],int(sys.argv[2]),sys.argv[3]; ids=sys.argv[4].split(",") if len(sys.argv)>4 else None
VV=json.load(open(T+"vivas.json",encoding="utf8")) if modo=="viva" else {}
tk=AutoTokenizer.from_pretrained(N); m=AutoModelForCausalLM.from_pretrained(N,trust_remote_code=True,dtype=torch.bfloat16).to("cuda").eval()

Z=sys.modules[type(m).__module__]
@torch.inference_mode()
def lote(texto,w,sr,rt,B,seed,mx=420):
    torch.manual_seed(seed); D=Z.apply_delay_pattern(m._encode_reference(w,sr).cpu()); ids=m._build_prompt_ids(tk,texto,num_ref_tokens=D.shape[0],reference_text=rt)
    e=m._prefill_embeds(ids,D); e=e.expand(B,-1,-1); o=m.model(inputs_embeds=e,use_cache=True); pos=e.shape[1]; N=m.num_codebooks; S=[Z._SamplerState(num_codebooks=N) for _ in range(B)]; R=[[] for _ in range(B)]; ult=[None]*B
    for _ in range(mx):
        L=m.audio_head(o.last_hidden_state[:,-1,:]).to(torch.float32)
        for b in range(B):
            if S[b].generation_done: continue
            c=Z._sampler_step(L[b],S[b],temperature=.8,top_p=None,top_k=50)
            if not S[b].generation_done: R[b].append(c); ult[b]=c
        if all(x.generation_done for x in S): break
        x=m.audio_embedding(torch.stack(ult)).unsqueeze(1).to(e.dtype); o=m.model(inputs_embeds=x,past_key_values=o.past_key_values,use_cache=True,cache_position=torch.tensor([pos],device=e.device)); pos+=1
    return [m._decode_codes(Z.reverse_delay_pattern(torch.stack(r).cpu())) if S[b].generation_done else None for b,r in enumerate(R)]
for i,q,_,_,d in F:
    if ids and i not in ids or os.path.exists(f"{T}voz/{v}-{i}-0.wav"): continue
    r,rt=VV.get(q) or ref(q); w,sr=sf.read(r,dtype="float32",always_2d=True); t=time.time(); A=lote(d,torch.from_numpy(w.T.copy()),sr,rt,seeds,7)
    for n,a in enumerate(A):
        if a is not None: sf.write(f"{T}voz/{v}-{i}-{n}.wav",a.numpy(),m.config.sample_rate)
    print(v,i,[round(len(a)/m.config.sample_rate,1) if a is not None else "sem fim" for a in A],round(time.time()-t,1),"s",flush=True)
