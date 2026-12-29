# Escreve roteiro10.json, no formato do gera.py. O texto é o da tela; o gera.py troca só a pontuação. Rodar da raiz. "n" = sem marca de emoção.
import json
n=lambda *t:[["n","neutral",x] for x in t]; F=[]
def f(i,q,*t,tel=False): F.append(dict(id=i,quem=q,trechos=[x for y in t for x in (n(y) if isinstance(y,str) else [y])],telefone=tel))
# Saúde: scene_6, as falas em que ele marcou "Entonação ruim", mais a que já estava boa
f("s1","doutora_2","Ih, semana passada mesmo! Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou!")
f("s2","doutora_2","Perdi tudo! Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia. E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar!")
f("s3","doutora_1","Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando.")
f("s4","doutora_1","Passei dois dias conferindo ficha de papel para acertar os números. Dois dias!")
# Startup: st_05
f("t1","st_estudante","Eu tava no ônibus, voltando do campus, e fui lançar o almoço. Vinte reais, do prato feito lá perto do bloco.")
f("t2","st_estudante","Aí a internet caiu, ficou aquela rodinha girando, girando, e eu toquei em salvar de novo.")
f("t3","st_estudante","Égua! Eu achei que tinha perdido dinheiro! Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar!")
# Davi, mais rápido: s01
f("dv1","st_mobile","Quer ajudar de verdade? Fechou. Primeiro você tem que rodar o projeto no seu notebook, e nessa parte todo mundo sofre.")
f("dv2","st_mobile","Pronto, você já tá no histórico do GranaGo! Agora roda de novo pra conferir.")
# Joseph: s05 e s02
f("jp1","developer_coding","O servidor de testes é rápido de manhã e lento à tarde. Todo dia! Com o mesmo código e a mesma carga.")
f("jp2","developer_coding","Se não dá pra conferir, não tá pronto.")
f("jp3","developer_coding","Três da manhã não tem ninguém mexendo em nada. Por que é que cai?")
# Robert: scene_21 e s07
f("rb1","developer_management","Pessoal, caprichem na apresentação, hein? É a nossa chance de mostrar o trabalho pro Instituto!")
f("rb2","developer_management","Se o deploy da semana que vem der errado, quem é que decide voltar? E em quanto tempo?")
# A copa, com o texto novo: 16_campeonato 41 a 69 e 128 a 147
C=[("copa_tomas","Aí, ó! Campo reservado, folha reservada! Só falta reservar a minha tarde pra jogar!"),
("copa_renato","Calma, campeão. Qual dos dois sábados você reservou? O cartaz diz um dia e a página diz outro."),
("copa_tomas","Ih, esse aí era o cartaz de ensaio!"),
("copa_danilo","Só que teve gente que ensaiou se inscrever nele, pô!"),
("copa_danilo","E aí, dá uma força pra gente? Hoje a gente só combina o que entra nela, coisa de trinta minutos."),
("copa_tomas","Eu preenchi a primeira linha e já copiei pra segunda, pra adiantar!"),
("copa_renato","E clonou o horário junto, gênio!"),
("copa_tomas","Pior que o campo não veio junto!"),
("copa_renato","Duas partidas entram em campo! O gramado pede demissão!"),
("copa_tomas","Narra o meu time, vai! Só não narra quando eu chutar pra fora."),
("copa_renato","Pô, aí acabou a transmissão!")]
for k,(q,t) in enumerate(C,1): f(f"fc{k}",q,t)
# Bento: 20_plaquinha 107, 111, 121
f("bt1","favor_bento","Você veio mesmo, que maneiro! Não repara, é provisório. O cadarço é do meu tênis. A gente tá andando meio solto, eu e ele.")
f("bt2","favor_bento","Arrebentou na terça, naquela chuva, e o Pingo sumiu. Foi vinte minutos, pô. Vinte minutos.")
f("bt3","favor_bento","De boa! O cadarço aguenta mais um pouco. E hoje ele nem tem plano nenhum.")
# Rafa: rede 82 e jantar 179, 279, da lista rafa-tom.md
f("rf1","npc_roommate","Cheguei com reforço! Sabe aquele cartaz da matrícula, o do código? Então... eu digitei a minha senha.")
f("rf2","npc_roommate","Deixa ela aí mesmo! Com esse seu horário, a coitada nunca mais voltava.")
f("rf3","npc_roommate","Epa, outra panela? E a minha, volta quando?")
# Joice e a pilha, semana 4
f("jo1","joice","Pera. É um jogo de louça? E você joga por vontade própria?")
f("jo2","joice","Ah, então é arquitetura! Me empresta.")
f("jo3","joice","Eu vi o copo. Mas olha isso! A panela e o prato ficaram tortos pro mesmo lado. Se eu puser mais um, estraga.")
f("jo4","joice","Eu avisei! Mas foi uma queda linda.")
# A TIA NEIDE, semana 8
f("tn1","co_legado","Já que está tudo registrado, falta um chamado meu. Quem é a TIA NEIDE que está em primeiro naquele jogo de pombo do celular?")
f("tn2","co_qualidade","Está em apuração.")
f("tn3","co_legado","Então eu ajudo. O recorde foi às onze e dez da noite. Hoje eu abri o registro do backup, e nessa mesma noite tem um visto às onze e doze. No seu nome.")
f("tn4","co_qualidade","Eu terminei a rodada e fui conferir a cópia. Não me orgulho da ordem.")
f("tn5","co_qualidade","Eu troco o apelido hoje.")
f("tn6","co_legado","Não troca, não. Em março eu vou para casa. Quero abrir esse jogo de pijama e ver a Tia Neide em primeiro.")
f("tn7","co_qualidade","Então eu vou ter que continuar jogando.")
f("tn8","co_legado","Vai. Mas confere a cópia primeiro.")
json.dump(F,open("docs/evolucao-2026-12-28/achados/rodada-10/ferramentas/roteiro10.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=0); print(len(F),"falas")
