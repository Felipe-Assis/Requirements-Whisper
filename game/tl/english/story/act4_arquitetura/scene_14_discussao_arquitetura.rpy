# TODO: Translation updated at 2026-06-06 18:51

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:9
translate english scene_14_discussao_arquitetura_8670431f:

    # "{i}Na segunda-feira que abre a semana 4, a equipe se reúne no escritório para desenhar a arquitetura do sistema. No quadro branco já aparecem as primeiras caixas.{/i}"
    "{i}On the Monday that opens week 4, the team gathers at the office to design the system's architecture. The first boxes are already up on the whiteboard.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:15
translate english scene_14_discussao_arquitetura_62f4b182:

    # developer_project "Hoje a gente define a arquitetura base do sistema. O que a gente escolher agora fica difícil de mudar depois, então nada de pressa."
    developer_project "Today we define the base architecture of the system. Whatever we choose now is hard to change later, so let's not rush."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:19
translate english scene_14_discussao_arquitetura_cdbef196:

    # developer_coding "Eu sempre digo: sistema bom é o que a equipe consegue manter. Moda a gente vê depois. Primeiro ele tem que ficar de pé e dar pra entender."
    developer_coding "I always say: a good system is one the team can maintain. We can think about trends later. First it has to stand up and make sense."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:22
translate english scene_14_discussao_arquitetura_cd9d83ae:

    # developer_test "Pra testar, quanto mais modular e desacoplado, melhor! Eu automatizo cada pedaço e acho o bug mais rápido."
    developer_test "For testing, the more modular and decoupled, the better! I automate each piece and find the bug faster."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:26
translate english scene_14_discussao_arquitetura_5a339e4d:

    # developer_project "Falando em banco, eu começaria pelas tabelas principais: paciente, atendimento, exame, histórico clínico, tentativa de parada e escala tabágica."
    developer_project "Speaking of the database, I'd start with the main tables: patient, appointment, exam, clinical history, quit attempt and smoking scale."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:36
translate english scene_14_discussao_arquitetura_56f71976:

    # developer_coding "Concordo. Paciente e atendimento é um-para-muitos, e o exame aponta pros dois. As tabelas de escala a gente normaliza, pra facilitar na hora de juntar os números."
    developer_coding "Agreed. Patient and appointment is one-to-many, and the exam points to both. We normalize the scale tables, so it's easier to put the numbers together."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:39
translate english scene_14_discussao_arquitetura_82143ab0:

    # developer_test "Cada registro de evolução pode apontar pra um exame ou pra uma tentativa de parada. Ah, e log de alteração tem que ter tabela própria! Senão, como é que eu rastreio quem mexeu?"
    developer_test "Each progress entry can point to an exam or to a quit attempt. Oh, and the change log needs its own table! Otherwise, how do I track who touched what?"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:41
translate english scene_14_discussao_arquitetura_96ada3b7:

    # developer_ai "E se depois a gente quiser fazer análise preditiva? Já bota timestamp nas tabelas principais, que ajuda muito na mineração de dados!"
    developer_ai "What if we want to do predictive analysis later? Let's put timestamps on the main tables now, it helps a lot with data mining!"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:47
translate english scene_14_discussao_arquitetura_83caf8fe:

    # developer_project "Agora, o que vocês preferem? Monolito, que é mais simples e mais fácil de entender, ou microsserviços, já pensando em crescer depois?"
    developer_project "So, what do you prefer? A monolith, which is simpler and easier to understand, or microservices, already planning to grow later?"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:49
translate english scene_14_discussao_arquitetura_e98255a6:

    # developer_coding "Monolito é mais fácil de implantar e de debugar. Menos dependência, menos dor de cabeça no começo."
    developer_coding "A monolith is easier to deploy and to debug. Fewer dependencies, fewer headaches at the start."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:51
translate english scene_14_discussao_arquitetura_d2c9aa86:

    # developer_test "Mas com microsserviços eu testo cada um separado! E dá pra escalar só a parte crítica, sem mexer no sistema todo."
    developer_test "But with microservices I can test each one separately! And you can scale just the critical part, without touching the whole system."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:56
translate english scene_14_discussao_arquitetura_9d51cc87:

    # developer_ai "Posso jogar uma ideia? E se alguns módulos fossem funções serverless? Custa pouco e atualiza rapidinho!"
    developer_ai "Can I throw out an idea? What if some modules were serverless functions? It's cheap and updates in no time!"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:59
translate english scene_14_discussao_arquitetura_b57e0d28:

    # developer_coding "Só não vamos reinventar a roda... Cada escolha dessas é mais uma coisa pra monitorar e pra integrar."
    developer_coding "Let's just not reinvent the wheel... Every one of these choices is one more thing to monitor and to integrate."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:67
translate english scene_14_discussao_arquitetura_6c3116ae:

    # developer_project "Vai ser mais fácil pra quem entrar no projeto depois. Mas a documentação tem que ser clara."
    developer_project "It'll be easier for whoever joins the project later. But the documentation has to be clear."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:69
