# Diz o texto da Vó no VoxCPM2 a partir das vozes criadas em vo_desenho.py. uso: vo_fala.py <saida> <c=arquivo.wav> ... Python do VoxCPM.
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); import torch,soundfile as sf; from voxcpm import VoxCPM
O=sys.argv[1].rstrip("/")+"/"; os.makedirs(O,exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
D="Elderly woman in her eighties, raspy, slight breathy tremor, warm, lively intonation, natural phone conversation"
T=dict(w="Oi, é a vó. Tô aqui no quintal. Sabe o mamoeiro que o vento quebrou? Soltou folha! Uma só. Não, duas, tem outra aqui atrás! Bom, vou entrar que tá ventando. Um beijo.",
x="Alô? Oi, sou eu. Deixa eu te perguntar uma coisa, você que entende disso. A farmácia me cobrou o remédio duas vezes! Eu voltei lá e o moço falou que foi o sistema. É nesse que você mexe?")
for a in sys.argv[2:]:
    c,r=a.split("=",1)
    for k,t in T.items():
        for s in range(3):
            z=time.time(); torch.manual_seed(s+11); w=m.generate(text=f"({D}){t}",reference_wav_path=r,cfg_value=2.0,inference_timesteps=10); sf.write(f"{O}{k}{c}V-{s}.wav",w,sr); print(k,c,s,round(len(w)/sr,1),round(time.time()-z,1),flush=True)
