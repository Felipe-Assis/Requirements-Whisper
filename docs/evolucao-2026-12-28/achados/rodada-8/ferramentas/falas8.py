# Falas da rodada 8 com a direção nova. Cada fala é uma lista de trechos (tipo, emoção, texto). Rodar da raiz: falas8.py grava a fila do hig8.
# Regra: um grupo de marcas novo apaga o anterior, então cada trecho repete tudo. Trecho de impacto leva voz alta (shouting) só na palavra; pergunta e "né" levam surpresa ou dúvida.
import re,json,sys
sys.path.insert(0,"docs/evolucao-2026-12-28/achados/rodada-7/ferramentas")
V="docs/evolucao-2026-12-28/vozes/rodada-7/"
X="<|prosody:expressive_high|>"; R="<|prosody:speed_fast|>"; Lw="<|prosody:pitch_low|>"
def m(tipo,emo): # f = fala, r = fala rápida, g = impacto, p = pergunta ou apoio, b = grave
    e=f"<|emotion:{emo}|>"; return {"f":e+X,"r":e+R+X,"g":"<|style:shouting|>"+e+X,"p":e+X,"b":e+Lw+X}[tipo]
F=[
("s1","doutora_2",[("g","amusement","Ih, semana passada mesmo!"),("r","amusement","Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou!")]),
("s2","doutora_2",[("g","helplessness","Perdi tudo!"),("r","helplessness","Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia."),("r","anger","E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar!")]),
("s3","doutora_1",[("b","bitterness","Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando!")]),
("s4","doutora_1",[("b","bitterness","Passei dois dias conferindo ficha de papel para acertar os números."),("b","determination","Dois dias!")]),
("t1","st_estudante",[("f","contentment","Eu tava no ônibus, voltando do campus, e fui lançar o almoço. Vinte reais, do prato feito lá perto do bloco.")]),
("t2","st_estudante",[("f","amusement","Aí a internet caiu, ficou aquela rodinha girando, girando, e eu toquei em salvar de novo.")]),
("t3","st_estudante",[("g","surprise","Égua! Eu achei que tinha perdido dinheiro!"),("r","amusement","Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar!")]),
("t4","st_ceo",[("p","surprise","E eu quero que os estudantes voltem, né?"),("f","longing","Que usem no segundo mês, no terceiro...")]),
("t5","st_mentora",[("g","surprise","Ué!"),("f","surprise","Então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar!")]),
("t6","st_ceo",[("f","contemplation","É, isso é a retenção. É bem o que o fundo vai perguntar.")]),
("t7","st_ceo",[("r","fear","Vou abrir o jogo: a retenção de trinta dias tá em vinte e dois por cento."),("g","fear","Era quarenta!"),("r","fear","Eu tô assustado, gente.")]),
("c1","co_supervisora",[("f","contemplation","Cobrança de andamento... Dezoito por cento."),("f","surprise","É quase uma em cada cinco ligações!")]),
("c2","co_supervisora",[("f","contemplation","Isso é fila, é retrabalho..."),("f","surprise","Olha, eu nunca tinha visto por esse lado.")]),
("c3","co_solicitante",[("g","enthusiasm","Então!"),("f","enthusiasm","Se a pessoa consegue ver o que foi feito, ela não precisa ligar."),("p","surprise","E a sua fila diminui, né?")]),
("c4","co_supervisora",[("r","determination","Tá, descrição obrigatória eu aceito, se for curta e se já tiver modelo pronto pros casos de sempre: senha, vê pê ene, notebook.")]),
("c5","co_solicitante",[("g","elation","Fechado!"),("f","amusement","Três linhas já é melhor que nada!")]),
("c6","co_supervisora",[("f","determination","Já falei com quem tava aqui, e ninguém vai ser mandado embora por causa disso."),("f","shame","A meta era minha, e regra pra isso nem existia.")]),
]
# ligações da rodada 8; referência = voz aprovada do elenco
L=[
("r1","npc_roommate",[("f","amusement","Sou eu, o Rafa! Troquei... não, não troquei de número!"),("f","shame","Esquece, comecei mal.")]),
("r2","npc_roommate",[("g","amusement","Nenhum! O Léo nem dirige!"),("f","amusement","Tá, essa foi boa. Agora desce, que eu tô na padaria sem chave e sem celular.")]),
("d1","st_mobile",[("g","enthusiasm","Fala!"),("p","surprise","Te acordei? Pô, te acordei."),("r","enthusiasm","É rápido, eu tô no ônibus com o beta aberto!")]),
("v1","st_ceo",[("f","affection","Oi, mãe, sou eu. Escuta, na quinta não precisa levar nada, tá? Vai ter comida lá.")]),
("v2","st_ceo",[("p","surprise","Como assim, errado?"),("f","confusion","Mãe, sua voz tá..."),("f","shame","Ai. Ai, meu. Não é a minha mãe!")]),
("z1","developer_test",[("p","confusion","Não tá. Tá?"),("g","shame","Droga!"),("r","amusement","Tá, finge que não tá, que eu preciso ensaiar.")]),
]
def texto(t): return " ".join(x[2] for x in t)
def marcado(t): return " ".join(m(a,b)+c for a,b,c in t)
def impacto(t): return len(t[0][2].split()) if len(t)>1 and t[0][0]=="g" else 0
if __name__=="__main__":
    from falas7 import F as F7,limpo,ref
    H={f[0]:limpo(f[4]) for f in F7}; MI=json.load(open(sys.argv[2],encoding="utf8")) if len(sys.argv)>2 else None  # referência nova da Michelle [arquivo, texto]
    Q=[dict(id=i,t=marcado(t),ref=MI[0] if q=="doutora_1" else V+i+"h.mp3",rt=MI[1] if q=="doutora_1" else H[i]) for i,q,t in F if q!="doutora_1" or MI]
    Q+=[dict(id=i,t=marcado(t),ref=ref(q)[0],rt=ref(q)[1]) for i,q,t in L]
    json.dump(Q,open(sys.argv[1],"w",encoding="utf8"),ensure_ascii=False,indent=0); print(len(Q))
