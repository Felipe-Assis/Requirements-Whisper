# Mede as vozes desenhadas: tom, melodia, final, idade estimada e a semelhança com quem divide cena. CPU, Python do chatterbox, da raiz. uso: novas10.py <pasta> <saida.json>
import sys,json,glob,os,re; os.environ.update(CUDA_VISIBLE_DEVICES="",HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); sys.path[:0]=["docs/vozes","docs/evolucao-2026-12-28/achados/rodada-10/ferramentas"]
from concurrent.futures import ProcessPoolExecutor
import mede; from desenha10 import Q; from gera import entonacao
def um(a):
    n=os.path.basename(a)[:-4]; t=Q[n.rsplit("-",2)[0]][0]; return n,mede.medir_tom(mede.le_para_medir(a),{"texto":t,"trechos":[["n","",t]]})
PERTO={"copa_renato":["copa_danilo","copa_tomas","favor_bento"],"copa_danilo":["copa_renato","copa_tomas","favor_bento"],"favor_bento":["copa_danilo","npc_roommate","favor_guto"],"npc_roommate":["favor_guto","favor_bento","st_mobile"],"developer_coding":["developer_security","developer_test","developer_management","developer_project"],"developer_management":["developer_coding","developer_ai","developer_test"]}
if __name__=="__main__":
    import torch,numpy as np,librosa; from torch import nn; from safetensors.torch import load_file; from transformers import Wav2Vec2Config,Wav2Vec2Model
    A=sorted(glob.glob(sys.argv[1]+"/*.wav"))
    with ProcessPoolExecutor(8) as p: M=dict(p.map(um,A,chunksize=2))
    E=json.load(open("docs/vozes/elenco.json",encoding="utf8")); v=mede.codificador(E["caminhos"],E["medidor"]); V={q:v(librosa.load("docs/vozes/"+x["matriz"],sr=16000)[0]) for q,x in E["vozes"].items() if q in sum(PERTO.values(),[])}
    class Idade(nn.Module):
        def __init__(s,d):
            super().__init__(); c=Wav2Vec2Config.from_pretrained(d); s.wav2vec2=Wav2Vec2Model(c); h=c.hidden_size; f=lambda n:nn.ModuleDict(dict(dense=nn.Linear(h,h),out_proj=nn.Linear(h,n))); s.age=f(1); s.gender=f(3)
        def forward(s,x): h=s.wav2vec2(x)[0].mean(1); return s.age["out_proj"](torch.tanh(s.age["dense"](h)))
    d=glob.glob("X:/audio-local/cache/huggingface/hub/models--audeering--*/snapshots/*/")[0]; m=Idade(d); st=load_file(d+"model.safetensors"); st={k.replace("weight_g","parametrizations.weight.original0").replace("weight_v","parametrizations.weight.original1"):x for k,x in st.items()}; m.load_state_dict(st,strict=False); m.eval(); torch.set_num_threads(8)
    for a in A:
        n=os.path.basename(a)[:-4]; q=n.rsplit("-",2)[0]; y=mede.le_para_medir(a); e=v(y); M[n]["perto"]={k:mede.semelhanca(e,V[k]) for k in PERTO[q]}; M[n]["ent"]=entonacao(M[n]["finais"]); y=y[:16000*8]
        with torch.no_grad(): M[n]["idade"]=round(float(m(torch.tensor((y-y.mean())/np.sqrt(y.var()+1e-7),dtype=torch.float32)[None]))*100)
    json.dump(M,open(sys.argv[2],"w"),ensure_ascii=False)
    for n,x in M.items(): print(n,"tom",x["tom"],"var",x["var"],"ent",x["ent"],"ritmo",x["ritmo"],"idade",x["idade"],"dur",round(x["dur"],1),"perto",max(x["perto"].values()))
