# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:14
translate english scene_14_discussao_arquitetura_8670431f:

    # "{i}Na segunda-feira que abre a semana 4, a equipe se reúne no escritório para desenhar a arquitetura do sistema. No quadro branco já aparecem as primeiras caixas.{/i}" id scene_14_discussao_arquitetura_8670431f
    "{i}On the Monday that opens week 4, the team gathers at the office to design the system's architecture. The first boxes are already up on the whiteboard.{/i}" id scene_14_discussao_arquitetura_8670431f

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:24
translate english scene_14_discussao_arquitetura_62f4b182:

    # developer_project "Hoje a gente define a arquitetura base do sistema. O que a gente escolher agora fica difícil de mudar depois, então nada de pressa." id scene_14_discussao_arquitetura_62f4b182
    developer_project "Today we define the base architecture of the system. Whatever we choose now is hard to change later, so let's not rush." id scene_14_discussao_arquitetura_62f4b182

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:29
translate english scene_14_discussao_arquitetura_cdbef196:

    # developer_coding "O que me preocupa é a gente abrir esse código daqui a um ano e não conseguir mexer sem derrubar tudo. Se tá na moda, pra mim tanto faz. Tem que ficar de pé e dar pra entender." id scene_14_discussao_arquitetura_cdbef196
    developer_coding "What worries me is opening this code a year from now and finding we can’t touch it without bringing the whole thing down. I don’t care what’s in fashion. It has to hold up and we have to be able to understand it." id scene_14_discussao_arquitetura_cdbef196

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:33
translate english scene_14_discussao_arquitetura_cd9d83ae:

    # developer_test "Pra testar, quanto mais modular e desacoplado, melhor! Eu automatizo cada pedaço e acho o bug mais rápido." id scene_14_discussao_arquitetura_cd9d83ae
    developer_test "For testing, the more modular and decoupled, the better! I automate each piece and find the bug faster." id scene_14_discussao_arquitetura_cd9d83ae

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:36
translate english scene_14_discussao_arquitetura_cfbcc2c2:

    # developer_test "(baixinho) Tá com cara de sono. Pega um café, que essa discussão vai longe."
    developer_test "(quietly) You look sleepy. Grab a coffee, this discussion is going to take a while."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:40
translate english scene_14_discussao_arquitetura_54847be8:

    # "{i}A conversa esquenta. No quadro, caixas e setas ligam cadastro, prontuário, escalas e relatórios, enquanto os argumentos se multiplicam.{/i}"
    "{i}The discussion heats up. On the board, boxes and arrows link registration, patient records, scoring scales and reports as the arguments pile up.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:48
