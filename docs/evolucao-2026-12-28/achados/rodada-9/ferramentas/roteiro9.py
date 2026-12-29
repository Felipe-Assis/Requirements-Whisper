# Monta o arquivo de falas da rodada 9 no formato do blueprint. uso: roteiro9.py <saida.json> [quem ...]
import sys,json; sys.path.insert(0,"docs/evolucao-2026-12-28/achados/rodada-9/ferramentas"); sys.dont_write_bytecode=True
from falas9 import F,L,TEL
def c(*x): return [(f"{x[0]}{i+1}",q,t) for i,(q,t) in enumerate(x[1:])]
JANTAR=c("fj",
("npc_roommate",[["f","contentment","E aí, vai comer por aqui? A gente tá fazendo uma coisa pequena."]]),
("favor_guto",[["f","amusement","Pequena com sete pessoas."]]),
("favor_lia",[["g","surprise","Sete?"],["p","surprise","Como assim, sete?"]]),
("npc_roommate",[["f","amusement","É, o número acabou de subir."]]),
("favor_lia",[["f","confusion","Eu combinei macarrão pra três."],["f","amusement","Pra sete, vai ser macarrão com uma lembrança de molho!"]]),
("favor_guto",[["f","shame","É que eu achei que cada um ia trazer alguma coisa..."]]),
("favor_lia",[["p","surprise","E você falou isso pra eles?"]]),
("favor_lia",[["f","determination","Eu quero comer com vocês, não ficar aqui só ouvindo vocês comerem!"]]))
COPA=c("fc",
("copa_danilo",[["f","contentment","Eu chamaria de teste."]]),
("copa_renato",[["f","amusement","Esse nome explica melhor o que eu vou fazer."]]),
("copa_danilo",[["f","contentment","Já testei receber um pedido no papel, e ele ficou com comprovante e horário, igual aos outros. Agora quero ver o que acontece quando falta uma pessoa no elenco."]]),
("copa_tomas",[["f","contentment","Eu preenchi a primeira linha e usei de modelo pra segunda."]]),
("copa_renato",[["f","amusement","E clonou o horário junto."]]),
("copa_tomas",[["f","amusement","O campo, infelizmente, não veio junto."]]),
("copa_renato",[["g","enthusiasm","Duas partidas entram em campo!"],["r","amusement","O gramado pede demissão!"]]),
("copa_tomas",[["f","amusement","Pode narrar o meu time. Só não narra quando eu chutar pra fora."]]),
("copa_renato",[["f","amusement","Aí você tá cortando quase todo o meu material."]]))
CINE=c("fi",
("favor_celina",[["g","surprise","Ué, acabou?"],["f","surprise","Eu lembrava de outra última cena!"]]),
("favor_ademar",[["f","amusement","Minha filha perguntou se eu tinha tempo de fala."]]),
("favor_celina",[["f","shame","Na cópia que chegou, a sua conversa não aparece. Desculpa, eu devia ter conferido antes de te convidar desse jeito."]]),
("favor_ademar",[["f","longing","Ah... Eu nem lembrava o que eu tinha dito. Eu lembrava era de quem tava do meu lado."]]))
CENAS=JANTAR+COPA+CINE
if __name__=="__main__":
    X=[dict(id=i,quem=q,trechos=[list(a) for a in t],telefone=i in TEL) for i,q,t in F+L+CENAS]; so=set(sys.argv[2:])
    X=[a for a in X if not so or a["quem"] in so]; assert len({a["id"] for a in X})==len(X)
    json.dump(X,open(sys.argv[1],"w",encoding="utf8"),ensure_ascii=False,indent=1); print(len(X),"falas",len({a["quem"] for a in X}),"pessoas",sorted({a["quem"] for a in X}))
