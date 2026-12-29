# Higgs Audio v3 (pesquisa/nao comercial): direcao por marcas. saida hi-<k>-<seed>.wav
import sys,os,time; T="X:/dev-tmp/requirements-whisper/evolucao-r6-20261229/"; sys.path.insert(0,T)
os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1")
import torch,soundfile as sf,numpy as np; from direcao import F,ref
from transformers import AutoModelForCausalLM,AutoTokenizer
# revisões fixas: o código remoto destas foi lido antes de rodar
from huggingface_hub import snapshot_download as sd
N=sd("multimodalart/higgs-audio-v3-tts-4b-transformers",revision="30f01593ee6a12efa586c92455afe4b76e45095d"); e=lambda x:f"<|emotion:{x}|>"; p="<|prosody:pause|>"; P="<|prosody:long_pause|>"; X="<|prosody:expressive_high|>"
D={"01_doutora_2":f"{e('amusement')}Tenho uma bem fresca.{p} Semana passada, no meio do plantão, o sistema travou enquanto eu preenchia o histórico de saúde de um paciente.",
"02_doutora_2":f"{e('bitterness')}<|sfx:sigh|>Ah... Perdi tudo.{P} Tive que refazer a entrevista com ele, com a sala de espera cheia.{p} E nem dava para saber quais campos eram obrigatórios antes de salvar.",
"03_doutora_1":f"{e('contemplation')}O meu caso é outro.{p} Um dado de consumo saiu errado no relatório da diretoria, e ninguém conseguiu descobrir quem tinha mudado o registro,{p} nem quando.",
"05_st_ceo":f"{e('longing')}Eu quero que os estudantes voltem.{p} Que usem no segundo mês, no terceiro...",
"06_st_mentora":f"{e('contentment')}Então os dois querem a mesma coisa:{p} estudante que confia no total e volta a usar.",
"07_st_ceo":f"{e('contemplation')}Retenção.{P} É exatamente o que o fundo vai perguntar.",
"08_st_estudante":f"{e('surprise')}{X}Égua, eu achei que tinha perdido dinheiro.{p} Fui procurar como apagar e não achei. Desinstalei e fiquei três dias sem usar.",
"09_co_supervisora":f"{e('contemplation')}Isso é fila.{p} E é retrabalho.{P} Eu nunca tinha olhado por esse lado.",
"10_co_solicitante":f"{e('contentment')}Então se a pessoa vê o que foi feito, ela não liga.{p} E sua fila diminui.",
"11_co_supervisora":f"{e('determination')}Eu aceito descrição obrigatória se for curta.{p} E se tiver modelo pronto para os casos comuns: senha, VPN, notebook.",
"12_co_supervisora":f"{e('determination')}<|sfx:sigh|>Ah... Já conversei com quem estava aqui.{p} Ninguém sai por causa disso.{P} A meta era minha, e a regra não existia."}
tk=AutoTokenizer.from_pretrained(N); m=AutoModelForCausalLM.from_pretrained(N,trust_remote_code=True,dtype=torch.bfloat16).to("cuda").eval(); print("GB",round(torch.cuda.memory_allocated()/1e9,1),flush=True)
for k,_,_ in F:
    r,rt=ref(k); w,sr=sf.read(r,dtype="float32",always_2d=True); w=torch.from_numpy(w.T.copy())
    for s in (7,21,42):
        o=f"{T}voz/hi-{k}-{s}.wav"
        if os.path.exists(o): continue
        torch.manual_seed(s); t=time.time()
        with torch.inference_mode(): a=m.generate_speech(D[k],tk,reference_audio=w,reference_sample_rate=sr,reference_text=rt,temperature=.7,top_p=.95,max_new_tokens=700)
        sf.write(o,a.numpy(),m.config.sample_rate); print(os.path.basename(o),round(len(a)/m.config.sample_rate,1),round(time.time()-t,1),flush=True)