translate english scene_14_discussao_arquitetura_5a339e4d:

    # developer_project "Falando em banco, eu começaria pelas tabelas principais: paciente, atendimento, exame, histórico clínico, tentativa de parada e escala tabágica." id scene_14_discussao_arquitetura_5a339e4d
    developer_project "Speaking of the database, I'd start with the main tables: patient, appointment, exam, clinical history, quit attempt and smoking scale." id scene_14_discussao_arquitetura_5a339e4d

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:50
translate english scene_14_discussao_arquitetura_56f71976:

    # developer_coding "Concordo. Paciente e atendimento é um-para-muitos, e o exame aponta pros dois. As tabelas de escala a gente normaliza, pra facilitar na hora de juntar os números." id scene_14_discussao_arquitetura_56f71976
    developer_coding "Agreed. Patient and appointment is one-to-many, and the exam points to both. We normalize the scale tables, so it's easier to put the numbers together." id scene_14_discussao_arquitetura_56f71976

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:53
translate english scene_14_discussao_arquitetura_82143ab0:

    # developer_test "Cada registro de evolução pode apontar pra um exame ou pra uma tentativa de parada. Ah, e log de alteração tem que ter tabela própria! Senão, como é que eu rastreio quem mexeu?" id scene_14_discussao_arquitetura_82143ab0
    developer_test "Each progress entry can point to an exam or to a quit attempt. Oh, and the change log needs its own table! Otherwise, how do I track who touched what?" id scene_14_discussao_arquitetura_82143ab0

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:56
translate english scene_14_discussao_arquitetura_96ada3b7:

    # developer_ai "E se depois a gente quiser fazer análise preditiva? Já bota timestamp nas tabelas principais, que ajuda muito na mineração de dados!" id scene_14_discussao_arquitetura_96ada3b7
    developer_ai "What if we want to do predictive analysis later? Let's put timestamps on the main tables now, it helps a lot with data mining!" id scene_14_discussao_arquitetura_96ada3b7

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:63
translate english scene_14_discussao_arquitetura_83caf8fe:

    # developer_project "Agora, o que vocês preferem? Monolito, que é mais simples e mais fácil de entender, ou microsserviços, já pensando em crescer depois?" id scene_14_discussao_arquitetura_83caf8fe
    developer_project "So, what do you prefer? A monolith, which is simpler and easier to understand, or microservices, already planning to grow later?" id scene_14_discussao_arquitetura_83caf8fe

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:65
translate english scene_14_discussao_arquitetura_e98255a6:

    # developer_coding "Com o monolito eu tenho menos dependências pra resolver no começo. Fica mais fácil implantar e debugar também." id scene_14_discussao_arquitetura_e98255a6
    developer_coding "With a monolith I’ve got fewer dependencies to sort out at the start. It’s easier to deploy and debug too." id scene_14_discussao_arquitetura_e98255a6

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:67
translate english scene_14_discussao_arquitetura_d2c9aa86:

    # developer_test "Mas com microsserviços eu testo cada um separado! E dá pra escalar só a parte crítica, sem mexer no sistema todo." id scene_14_discussao_arquitetura_d2c9aa86
    developer_test "But with microservices I can test each one separately! And you can scale just the critical part, without touching the whole system." id scene_14_discussao_arquitetura_d2c9aa86

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:72
translate english scene_14_discussao_arquitetura_9d51cc87:

    # developer_ai "Posso jogar uma ideia? E se alguns módulos fossem funções serverless? Custa pouco e atualiza rapidinho!" id scene_14_discussao_arquitetura_9d51cc87
    developer_ai "Can I throw out an idea? What if some modules were serverless functions? It's cheap and updates in no time!" id scene_14_discussao_arquitetura_9d51cc87

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:75
translate english scene_14_discussao_arquitetura_b57e0d28:

    # developer_coding "Só não vamos reinventar a roda... Cada escolha dessas é mais uma coisa pra monitorar e pra integrar." id scene_14_discussao_arquitetura_b57e0d28
    developer_coding "Let's just not reinvent the wheel... Every one of these choices is one more thing to monitor and to integrate." id scene_14_discussao_arquitetura_b57e0d28

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:83
translate english scene_14_discussao_arquitetura_6c3116ae:

    # developer_project "Vai ser mais fácil pra quem entrar no projeto depois. Mas a documentação tem que ser clara." id scene_14_discussao_arquitetura_6c3116ae
    developer_project "It'll be easier for whoever joins the project later. But the documentation has to be clear." id scene_14_discussao_arquitetura_6c3116ae

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:85
translate english scene_14_discussao_arquitetura_80d98bd0:

    # developer_coding "Menos armadilha no caminho. Gostei." id scene_14_discussao_arquitetura_80d98bd0
    developer_coding "Fewer traps along the way. I like it." id scene_14_discussao_arquitetura_80d98bd0

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:90
translate english scene_14_discussao_arquitetura_7cb01b1e:

    # developer_test "Adoro! Vai dar pra brincar com teste automatizado em cada serviço. Só que a integração entre eles tem que ficar caprichada." id scene_14_discussao_arquitetura_7cb01b1e
    developer_test "Love it! I'll get to play with automated tests in every service. But the integration between them has to be done really well." id scene_14_discussao_arquitetura_7cb01b1e

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:92
translate english scene_14_discussao_arquitetura_f6b3c5c0:

    # developer_ai "Com a nuvem bem configurada, cada módulo cresce conforme o uso. A gente só precisa bolar um jeito bom de monitorar isso tudo." id scene_14_discussao_arquitetura_f6b3c5c0
    developer_ai "With the cloud set up right, each module grows with demand. We just need to come up with a good way to monitor all of it." id scene_14_discussao_arquitetura_f6b3c5c0

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:97
translate english scene_14_discussao_arquitetura_c345e317:

    # developer_project "Interessante. A gente começa simples e vai separando os módulos críticos aos poucos." id scene_14_discussao_arquitetura_c345e317
    developer_project "Interesting. We start simple and split off the critical modules little by little." id scene_14_discussao_arquitetura_c345e317

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:99
translate english scene_14_discussao_arquitetura_aff00835:

    # developer_coding "Vai dar mais trabalho de revisão. Mas a gente entrega rápido e ainda consegue crescer depois." id scene_14_discussao_arquitetura_aff00835
    developer_coding "It'll take more review work. But we deliver fast and can still grow later." id scene_14_discussao_arquitetura_aff00835

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:101
translate english scene_14_discussao_arquitetura_60f439e1:

    # developer_ai "Gostei! Se for pra automatizar a migração, eu ajudo com os scripts e os pipelines." id scene_14_discussao_arquitetura_60f439e1
    developer_ai "I like it! If we're automating the migration, I'll help with the scripts and the pipelines." id scene_14_discussao_arquitetura_60f439e1

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:106
translate english scene_14_discussao_arquitetura_0f364a11:

    # "{i}Você faz um esboço no notebook e projeta para o grupo: os módulos, o banco e por onde passam os dados do paciente. O diagrama vira o centro da discussão.{/i}"
    "{i}You sketch the modules, the database and the paths patient data takes on your laptop and project it for the group. The discussion turns to your diagram.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:110
