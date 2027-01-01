# Texto para tradução

Costura da história em 27ef31f4 e 4c6e42cb. O sinal + indica o texto atual e a linha em 4c6e42cb. O sinal − indica o texto substituído e a linha em 2cecc1b5. Os IDs indicados no roteiro foram mantidos. Nos registros de dados, aparecem apenas as strings traduzíveis.

## game/data/chat_roteiros.rpy

```text
+  198  Como é que vcs montam o jogo do robô de novo?
+  199  A Yasmin me fez contar quantos pisos tem entre a mesa e a estante
+  200  No rolo da fita! Se eu perder a conta é só olhar por dentro
+  201  Vou guardar a fita antes que ela resolva medir o Centro todo. Até!
+  202  E ela guardou a medida onde?
+  205  o Pingo gostou de brincar de robô?
+  206  pô, adorou! o pessoal risca o chão inteiro e ele escolhe justo o meio pra deitar
+  207  eu chamo, ele levanta. aí eu saio do lugar e adivinha onde ele deita de novo 😂
+  208  vou levar ele pra dar uma volta. Falou!
+  209  e como vcs tiram ele do caminho?
```

## game/data/finais.rpy

```text
−   35  Estágio renovado
−   36  O estágio continua por mais um período.
+   35  Proposta de renovação
+   36  A equipe ofereceu mais um período de estágio.
−   38  Você segue na equipe, com acompanhamento toda semana.
+   38  A equipe propôs mais um ciclo com acompanhamento toda semana.
−   67  Seu estágio tá renovado! A próxima versão sai em dois meses.
+   67  A gente quer renovar seu estágio! A próxima versão sai em dois meses.
−   69  Renovei o seu estágio. O [NOME_CO_LEGADO] pediu para eu avisar que ainda faltam causos.
+   69  A renovação está aprovada, se você quiser ficar. O [NOME_CO_LEGADO] pediu para avisar que ainda faltam causos.
```

## game/logic/intermissao.rpy

```text
+  443  Você volta ao casarão. Ainda falta uma conversa antes de ir para o ponto de ônibus.
−  448  Antes das onze e meia, você está de volta à torre para a janela de mudança.
```

## game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy

```text
−    7  "{i}Na volta, você relembrou as conversas com as profissionais e os pontos levantados na entrevista.{/i}"
+    7  "{i}Na volta, você relembrou o plantão da [NOME_DOUTORA_2] e anotou no celular uma pergunta que ficou faltando na entrevista.{/i}"
−   15  "{i}O dia da entrevista chega ao fim. Você embarca em um ônibus lotado, o cansaço pesando nas costas, mas a mente cheia de ideias.{/i}"
+   15  "{i}O dia da entrevista chega ao fim. O ônibus vem tão cheio que você precisa tirar a mochila das costas para passar pela roleta.{/i}"
−   22  "{i}Enquanto olha pela janela e observa as luzes da cidade, você relembra os principais pontos levantados nas conversas com os stakeholders.{/i}"
−   23  "{i}Aos poucos, o trajeto para casa se torna um momento de reflexão silenciosa.{/i}"
+   22  "{i}Pela janela passam as luzes da avenida. Você tenta lembrar as palavras da [NOME_DOUTORA_2] quando contou que perdeu o histórico no plantão.{/i}" id scene_9_retorno_casa_sem2_a08b19ca
+   23  "{i}Quando finalmente sobra um lugar, você se senta e anota no celular uma pergunta que só agora veio à cabeça.{/i}" id scene_9_retorno_casa_sem2_458c45b5
−   45  "{i}Faz pequenas correções nos requisitos, anotando os exemplos reais que ouviu — como o histórico perdido quando o sistema travou no plantão e o dado alterado sem registro de quem mudou.{/i}"
+   45  "{i}Você separa os dois relatos que tinha anotado na mesma linha. Num deles, o histórico sumiu quando o sistema travou. No outro, o dado mudou e ninguém sabia quem tinha feito a alteração.{/i}"
−   47  "{i}Para não esquecer, decide criar um checklist rápido para as próximas entrevistas: sempre perguntar por situações concretas, explorar não só o que o usuário deseja, mas também o que realmente precisa no dia a dia.{/i}" id scene_9_retorno_casa_sem2_29b26bc1
+   47  "{i}No alto da página seguinte, você copia a pergunta que anotou na volta. “O que estava na tela quando travou?” E, logo embaixo, acrescenta outra. “Quando abriu de novo, o que ainda estava lá?”{/i}" id scene_9_retorno_casa_sem2_29b26bc1
−   69  "{i}Contente com o progresso, você fecha o notebook, prepara tudo para o dia seguinte e se permite finalmente descansar.{/i}"
+   69  "{i}Você marca a página do plantão para achar fácil na segunda. Fecha o notebook e só então percebe que ainda está com a mochila em cima da cama.{/i}"
```

## game/story/act3_especificacao/scene_11_almoco_equipe.rpy

```text
−  253  "{i}O almoço termina em clima leve, com risos e provocações saudáveis entre os colegas.{/i}"
+  253  "{i}O almoço termina com a [NOME_DEVELOPER_QUALITY] raspando o fundo do potinho de pudim. Do outro lado da mesa, alguém ainda tenta negociar uma colherada.{/i}" id scene_11_almoco_equipe_85fdb29d
−  260  "{i}Hora de voltar ao trabalho, agora com mais confiança para encarar as próximas etapas do projeto.{/i}"
+  260  "{i}Na sua mesa, você abre o rascunho da manhã e manda os casos de uso para a [NOME_DEVELOPER_QUALITY], como ela pediu antes do almoço.{/i}" id scene_11_almoco_equipe_cff86b0c
```

## game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy

```text
−   11  "{i}De volta à sala de trabalho, você e [NOME_DEVELOPER_REQUIREMENTS] se preparam para transformar todos os requisitos levantados em uma especificação formal.{/i}"
+   11  "{i}Enquanto a [NOME_DEVELOPER_QUALITY] lê os casos de uso, você e [NOME_DEVELOPER_REQUIREMENTS] abrem a especificação. A primeira coisa que ela faz é puxar uma cadeira para perto da sua.{/i}" id scene_12_especificacao_requisitos_10c63f56
```

## game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy

```text
−   69  "{i}O projeto está chegando na parte crítica. Talvez seja bom falar com mais alguém da equipe antes de dormir.{/i}"
+   69  "{i}Antes de guardar o celular, você lembra da dica da [NOME_DEVELOPER_QUALITY]. Será que quem vai programar leu os dois segundos do mesmo jeito que você?{/i}"
```

## game/story/act5_implementacao/scene_19_testes_seguranca.rpy

```text
−   14  "{i}Novo dia. O clima no escritório é diferente: hoje o foco é testar o sistema, validar requisitos e reforçar a segurança da informação.{/i}"
+   14  "{i}Nove e dez da manhã. Na mesa de testes, [NOME_DEVELOPER_QUALITY] já abriu o checklist. Ao lado dela, [NOME_DEVELOPER_SECURITY] confere quem pode entrar no sistema.{/i}" id scene_19_testes_seguranca_b9444834
+   23  developer_quality "O [NOME_DEVELOPER_TEST] tá lá no café contando do jogo no Aterro. Pelo tempo que ele levou pra descrever os dois toques, achei que tinha feito gol!"
+   25  "{i}Você conta à [NOME_DEVELOPER_QUALITY] que virou robô no Centro e recebeu uma ordem de uma palavra só. ANDA.{/i}"
+   26  developer_quality "Até onde? Olha, se eu der esse teste pra duas pessoas, uma para na porta e a outra vai até a rua!"
```

## game/story/act5_implementacao/scene_21_avaliacao_final.rpy

