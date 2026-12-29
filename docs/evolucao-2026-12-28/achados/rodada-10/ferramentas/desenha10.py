# Vozes novas da rodada 10, por descrição, no VoxCPM2 (não imita ninguém). uso: desenha10.py <saida> [pessoa ...]. Python do VoxCPM. A semente vai no nome do arquivo.
# Cada descrição vem do voto do dono sobre a rodada 9. Renato: pessoa brasileira; nenhuma descrição fala em sotaque estrangeiro nem em origem.
import os,sys,time; os.environ.update(HF_HOME="X:/audio-local/cache/huggingface",HF_HUB_OFFLINE="1")
BR=", natural everyday conversation, Brazilian Portuguese"
Q={
"copa_renato":("Calma que eu narro essa. Saiu a tabela, tem jogo cedo e ninguém confirmou o goleiro. Se der errado eu finjo que era parte do espetáculo!",
 ["Young Brazilian man, 26 years old, light clear tenor voice, soft-spoken and quick, deadpan humor"+BR,
  "Young Brazilian man, 25 years old, bright slightly nasal medium-high voice, playful, amused, talks fast with friends"+BR,
  "Homem brasileiro de 27 anos, voz leve, limpa e jovem, fala baixa e rápida, humor seco, conversa com amigos"]),
"copa_danilo":("Pô, chegou na hora boa! Tá todo mundo ali na beira do campo e ninguém resolve nada. Fica aqui comigo que daqui a pouco a gente começa.",
 ["Young Brazilian man, 27 years old, from the outskirts of Rio de Janeiro, strong carioca street accent, low sandy voice, relaxed swing, friendly and direct"+BR,
  "Homem brasileiro de 26 anos, da periferia do Rio de Janeiro, sotaque carioca de rua, voz grave e áspera, fala gingada, descontraída e animada, entre amigos"]),
"favor_bento":("Ó o tamanho da orelha desse aqui! Ele chegou todo desconfiado, agora não sai de perto. Pode fazer carinho que ele gosta, só vai devagar.",
 ["Young Brazilian man, 25 years old, from the outskirts of Rio de Janeiro, humble and sweet, light youthful medium voice, smiling, simple casual speech"+BR,
  "Rapaz brasileiro de 25 anos, da periferia do Rio de Janeiro, humilde e simpático, voz jovem e leve, nada grave, fala sorrindo e com carinho"]),
"npc_roommate":("Ih, olha quem chegou! Eu fiz macarrão, mas não me pergunta da panela. Senta aí que eu te conto, foi culpa minha e foi muito engraçado.",
 ["Young Brazilian man, 22 years old, playful roommate, bright youthful medium-high voice, giggly, teasing, bouncy and loose"+BR,
  "Rapaz brasileiro de 22 anos, brincalhão, voz jovem e clara, fala rindo, solto e rápido, zoando um amigo em casa"]),
"developer_coding":("Para tudo. Ninguém mexe nesse código até a gente entender o que aconteceu. Anota a hora, guarda o registro e me mostra. Depois a gente conversa.",
 ["Brazilian man, 38 years old, senior programmer, deep firm authoritative voice, serious, commanding, clipped and decisive"+BR,
  "Homem brasileiro de 40 anos, programador experiente, voz grave, firme e séria, autoridade, frases curtas e decididas"]),
"developer_management":("Bom dia, pessoal! Vamos começar pelo prazo. Entregamos na sexta e eu preciso de uma pessoa responsável por cada parte. Quem fica com a primeira?",
 ["Brazilian man, 43 years old, project manager, confident resonant baritone voice, warm, lively and assertive"+BR,
  "Homem brasileiro de 44 anos, coordenador de projetos, voz cheia e segura, animado, simpático e firme"]),
}
if __name__=="__main__":
    import torch,soundfile as sf; from voxcpm import VoxCPM
    O=sys.argv[1].rstrip("/")+"/"; os.makedirs(O,exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    for q in sys.argv[2:] or Q:
        x,D=Q[q]
        for k,d in enumerate(D):
            for s in range(1,6):
                a=f"{O}{q}-{k}-{s}.wav"
                if os.path.exists(a): continue
                t=time.time(); torch.manual_seed(s); w=m.generate(text=f"({d}){x}",cfg_value=2.0,inference_timesteps=10); sf.write(a,w,sr); print(q,k,s,round(len(w)/sr,1),round(time.time()-t,1),flush=True)