translate english scene_14_discussao_arquitetura_764ef1cc:

    # developer_coding "Qualquer uma tem seu lado ruim. Eu quero saber onde vai doer e deixar anotado por que a gente escolheu." id scene_14_discussao_arquitetura_764ef1cc
    developer_coding "They all have their downside. I want to know where it's going to hurt and write down why we chose it." id scene_14_discussao_arquitetura_764ef1cc

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:113
translate english scene_14_discussao_arquitetura_92509559:

    # developer_test "Já anotou os critérios de aceitação da arquitetura? A gente precisa conseguir integrar sem dificuldade, cobrir com testes, monitorar e fazer o rollback automático." id scene_14_discussao_arquitetura_92509559
    developer_test "Have you written down the acceptance criteria for the architecture yet? We need easy integration, test coverage, monitoring and automatic rollback." id scene_14_discussao_arquitetura_92509559

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:116
translate english scene_14_discussao_arquitetura_90132057:

    # developer_project "No banco, eu quero índice pra CPF e pra data de exame, e um campo ativo, pra busca ficar rápida. E versão em cada registro, porque em histórico clínico a gente não apaga nada por cima." id scene_14_discussao_arquitetura_90132057
    developer_project "In the database, I want indexes on CPF and exam date, and an active field, so searches stay fast. And a version on every record, because with clinical history we never overwrite anything." id scene_14_discussao_arquitetura_90132057

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:130
translate english scene_14_discussao_arquitetura_08a9054f:

    # "{i}Duas da tarde. No quadro, uma caixa já mudou de lugar quatro vezes e tem uma seta que ninguém assume. O café acabou.{/i}" id scene_14_discussao_arquitetura_08a9054f
    "{i}Two in the afternoon. One box on the board has already moved four times and nobody will own up to drawing one of the arrows. The coffee’s gone.{/i}" id scene_14_discussao_arquitetura_08a9054f

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:135
translate english scene_14_discussao_arquitetura_f7cc3e3c:

    # developer_quality "(mensagem no chat) Se precisarem de revisão de documentação técnica, me avisem! Quero ver esses diagramas bem feitos!"
    developer_quality "(message in the chat) If you need a review of the technical documentation, let me know! I want to see those diagrams done right!"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:144