```text
−   41  "{i}Depois de um almoço de comemoração fora do campus, a equipe pega o ônibus de volta, rumo ao Instituto. O trânsito do Rio de Janeiro, como sempre, é imprevisível. Todos revisam mentalmente os pontos principais da apresentação.{/i}"
+   41  "{i}Depois do almoço fora do campus, a equipe pega o ônibus de volta ao Instituto. A cada freada, alguém segura a mochila do colega. [NOME_DEVELOPER_REQUIREMENTS] aproveita o sinal fechado para ensaiar a primeira pergunta.{/i}"
−   47  "{i}Você desce do ônibus e segue com o grupo até a sala de reuniões do Instituto, sentindo a responsabilidade pesar — e o orgulho também.{/i}"
+   47  "{i}Você desce do ônibus ainda pensando no que as médicas vão pedir para ver primeiro. Na entrada do Instituto, a equipe se junta de novo e segue pelo corredor.{/i}" id scene_21_avaliacao_final_ba0da2bb
−   59  developer_requirements "Chegamos! Olha lá a [NOME_DOUTORA_1] e a [NOME_DOUTORA_2] esperando. Respira fundo, gente, que o trabalho tá pronto!"
+   59  developer_requirements "Chegamos! A [NOME_DOUTORA_1] e a [NOME_DOUTORA_2] já estão ali. Se elas perguntarem pelo cadastro, o que a gente consegue mostrar hoje?"
−   64  "{i}A equipe se organiza. Você apresenta o sistema, mostrando as principais funcionalidades, relatórios, telas e os diferenciais do projeto. Os stakeholders acompanham atentos.{/i}"
+   64  "{i}Você abre o notebook na página da entrega, com as anotações ao lado. Na tela da sala, as duas médicas acompanham a apresentação do sistema.{/i}" id scene_21_avaliacao_final_797abea0
```

## game/story/epilogue/desfecho.rpy

```text
−   29  "{i}Você volta à empresa só para devolver o crachá.{/i}"
+   29  "{i}Na tarde em que você volta para devolver o crachá, a equipe ainda está reunida. Já tem uma cadeira livre à sua espera.{/i}"
−   63  "{i}A equipe tinha escondido uma pizza na copa. Alguém fez um discurso de uma frase, e ele bastou.{/i}"
+   63  "{i}Na copa, tem uma pizza para a equipe toda. [NOME_ST_MOBILE] levanta dois dedos antes que alguém pergunte. É a segunda fatia, ele jura.{/i}"
+   65  "{i}Na copa, ao lado do bolo, alguém pôs uma plaquinha de papel. “NÃO MEXER.” [NOME_CO_LEGADO] risca o NÃO e corta a primeira fatia.{/i}"
−   65  "{i}A equipe tinha guardado um bolo na copa. Alguém fez um discurso de uma frase, e ele bastou.{/i}"
+   67  "{i}A equipe guardou um bolo na copa. [NOME_DEVELOPER_QUALITY] abre a geladeira e pergunta bem baixinho se por acaso também tem pudim.{/i}"
−  124  npc_roommate "Essa eu só ouvi pela metade. Conta de novo, que agora tem público."
+  126  npc_roommate "Fala alto, que eu lá da pia sempre perco a melhor parte!"
+  128  "{i}Você conta como foi ser o robô da [NOME_YASMIN] no largo. Quando chega na parte em que o Pingo deitou no meio do jogo, já tem gente imitando o cachorro debaixo da mesa.{/i}"
+  130  "{i}Você conta dos vinte minutos que o [NOME_COPA_TOMAS] passou sem olhar a tabela. Alguém pergunta como ele sabia que foram vinte.{/i}"
+  132  "{i}Você conta do biscoito de sete reais que virou quatorze no túnel. Da outra ponta da mesa já querem saber quanto custou o jantar.{/i}"
+  134  "{i}Você conta do aviso de 2010 que ninguém teve coragem de tirar. Alguém já está escrevendo NÃO MEXER na tampa da sobremesa.{/i}"
+  136  "{i}Você conta da ficha de teste que voltou com a última resposta pela metade. [NOME_NPC_ROOMMATE] espera você chegar à última palavra e completa a frase por você.{/i}"
−  142  joice "Eu fui desenhando enquanto você falava. Olha só a sua cara aqui... Parece até que você descansou! Fazia oito semanas que eu não te via assim."
+  154  joice "Fui desenhando enquanto você falava. Olha a sua cara aqui! Comecei com essa ruguinha na testa. Quando fui fazer a boca, você já tava rindo."
+  157  "{i}Por um tempo, só se ouve o lápis correndo no papel. Quando você se inclina para ver, ela vira o caderno para o seu lado.{/i}"
+  174  joice "Pera, desenhei um moço com três pernas lá no Aterro. Vou pegar uma emprestada!"
```

## game/story/epilogue/scene_epilogo_conquistas_final.rpy

```text
+  159  npc_roommate "O seu eu ainda não alcancei. Agora me explica como é que você equilibra aquele copo?"
+  161  npc_roommate "Empate! Agora a gente vai ter que decidir isso na pia."
+  162  elif "louca" in jogos_recorde:
+  163  npc_roommate "Passei o seu! Não vai jogar agora, não. Me dá pelo menos um minuto pra curtir isso!"
```

## game/story/intermissoes/startup/s08.rpy

```text
+  127  st_estudante "Falei que o lanche do ônibus agora entra uma vez só. E avisei que por enquanto não dá pra apagar."
+  129  st_estudante "Mostrei como eu confiro no caderno. Depois do susto de hoje, eu é que não vou mandar ninguém confiar de olho fechado!"
+  131  st_estudante "Contei da ligação que eu fiz pra vocês. Falei que hoje à noite vou conferir se dá pra apagar o almoço certo."
−  158  "{i}E pergunta. Bia só responde: \"Usa o que você quiser. Eu uso o GranaGo porque o total não mente.\"{/i}"
+  165  "{i}E pergunta. [NOME_ST_ESTUDANTE] aponta para o próprio celular. “Eu uso o GranaGo. Tenta lançar o almoço aí e vê se você acha o total.”{/i}"
+  199  st_qualidade "Mas a ligação da [NOME_ST_ESTUDANTE] não aparece aqui, viu? Se eu lesse só a loja, nem ia saber do problema na hora de apagar."
```

## game/story/jogos/papos.rpy

```text
−   38  saude_npc_ivo "Ih, você passou de mim. Vi ontem, sentado aqui."
+   38  saude_npc_ivo "Ih, você passou de mim. E eu aqui no banco achando que ainda tava na frente!"
```

## game/story/jogos/rafa_louca.rpy

```text
−   73  npc_roommate "Lembra de quando você fez duzentos pontos? Já dava pra servir o café da manhã."
+   73  npc_roommate "Lembra quando a pilha chegou na marca dos duzentos? Já dava pra servir o café da manhã."
−   75  npc_roommate "Duzentos pontos. Já dá pra servir o café da manhã."
+   75  npc_roommate "Já chegou na marca dos duzentos, hein? Com essa pilha aí dá pra servir o café da manhã."
−  179  npc_roommate "Posso contar que você deixou? Não, né? Aí ele não dorme."
+  179  npc_roommate "Vou tirar uma foto desse empate. Se eu conheço meu primo, daqui a cinco minutos ele já tá jogando de novo."
```

## game/story/rota_corporativo/co_07_cafe.rpy

```text
+   63  co_legado "Olha, eu costumo exigir um crachá definitivo para contar essa. Mas você pediu código estranho e eu não tenho outro melhor."
```

## game/story/rota_corporativo/co_08_casa_sem2.rpy

```text
−  123  "Quem será que ainda está online?"
+  123  "Só de ver o nome do [NOME_CO_DEV] no Papo, você lembra da moldura dourada em volta daquele aviso."
```

## game/story/rota_corporativo/co_12_casa_sem3.rpy

```text
−   93  "{i}A semana pesou, mas foi boa. Talvez valha mandar mensagem para mais alguém antes de dormir.{/i}"
+   93  "{i}Você amplia a foto de 2008 para ver quem está no canto. Será que alguém da equipe ainda guarda outras fotos daquele dia?{/i}"
```

## game/story/rota_corporativo/co_17_testes_seguranca.rpy

```text
+   35  co_dev "E se eu confundir os lados que nem no Aterro, me avisa logo, tá? Dessa vez eu não quero descobrir no meio da corrida."
+   39  "{i}Você conta à [NOME_CO_QUALIDADE] que, no jogo do robô, a ordem era só VIRA. Para a [NOME_YASMIN], era óbvio que tinha que virar para o lado do varal.{/i}"
+   40  co_qualidade "Pois aqui está escrito ‘consultar a trilha’. De qual setor? Me empresta a caneta, vou pôr isso no roteiro."
```

## game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy

```text
−  388  co_mentora "Nós conversamos aqui. Vai ter uma próxima rodada do Compasso, e a gente quer você nela."
+  388  co_mentora "A gente combinou uma coisa. No próximo café da equipe, você vem também. O [NOME_CO_DEV] vai avisar o dia."
−  390  co_qualidade "Convite registrado. Agora aconteceu."
+  390  co_qualidade "Vou registrar o convite. Senão ele toma o café e esquece de avisar."
```

