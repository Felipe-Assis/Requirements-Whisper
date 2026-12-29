# Voz da avó desenhada por texto no VoxCPM2 (não imita ninguém). três desenhos × 2 tentativas
import os,sys,torch,soundfile as sf; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); from voxcpm import VoxCPM
T="X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/"; m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
X="Alô? Ó, você que entende de computador! A farmácia me cobrou o remédio duas vezes. Fui lá reclamar, e o moço falou que foi o sistema."
Q=dict(a="Elderly Brazilian woman, about 78 years old, warm slightly raspy voice, lively and bossy, Rio de Janeiro accent, talking on the phone, natural conversation",b="Old Brazilian grandmother in her late seventies, thin aged voice, funny and curious, quick everyday speech, Brazilian Portuguese from Rio de Janeiro",c="Brazilian grandmother, 80 years old, deep husky aged voice, no-nonsense and amused, unhurried but fluent, Brazilian Portuguese")
for k,q in Q.items():
    for s in(7,21): torch.manual_seed(s); w=m.generate(text=f"({q}){X}",cfg_value=2.0,inference_timesteps=12); sf.write(f"{T}voz/vv-{k}-{s}.wav",w,sr); print(k,s,round(len(w)/sr,1),flush=True)