translate english scene_14_discussao_arquitetura_80d98bd0:

    # developer_coding "Menos armadilha no caminho. Gostei."
    developer_coding "Fewer traps along the way. I like it."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:74
translate english scene_14_discussao_arquitetura_7cb01b1e:

    # developer_test "Adoro! Vai dar pra brincar com teste automatizado em cada serviço. Só que a integração entre eles tem que ficar caprichada."
    developer_test "Love it! I'll get to play with automated tests in every service. But the integration between them has to be done really well."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:76
translate english scene_14_discussao_arquitetura_f6b3c5c0:

    # developer_ai "Com a nuvem bem configurada, cada módulo cresce conforme o uso. A gente só precisa bolar um jeito bom de monitorar isso tudo."
    developer_ai "With the cloud set up right, each module grows with demand. We just need to come up with a good way to monitor all of it."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:81
translate english scene_14_discussao_arquitetura_c345e317:

    # developer_project "Interessante. A gente começa simples e vai separando os módulos críticos aos poucos."
    developer_project "Interesting. We start simple and split off the critical modules little by little."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:83
translate english scene_14_discussao_arquitetura_aff00835:

    # developer_coding "Vai dar mais trabalho de revisão. Mas a gente entrega rápido e ainda consegue crescer depois."
    developer_coding "It'll take more review work. But we deliver fast and can still grow later."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:85
translate english scene_14_discussao_arquitetura_60f439e1:

    # developer_ai "Gostei! Se for pra automatizar a migração, eu ajudo com os scripts e os pipelines."
    developer_ai "I like it! If we're automating the migration, I'll help with the scripts and the pipelines."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:88
translate english scene_14_discussao_arquitetura_764ef1cc:

    # developer_coding "Qualquer uma tem seu lado ruim. Eu quero saber onde vai doer e deixar anotado por que a gente escolheu."
    developer_coding "They all have their downside. I want to know where it's going to hurt and write down why we chose it."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:95
translate english scene_14_discussao_arquitetura_92509559:

    # developer_test "E os critérios de aceitação da arquitetura, já anotou? Fácil de integrar, coberta por teste, monitorada e com rollback automático."
    developer_test "And the acceptance criteria for the architecture, did you write those down? Easy to integrate, covered by tests, monitored, with automatic rollback."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:98
translate english scene_14_discussao_arquitetura_90132057:

    # developer_project "No banco, eu quero índice pra CPF e pra data de exame, e um campo ativo, pra busca ficar rápida. E versão em cada registro, porque em histórico clínico a gente não apaga nada por cima."
    developer_project "In the database, I want indexes on CPF and exam date, and an active field, so searches stay fast. And a version on every record, because with clinical history we never overwrite anything."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:109
translate english scene_14_discussao_arquitetura_08a9054f:

    # "{i}Horas se passam, a luz do escritório muda. O grupo faz pausas para café e logo todos voltam animados para finalizar os detalhes.{/i}"
    "{i}Hours go by, and the light in the office changes. The group takes coffee breaks, and soon everyone's back, excited to finish the details.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:114
translate english scene_14_discussao_arquitetura_f7cc3e3c:

    # developer_quality "(mensagem no chat) Se precisarem de revisão de documentação técnica, me avisem! Quero ver esses diagramas bem feitos!"
    developer_quality "(message in the chat) If you need a review of the technical documentation, let me know! I want to see those diagrams done right!"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:120
translate english scene_14_discussao_arquitetura_adcb16a7:

    # developer_coding "É simples, direto, e dá pra evoluir. Só não me esqueçam do versionamento."
    developer_coding "It's simple, direct, and it can evolve. Just don't forget versioning."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:124
translate english scene_14_discussao_arquitetura_c89fcc0f:

    # developer_ai "Bora testar as integrações automatizadas desde já! Eu até já tenho um template pronto pra deploy."
    developer_ai "Let's start testing the automated integrations right away! I've even got a deploy template ready."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:128
translate english scene_14_discussao_arquitetura_cd6b6e2d:

    # developer_project "É um pouco dos dois, e funciona se a equipe combinar direito. Vamos documentar o plano de migração."
    developer_project "It's a bit of both, and it works if the team sets clear rules. Let's document the migration plan."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:132
translate english scene_14_discussao_arquitetura_66507865:

    # developer_test "Boa, gente! Já dá pra começar a escrever os testes disso."
    developer_test "Nice, guys! We can already start writing the tests for this."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:136
translate english scene_14_discussao_arquitetura_08fa9309:

    # "{i}A reunião termina, e cada um volta para a mesa com uma tarefa.{/i}"
    "{i}The meeting ends, and everyone goes back to their desk with a task.{/i}"

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:141
# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:36
translate english scene_14_discussao_arquitetura_cfbcc2c2:

    # developer_test "(baixinho) Tá com cara de sono. Pega um café, que essa discussão vai longe."
    developer_test "(quietly) You look sleepy. Grab a coffee, this discussion is going to take a while."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:163
