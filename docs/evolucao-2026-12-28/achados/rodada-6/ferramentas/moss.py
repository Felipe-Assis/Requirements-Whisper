import sys,os,time; T="X:/dev-tmp/requirements-whisper/evolucao-r6-20261229/"; sys.path.insert(0,T)
os.environ["HF_HOME"]="X:/audio-local/cache/huggingface"; os.environ["HF_HUB_OFFLINE"]="1"
import torch,soundfile as sf; from direcao import *; from transformers import AutoModel,AutoProcessor
from transformers.processing_utils import ProcessorMixin as PM
_o=PM.__init__
def _i(s,*a,**k):
    for x in("revision","code_revision","token","cache_dir"): k.pop(x,None)
    _o(s,*a,**k)
PM.__init__=_i
# revisões fixas: o código remoto destas foi lido antes de rodar
from huggingface_hub import snapshot_download as sd
N=sd("OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5",revision="d6c6076c164060c822fbc6ef9fce409cb5f99cc6"); K=sd("OpenMOSS-Team/MOSS-Audio-Tokenizer-v2",revision="f6e20e543b33d2c252a7ef71bdf8aa71e5ff9169")
torch.backends.cuda.enable_cudnn_sdp(False)
p=AutoProcessor.from_pretrained(N,trust_remote_code=True,codec_path=K); p.audio_tokenizer=p.audio_tokenizer.to("cuda")
m=AutoModel.from_pretrained(N,trust_remote_code=True,attn_implementation="sdpa",dtype=torch.bfloat16).to("cuda").eval(); print("GB",torch.cuda.memory_allocated()/1e9,flush=True)
for k,ij,fs in F:
    r,_=ref(k); t="".join(f[0]+(f"[pause {f[1]:.1f}s]" if i<len(fs)-1 else "") for i,f in enumerate(fs))
    for s in (7,21,42):
        a=f"{T}voz/mo-{k}-{s}.wav"
        if os.path.exists(a): continue
        torch.manual_seed(s); t0=time.time(); b=p([[p.build_user_message(text=t,reference=[r],language="Portuguese")]],mode="generation")
        with torch.no_grad(): o=m.generate(input_ids=b["input_ids"].to("cuda"),attention_mask=b["attention_mask"].to("cuda"),max_new_tokens=400,do_sample=True,audio_temperature=1.7,audio_top_p=.8,audio_top_k=25,audio_repetition_penalty=1.0)
        for x in p.decode(o):
            if x is None: print(a,"vazio"); continue
            w=x.audio_codes_list[0].float().cpu().numpy(); sf.write(a,w.T if w.ndim>1 else w,p.model_config.sampling_rate); print(os.path.basename(a),round(w.shape[-1]/p.model_config.sampling_rate,1),round(time.time()-t0,1),flush=True)