## game/story/rota_startup/st_08_casa_sem2.rpy

```text
−   88  "Quem será que ainda está online?"
+   88  "A foto do caderno da [NOME_ST_ESTUDANTE] ficou no Papo. Será que mais alguém confere os gastos assim?"
−   97  "{i}Você fecha o notebook. Na última página, uma frase escrita à mão: \"Perguntar pela última vez em que aconteceu.\"{/i}"
+   97  "{i}Você fecha o notebook e pega o seu caderno de papel. Na última página, anota à mão a pergunta para a próxima entrevista. “Quando foi a última vez que isso aconteceu?”{/i}"
```

## game/story/rota_startup/st_10_almoco.rpy

```text
+   27  st_mobile "E aí, revisou os critérios? Depois do almoço a gente liga a confirmação na lista. Falei que eu ia cobrar!"
+  157  "{i}Dessa vez, [NOME_ST_MOBILE] leva o café. Você lê os critérios no cartão e ele mexe no protótipo até a confirmação aparecer na lista.{/i}"
```

## game/story/rota_startup/st_15_gestao.rpy

```text
−  310  "{i}O celular está ao lado do teclado. Talvez valha conversar com alguém antes de dormir.{/i}"
+  310  "{i}Antes de dormir, você pega o celular. Como será que o [NOME_ST_MOBILE] vai se virar com os dois cartões e a data de envio às lojas?{/i}"
```

## game/story/rota_startup/st_16_codificacao.rpy

```text
−  370  "{i}Ainda tem gente online. Talvez valha mandar uma mensagem para alguém.{/i}"
+  370  "{i}Os dois recibos da cozinha ainda estão na sua cabeça. Você abre os contatos da equipe. Quem costuma dividir as contas de casa pelo celular?{/i}"
```

## game/story/rota_startup/st_17_testes_seguranca.rpy

```text
+   30  "{i}Você conta à [NOME_ST_QUALIDADE] como era ser o robô da [NOME_YASMIN]. Ela escrevia BOTA e você tinha que descobrir onde deixar o pote de lápis.{/i}"
+   31  st_qualidade "Oxe, eu tenho um desses aqui! Tá escrito ‘confere o total’. Se eu não botar o valor que eu espero, qualquer número serve."
−  318  "{i}Ainda tem gente online. Talvez valha conversar com alguém antes de dormir.{/i}"
+  321  "{i}Você abre o Papo para reler a resposta que mandou à [NOME_ST_ESTUDANTE]. Lá estão os quinze dias que ela vai contar para as amigas.{/i}"
```

## game/story/rota_startup/st_18_lancamento.rpy

```text
−  453  st_mentora "A gente conversou e decidiu uma coisa. Nas férias, tem vaga aqui, se você quiser voltar."
+  453  st_mentora "Nas férias você vem almoçar com a gente, combinado? Ainda falta descobrir quem é que traz aquele bolo de cenoura."
+  475  "{i}Você abre um dos gastos. Ainda não dá para apagar. No caderno, ao lado do nome da [NOME_ST_ESTUDANTE], você escreve “avisar quando voltar”.{/i}"
+  477  "{i}A exclusão continua com uma pessoa em cada dez. Você deixa uma pergunta no caderno para a equipe de suporte. Mais alguém teve o mesmo problema que a [NOME_ST_ESTUDANTE]?{/i}"
+  479  "{i}A exclusão já chegou a todo mundo. Você se lembra dos dois celulares da [NOME_ST_QUALIDADE] de manhã e das três vezes que ela repetiu o mesmo teste em cada um.{/i}"
−  480  "{i}Você lembra da primeira reclamação que ouviu. Desde então, a equipe escreveu o requisito, montou o teste e publicou a versão nas lojas. Vocês passaram por todas as etapas, um pouco de cada vez.{/i}"
+  486  "{i}Você abre as notas daquela noite e encontra a hora exata, 19h40, ao lado dos dois toques em Salvar. Foi com essa anotação que o [NOME_ST_TECHLEAD] achou os dois pedidos no servidor.{/i}"
−  483  "{i}O celular não para de vibrar no grupo da equipe. Talvez valha responder alguém.{/i}"
+  489  "{i}O celular vibra de novo. Dessa vez é o grupo da equipe. Você ainda tem tempo de responder antes de dormir.{/i}"
```

## game/story/rota_startup/st_letra.rpy

```text
+   78  st_mentora "O botão continua desligado. Vamos aproveitar a cópia de teste pra ver se a ajuda explica como apagar um gasto?"
```

## game/story/rota_startup/st_plantao.rpy

```text
+  165  "{i}Chega a resposta da [NOME_ST_ESTUDANTE]. Ela quer mostrar como ficou a lista no celular dela. Vocês combinam de se encontrar à noite no ponto de ônibus.{/i}"
+  170  "{i}Você avisa à [NOME_ST_ESTUDANTE] que vai ter uma correção hoje. Ela quer testar no celular dela e combina de encontrar você à noite no ponto de ônibus.{/i}"
+  175  "{i}Você avisa à [NOME_ST_ESTUDANTE] que o botão vai ficar ligado como está. Ela vai usar o caderno e mostrar a tela a você à noite, no ponto de ônibus.{/i}"
```

## Segunda leitura · a partir de 6ca2623c

Parecer em bbba3df0 e tempo livre, favores, cidade e epílogo em 7b4badec. Linhas com + são as de 7b4badec. Linhas com − são as de 6ca2623c. Há 112 ocorrências novas ou alteradas. Os identificadores já vinculados à tradução ficam nas falas. A fala de Otávio movida na demonstração tem o mesmo texto e não entra nesta lista.

### game/data/chat_roteiros.rpy

```text
−  206  pô, adorou! o pessoal risca o chão inteiro e ele escolhe justo o meio pra deitar
−  207  eu chamo, ele levanta. aí eu saio do lugar e adivinha onde ele deita de novo 😂
−  208  vou levar ele pra dar uma volta. Falou!
+  206  Pô, adorou! O pessoal risca o chão inteiro e ele escolhe justo o meio pra deitar
+  207  Eu chamo, ele levanta. Aí eu saio do lugar e adivinha onde o Pingo deita de novo 🐾
+  208  Vou levar ele pra dar uma volta. Falou!
```

### game/story/act1_descoberta/scene_2_escritorio.rpy

```text
−  147  "{i}Você sente um misto de ansiedade e empolgação ao olhar para aquela equipe diversa e acolhedora.{/i}"
+  147  "{i}Muita gente se apresentou em pouco tempo. Você guardou quatro nomes e torce para lembrar dos outros.{/i}" id scene_2_escritorio_abed9258
```

### game/story/act1_descoberta/scene_3_reuniao_inicial.rpy

```text
−  170  "{i}O grupo ri e concorda, criando clima acolhedor. Você se sente cada vez mais parte da equipe.{/i}"
+  170  "{i}Todo mundo levanta a mão antes de ela terminar a pergunta. Você levanta a sua também, por reflexo.{/i}"
```

### game/story/act2_levantamento/scene_8_cafe_informal.rpy

```text
−   58  "Conto um perrengue engraçado que vivi em outro estágio.":
+   58  "Conto da escala de louça que virou suporte de lista de compras.":
−   60  "{i}Você conta do dia em que mandou um relatório de teste para a lista de e-mails inteira do antigo estágio. Os dois riem.{/i}"
+   60  "{i}Você conta da escala que fez para a república. Em casa, ninguém usa. A lista de compras está por cima dela na geladeira. Os dois riem.{/i}"
−  101  "{i}Entre goles de café, você percebe que está se integrando mais à equipe. O ambiente é leve, e o clima de camaradagem motiva todo mundo.{/i}"
+  101  "{i}Na hora de voltar para a sala, [NOME_DEVELOPER_CODING] já está na porta. [NOME_DEVELOPER_TEST] ainda tenta tirar da garrafa café suficiente para encher o fundo da xícara.{/i}" id scene_8_cafe_informal_eccab58c
```

### game/story/act3_especificacao/scene_11_almoco_equipe.rpy

```text
−  204  "Comento sobre bugs que já presenciei em outros projetos.":
+  204  "Conto o que deu errado na minha escala de louça.":
```

### game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy

