# Voz alternativa para a Dra. Michelle, criada por descrição (não imita ninguém), mais grave e madura que a da Dra. Nathalia. Python do VoxCPM. uso: michelle_desenho.py <saida>
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); import torch,soundfile as sf; from voxcpm import VoxCPM
O=sys.argv[1].rstrip("/")+"/"; os.makedirs(O,exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
X="Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando!"
Q=dict(p="Brazilian woman doctor, about 50 years old, low-pitched contralto voice, dark warm timbre, composed and firm, slightly annoyed, natural conversation, Brazilian Portuguese",
q="Mulher brasileira de 52 anos, médica experiente, voz grave e encorpada, firme e calma, um pouco contrariada, conversa natural")
for k,q in Q.items():
    for s in range(1,6): t=time.time(); torch.manual_seed(s); w=m.generate(text=f"({q}){X}",cfg_value=2.0,inference_timesteps=10); sf.write(f"{O}{k}-{s}.wav",w,sr); print(k,s,round(len(w)/sr,1),round(time.time()-t,1),flush=True)
