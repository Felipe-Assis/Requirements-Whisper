# Semelhança entre vozes, tom e brilho. uso: semelhanca.py <audio> <audio> ... Python do chatterbox.
import sys,glob,numpy as np,librosa,torch
from chatterbox.models.voice_encoder import VoiceEncoder
from huggingface_hub import snapshot_download
import os; os.environ["HF_HUB_OFFLINE"]="1"
from safetensors.torch import load_file
d=glob.glob("X:/audio-local/cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/ve.safetensors")[0]
ve=VoiceEncoder(); ve.load_state_dict(load_file(d)); ve.eval()
A=sys.argv[1:]; E=[]
for a in A:
    y,_=librosa.load(a,sr=16000); e=ve.embeds_from_wavs([y],sample_rate=16000,as_spk=True); E.append(e/np.linalg.norm(e))
    f,_,_=librosa.pyin(y,fmin=80,fmax=450,sr=16000,hop_length=320); f=f[~np.isnan(f)]; c=librosa.feature.spectral_centroid(y=y,sr=16000)[0]; r=librosa.feature.rms(y=y)[0]; n=min(len(c),len(r)); print(a.split("/")[-2]+"/"+a.split("/")[-1],"tom",round(float(np.median(f))),"Hz brilho",round(float(np.average(c[:n],weights=r[:n]))))
print(np.round(np.array([[float(x@y) for y in E] for x in E]),2))