```text
−  237  "{i}Vocês debatem exemplos, e [NOME_DEVELOPER_QUALITY] destaca um erro clássico:{/i}"
+  237  developer_quality "Olha esse aqui. ‘O sistema deve exibir gráficos 3D animados.’ Quem pediu isso?" id scene_12_especificacao_requisitos_b83f4a1f
−  243  "\"Requisito estranho: 'O sistema deve exibir gráficos 3D animados.' — Será mesmo necessário? Está alinhado ao contexto da clínica?\""
+  243  developer_requirements "Das entrevistas não veio. Eu ia lembrar! Deixa eu ver em que versão isso entrou." id scene_12_especificacao_requisitos_a67f9cf9
```

### game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy

```text
−   69  "{i}Antes de guardar o celular, você lembra da dica da [NOME_DEVELOPER_QUALITY]. Será que quem vai programar leu os dois segundos do mesmo jeito que você?{/i}"
+   69  "{i}Antes de guardar o celular, você relê a linha dos dois segundos que vocês discutiram na inspeção. Falta perguntar a quem vai programar o que entendeu dela.{/i}"
```

### game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy

```text
−   36  "{i}Você resolve testar seus conhecimentos com um quiz rápido no notebook:{/i}"
+   36  "{i}No fim do material há duas perguntas. Você abre o caderno para anotar as respostas.{/i}" id scene_17_tarde_estudos_tecnicos_822dc8d4
−   44  "Correto! Critérios claros facilitam os testes."
+   44  "Acertou! Dá para testar. Na Fagerström, 11 tem que ser recusado, e isso não depende de gosto." id scene_17_tarde_estudos_tecnicos_f4496544
−   46  "Errado! O importante é ser testável e objetivo."
+   46  "Não foi dessa vez. Bonito para quem? Com esse critério, ninguém sabe se o 11 passa." id scene_17_tarde_estudos_tecnicos_782d58bf
−   48  "Errado! O objetivo é garantir que o requisito seja atendido."
+   48  "Essa não. Se a ficha aceitar 11 na Fagerström, o teste precisa acusar o erro. Só preencher mais uma linha do documento não ajuda." id scene_17_tarde_estudos_tecnicos_04e1decf
−   54  "Exato! Quem revisa pode encontrar um erro que passou despercebido por quem escreveu o código." id scene_17_tarde_estudos_tecnicos_ffbce705
+   54  "Acertou! Quem escreveu a validação pode ter esquecido a ficha sem CPF. Outra pessoa, lendo o código, pode dar pela falta desse caso." id scene_17_tarde_estudos_tecnicos_ffbce705
−   56  "No code review, outra pessoa lê o que mudou e aponta o que precisa de ajuste. Comentário pode fazer parte disso."
+   56  "Essa não. Um comentário pode explicar o que a função faz. Na revisão, outra pessoa lê o que mudou e pode perguntar o que acontece se o CPF ficar em branco." id scene_17_tarde_estudos_tecnicos_dfdcf6a1
−   58  "Não exatamente! Isso é importante, mas não é code review."
+   58  "Não foi dessa vez. Cronometrar a busca mede o desempenho. Na revisão, um colega lê o código da busca." id scene_17_tarde_estudos_tecnicos_dbb49ae0
−   70  "Correto! No TDD, você escreve o teste primeiro e depois vai conferindo se o código faz o que o teste pede." id scene_17_tarde_estudos_tecnicos_69c29a96
+   70  "Acertou! Primeiro vem o teste. Por exemplo, você tenta cadastrar a mesma ficha duas vezes. Só depois escreve o código que impede a duplicação." id scene_17_tarde_estudos_tecnicos_69c29a96
−   72  "Errado! No TDD, primeiro você escreve o teste. Depois, o código pra passar nele."
+   72  "Você inverteu a ordem. Primeiro escreve o teste que recusa a ficha duplicada. Aí faz o código passar nele." id scene_17_tarde_estudos_tecnicos_b848c4e5
−   74  "Não, TDD é uma prática de programação orientada a testes."
+   74  "Essa não. O relatório conta o que deu errado. No TDD, o teste vem antes do código que vai fazê-lo passar." id scene_17_tarde_estudos_tecnicos_4fc6cb75
−   80  "Correto! Manutenibilidade está entre os fatores de qualidade ISO."
+   80  "Acertou! Se amanhã a regra de cadastro mudar, quanto trabalho vai dar para achar o trecho e corrigir?" id scene_17_tarde_estudos_tecnicos_253e45f6
−   82  "Eficiência é sobre performance, não manutenção."
+   82  "Essa não. A busca pode ser rápida e ainda dar um trabalhão para corrigir. A resposta é manutenibilidade." id scene_17_tarde_estudos_tecnicos_b3b5fdf1
−   84  "Portabilidade está relacionada à capacidade de rodar em outros ambientes."
+   84  "Essa não. Portabilidade é poder levar o sistema para outro ambiente. A facilidade de fazer uma correção é manutenibilidade." id scene_17_tarde_estudos_tecnicos_28d9c24b
−   87  "{i}O tempo voa enquanto você revisa conceitos e testa seus conhecimentos.{/i}" id scene_17_tarde_estudos_tecnicos_cb308762
+   87  "{i}Na margem, quase não sobra espaço para escrever “manutenibilidade” por inteiro.{/i}" id scene_17_tarde_estudos_tecnicos_cb308762
−   94  "{i}Você decide que já revisou o suficiente por hoje e fecha o notebook para descansar um pouco.{/i}" id scene_17_tarde_estudos_tecnicos_366dfb95
+   94  "{i}Você guarda as duas questões extras para outro dia e confere as respostas que marcou até aqui.{/i}" id scene_17_tarde_estudos_tecnicos_366dfb95
−  105  "Resumo dos estudos:"
+  105  "{i}No fim da página, você soma os acertos a lápis.{/i}" id scene_17_tarde_estudos_tecnicos_64fe4a48
−  109  "Excelente desempenho! Você desbloqueia o item especial: 'Medalha de Estudioso'."
+  109  "{i}Você fecha o notebook com a página de anotações cheia.{/i}" id scene_17_tarde_estudos_tecnicos_fa8cf975
−  113  "Você foi bem! Vale praticar mais um pouco com as questões que deixaram dúvida."
+  113  "{i}Você circula o que errou e deixa espaço ao lado para escrever um exemplo do projeto.{/i}"
−  115  "Valeu o esforço! Agora dá para voltar às anotações e rever o que não ficou claro." id scene_17_tarde_estudos_tecnicos_7f557928
+  115  "{i}Você volta à primeira questão que errou. Na margem da página, anota o que quer perguntar à equipe.{/i}" id scene_17_tarde_estudos_tecnicos_7f557928
```

### game/story/act5_implementacao/scene_18_2_codificacao_final.rpy

```text
−  137  "Sua demonstração foi elogiada por todos!"
+  137  developer_test "Volta um passo? Quero anotar como você chegou nisso." id scene_18_2_codificacao_final_b1a74adf
−  144  "Você ganha o item 'Mindfulness Dev' no inventário."
+  144  "{i}Você solta os ombros e tira as mãos do teclado por um instante.{/i}" id scene_18_2_codificacao_final_813b1c09
```

### game/story/act5_implementacao/scene_19_ficha_volta.rpy

```text
+   15  doutora_2 "A encarregada e eu já falamos com os catorze. Teve um que só queria saber se o computador achou que ele ia conseguir parar."
```

### game/story/act5_implementacao/scene_19_testes_seguranca.rpy

```text
−   23  developer_quality "O [NOME_DEVELOPER_TEST] tá lá no café contando do jogo no Aterro. Pelo tempo que ele levou pra descrever os dois toques, achei que tinha feito gol!"
+   23  developer_quality "O [NOME_DEVELOPER_TEST] já chegou hoje de manhã contando do jogo no Aterro. Pelo tempo que ele levou pra descrever os dois toques, achei que tinha feito gol!"
```

### game/story/act5_implementacao/scene_20_deploy_final.rpy

```text
−  238  "{i}A equipe vê a mensagem: 'Deploy realizado com sucesso! Parabéns!' — O sistema está oficialmente no ar, com monitoramento ativo e checklist final arquivado.{/i}"
+  238  "{i}O painel fica verde. Por uns dois segundos ninguém fala nada, todo mundo esperando ele mudar de ideia. O ByeByeFumo está no ar. O painel continua verde.{/i}" id scene_20_deploy_final_9fcc3b35
```

