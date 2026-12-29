# Fila das matrizes novas: a pessoa lê um texto vivo, com ponto, pergunta e exclamação, sem marca de emoção. uso: matrizes10.py <pasta das vozes novas> <saida.json> id=arquivo ...
import json,sys,os
sys.path.insert(0,"docs/evolucao-2026-12-28/achados/rodada-10/ferramentas"); from desenha10 import Q
TX={
"copa_renato":"Calma, campeão! Qual dos dois sábados você reservou? O cartaz diz um dia e a página diz outro. Três responderam. O Palmeiras, nada! Eu não copio a mesma resposta dezoito vezes.",
"copa_danilo":"Ué, a regra diz que não repete e já repetiu! E se o cara trocar de número no meio do ano, vira outra camisa? Você só me conhece de prancheta na mão. Hoje eu sou o cliente. É bem pior!",
"copa_tomas":"Eu preenchi a primeira linha e já copiei pra segunda! Só não narra quando eu chutar pra fora. E o time que não respondeu? Quem é que fala com eles? Pode acabar a bateria que sábado tem jogo.",
"favor_bento":"Você veio mesmo, que maneiro! O cadarço é do meu tênis. A gente tá andando meio solto. Se fosse você que achasse o Pingo, o que é que tinha que tá escrito? Vou ligar, hein? Vou pedir desculpa antes, mas vou ligar!",
"npc_roommate":"Cheguei com reforço! Sabe aquele cartaz da matrícula? Eu digitei a minha senha. Deixa ela aí mesmo! Com esse seu horário a coitada nunca mais voltava. E a minha panela, volta quando?",
"developer_coding":"Cuidado com o relógio, que o prazo não perdoa. Três da manhã não tem ninguém mexendo em nada. Por que é que cai? Anota o gráfico, a rotina e o horário. Se não dá pra conferir, não tá pronto!",
"developer_management":"Pessoal, caprichem na apresentação! É a nossa chance de mostrar o trabalho pro Instituto. E o prazo? Alguém acha que o cronograma tá ficando apertado? Cada cartão tem começo e fim.",
"doutora_1":"Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria. Quem tinha mexido no registro? Ninguém conseguiu me dizer! Na próxima atualização, me avisem com antecedência. Plantão não combina com surpresa.",
"doutora_2":"Hoje quem vai trabalhar é uma paciente, eu só olho. Relatório é importante, eu sei. Mas sem aviso eu deixo passar coisa urgente no plantão! Você já ficou com a sala de espera cheia e o sistema travado? Eu já.",
"st_mobile":"Pô, melhor coisa já inventada! Deu problema com dez por cento, você para e respira. E se ela excluir sem internet? No ônibus, no túnel? Primeiro você roda o projeto no seu notebook. Nessa parte todo mundo sofre!",
}
E=json.load(open("docs/vozes/elenco.json",encoding="utf8")); V=E["vozes"]; F=[]
for a in sys.argv[3:]:
    k,arq=a.split("="); q=k.split(".")[0]                       # copa_renato.b=... é a segunda opção
    if arq=="atual":                                            # mesma voz: parte da gravação que gerou a matriz de hoje, ou da própria matriz
        o=V["doutora_1_b" if q=="doutora_1" else q]; ref,rt="docs/vozes/"+o["matriz"],o["texto_matriz"]
    else: ref,rt=sys.argv[1].rstrip("/")+"/"+arq+".wav",Q[q][0]
    F.append(dict(id="mz_"+k,t=("<|prosody:speed_fast|>" if q=="st_mobile" else "")+TX[q],rt=rt,ref=os.path.abspath(ref).replace("\\","/"),semente=11,max=700))
json.dump(dict(caminhos=E["caminhos"],motor=dict(E["motor"],tentativas=6),falas=F),open(sys.argv[2],"w",encoding="utf8"),ensure_ascii=False,indent=0); print(len(F),"matrizes na fila")
