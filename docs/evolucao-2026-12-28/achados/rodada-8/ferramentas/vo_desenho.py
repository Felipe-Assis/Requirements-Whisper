# Cria candidatas a voz da Vó por descrição escrita (não imita ninguém). uso: vo_desenho.py <vox|qwen> <saida>. Pythons: VoxCPM/.venv ou Qwen3-TTS/.venv
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); import torch,soundfile as sf
O=sys.argv[2].rstrip("/")+"/"; os.makedirs(O,exist_ok=True)
X="Oi, meu amor, é a vó. Ó, eu fui lá ver o mamoeiro, aquele que o vento quebrou, e não é que ele deu folha nova? Eu nem acreditei. Bom, depois você me liga, tá? Um beijo."
BASE=dict(
a="An 82-year-old Brazilian great-grandmother. Frail, thin, raspy elderly voice with grainy texture and subtle breathy tremor. Slow, warm, amused. Speaks Brazilian Portuguese.",
b="Very old woman, 85 years old, low-pitched hoarse aged voice, creaky and shaky, short of breath, talking close to the phone, affectionate and bossy. Brazilian Portuguese.",
c="Elderly lady in her eighties, trembling high thin voice, wavering pitch, dry throat, slow uneven rhythm with small hesitations, cheerful. Brazilian Portuguese.",
d="A quiet raspy, elderly woman of a low-pitched voice with a distinct, grainy texture and subtle breathy tremors. Slow speech.")
PT=dict(
e="Senhora brasileira de 83 anos, voz bem idosa, rouca, fraca e trêmula, com ar na voz, fala devagar, com carinho e graça, gravando um áudio de celular.",
f="Velhinha brasileira de 85 anos, voz grave, rouca e gasta pela idade, falhando um pouco no fim das frases, ritmo lento, mandona e divertida.")
Q={**BASE,**PT}
if sys.argv[1]=="vox":
    from voxcpm import VoxCPM; m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    for k,q in Q.items():
        for s in range(1,6):
            t=time.time(); torch.manual_seed(s); w=m.generate(text=f"({q}){X}",cfg_value=2.0,inference_timesteps=10); sf.write(f"{O}vox-{k}-{s}.wav",w,sr); print(k,s,round(len(w)/sr,1),round(time.time()-t,1),flush=True)
else:
    from qwen_tts import Qwen3TTSModel; m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cuda:0",dtype=torch.bfloat16)
    for k,q in Q.items():
        t=time.time(); torch.manual_seed(3); w,sr=m.generate_voice_design(text=[X]*5,language=["Portuguese"]*5,instruct=[q]*5)
        for s,y in enumerate(w,1): sf.write(f"{O}qwen-{k}-{s}.wav",y,sr)
        print(k,[round(len(y)/sr,1) for y in w],round(time.time()-t,1),flush=True)