### game/story/act5_implementacao/scene_21_avaliacao_final.rpy

```text
+   94  doutora_2 "[NOME_DEVELOPER_TEST], já é semana que vem. Eu falei que ia cobrar!"
+   95  developer_test "Essa pode ficar, doutora."
+  204  "{i}A recepcionista levanta para atender uma senhora, volta e olha a tela.{/i}"
+  205  saude_npc_recepcao "Ó, levantei, voltei e a ficha tá aqui!"
```

### game/story/cartaz_sopa.rpy

```text
−   91  o Guto fez um cartaz pra sopa e tem uma coisa que vc precisa ver. Vem aqui na cozinha?
+   91  o Guto fez um cartaz pra sopa e tem uma folha tortinha igual à do seu desenho. Vem aqui na cozinha ver de perto?
```

### game/story/epilogue/desfecho.rpy

```text
−   65  "{i}Na copa, ao lado do bolo, alguém pôs uma plaquinha de papel. “NÃO MEXER.” [NOME_CO_LEGADO] risca o NÃO e corta a primeira fatia.{/i}"
+   65  "{i}Na copa, tem bolo. [NOME_CO_LEGADO] corta a primeira fatia e quer saber o nome de quem fez, para anotar no caderno dele.{/i}"
+  112  "{i}Na entrada do túnel, o celular perde o sinal. Você se lembra do biscoito de sete reais e, por um instante, até do gosto que ele tinha.{/i}"
+  114  "{i}Por duas esquinas, ainda dá para ver a torre. Você tenta achar a janela do andar do Compasso. A de lá era enorme. Daqui, cabe na ponta do dedo.{/i}"
+  116  "{i}Na ponte, você vira para olhar a ilha. Quanto tempo faz que você passa por aqui olhando a hora em vez de olhar a baía?{/i}"
```

### game/story/favores/04_feira.rpy

```text
+  149  favor_nair "Escrevi os quarenta minutos bem aqui, do lado da mancha. E copiei a receita inteira na outra página, por via das dúvidas!"
```

### game/story/favores/05_jantar.rpy

```text
+  154  favor_lia "Eu tava quase com raiva de gente que só fez uma coisa. Aceitou um convite pra jantar."
−  262  favor_lia "Escrevi ‘uma panela’ na receita e esqueci de dizer o tamanho! Pra sete pessoas, qual você ia usar?"
+  265  favor_lia "Tô pensando na receita pro próximo jantar. Aqui diz ‘uma panela’. Custava dizer o tamanho? Pra sete pessoas, qual você ia usar?"
```

### game/story/favores/06_cineclube.rpy

```text
+  147  favor_ademar "Anotou que eu tava segurando a placa? Se esquecer essa parte, como é que eu viro endereço?"
−  159  Depois dos créditos
+  162  No fim do encontro
```

### game/story/favores/13_voluntariado.rpy

```text
−   80  favor_aline "A gente terminou os cadernos e guardou a mesa com a Rosa. Os carimbos nem saíram da caixa. Falta combinar a próxima data."
+   80  favor_aline "A gente terminou os cadernos e guardou o material com a Rosa. Os carimbos nem saíram da caixa. Falta combinar a próxima data."
−   89  Cadernos, 10h–12h, com Aline e Rosa. A mesa foi guardada às 12h.
+   89  Cadernos, das 10h às 12h, com Aline e Rosa. Às 12h a sala já estava arrumada.
−   91  Cadernos, 10h–12h, com Aline e Rosa. A mesa foi guardada às 12h.
+   91  Cadernos, das 10h às 12h, com Aline e Rosa. Às 12h a sala já estava arrumada.
+  111  favor_aline "Anota a parte da cola! Tinha duas mesas e eu fiz mais viagem que os potes."
```

### game/story/favores/17_versoes_joice.rpy

```text
−  144  "{i}Vocês fazem o teste que faltava: trazem um desenho para uma pasta vazia e abrem em tamanho real no seu notebook.{/i}"
+  144  "{i}No notebook de [NOME_JOICE], o desenho original abre inteiro. Vocês copiam de novo para o HD, trazem essa cópia para uma pasta vazia no seu notebook e abrem. Agora dá até para ver o traço do lápis.{/i}"
```

### game/story/favores/18_conta_sopa.rpy

```text
−  469  "{i}Você mostra onde a soma termina, e ele puxa a fórmula até pegar a coluna inteira. O total vira 480 e dá 60 para cada um, igual ao papel.{/i}"
+  469  "{i}Você mostra onde a soma termina. [NOME_FAVOR_GUTO] estende a seleção até a quarta linha, a do gás. O total vira 480 e dá 60 para cada um, igual ao papel.{/i}"
−  819  "{i}Vocês trocam a explicação por uma frase com a regra e um exemplo: 480 no total e, se duas pessoas avisam, 80 para cada uma das outras seis.{/i}"
+  819  "{i}Vocês deixam a fórmula na planilha. Na primeira aba, escrevem que quem avisa até terça não paga. Se duas pessoas avisarem a tempo, as outras seis dividem os 480. Dá 80 para cada uma.{/i}"
−  827  "{i}Vocês trocam o recado por uma frase com a regra e um exemplo: 480 no total e, se duas pessoas avisam, 80 para cada uma das outras seis.{/i}"
+  827  "{i}No lugar do telefone, entra a regra. Quem avisa até terça não paga. Se os dois avisos chegarem até lá, ficam seis pessoas para dividir os 480, a 80 por pessoa.{/i}"
```

### game/story/favores/19_camisas.rpy

```text
−  110  copa_danilo "O time é de nove. Do jeito que tá, alguém vai jogar de casaco."
+  110  copa_danilo "O time é de nove, pô. Pra Copa só dá pra inscrever oito, mas no treino vai todo mundo. Do jeito que tá, alguém vai treinar de casaco."
```

### game/story/favores/20_plaquinha.rpy

```text
−  160  favor_bento "E atrás vai um código que abre a página. Se o remédio mudar, eu mexo lá e não preciso gravar outra plaquinha."
+  160  favor_bento "E atrás vai um código que abre a página. Meu endereço e meu horário ficam de fora dela também, hein! Se o remédio mudar, eu mexo lá e pronto."
−  329  "{i}A página existe justamente para poder mudar. O que precisa ficar parado é o endereço. Vocês gravam um endereço fixo, que leva à página atual.{/i}"
+  329  "{i}A página existe justamente para poder mudar. Vocês escolhem um endereço fixo para o código e conferem se ele leva à página atual, mesmo depois de outra troca de nome.{/i}"
−  333  joice "Só o verso dá pra regravar hoje mesmo. E eu passo o furo pro outro lado, que ela para de virar."
+  333  joice "Só o verso dá pra regravar hoje mesmo. Ainda bem que eu trouxe duas pra prova! Vou pôr o código novo nessa aqui, com o furo do outro lado."
−  342  "{i}Você molha a plaquinha com a garrafa, apaga a lanterna e usa o seu telefone. Na frente, os números continuam legíveis. Você liga.{/i}"
+  342  "{i}Na segunda plaquinha, a câmera do seu celular abre a página do Pingo. Você molha a plaquinha com a água da garrafa e apaga a lanterna. Na frente, os números continuam legíveis. Você liga.{/i}"
```

### game/story/gente/campeonato.rpy

```text
−  451  copa_tomas "Eu nem sei quantos minutos eu joguei. Mentira. Foram dezoito."
+  451  copa_tomas "Eu nem sei quantos minutos eu joguei. Mentira. Vinte em campo, dezoito jogando. Dois eu passei de mão no joelho, fingindo que amarrava o tênis."
```

### game/story/gente/encontros.rpy

```text
−  206  st_npc_joana "Lembra aquele livro que eu tava lendo aqui? O moço ainda não pediu desculpa."
+  206  st_npc_joana "Lembra daquele livro que eu tava lendo aqui? Pois o moço fez uma besteira das grandes e até agora não pediu desculpa."
```

### game/story/interiores/cidade_aberta.rpy

```text
−   59  "{i}Vocês recortam dois cartazes de papel: um começa pela programação, outro pelo que a pessoa quer fazer. Ao trocar os papéis de visitante e organizador, fica claro qual orientação faltou.{/i}"
+   59  "{i}Vocês recortam dois cartazes de papel. Um começa pela programação, o outro pelo que a pessoa quer fazer. Quem faz o papel de visitante escolhe uma oficina nos dois e para com o dedo no ar. “Tá, mas eu me inscrevo onde?”{/i}"
```