translate english scene_14_discussao_arquitetura_adcb16a7:

    # developer_coding "É simples, direto, e dá pra evoluir. Só não me esqueçam do versionamento." id scene_14_discussao_arquitetura_adcb16a7
    developer_coding "It's simple, direct, and it can evolve. Just don't forget versioning." id scene_14_discussao_arquitetura_adcb16a7

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:150
translate english scene_14_discussao_arquitetura_c89fcc0f:

    # developer_ai "Bora testar as integrações automatizadas desde já! Eu até já tenho um template pronto pra deploy." id scene_14_discussao_arquitetura_c89fcc0f
    developer_ai "Let's start testing the automated integrations right away! I've even got a deploy template ready." id scene_14_discussao_arquitetura_c89fcc0f

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:156
translate english scene_14_discussao_arquitetura_cd6b6e2d:

    # developer_project "É um pouco dos dois, e funciona se a equipe combinar direito. Vamos documentar o plano de migração." id scene_14_discussao_arquitetura_cd6b6e2d
    developer_project "It's a bit of both, and it works if the team sets clear rules. Let's document the migration plan." id scene_14_discussao_arquitetura_cd6b6e2d

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:166
translate english scene_14_discussao_arquitetura_74ca892f:

    # "{i}No meio da tarde, chega uma chamada de vídeo do Instituto. [NOME_DEVELOPER_PROJECT] passa a chamada para o telão da sala.{/i}"
    "{i}A video call comes in from the Institute midafternoon. [NOME_DEVELOPER_PROJECT] puts it up on the big screen.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:170
translate english scene_14_discussao_arquitetura_f3a2d4e1:

    # doutora_1 "Boa tarde, pessoal. Vou ser rápida, que tenho ambulatório daqui a pouco."
    doutora_1 "Good afternoon, everyone. I’ll be quick. I’m due at the clinic soon."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:172
translate english scene_14_discussao_arquitetura_14d6d9a5:

    # doutora_1 "Lembram do app Adeus Cigarro? Muito paciente meu já usa. Eu quero que o sistema puxe de lá as recaídas e o consumo de cada um, já nesta primeira entrega."
    doutora_1 "Remember the Adeus Cigarro app? Many of my patients already use it. I want the system to pull each person's relapses and consumption from it, right in this first delivery."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:174
translate english scene_14_discussao_arquitetura_10977999:

    # developer_coding "Doutora, a ideia é boa. Mas o app é de outra empresa: a gente precisa de autorização, de acesso aos dados, e ninguém aqui conhece essa API ainda."
    developer_coding "Doctor, it's a good idea. But the app belongs to another company: we need authorization, access to the data, and nobody here knows that API yet."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:176
translate english scene_14_discussao_arquitetura_bc7a3d9f:

    # developer_coding "Se a integração entrar agora, eu tiro tempo do autosave do histórico e do cálculo das escalas. E foi isso que vocês pediram primeiro."
    developer_coding "If the integration goes in now, I take time away from the history autosave and from the scale calculations. And that's what you both asked for first."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:177
translate english scene_14_discussao_arquitetura_a8a62e0c:

    # doutora_1 "Eu entendo. Mas hoje eu passo horas copiando esses números na mão para as planilhas da pesquisa. Horas."
    doutora_1 "I understand. But right now I spend hours copying those numbers by hand into my research spreadsheets. Hours."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:178
translate english scene_14_discussao_arquitetura_ddd0983d:

    # "{i}Os olhares se voltam para você. Como o pedido vai ser conduzido?{/i}"
    "{i}Everyone turns to you. How will you handle the request?{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:187
translate english scene_14_discussao_arquitetura_84553d7c:

    # developer_coding "Pra caber no prazo, eu ia ter que cortar os testes do autosave. As duas coisas, com segurança, eu não consigo prometer."
    developer_coding "To make the deadline, I'd have to cut the autosave tests. I can't promise to do both things safely."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:189
translate english scene_14_discussao_arquitetura_cda5df08:

    # doutora_1 "Então eu ganho um recurso novo e continuo perdendo histórico no meio do plantão? Assim não serve."
    doutora_1 "So I'd get a new feature and keep losing patient history in the middle of a shift? That doesn't work."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:190
