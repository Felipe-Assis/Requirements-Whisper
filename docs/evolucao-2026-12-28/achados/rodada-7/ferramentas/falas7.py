# Falas da rodada 7. antes = texto do jogo; tela = texto proposto; dita = o que vai para o Higgs (mesmas palavras; números e siglas por extenso), com as marcas.
# Regra das marcas (docs.boson.ai): emoção, velocidade e expressão no começo; um grupo novo APAGA o anterior inteiro, então repete-se tudo; sem marca de pausa.
R="X:/audio-local/producao/requirements-whisper-20261111/referencias/vozes/"
RT="Ah, certo. Vou conferir isso com você e depois a gente combina como continuar. Se alguma coisa mudar, podemos conversar de novo com calma."
RT2="Ah, tá. Vou conferir isso com você. Depois a gente combina com calma. Se mudar alguma coisa, me avisa."
def g(emo,vel=0,exp=1): return f"<|emotion:{emo}|>"+({1:"<|prosody:speed_fast|>",0:""}[vel])+("<|prosody:expressive_high|>" if exp else "")
F=[
('s1','doutora_2','Tenho uma bem fresca. Semana passada, no meio do plantão, o sistema travou enquanto eu preenchia o histórico de saúde de um paciente.',
 'Ih, semana passada mesmo! Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou.',
 g('amusement',1)+'Ih, semana passada mesmo! Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou.'),
('s2','doutora_2','Perdi tudo. Tive que refazer a entrevista com ele, com a sala de espera cheia. E nem dava para saber quais campos eram obrigatórios antes de salvar.',
 'Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia. E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar.',
 g('helplessness',1)+'Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia.'+' '+g('anger',1)+'E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar.'),
('s3','doutora_1','O meu caso é outro. Um dado de consumo saiu errado no relatório da diretoria, e ninguém conseguiu descobrir quem tinha mudado o registro, nem quando.',
 'Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando.',
 g('bitterness',1)+'Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando.'),
('s4','doutora_1','Passei dois dias conferindo fichas de papel para corrigir os números.',
 'Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias.',
 g('helplessness',1)+'Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias.'),
('t1','st_estudante','Tipo assim: eu estava no ônibus, voltando do campus. Lancei o almoço, R$ 20, que foi o prato feito do restaurante perto do bloco.',
 'Eu tava no ônibus, voltando do campus, e fui lançar o almoço. R$ 20, do prato feito lá perto do bloco.',
 g('contentment',0)+'Eu tava no ônibus, voltando do campus, e fui lançar o almoço. Vinte reais, do prato feito lá perto do bloco.'),
('t2','st_estudante','A internet caiu. Ficou aquela rodinha girando. Eu toquei em Salvar de novo.',
 'Aí a internet caiu, ficou aquela rodinha girando, girando, e eu toquei em Salvar de novo.',
 g('amusement',0)+'Aí a internet caiu, ficou aquela rodinha girando, girando, e eu toquei em salvar de novo.'),
('t3','st_estudante','Égua, eu achei que tinha perdido dinheiro. Fui procurar como apagar e não achei. Desinstalei e fiquei três dias sem usar.',
 'Égua, eu achei que tinha perdido dinheiro! Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar.',
 g('surprise',0)+'Égua, eu achei que tinha perdido dinheiro!'+' '+g('amusement',1)+'Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar.'),
('t4','st_ceo','Eu quero que os estudantes voltem. Que usem no segundo mês, no terceiro...',
 'E eu quero que os estudantes voltem, né? Que usem no segundo mês, no terceiro...',
 g('longing',1)+'E eu quero que os estudantes voltem, né? Que usem no segundo mês, no terceiro...'),
('t5','st_mentora','Então os dois querem a mesma coisa: estudante que confia no total e volta a usar.',
 'Ué, então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar.',
 g('surprise',0)+'Ué, então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar.'),
('t6','st_ceo','Retenção. É exatamente o que o fundo vai perguntar.',
 'É, isso é a retenção. É bem o que o fundo vai perguntar.',
 g('contemplation',1)+'É, isso é a retenção. É bem o que o fundo vai perguntar.'),
('t7','st_ceo','Vou abrir o jogo: a retenção de 30 dias está em 22%. Era 40. É isso que me tira o sono.',
 'Vou abrir o jogo: a retenção de 30 dias tá em 22%. Era 40! Eu tô assustado, gente.',
 g('fear',1)+'Vou abrir o jogo: a retenção de trinta dias tá em vinte e dois por cento. Era quarenta! Eu tô assustado, gente.'),
('c1','co_supervisora','Cobrança de andamento... 18%. Quase uma em cada cinco ligações.',
 'Cobrança de andamento... 18%. É quase uma em cada cinco ligações.',
 g('contemplation',0)+'Cobrança de andamento... Dezoito por cento. É quase uma em cada cinco ligações.'),
('c2','co_supervisora','Isso é fila. E é retrabalho. Eu nunca tinha olhado por esse lado.',
 'Isso é fila, é retrabalho... Olha, eu nunca tinha visto por esse lado.',
 g('surprise',0)+'Isso é fila, é retrabalho... Olha, eu nunca tinha visto por esse lado.'),
('c3','co_solicitante','Então se a pessoa vê o que foi feito, ela não liga. E sua fila diminui.',
 'Então! Se a pessoa consegue ver o que foi feito, ela não precisa ligar. E a sua fila diminui, né?',
 g('enthusiasm',0)+'Então! Se a pessoa consegue ver o que foi feito, ela não precisa ligar. E a sua fila diminui, né?'),
('c4','co_supervisora','Eu aceito descrição obrigatória se for curta. E se tiver modelo pronto para os casos comuns: senha, VPN, notebook.',
 'Tá, descrição obrigatória eu aceito, se for curta e se já tiver modelo pronto pros casos de sempre: senha, VPN, notebook.',
 g('determination',1)+'Tá, descrição obrigatória eu aceito, se for curta e se já tiver modelo pronto pros casos de sempre: senha, vê pê ene, notebook.'),
('c5','co_solicitante','Fechado. Prefiro três linhas a nenhuma.',
 'Fechado! Três linhas já é melhor que nada.',
 g('amusement',0)+'Fechado! Três linhas já é melhor que nada.'),
('c6','co_supervisora','Já conversei com quem estava aqui. Ninguém sai por causa disso. A meta era minha, e a regra não existia.',
 'Já falei com quem tava aqui, e ninguém vai ser mandado embora por causa disso. A meta era minha, e regra pra isso nem existia.',
 g('determination',0)+'Já falei com quem tava aqui, e ninguém vai ser mandado embora por causa disso.'+' '+g('shame',0)+'A meta era minha, e regra pra isso nem existia.'),
]
import re
def limpo(d): return re.sub(r"<\|[^|]*\|>","",d).strip()
def ref(q): return R+q+"/base_neutra.wav",(RT2 if q=="co_supervisora" else RT)
# avó: voz criada por descrição (vovoz.py), depois falada pelo Higgs. w = áudio da semana 2; x = começo da ligação
XV="Alô? Ó, você que entende de computador! A farmácia me cobrou o remédio duas vezes. Fui lá reclamar, e o moço falou que foi o sistema."
_w="Sabe o mamoeiro que o vento quebrou? Soltou folha! E os mamões que sobraram tão firmes. Verdes ainda, nem adianta vir."
_x="Alô? Ó, você que entende de computador. A farmácia me cobrou o remédio duas vezes! Fui lá reclamar e o moço falou que foi o sistema. É esse sistema que você mexe?"
for _k in "abc":
    F.append(("w"+_k,"vo_"+_k,"",_w,g("amusement",0)+"Sabe o mamoeiro que o vento quebrou? Soltou folha! E os mamões que sobraram tão firmes. "+g("affection",0)+"Verdes ainda, nem adianta vir."))
    F.append(("x"+_k,"vo_"+_k,"",_x,g("anger",0)+_x.split(" É esse")[0]+" "+g("confusion",0)+"É esse sistema que você mexe?"))
_r=ref
def ref(q): return (f"X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/voz/vv-{q[-1]}-21.wav",XV) if q.startswith("vo_") else _r(q)