### game/story/intermissoes/corporativo/mentoria.rpy

```text
−   48  "{i}No alto de uma página em branco, você escreve: Causos do SGC. Na primeira linha: 2008, Tia Neide, quem batizou e por quê.{/i}"
+   48  "{i}No alto de uma página em branco, você escreve “Causos do SGC”. Primeiro a caneca de 2008. Depois, as quedas das três da tarde em 2009 e o DBA que batizou a Tia Neide.{/i}"
```

### game/story/intermissoes/corporativo/s01.rpy

```text
−   92  "{i}No fim da tarde, o Compasso roda na sua máquina pela primeira vez. Na tela de consulta, só tem um chamado de exemplo.{/i}"
+   92  "{i}Depois de uma última tentativa, o Compasso roda na sua máquina pela primeira vez. Na tela de consulta, só tem um chamado de exemplo.{/i}"
−  158  "{i}\"Três. E ainda nem deu quatro horas.\"{/i}"
+  158  "{i}“Três. E só desde que você sentou aqui.” Ele bate a ponta da caneta no terceiro risco.{/i}"
−  212  "{i}Você quase cochila na banqueta. O atendente do café deixa um copo d'água do seu lado sem perguntar nada.{/i}"
+  212  "{i}Sua cabeça pende para a frente. O atendente deixa um copo d’água perto da sua mão. Na calçada, o ambulante já abriu um guarda-chuva.{/i}"
```

### game/story/intermissoes/corporativo/s02.rpy

```text
−  185  "{i}Você quase cochila na banqueta. O atendente do café deixa um copo d'água do seu lado sem perguntar nada.{/i}"
+  185  "{i}A porta dá uma volta inteira enquanto você pisca. Pelo menos é o que parece. Na segunda volta, o atendente já pôs água ao lado do café.{/i}"
−  222  "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara.{/i}"
+  222  "{i}Você deita a cabeça nos braços. Dez minutos depois, a funcionária já está em outra música.{/i}"
```

### game/story/intermissoes/corporativo/s03.rpy

```text
−  223  co_qualidade "É de 2019. Uma mudança pequena, numa sexta, zerou o relatório da diretoria. Desde então eu prefiro incomodar na quinta a ver alguém trabalhando no sábado."
+  223  co_qualidade "De uma sexta de 2019. Uma mudança pequena zerou o relatório da diretoria. Agora eu pergunto na quinta quem vai conferir os números antes de ir pra casa."
−  226  co_qualidade "Toda quinta, no CAB. Sou a chata de lá desde 2019, quando uma mudança de sexta zerou o relatório da diretoria."
+  226  co_qualidade "Toda quinta, no CAB. Basta alguém dizer que a mudança é pequena e eu perguntar se testaram com o relatório da diretoria. Já tem gente que traz o relatório aberto."
−  238  "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara.{/i}"
+  238  "{i}Você encosta a cabeça nos braços. Quando acorda, dez minutos depois, ainda sabe cantar o fim do refrão.{/i}"
```

### game/story/intermissoes/corporativo/s04.rpy

```text
−  243  "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara.{/i}"
+  243  "{i}Um barulho de bandeja acorda você. Já se passaram dez minutos e o chá ainda está morno.{/i}"
```

### game/story/intermissoes/corporativo/s05.rpy

```text
−  298  "{i}No café do térreo, o atendente já sabe o seu pedido. Coado, sem açúcar, xícara grande.{/i}"
+  298  "{i}No café do térreo, o atendente levanta duas xícaras para você escolher. Você aponta a grande e pede um coado sem açúcar.{/i}"
−  310  "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara, e você acorda com a marca da manga no rosto.{/i}"
+  310  "{i}Você apoia a testa no braço. Dez minutos depois, passa a mão no rosto e sente até a costura da manga marcada na bochecha.{/i}"
```

### game/story/intermissoes/corporativo/s06.rpy

```text
−  170  "{i}Você lembra da apostila de ITIL. Cada queda da VPN é um incidente. O trabalho da central é fazer o acesso voltar.{/i}"
+  170  "{i}Você anota um exemplo de incidente, como se diz em ITIL. A VPN cai. O trabalho da central é fazer o acesso voltar.{/i}"
−  175  co_supervisora "Pra mim, é. Sempre sexta, sempre à tarde."
+  175  co_supervisora "Desconfio que sim. Onze só hoje à tarde? Vou mandar os horários juntos, pra conferirem."
−  357  "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara.{/i}"
+  357  "{i}Você fecha os olhos por dez minutos. Ao abrir, procura o navio. Continua no mesmo lugar.{/i}"
−  359  "{i}Você não abre o notebook. Tenta adivinhar para onde o navio vai, e não chega a conclusão nenhuma.{/i}"
+  359  "{i}O notebook fica fechado. Você tenta adivinhar o destino do navio pelo rumo da proa. Daqui, tanto pode ser Niterói quanto o resto do mundo.{/i}"
```

### game/story/intermissoes/startup/mentoria.rpy

```text
+  241  "{i}Tarefa 3. Achar o gasto de ontem. [NOME_ST_NPC_ITALO] procura a palavra “ontem”, passa direto pela data e volta ao começo da lista.{/i}"
```

### game/story/intermissoes/startup/s01.rpy

```text
−   68  "{i}Às sete em ponto, o varal de lâmpadas acende sozinho, uma de cada vez.{/i}"
+   68  "{i}O varal de lâmpadas ainda está apagado. Uma das pontas balança com o vento.{/i}"
−   96  "{i}No ponto, você senta no banco e não levanta mais.{/i}"
+   96  "{i}No ponto, você senta no banco. Que vontade de ficar aqui até amanhã.{/i}"
−  164  st_mobile "Rodou? Agora vem o passeio. Lança um gasto de teste e toca em Salvar, que a gente vai atrás dele."
−  165  st_mobile "Você toca em Salvar, o app grava no celular e manda pra nuvem. Depois a lista lê tudo de novo e o total faz a soma."
+  164  st_mobile "Rodou? Agora vem o passeio. Lança um gasto de teste e confirma ali embaixo, que a gente vai atrás dele."
+  165  st_mobile "Na hora que você confirma, o app grava no celular e manda pra nuvem. Depois a lista lê tudo de novo e o total faz a soma."
```

### game/story/intermissoes/startup/s02.rpy

```text
+   85  st_techlead "O seu lanche, por exemplo. Anotei aqui no bloco, ó. Sete e quarenta da noite, na entrada do túnel."
−  157  "{i}Verde. O caderno dela deve aparecer nessa resposta.{/i}"
+  160  "{i}Verde. Na margem você acrescenta uma segunda pergunta. “Pode me mostrar como fez da última vez?”{/i}"
```

### game/story/intermissoes/startup/s03.rpy

```text
+   76  "{i}Na sala de vidro, [NOME_ST_TECHLEAD] segura o bloquinho da conversa na escada bem junto da tela. Com a outra mão, percorre os registros do servidor.{/i}"
+  100  "{i}Ele fecha a lista de registros. No bloquinho, passa o marca-texto amarelo por cima da hora que você deu na escada.{/i}"
−  178  st_qualidade "A [NOME_ST_ESTUDANTE] chamou a gente pra descer. O combinado é o mesmo: a gente olha, anota e deixa ela mexer sozinha."
+  184  st_qualidade "A [NOME_ST_ESTUDANTE] chamou a gente pra descer. Combinei com ela que a gente senta por perto, olha, anota e deixa ela mexer sozinha."
```

### game/story/intermissoes/startup/s04.rpy

```text
−  110  st_mentora "Agora bora, que eu preciso tirar três exclamações daquele post."
+  110  st_mentora "Agora bora, que eu vou contar quantas exclamações o [NOME_ST_CEO] conseguiu enfiar naquele post."
−  197  "{i}Na mesa comprida, a Bia e mais cinco estudantes da república, no lanche da tarde: seis copos de suco e seis celulares. Lorena senta duas mesas para trás, sem chamar atenção.{/i}"
+  197  "{i}Na mesa comprida, [NOME_ST_ESTUDANTE] e mais cinco estudantes da república, seis copos de suco e seis celulares. [NOME_ST_QUALIDADE] explica o que vocês querem observar. Todo mundo topa. Vocês se sentam duas mesas atrás.{/i}"
```

### game/story/intermissoes/startup/s06.rpy

