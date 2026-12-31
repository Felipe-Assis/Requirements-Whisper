"""As quatro mensagens de voz da Claire, no Maya1: seis tomadas por fala, com sementes fixas.

Receita guardada de 31/12/2026. Precisa do modelo, do SNAC e das dependências nos caminhos abaixo.
A leva 1 usou os textos sem "a" no nome; a leva 2, os outros. As escolhidas estão em quem-fala.md.
"""
import os,sys; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); sys.path.append("X:/dev-tmp/requirements-whisper/maya1/deps")
import torch,soundfile as sf
from transformers import AutoModelForCausalLM,AutoTokenizer; from snac import SNAC
S=sys.argv[1].rstrip("/")+"/"; os.makedirs(S,exist_ok=True); OFF=128266
m=AutoModelForCausalLM.from_pretrained("maya-research/maya1",revision="b1b9b38ca9decbfcfd6c98ea93dd502bfd0f9572",dtype=torch.bfloat16).to("cuda").eval()
tk=AutoTokenizer.from_pretrained("maya-research/maya1",revision="b1b9b38ca9decbfcfd6c98ea93dd502bfd0f9572"); sn=SNAC.from_pretrained(__import__('glob').glob('X:/audio-local/cache/huggingface/hub/models--hubertsiuzdak--snac_24khz/snapshots/*')[0]).eval().to("cuda")
CLAIRE="Realistic female voice in the 20s age with Canadian English accent. Medium pitch, warm friendly timbre, relaxed conversational pacing, exchange student leaving a voice message to a friend."
TEXTOS={
 "1a":"Oi, Bia! Aqui é a Claire, do quarto de cima. Eu baixêi o aplicativo dos gastos. Aquele que você me mostrou.",
 "2":"Mas tem um botão que eu não entendi. <sigh> Ele fala: lançar gasto. Eu procurei no dicionário. Lançar é jogar longe!",
 "3a":"Eu não quero jogar o meu dinyêiro longe, Bia. <chuckle> Eu quero guardar!",
 "4":"<excited> Ah! Hoje tem bolo aqui em casa. Traz café?"}
SEMENTE={"2":70,"4":70}  # as outras duas saíram da leva 2, com 170
F=[(n,CLAIRE,t) for n,t in TEXTOS.items()]
for n,d,t in F:
    ids=torch.tensor([[128259,tk.bos_token_id,*tk(f'<description="{d}"> {t}',add_special_tokens=False)["input_ids"],128009,128260,128261,128257]],device="cuda")
    for i in range(6):
        torch.manual_seed(SEMENTE.get(n,170)+i)
        with torch.inference_mode(): o=m.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=1600,min_new_tokens=28,temperature=.4,top_p=.9,repetition_penalty=1.1,do_sample=True,eos_token_id=128258,pad_token_id=128263)
        c=[x for x in o[0,ids.shape[1]:].tolist() if OFF<=x<=156937]; q=len(c)//7
        if not q: print(n,i,"sem áudio"); continue
        g=[[(x-OFF)%4096 for x in c[k*7:k*7+7]] for k in range(q)]
        cod=[torch.tensor([[v for s in g for v in [s[j] for j in js]]],device="cuda") for js in ((0,),(1,4),(2,3,5,6))]
        with torch.inference_mode(): w=sn.decoder(sn.quantizer.from_codes(cod))[0,0].float().cpu().numpy()[2048:]
        sf.write(f"{S}{n}-{i}.wav",w,24000); print(n,i,round(len(w)/24000,1),"s",flush=True)
