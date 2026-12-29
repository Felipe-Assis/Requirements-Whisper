import sys,json,glob,torch,librosa,torch.nn.functional as F
sys.path.insert(0,"X:/audio-local/repos/chatterbox/src")
from safetensors.torch import load_file
from chatterbox.models.voice_encoder import VoiceEncoder
b=glob.glob("X:/audio-local/cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*")[0]; v=VoiceEncoder()
s=glob.glob(b+"/ve.safetensors"); v.load_state_dict(load_file(s[0]) if s else torch.load(b+"/ve.pt",weights_only=True)); v.eval()
e=lambda p:torch.tensor(v.embeds_from_wavs([librosa.load(p,sr=16000)[0]],sample_rate=16000)).mean(0)
C={}
for l in sys.stdin:
    a=json.loads(l); r=C.setdefault(a["ref"],e(a["ref"])); print(a["id"],round(float(F.cosine_similarity(r,e(a["arq"]),dim=0)),3))