```text
−  125  "{i}Ele olha a hora. Faltam alguns minutos para as nove.{/i}"
+  125  "{i}Ele confere a hora e alisa a ponta do post-it que começou a soltar.{/i}"
−  170  st_estudante "Deixa eu te apresentar. Essa é a Joana, da Letras, e essa é a Rayane, da Educação Física. Elas moram comigo na república."
+  170  st_estudante "Olha a turma da minha república aqui! A [NOME_ST_NPC_JOANA] saiu da Letras, a [NOME_ST_NPC_RAYANE] veio da Educação Física e a gente se juntou pra testar a versão nova."
−  207  st_estudante "Ah, oi! Essas são a Joana e a Rayane, lá da minha república. Elas testam tudo comigo."
+  207  st_estudante "Ah, oi! Hoje eu trouxe reforço lá da república. A [NOME_ST_NPC_JOANA] e a [NOME_ST_NPC_RAYANE] testam tudo comigo, viu?"
−  336  st_ceo "Não, o silêncio foi pior! Eu fiquei olhando pra ela, com a boca aberta, procurando um número que eu não tinha."
+  336  st_ceo "Não, o silêncio foi pior! Uma coisa é saber quantos voltam na semana seguinte. Ela perguntou de um mês. E eu lá, de boca aberta."
```

### game/story/intermissoes/startup/s08.rpy

```text
−  127  st_estudante "Falei que o lanche do ônibus agora entra uma vez só. E avisei que por enquanto não dá pra apagar."
+  127  st_estudante "Falei que agora o almoço do ônibus entra uma vez só. E avisei que por enquanto não dá pra apagar."
```

### game/story/rota_corporativo/co_07_cafe.rpy

```text
−   64  co_legado "Ah, aí eu conto a história da Tia Neide inteira. Em 2009, o servidor do SGC caía todo dia, às três da tarde."
+   64  co_legado "É o da Tia Neide. Puxa uma cadeira. Em 2009, o servidor do SGC caía todo santo dia, às três da tarde em ponto."
```

### game/story/rota_corporativo/co_12_casa_sem3.rpy

```text
−   93  "{i}Você amplia a foto de 2008 para ver quem está no canto. Será que alguém da equipe ainda guarda outras fotos daquele dia?{/i}"
+   93  "{i}Você amplia a foto de 2008. O monitor de tubo ocupa metade da mesa, e todo mundo se aperta em volta para aparecer.{/i}"
```

### game/story/rota_corporativo/co_17_testes_seguranca.rpy

```text
−  291  co_supervisora "Era disso que eu precisava! Na auditoria interna de 2021 eu passei uma semana montando planilha pra explicar quem fechou o quê."
+  291  co_supervisora "Era disso que eu precisava! Lembra da semana que eu passei montando planilha, na auditoria de 2021, pra explicar quem fechou o quê?"
```

### game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy

```text
+  270  co_supervisora "Já a noite ficou sem treino. São doze pessoas, e a VPN caiu bem na hora. Quero quinze minutos com eles, no horário deles."
−  271  co_solicitante "Agora é a minha vez. Sábado à tarde o notebook do Wellington perdeu a VPN de novo."
−  272  co_solicitante "O chamado dizia Resolvido, com a solução escrita e tudo, só que não resolveu. Aí eu reabri pelo celular, na porta da subestação, e escrevi o motivo."
+  272  co_solicitante "Agora é a minha vez. É o 48213 de novo! No sábado à tarde o notebook do Wellington perdeu a VPN."
+  273  co_solicitante "Dessa vez a solução tava escrita, só que não resolveu. Aí eu reabri pelo celular, na porta da subestação, e escrevi o motivo."
```

### game/story/rota_startup/st_04_preparacao.rpy

```text
+   38  "{i}Você abre o caderno no post-it de sexta. Ao lado da sua pergunta, agora cabem duas respostas.{/i}"
```

### game/story/rota_startup/st_08_casa_sem2.rpy

```text
−   88  "A foto do caderno da [NOME_ST_ESTUDANTE] ficou no Papo. Será que mais alguém confere os gastos assim?"
+   88  "A foto do caderno da [NOME_ST_ESTUDANTE] ficou no Papo. São duas na mesma república conferindo as contas do app no papel."
−   97  "{i}Você fecha o notebook e pega o seu caderno de papel. Na última página, anota à mão a pergunta para a próxima entrevista. “Quando foi a última vez que isso aconteceu?”{/i}"
+   97  "{i}Você fecha o notebook e pega o seu caderno de papel. Na última página, anota à mão a pergunta para a próxima entrevista. “Posso ver onde você anota?”{/i}"
```

### game/story/rota_startup/st_10_almoco.rpy

```text
−  157  "{i}Dessa vez, [NOME_ST_MOBILE] leva o café. Você lê os critérios no cartão e ele mexe no protótipo até a confirmação aparecer na lista.{/i}"
+  157  "{i}[NOME_ST_MOBILE] leva o café para a mesa. Você lê os critérios no cartão e ele mexe no protótipo até a confirmação aparecer na lista.{/i}"
```

### game/story/rota_startup/st_13_arquitetura.rpy

```text
+   32  st_mentora "Ah, e a sua pergunta do mês fechado eu já mandei pra Bia. Ela quer que mude o total do mês em que gastou, não o de agora."
```

### game/story/rota_startup/st_15_gestao.rpy

```text
−  310  "{i}Antes de dormir, você pega o celular. Como será que o [NOME_ST_MOBILE] vai se virar com os dois cartões e a data de envio às lojas?{/i}"
+  310  "{i}Antes de dormir, você pega o celular. Na lista de contatos, você para no nome do [NOME_ST_MOBILE]. Ele ficou com os dois cartões e a data de envio às lojas.{/i}"
```

### game/story/rota_startup/st_18_lancamento.rpy

```text
+  207  st_estudante "A Claire veio! Falei que hoje era o lançamento, e ela perguntou o que vocês iam jogar longe."
```

## Terceira leitura · a partir de ed34cf35

Linhas com + são as de 8c8f8394. Linhas com − são as de ed34cf35. Há 29 ocorrências novas ou alteradas. A fala do registro de Otávio só mudou de lugar. Na cena 17 a conta fica no segundo ID. Na 18.2 a fala do PR passou do narrador para developer_coding.

### game/story/act1_descoberta/scene_2_escritorio.rpy

```text
−  148  "{i}A tarde começa rápido enquanto você conhece os processos, explora o escritório e aprende sobre as primeiras tarefas do projeto ByeByeFumo, desde o levantamento de requisitos até o planejamento de sprints no Trello.{/i}" id scene_2_escritorio_44f0cf31
+  148  "{i}O começo da tarde passa entre senhas, pastas do drive e um quadro do Trello com mais colunas do que você esperava. Você arrasta a barra até o canto direito da tela. Tem mais duas.{/i}" id scene_2_escritorio_44f0cf31
```

### game/story/act1_descoberta/scene_3_reuniao_inicial.rpy

```text
−   16  "{i}O clima é leve, todos estão curiosos sobre como será trabalhar juntos.{/i}" id scene_3_reuniao_inicial_66d4badd
+   16  "{i}Ninguém sabe direito onde sentar. A cadeira mais perto da porta é a última a ser ocupada e sobra para você.{/i}" id scene_3_reuniao_inicial_66d4badd
```

### game/story/act1_descoberta/scene_4_retorno_casa.rpy

```text
−   60  "{i}Você sorri. É um alívio sentir que a equipe te acolheu bem.{/i}"
+   60  "{i}Você relê o “Se precisar, me chama”. Hoje você precisou umas seis vezes e ninguém reclamou.{/i}"
−   70  "{i}Decide tomar um banho rápido e fazer um lanche, refletindo sobre os desafios e aprendizados do dia.{/i}" id scene_4_retorno_casa_815554b9
+   70  "{i}Você toma um banho rápido. A fome chega antes de a toalha secar.{/i}" id scene_4_retorno_casa_815554b9
```

### game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy

```text
−   90  "{i}Vocês atravessam juntos a praça do campus até o Instituto, onde as médicas atendem. O clima é de leve tensão, mas também de expectativa pelo que você pode aprender hoje.{/i}"
+   90  "{i}Vocês atravessam a praça do campus a caminho do Instituto. Até a metade da praça, você ensaia a primeira pergunta em silêncio. Daí até a porta, tenta dizer a mesma coisa sem olhar o roteiro.{/i}"
```

