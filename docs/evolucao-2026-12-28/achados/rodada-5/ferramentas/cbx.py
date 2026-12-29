# Chatterbox pt-BR. stdin: json por linha {id,texto,ref,exag,cfg,temp,seed}
import sys,os,json,glob,torch,time,soundfile as sf
os.environ["HF_HOME"]="X:/audio-local/cache/huggingface"; sys.path.insert(0,"X:/audio-local/repos/chatterbox/src")
from pathlib import Path
from safetensors.torch import load_file
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C,T3,T3Config,S3Gen,MTLTokenizer,VoiceEncoder
H="X:/audio-local/cache/huggingface/hub/"; br=Path(glob.glob(H+"models--ResembleAI--Chatterbox-Multilingual-pt-br/snapshots/*")[0]); ba=Path(glob.glob(H+"models--ResembleAI--chatterbox/snapshots/*")[0])
ve=VoiceEncoder(); p=ba/"ve.safetensors"; ve.load_state_dict(load_file(p) if p.exists() else torch.load(ba/"ve.pt",weights_only=True)); ve.cuda().eval()
t3=T3(T3Config.multilingual()); t3.load_state_dict(load_file(br/"t3_pt_br.safetensors")); t3.cuda().eval()
g=S3Gen(); print(g.load_state_dict(load_file(br/"s3gen_v3.safetensors"),strict=False),file=sys.stderr); g.cuda().eval()
m=C(t3,g,ve,MTLTokenizer(str(br/"grapheme_mtl_merged_expanded_v1.json")),"cuda")
for l in sys.stdin:
    a=json.loads(l); torch.manual_seed(a.get("seed",7)); t=time.time()
    w=m.generate(a["texto"],"pt",audio_prompt_path=a["ref"],exaggeration=a.get("exag",.5),cfg_weight=a.get("cfg",.5),temperature=a.get("temp",.8))
    sf.write(a["arq"],w[0].cpu().numpy(),m.sr); print(a["id"],round(w.shape[-1]/m.sr,1),"s em",round(time.time()-t,1),flush=True)
