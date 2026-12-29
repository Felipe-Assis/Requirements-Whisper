# Cria vozes por descrição no VoxCPM2 (não imita ninguém). uso: desenha.py <saida> [pessoa ...]. Python do VoxCPM. Cinco sementes por descrição; a semente vai no nome do arquivo.
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1"); import torch,soundfile as sf; from voxcpm import VoxCPM
BR=", natural conversation, Brazilian Portuguese"
Q={
"doutora_1":("Se um número sai errado aqui, sai errado num artigo. Prefiro esperar uns dias pela investigação do que descobrir o problema na véspera. Qualquer dúvida, pode me chamar.",
 ["Brazilian woman, 48 years old, senior physician and researcher, educated and articulate, calm, composed and reassuring, smooth low-pitched voice, clear diction, unhurried"+BR,
  "Médica brasileira de 50 anos, professora universitária, voz grave, aveludada e serena, dicção clara, segura e gentil, fala com calma e autoridade"]),
"favor_nair":("Você tem uma hora pra passear por aqui? Não precisa levar nada, não. Só de olhar eu já gosto. Eu ainda tô procurando o tempo do forno debaixo daquela mancha.",
 ["Elderly Brazilian woman from Bahia, 68 years old, warm husky voice, slow musical northeastern accent, chatty and kind"+BR,
  "Senhora baiana de 67 anos, voz rouca e quente, de idosa, fala cantada e sem pressa, conversadeira e afetuosa"]),
"neusa":("Central, bom dia, é a Neusa. Deixa eu ver o seu chamado aqui. Olha, essa impressora já parou três vezes esse mês, então dessa vez eu vou mandar alguém aí.",
 ["Brazilian woman, 60 years old, veteran call center attendant, slightly raspy mature voice, brisk, practical and good-humored"+BR,
  "Mulher brasileira de 61 anos, atendente experiente, voz madura e um pouco rouca, ligeira, prática e bem-humorada"]),
"favor_dora":("Ela cabe bem na mão. Parece bobagem, até você ter uma linda que é quase impossível de segurar. A etiqueta ficou junto da foto, que quem chega depois também precisa saber de quem é.",
 ["Elderly Brazilian woman, 65 years old, retired art teacher, thin light aged voice, gentle, precise and attentive, slightly trembling"+BR,
  "Senhora brasileira de 66 anos, professora de artes aposentada, voz fina e delicada de idosa, atenciosa, fala pausada"]),
"favor_celina":("Se você ouvir um estalo, hoje é o banco da praça. Minha cabeça ainda quer saber de onde vem cada barulho. No programa, as duas partes ficaram bem separadas.",
 ["Brazilian woman, 62 years old, cinema projectionist, deep smoky contralto voice, dry humor, relaxed and thoughtful"+BR,
  "Mulher brasileira de 63 anos, projecionista de cinema, voz bem grave e enfumaçada, madura, humor seco, fala tranquila"]),
"copa_danilo":("Chegou na hora certa. Ainda tô entre os dois bolos, mas queria te contar uma coisa. O Bruno perguntou por que não era eu que conduzia, como sempre. Aí eu tive que contar.",
 ["Young Brazilian man, 27 years old, amateur football organizer, bright energetic tenor voice, friendly and quick"+BR]),
"copa_renato":("As quatro confirmações já foram registradas. Falta decidir se a gente publica a proposta guardada. Deixa que eu ligo, eles já têm o meu número.",
 ["Brazilian man, 38 years old, methodical and calm, medium-low slightly nasal voice, precise, dry and polite"+BR]),
"copa_tomas":("Saí sem a prancheta. Minha mão levou um quarteirão pra aceitar que não tava faltando nada. Pronto, campo reservado e folha reservada!",
 ["Brazilian man, 30 years old, deep rounded bass voice, easygoing, warm and unhurried, good-humored"+BR]),
"favor_ademar":("A mais clara. De manhã bate um sol ali que muda tudo. Vou perguntar como a impressão fica com aquela luz. O que eu contei você pode anotar no seu caderno. Só não precisa me fazer famoso!",
 ["Elderly Brazilian man, 72 years old, retired, warm slightly hoarse aged voice, slow, tender and witty"+BR,
  "Senhor brasileiro de 72 anos, voz rouca e gasta de idoso, fala devagar, com carinho e humor"+BR]),
"saude_npc_ivo":("É um nome muito respeitável. Diz exatamente o que me trouxe até aqui. Só não vai botar minha vida num gráfico pra mostrar em palestra, hein? Eu deixei você ficar na consulta, não virei cartaz.",
 ["Elderly Brazilian man, 70 years old, former smoker, low gravelly dry male voice, short sentences, grumpy but kind"+BR,
  "Senhor brasileiro de 70 anos, homem, ex-fumante, voz grave, seca e arranhada, fala curta, resmungão e gentil"+BR]),
"saude_npc_celia":("Hoje eu já sei que esse negócio não morde! Posso olhar de novo? Mas sem pergunta de saúde, só os botões. Resolveu nada! A letra continua pequena, e eu continuo afastando e trazendo pra perto.",
 ["Brazilian woman, 64 years old, lively bright aged voice, playful, curious and direct"+BR,
  "Senhora brasileira de 65 anos, voz de idosa animada, meio anasalada, brincalhona e direta"+BR]),
"st_techlead":("Exato! Guardar dinheiro em float é que nem medir farinha com régua. Centavo é inteiro. E se a sincronização chegar depois da exclusão? Isso você só pega testando de propósito. Clicando no celular de alguém, passa batido.",
 ["Brazilian man, 51 years old, veteran software engineer, low warm resonant voice, patient, ironic and precise"+BR]),
"developer_project":("Prontuário a gente nunca sobrescreve. Mudou alguma coisa, vira uma versão nova, e a antiga continua lá. Falando em banco, eu começaria pelas tabelas principais: paciente, atendimento, exame, histórico clínico, tentativa de parada e escala tabágica.",
 ["Brazilian man, 40 years old, database architect, low dry monotone male voice, very calm, formal and brief"+BR]),
}
# Segunda leva, 29/12: a primeira destas sete não batia com docs/personagens.md nem com as fichas (Dora virou professora, Seu Ivo virou resmungão). Agora cada descrição sai da ficha.
T={q:Q[q][0] for q in Q}
Q.update({
"favor_dora":(T["favor_dora"],["Brazilian woman, 60 years old, organizes a neighborhood art show, low compact textured mature voice, brisk, practical and composed, direct"+BR]),
"favor_celina":(T["favor_celina"],["Brazilian woman, 61 years old, film projectionist, medium-pitched clear fine-grained mature voice, precise, measured, modest dry humor"+BR]),
"saude_npc_ivo":(T["saude_npc_ivo"],["Elderly Brazilian man, 70 years old, low soft woody aged voice, spaced pauses, gentle quiet humor, tender"+BR]),
"saude_npc_celia":(T["saude_npc_celia"],["Brazilian woman, 63 years old, medium-low aged voice with a focused bright edge, short pointed questions, ironic, playful and resolute"+BR]),
"copa_danilo":(T["copa_danilo"],["Brazilian man, 30 years old, low firm sandy voice, short decisive sentences, light irony, warm"+BR,"Young Brazilian man, 27 years old, youthful low voice, relaxed and direct, light irony, friendly"+BR]),
"copa_renato":(T["copa_renato"],["Brazilian man, 30 years old, medium-high dry focused voice, quick clipped remarks, deadpan and playful"+BR,"Young Brazilian man, 26 years old, youthful medium-high voice, dry and quick, deadpan and playful"+BR]),
"copa_tomas":(T["copa_tomas"],["Brazilian man, 30 years old, medium-pitched open resonant voice, medium measured pace, friendly, apologetic organizer humor"+BR,"Young Brazilian man, 28 years old, youthful medium-pitched open voice, even pace, friendly and a little apologetic"+BR]),
})
SEGUNDA=("favor_dora","favor_celina","saude_npc_ivo","saude_npc_celia","copa_danilo","copa_renato","copa_tomas")
if __name__=="__main__":
    O=sys.argv[1].rstrip("/")+"/"; os.makedirs(O,exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    for q in sys.argv[2:] or Q:
        x,D=Q[q]
        for k,d in enumerate(D):
            for s in range(1,6):
                a=f"{O}{q}-{k+2 if q in SEGUNDA else k}-{s}.wav"  # 2 e 3 = segunda e terceira levas
                if os.path.exists(a): continue
                t=time.time(); torch.manual_seed(s); w=m.generate(text=f"({d}){x}",cfg_value=2.0,inference_timesteps=10); sf.write(a,w,sr); print(q,k,s,round(len(w)/sr,1),round(time.time()-t,1),flush=True)