translate english scene_14_discussao_arquitetura_2745d07b:

    # "{i}Prometer tudo sem olhar a capacidade só empurra o problema para a véspera da entrega. Vale pensar de novo.{/i}"
    "{i}Promising everything without checking capacity just puts the problem off until the night before delivery. Think it over.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:193
translate english scene_14_discussao_arquitetura_37ef8b55:

    # doutora_1 "A especificação é da semana passada. E eu continuo copiando número por número na mão. Isso não some só porque ninguém anotou."
    doutora_1 "The specification is from last week. And I'm still copying number after number by hand. That doesn't go away just because nobody wrote it down."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:195
translate english scene_14_discussao_arquitetura_c3204d26:

    # developer_coding "Ela tem razão. Requisito muda. O que a gente precisa é mostrar o que essa mudança custa e combinar o que vem primeiro."
    developer_coding "She's right. Requirements change. What we need to do is show what this change costs and agree on what comes first."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:196
translate english scene_14_discussao_arquitetura_c0670d41:

    # "{i}A médica ainda vai passar horas copiando os números. O que vocês poderiam combinar com ela?{/i}"
    "{i}The doctor will still spend hours copying numbers. What could you work out with her?{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:199
translate english scene_14_discussao_arquitetura_3c620e76:

    # doutora_1 "Tudo bem. Sigo com as planilhas por enquanto, mas quero participar dessa investigação."
    doutora_1 "All right. I’ll stick with the spreadsheets for now, but I want to be part of that investigation."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:201
translate english scene_14_discussao_arquitetura_cb4b3321:

    # developer_coding "Combinado. O autosave, as escalas e os testes ficam. A integração eu anotei pra gente estudar, mas data eu ainda não tenho, doutora."
    developer_coding "Deal. The autosave, the scales and the tests stay. I've put the integration down for us to look into, but I don't have a date yet, Doctor."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:202
translate english scene_14_discussao_arquitetura_1b9e1373:

    # "Acordo proposto: a primeira entrega mantém o autosave do histórico e o cálculo das escalas. Na rodada seguinte, a equipe e a [NOME_DOUTORA_1] investigam a integração com o Adeus Cigarro antes de estimar uma data."
    "Proposed agreement: The first delivery keeps autosave for patient histories and automatic scoring. Next round, the team and [NOME_DOUTORA_1] will look into integrating Adeus Cigarro before estimating a date."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:211
translate english scene_14_discussao_arquitetura_5573ca4a:

    # doutora_1 "Eu prefiro esperar alguns dias a receber o sistema sem isso. Enquanto vocês investigam, eu sigo com as planilhas."
    doutora_1 "I'd rather wait a few days than get the system without it. While you look into it, I'll keep going with the spreadsheets."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:213
translate english scene_14_discussao_arquitetura_72abad6e:

    # developer_coding "Vou ver o que a API oferece, que autorização a gente precisa e quanto trabalho dá. Mas já aviso: pode ser que a gente investigue e descubra que não dá."
    developer_coding "I'll see what the API offers, what authorization we need and how much work it is. But fair warning: we might look into it and find out it can't be done."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:214
translate english scene_14_discussao_arquitetura_cf1d7f15:

    # "Acordo proposto: a equipe investiga agora a integração com o Adeus Cigarro. A [NOME_DOUTORA_1] aceita adiar a primeira entrega; a nova data só será combinada depois da investigação, sem cortar o autosave nem as escalas."
    "Proposed agreement: The team will look into integrating Adeus Cigarro now. [NOME_DOUTORA_1] agrees to delay the first delivery. You’ll agree on a new date only after the investigation, keeping both autosave and scoring."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:224
translate english scene_14_discussao_arquitetura_31a8c03a:

    # developer_coding "Tá anotado o que muda e o que vem primeiro. Agora a equipe sabe no que tá entrando."
    developer_coding "It's written down what changes and what comes first. Now the team knows what it's getting into."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:225
