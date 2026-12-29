# Voz de teste para o Jorge, criada por descrição (não imita ninguém), com a idade de quem está para se aposentar. Python do VoxCPM. uso: jorge_desenho.py <saida>
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); import torch,soundfile as sf; from voxcpm import VoxCPM
O=sys.argv[1].rstrip("/")+"/"; os.makedirs(O,exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
X="Contei para eles, Neide. Março. Ficou todo mundo quieto, depois teve bolo. A senhora fica com quem, hein? O Kauã tem mão boa. Aperta tudo, mas tem mão boa."
D="Brazilian man in his late sixties, deep gravelly aged voice, dry humor, calm and unhurried, quiet and close to the microphone, natural conversation, Brazilian Portuguese"
for s in range(1,7): t=time.time(); torch.manual_seed(s); w=m.generate(text=f"({D}){X}",cfg_value=2.0,inference_timesteps=10); sf.write(f"{O}jo-{s}.wav",w,sr); print(s,round(len(w)/sr,1),round(time.time()-t,1),flush=True)
