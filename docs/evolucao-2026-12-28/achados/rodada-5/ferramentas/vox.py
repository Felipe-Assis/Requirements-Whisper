# VoxCPM2. stdin: json por linha {id,texto,arq,ref?,desc?,ref_text?}
import sys,os,json,time,torch,soundfile as sf
os.environ["HF_HOME"]="X:/audio-local/cache/huggingface"
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False)
for l in sys.stdin:
    a=json.loads(l); torch.manual_seed(a.get("seed",7)); t=time.time(); k={}
    if a.get("ref"): k["reference_wav_path"]=a["ref"]
    x=("("+a["desc"]+")" if a.get("desc") else "")+a["texto"]
    w=m.generate(text=x,cfg_value=a.get("cfg",2.0),inference_timesteps=10,**k); sf.write(a["arq"],w,m.tts_model.sample_rate)
    print(a["id"],round(len(w)/m.tts_model.sample_rate,1),"s em",round(time.time()-t,1),flush=True)