translate english scene_14_discussao_arquitetura_95fb74ac:

    # doutora_1 "E eu já sei o que vou continuar fazendo na mão enquanto isso. Obrigada pela franqueza."
    doutora_1 "And I know what I'll keep doing by hand in the meantime. Thank you for being honest."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:229
translate english scene_14_discussao_arquitetura_5a081621:

    # "{i}A chamada termina, e o telão volta a mostrar o quadro da reunião.{/i}"
    "{i}The call ends and the meeting board reappears on the big screen.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:233
translate english scene_14_discussao_arquitetura_66507865:

    # developer_test "Boa, gente! Já dá pra começar a escrever os testes disso." id scene_14_discussao_arquitetura_66507865
    developer_test "Nice, guys! We can already start writing the tests for this." id scene_14_discussao_arquitetura_66507865

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:238
translate english scene_14_discussao_arquitetura_08fa9309:

    # "{i}A reunião termina, e cada um volta para a mesa com uma tarefa.{/i}" id scene_14_discussao_arquitetura_08fa9309
    "{i}The meeting ends, and everyone goes back to their desk with a task.{/i}" id scene_14_discussao_arquitetura_08fa9309

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:244
translate english scene_14_discussao_arquitetura_8781414c:

    # "{i}Você fecha o notebook, mas deixa o caderno aberto na página do diagrama. Ao lado daquela seta, você escreveu “perguntar de novo amanhã”.{/i}"
    "{i}You close your laptop but leave your notebook open to the diagram. Beside that arrow, you’ve written “ask again tomorrow.”{/i}"

translate english strings:

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:78
    old "Qual abordagem você sugere?"
    new "Which approach do you suggest?"

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:80
    old "Eu começaria com um monolito. É mais simples e dá pra entregar logo."
    new "Eu começaria com um monolito. É mais simples e dá pra entregar logo."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:87
    old "Eu iria de microsserviços, pensando em como o sistema vai crescer depois."
    new "Eu iria de microsserviços, pensando em como o sistema vai crescer depois."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:94
    old "Eu tentaria um híbrido: começa junto e vai separando os módulos aos poucos."
    new "Eu tentaria um híbrido: começa junto e vai separando os módulos aos poucos."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:182
    old "Como você conduz o pedido da [NOME_DOUTORA_1]?"
    new "How do you handle [NOME_DOUTORA_1]’s request?"

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:184
    old "Aceitar a integração e manter o prazo, sem falar da capacidade da equipe."
    new "Agree to the integration and keep the deadline without discussing team capacity."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:191
    old "Recusar, porque a integração não estava na especificação."
    new "Say no because integration wasn’t in the specification."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:197
    old "Entregar primeiro o autosave e as escalas. Investigar a integração na próxima rodada."
    new "Deliver autosave and scoring first. Look into integration next round."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:197
    old "Entregar autosave e escalas primeiro preserva o trabalho combinado e os testes. A integração continua registrada para investigação; a limitação é adiar esse novo recurso sem prometer uma data."
    new "Delivering autosave and scoring first protects the work and testing you agreed on. The integration stays on the list to investigate. The trade-off is putting off the new feature without promising a date."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:203
    old "[NOME_DOUTORA_1] e [NOME_DEVELOPER_CODING] conferem o registro."
    new "[NOME_DOUTORA_1] and [NOME_DEVELOPER_CODING] review the note."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:205
    old "Confirmar o acordo com os dois."
    new "Confirm the agreement with both of them."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:207
    old "Rever o acordo antes de confirmar."
    new "Review the agreement before confirming."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:209
    old "Investigar a integração agora e renegociar a data da primeira entrega."
    new "Look into integration now and renegotiate the first delivery date."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:209
    old "Investigar a integração agora esclarece o acesso à API, as autorizações e o esforço necessário. O custo é adiar a primeira entrega, preservando autosave e escalas; a nova data será renegociada depois da investigação, que não garante que a integração seja viável."
    new "Looking into integration now clarifies API access, permissions and the effort involved. It delays the first delivery while keeping autosave and scoring in scope. You’ll renegotiate the date afterward. The investigation doesn’t guarantee that integration is feasible."
