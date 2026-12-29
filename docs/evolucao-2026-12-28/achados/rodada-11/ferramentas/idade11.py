# Idade estimada da voz e semelhança entre arquivos (o primeiro grupo contra o elenco). CPU, da raiz. uso: idade11.py <arquivo> ... [--contra pessoa,pessoa]
import sys,json,glob,os; os.environ.update(CUDA_VISIBLE_DEVICES="",HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); sys.path.insert(0,"docs/vozes")
import torch,numpy as np,librosa,mede; from torch import nn; from safetensors.torch import load_file; from transformers import Wav2Vec2Config,Wav2Vec2Model
class Idade(nn.Module):
    def __init__(s,d):
        super().__init__(); c=Wav2Vec2Config.from_pretrained(d); s.wav2vec2=Wav2Vec2Model(c); h=c.hidden_size; f=lambda n:nn.ModuleDict(dict(dense=nn.Linear(h,h),out_proj=nn.Linear(h,n))); s.age=f(1); s.gender=f(3)
    def forward(s,x): h=s.wav2vec2(x)[0].mean(1); return s.age["out_proj"](torch.tanh(s.age["dense"](h)))
A=sys.argv[1:]; K=A[A.index("--contra")+1].split(",") if "--contra" in A else []; A=A[:A.index("--contra")] if K else A
d=glob.glob("X:/audio-local/cache/huggingface/hub/models--audeering--*age*/snapshots/*/")[0]; m=Idade(d); st=load_file(d+"model.safetensors"); m.load_state_dict({k.replace("weight_g","parametrizations.weight.original0").replace("weight_v","parametrizations.weight.original1"):x for k,x in st.items()},strict=False); m.eval(); torch.set_num_threads(6)
E=json.load(open("docs/vozes/elenco.json",encoding="utf8")); v=mede.codificador(E["caminhos"],E["medidor"]); V={q:v(librosa.load("docs/vozes/"+E["vozes"][q]["matriz"],sr=16000)[0]) for q in K}
for a in A:
    y=mede.le_para_medir(a); z=y[:16000*8]
    with torch.no_grad(): i=round(float(m(torch.tensor((z-z.mean())/np.sqrt(z.var()+1e-7),dtype=torch.float32)[None]))*100)
    e=v(y); print(os.path.basename(a),"idade",i,{q:round(float(mede.semelhanca(e,V[q])),2) for q in K})
