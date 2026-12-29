# Vozes novas para o Joseph, por descrição, no VoxCPM2 (não imita ninguém). uso: desenha11.py <pasta>. Python do VoxCPM. A semente vai no nome.
# Voto da rodada 10: "Não gostei da voz do Joseph". Voto da rodada 9: "mais seria e autoritaria, parece muito passivo".
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1")
BR=", natural conversation at work, Brazilian Portuguese"
X="Para tudo! Ninguém mexe nesse código até a gente entender o que aconteceu. Quem rodou isso ontem? Anota a hora, guarda o registro e me mostra. Depois a gente conversa."
# No desenho, Joseph tem uns 55 anos, barba grisalha e braços cruzados. As rodadas 9 e 10 pediram 38 a 40 anos, e a voz não servia.
D=["Brazilian man, 56 years old, very deep bass voice, low pitch, chest resonance, stern veteran engineer, commanding, firm endings"+BR,
   "Brazilian man, 54 years old, low baritone voice, dry and serious, strict veteran, energetic and direct, gives orders"+BR,
   "Brazilian man, 58 years old, deep gravelly voice, low pitch, impatient, authoritative, speaks loud and clear"+BR,
   "Homem brasileiro de 55 anos, voz de baixo, bem grave e encorpada, sério, autoritário, seguro, fala firme e com energia"]
if __name__=="__main__":
    import torch,soundfile as sf; from voxcpm import VoxCPM
    O=sys.argv[1].rstrip("/")+"/"; os.makedirs(O,exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    for k,d in enumerate(D):
        for s in range(1,7):
            a=f"{O}joseph-{k}-{s}.wav"
            if os.path.exists(a): continue
            t=time.time(); torch.manual_seed(s); w=m.generate(text=f"({d}){X}",cfg_value=2.0,inference_timesteps=10); sf.write(a,w,sr); print(k,s,round(len(w)/sr,1),round(time.time()-t,1),flush=True)