### game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy

```text
−  128  "{i}Horas se passam, a luz do escritório muda. O grupo faz pausas para café e logo todos voltam animados para finalizar os detalhes.{/i}"
+  128  "{i}Duas da tarde. No quadro, uma caixa já mudou de lugar quatro vezes e tem uma seta que ninguém assume. O café acabou.{/i}" id scene_14_discussao_arquitetura_08a9054f
−  238  "{i}Já é noite quando você finalmente fecha o notebook, com a sensação de que o dia rendeu.{/i}"
+  238  "{i}Você fecha o notebook, mas deixa o caderno aberto na página do diagrama. Ao lado daquela seta, você escreveu “perguntar de novo amanhã”.{/i}"
```

### game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy

```text
−  109  "{i}De repente, todos surgem juntos:{/i}"
+  109  "{i}Uma cadeira raspa no chão. De cada canto da sala salta alguém de braços abertos.{/i}" id scene_15_aniversario_surpresa_66a50a58
−  166  "{i}No fim do dia, todos se despedem com abraços.{/i}" id scene_15_aniversario_surpresa_4b7dfeb7
+  166  "{i}Na porta, [NOME_DEVELOPER_SECURITY] já abraçou você duas vezes. Na terceira, vocês dois caem na risada.{/i}" id scene_15_aniversario_surpresa_4b7dfeb7
```

### game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy

```text
−   14  "{i}O novo dia começa com o time reunido em torno do quadro branco. A luz da manhã invade a sala enquanto todos ajeitam seus blocos de anotações e cafés.{/i}"
+   14  "{i}Pouco depois das nove, o sol bate bem no meio do quadro branco. Você inclina a cabeça para ler a primeira linha. Do outro lado da mesa, mais duas cabeças se inclinam.{/i}" id scene_16_reuniao_gerenciamento_45a5bd90
```

### game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy

```text
−  105  "{i}No fim da página, você soma os acertos a lápis.{/i}" id scene_17_tarde_estudos_tecnicos_64fe4a48
−  106  "Você respondeu corretamente [total_acertos] de [total_perguntas] perguntas."
+  105  "{i}Você vira a folha de lado. Entre a última resposta e a borda ainda cabe uma conta.{/i}" id scene_17_tarde_estudos_tecnicos_64fe4a48
+  106  "{i}No fim da página, você soma os acertos a lápis. [total_acertos] de [total_perguntas].{/i}" id scene_17_tarde_estudos_tecnicos_a40f2d18
−  154  "Você salva suas anotações, fecha o notebook e sente que tem base para os desafios dos próximos dias."
+  154  "{i}Você salva as anotações como “estudos_final”. Já existe um “estudos_final”. Você acrescenta um 2 e fecha o notebook.{/i}"
```

### game/story/act5_implementacao/scene_18_2_codificacao_final.rpy

```text
−  140  "Com as decisões anotadas no PR, a equipe entende por que você fez cada alteração!" id scene_18_2_codificacao_final_6a9fa60c
+  143  developer_coding "Li no PR por que você fez assim. Nem precisei te procurar pra tirar a dúvida." id scene_18_2_codificacao_final_6a9fa60c
```

### game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy

```text
−   33  "{i}Você revisa o layout da tela de cadastro de paciente, planejando cada campo e interação conforme os requisitos levantados. Essa interface será seu desafio do dia!{/i}"
+   33  "{i}Nome, documento, data de nascimento, nome da mãe. No papel eram quatro linhas. Na tela, cada uma quer saber o que acontece se ficar em branco.{/i}" id scene_18_codificacao_implementacao_727b10ec
```

### game/story/act5_implementacao/scene_20_deploy_final.rpy

```text
−  112  "{i}No café, vocês lembram como resolveram alguns bugs, como aprenderam a se falar melhor e quais erros acabaram virando meme.{/i}" id scene_20_deploy_final_efa32944
+  112  "{i}No café, alguém lembra dos gráficos 3D animados. “Quem foi que pediu mesmo?” Um olha para o outro por cima da xícara. Até hoje ninguém confessou.{/i}" id scene_20_deploy_final_efa32944
```

### game/story/act5_implementacao/scene_21_avaliacao_final.rpy

```text
−   13  "{i}O último dia começa. O escritório está mais silencioso que o normal; todos preparam documentos e apresentações para o grande encontro de entrega.{/i}"
+   13  "{i}No último dia, dá para ouvir o clique do mouse lá do fundo do escritório. Na parede, o primeiro slide da apresentação aparece, some e aparece de novo.{/i}" id scene_21_avaliacao_final_b9902d91
−   94  doutora_2 "[NOME_DEVELOPER_TEST], já é semana que vem. Eu falei que ia cobrar!"
−   95  developer_test "Essa pode ficar, doutora."
+   94  doutora_2 "[NOME_DEVELOPER_TEST], dessa vez eu não devolvo! Eu falei que ia cobrar."
+   95  developer_test "Essa é sua, doutora."
−  204  "{i}A recepcionista levanta para atender uma senhora, volta e olha a tela.{/i}"
+  204  "{i}A recepcionista que ligou para vocês na primeira tarde levanta para atender uma senhora, volta e olha a tela.{/i}"
```

### game/story/cartaz_sopa.rpy

```text
−   90  "{i}Você escreve que Guto fez um cartaz e que ela precisa ver uma coisa.{/i}"
+   90  "{i}Você escreve que o [NOME_FAVOR_GUTO] fez um cartaz e que uma das folhas é igual à do desenho dela.{/i}"
```

### game/story/favores/20_plaquinha.rpy

```text
−  333  joice "Só o verso dá pra regravar hoje mesmo. Ainda bem que eu trouxe duas pra prova! Vou pôr o código novo nessa aqui, com o furo do outro lado."
+  333  joice "Só o verso dá pra gravar hoje mesmo. Ainda bem que eu trouxe outra, já com a frente pronta! Vou pôr o código novo nessa, com o furo do outro lado."
```

### game/story/intermissoes/corporativo/s03.rpy

```text
−  199  "{i}Você quase cochila na banqueta. O atendente do café deixa um copo d'água do seu lado sem perguntar nada.{/i}"
+  199  "{i}No balcão, o atendente pousa uma xícara no pires. O barulho acorda você. Na vitrine, as canecas brancas continuam esperando.{/i}"
```

### game/story/intermissoes/corporativo/s06.rpy

```text
−  175  co_supervisora "Desconfio que sim. Onze só hoje à tarde? Vou mandar os horários juntos, pra conferirem."
+  175  co_supervisora "Desconfio que sim. Quando vem essa enxurrada de ligações, é sempre sexta à tarde. Vou mandar os horários juntos, pra conferirem."
```

### game/story/intermissoes/corporativo/s07.rpy

```text
−  167  "{i}Você fecha os olhos por um instante e quase escorrega da banqueta. O atendente deixa um copo d'água ao lado da xícara, sem perguntar nada.{/i}"
+  167  "{i}Você fecha os olhos por um instante e quase escorrega da banqueta. Você firma um pé no chão, o outro na barra de metal. Agora sim.{/i}"
−  211  "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara, e o chá esfria sem pressa.{/i}"
+  211  "{i}Você fecha os olhos por dez minutos. Quando abre, alguém já limpou a mesa em volta dos seus braços.{/i}"
```

### game/story/intermissoes/startup/s06.rpy

```text
−  170  st_estudante "Olha a turma da minha república aqui! A [NOME_ST_NPC_JOANA] saiu da Letras, a [NOME_ST_NPC_RAYANE] veio da Educação Física e a gente se juntou pra testar a versão nova."
+  170  st_estudante "Olha a turma da minha república aqui! A [NOME_ST_NPC_JOANA] é da Letras, a [NOME_ST_NPC_RAYANE] é da Educação Física, e hoje a gente se juntou pra testar a versão nova."
```

### game/story/rota_startup/st_13_arquitetura.rpy

```text
−   32  st_mentora "Ah, e a sua pergunta do mês fechado eu já mandei pra Bia. Ela quer que mude o total do mês em que gastou, não o de agora."
+   32  "{i}Você mostra à [NOME_ST_MENTORA] a pergunta do mês fechado. Ela manda a pergunta para [NOME_ST_ESTUDANTE]. A resposta chega antes de o café esfriar.{/i}"
+   33  st_mentora "Olha aí! Ela quer que mude o total do mês em que gastou, não o de agora."
```
