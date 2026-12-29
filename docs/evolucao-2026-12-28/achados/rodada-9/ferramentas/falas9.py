# Falas da rodada 9. Diferença para a 8: cada pessoa tem UMA gravação matriz e toda fala dela parte só dessa matriz.
# uso: falas9.py matriz <fila.json>  (fila das matrizes, a partir da referência de cada pessoa)  |  falas9.py falas <matrizes.json> <fila.json> [ids...]
import sys,json,os
sys.path[:0]=["docs/evolucao-2026-12-28/achados/rodada-8/ferramentas","docs/evolucao-2026-12-28/achados/rodada-7/ferramentas"]
from falas8 import F as F8,L as L8,m,texto,marcado,impacto
from falas7 import RT,RT2,R as BASE
V8="docs/evolucao-2026-12-28/vozes/rodada-8/"; T="X:/dev-tmp/requirements-whisper/evolucao-r9-20261229/"
F=[x for x in F8 if x[1]!="doutora_1" and x[0]!="t3"]+[
("t3","st_estudante",[("g","surprise","Égua!"),("f","surprise","Eu achei que tinha perdido dinheiro!"),("r","amusement","Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar!")]),
("s3","doutora_1",[("f","contemplation","Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando.")]),
("s4","doutora_1",[("f","contemplation","Passei dois dias conferindo ficha de papel para acertar os números."),("f","determination","Dois dias.")]),
]
L=[x for x in L8 if x[0] not in("r1","v2")]+[
("r1","npc_roommate",[("f","amusement","Sou eu, o Rafa! Troquei... não, não troquei de número!"),("f","amusement","Esquece, comecei mal.")]),
("v2","st_ceo",[("p","confusion","Como assim, errado? Mãe, sua voz tá..."),("f","shame","Ai. Ai, meu. Não é a minha mãe.")]),
("v3","st_ceo",[("f","amusement","Deixa eu ligar pra ela, agora olhando o nome. Boa noite, e desculpa o domingo!")]),
("e1","co_solicitante",[("f","enthusiasm","Fala! Tá me ouvindo? Eu tô na estrada!"),("p","surprise","Passou? A mudança do Compasso, passou?")]),
("e2","co_solicitante",[("f","amusement","Agora sim, parei o carro. E aí, passou?")]),
("j1","co_legado",[("f","contentment","Contei para eles, Neide. Março. Ficou todo mundo quieto. Depois teve bolo."),("p","amusement","A senhora fica com quem, hein? O Kauã tem mão boa. Aperta tudo, mas tem mão boa.")]),
("w1","vo",[("f","affection","Oi, é a vó. Tô aqui no quintal. Sabe o mamoeiro que o vento quebrou?"),("p","elation","Soltou folha! Uma só. Não, duas, tem outra aqui atrás!"),("f","affection","Bom, vou entrar que tá ventando. Um beijo.")]),
("x1","vo",[("f","affection","Alô? Oi, sou eu. Deixa eu te perguntar uma coisa, você que entende disso."),("f","confusion","A farmácia me cobrou o remédio duas vezes. Eu voltei lá e o moço falou que foi o sistema."),("p","surprise","É nesse que você mexe?")]),
("x2","vo",[("f","affection","Olha, vou desligar que tem passarinho no mamoeiro. Tchau, meu bem. Um beijo.")]),
]
TEL={x[0] for x in L}-{"w1"}
# referência de onde sai a matriz: fala já aprovada por ele, quando existe; senão a gravação neutra do elenco
def apro(i): return [V8+i+"k.mp3",next(texto(t) for a,_,t in F8 if a==i)]
def refs(q): # várias origens = várias tentativas de matriz
    A={"doutora_2":["s2","s1"],"st_estudante":["t1","t2"],"st_ceo":["t7","t4"],"st_mentora":["t5"],"co_supervisora":["c2","c1"],"co_solicitante":["c3"]}
    b=[BASE+{"favor_colega":"colega_optativa"}.get(q,q)+"/base_neutra.wav",RT2 if q=="co_supervisora" else RT]
    return [apro(i) for i in A[q]]+([b] if q=="st_mentora" else []) if q in A else [b]
if __name__=="__main__":
    if sys.argv[1]=="matriz":
        X=json.load(open(T+"textos.json",encoding="utf8")); NOVA=json.load(open(T+"novas.json",encoding="utf8")) if os.path.exists(T+"novas.json") else {}
        Q=[]
        for q,v in X.items():
            R=NOVA[q] if q in NOVA else refs(q)
            for k,(a,t) in enumerate(R):
                if not os.path.exists(a): print("sem referência:",q); continue
                Q.append(dict(id=f"mz_{q}_{k}",t=m("f","contentment")+v["texto"],ref=a,rt=t))
    else:
        MZ=json.load(open(sys.argv[2],encoding="utf8")); so=sys.argv[4:]
        Q=[dict(id=i,t=marcado(t),ref=MZ[q][0],rt=MZ[q][1]) for i,q,t in F+L if q in MZ and (not so or i in so)]
    json.dump(Q,open(sys.argv[2] if sys.argv[1]=="matriz" else sys.argv[3],"w",encoding="utf8"),ensure_ascii=False,indent=0); print(len(Q),"itens")