translate english scene_14_discussao_arquitetura_14d6d9a5:

    # doutora_1 "Lembram do app Adeus Cigarro? Muito paciente meu já usa. Eu quero que o sistema puxe de lá as recaídas e o consumo de cada um, já nesta primeira entrega."
    doutora_1 "Remember the Adeus Cigarro app? Many of my patients already use it. I want the system to pull each person's relapses and consumption from it, right in this first delivery."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:165
translate english scene_14_discussao_arquitetura_10977999:

    # developer_coding "Doutora, a ideia é boa. Mas o app é de outra empresa: a gente precisa de autorização, de acesso aos dados, e ninguém aqui conhece essa API ainda."
    developer_coding "Doctor, it's a good idea. But the app belongs to another company: we need authorization, access to the data, and nobody here knows that API yet."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:167
translate english scene_14_discussao_arquitetura_bc7a3d9f:

    # developer_coding "Se a integração entrar agora, eu tiro tempo do autosave do histórico e do cálculo das escalas. E foi isso que vocês pediram primeiro."
    developer_coding "If the integration goes in now, I take time away from the history autosave and from the scale calculations. And that's what you both asked for first."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:168
translate english scene_14_discussao_arquitetura_a8a62e0c:

    # doutora_1 "Eu entendo. Mas hoje eu passo horas copiando esses números na mão para as planilhas da pesquisa. Horas."
    doutora_1 "I understand. But right now I spend hours copying those numbers by hand into my research spreadsheets. Hours."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:178
translate english scene_14_discussao_arquitetura_84553d7c:

    # developer_coding "Pra caber no prazo, eu ia ter que cortar os testes do autosave. As duas coisas, com segurança, eu não consigo prometer."
    developer_coding "To make the deadline, I'd have to cut the autosave tests. I can't promise to do both things safely."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:180
translate english scene_14_discussao_arquitetura_cda5df08:

    # doutora_1 "Então eu ganho um recurso novo e continuo perdendo histórico no meio do plantão? Assim não serve."
    doutora_1 "So I'd get a new feature and keep losing patient history in the middle of a shift? That doesn't work."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:184
translate english scene_14_discussao_arquitetura_37ef8b55:

    # doutora_1 "A especificação é da semana passada. E eu continuo copiando número por número na mão. Isso não some só porque ninguém anotou."
    doutora_1 "The specification is from last week. And I'm still copying number after number by hand. That doesn't go away just because nobody wrote it down."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:186
translate english scene_14_discussao_arquitetura_c3204d26:

    # developer_coding "Ela tem razão. Requisito muda. O que a gente precisa é mostrar o que essa mudança custa e combinar o que vem primeiro."
    developer_coding "She's right. Requirements change. What we need to do is show what this change costs and agree on what comes first."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:192
translate english scene_14_discussao_arquitetura_cb4b3321:

    # developer_coding "Combinado. O autosave, as escalas e os testes ficam. A integração eu anotei pra gente estudar, mas data eu ainda não tenho, doutora."
    developer_coding "Deal. The autosave, the scales and the tests stay. I've put the integration down for us to look into, but I don't have a date yet, Doctor."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:202
translate english scene_14_discussao_arquitetura_5573ca4a:

    # doutora_1 "Eu prefiro esperar alguns dias a receber o sistema sem isso. Enquanto vocês investigam, eu sigo com as planilhas."
    doutora_1 "I'd rather wait a few days than get the system without it. While you look into it, I'll keep going with the spreadsheets."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:204
translate english scene_14_discussao_arquitetura_72abad6e:

    # developer_coding "Vou ver o que a API oferece, que autorização a gente precisa e quanto trabalho dá. Mas já aviso: pode ser que a gente investigue e descubra que não dá."
    developer_coding "I'll see what the API offers, what authorization we need and how much work it is. But fair warning: we might look into it and find out it can't be done."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:215
translate english scene_14_discussao_arquitetura_31a8c03a:

    # developer_coding "Tá anotado o que muda e o que vem primeiro. Agora a equipe sabe no que tá entrando."
    developer_coding "It's written down what changes and what comes first. Now the team knows what it's getting into."

# game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:216
translate english scene_14_discussao_arquitetura_95fb74ac:

    # doutora_1 "E eu já sei o que vou continuar fazendo na mão enquanto isso. Obrigada pela franqueza."
    doutora_1 "And I know what I'll keep doing by hand in the meantime. Thank you for being honest."

translate english strings:

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:62
    old "Qual abordagem você sugere?"
    new "Which approach do you suggest?"

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:62
    old "Eu começaria com um monolito. É mais simples e dá pra entregar logo."
    new "Eu começaria com um monolito. É mais simples e dá pra entregar logo."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:62
    old "Eu iria de microsserviços, pensando em como o sistema vai crescer depois."
    new "Eu iria de microsserviços, pensando em como o sistema vai crescer depois."

    # game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:62
    old "Eu tentaria um híbrido: começa junto e vai separando os módulos aos poucos."
    new "Eu tentaria um híbrido: começa junto e vai separando os módulos aos poucos."

