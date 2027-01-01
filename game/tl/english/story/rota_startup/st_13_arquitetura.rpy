# game/story/rota_startup/st_13_arquitetura.rpy:22
translate english st_13_arquitetura_a6b0b10a:

    # st_techlead "Bom dia! Puxa uma cadeira, que hoje a gente descobre por que o almoço da Bia aparece duas vezes."
    st_techlead "Good morning! Pull up a chair, because today we find out why Bia's lunch shows up twice."

# game/story/rota_startup/st_13_arquitetura.rpy:30
translate english st_13_arquitetura_f7e026c6:

    # st_mentora "Eu vim só pra ouvir. Quero entender a causa antes de prometer qualquer coisa pra Bia."
    st_mentora "I only came to listen. I want to understand the cause before I promise Bia anything."

# game/story/rota_startup/st_13_arquitetura.rpy:40
translate english st_13_arquitetura_7fe27083:

    # st_techlead "Veja bem, começa no celular. O app guarda cada lançamento num banco local, dentro do aparelho mesmo. É por isso que a Bia consegue lançar o bandejão até sem sinal."
    st_techlead "You see, it starts on the phone. The app keeps every expense in a local database, right on the device. That's how Bia can log the campus cafeteria even with no signal."

# game/story/rota_startup/st_13_arquitetura.rpy:41
translate english st_13_arquitetura_48cefb80:

    # st_techlead "Quando a internet volta, uma fila de sincronização vai mandando os lançamentos pra nuvem, um por um."
    st_techlead "When the internet comes back, a sync queue sends the expenses to the cloud, one by one."

# game/story/rota_startup/st_13_arquitetura.rpy:42
translate english st_13_arquitetura_45d389e6:

    # st_techlead "E na nuvem não tem servidor ligado o dia inteiro, não. São funções que acordam quando chega um pedido, fazem o trabalho e voltam a dormir, e a gente só paga pelo que roda."
    st_techlead "And in the cloud there's no server running all day long. They're functions that wake up when a request comes in, do the job and go back to sleep, and we only pay for what runs."

# game/story/rota_startup/st_13_arquitetura.rpy:43
translate english st_13_arquitetura_516645fa:

    # st_techlead "Lá no fim do caminho fica o banco relacional, que o provedor cuida pra gente. É ali que mora o total do mês."
    st_techlead "At the very end of the path there's the relational database, which the provider looks after for us. That's where the month's total lives."

# game/story/rota_startup/st_13_arquitetura.rpy:45
translate english st_13_arquitetura_75aedffc:

    # st_techlead "Essa caixa pontilhada ainda é só uma possibilidade. Daqui a pouco a gente volta nela."
    st_techlead "This dotted box is still just a possibility. We'll come back to it in a bit."

# game/story/rota_startup/st_13_arquitetura.rpy:56
translate english st_13_arquitetura_0e4dc753:

    # st_techlead "Agora, o bug. Lembra do horário que você me mandou na sua segunda semana?"
    st_techlead "Now, the bug. Remember the time you sent me in your second week?"

# game/story/rota_startup/st_13_arquitetura.rpy:70
translate english st_13_arquitetura_f9631bfd:

    # st_techlead "Fui olhar o registro daquele minuto e tinha dois pedidos iguais, com poucos segundos de diferença. O mesmo valor, a mesma descrição, o mesmo celular."
    st_techlead "I went to look at the log for that minute and there were two identical requests, a few seconds apart. Same amount, same description, same phone."

# game/story/rota_startup/st_13_arquitetura.rpy:73
translate english st_13_arquitetura_6227c55d:

    # st_techlead "É isso aqui. O app enviou, a resposta se perdeu no caminho, e ele não tem como saber se o servidor recebeu. Na dúvida, manda de novo."
    st_techlead "This is it. The app sent it, the answer got lost along the way, and it can't know if the server got it. When in doubt, it sends it again."

# game/story/rota_startup/st_13_arquitetura.rpy:74
translate english st_13_arquitetura_234cbc6e:

    # st_techlead "Só que o servidor acha que cada envio é um gasto novo. É como pedir uma pizza, a ligação cair e você ligar de novo: se a pizzaria não perguntar o número do pedido, chegam duas."
    st_techlead "Except the server thinks every request is a new expense. It's like ordering a pizza, the call drops and you call again: if the pizza place doesn't ask for the order number, you get two."

# game/story/rota_startup/st_13_arquitetura.rpy:76
translate english st_13_arquitetura_e8533261:

    # st_mobile "E a Bia paga as duas! Pelo menos na tela."
    st_mobile "And Bia pays for both! At least on the screen."

# game/story/rota_startup/st_13_arquitetura.rpy:79
translate english st_13_arquitetura_dcde3e8a:

    # st_techlead "Então me diz: como você evitaria o gasto duplicado? Mas testa antes de me responder."
    st_techlead "So tell me: how would you prevent the duplicate expense? But test it before you answer me."

# game/story/rota_startup/st_13_arquitetura.rpy:81
translate english st_13_arquitetura_cb3b2030:

    # st_techlead "Então me diz: como você evitaria o gasto duplicado?"
    st_techlead "So tell me: how would you prevent the duplicate expense?"

# game/story/rota_startup/st_13_arquitetura.rpy:97
translate english st_13_arquitetura_2f267d2f:

    # st_mobile "Mas a Bia lança no ônibus e no bandejão, que é bem onde o sinal some. Se não der pra salvar, ela esquece o gasto, e o total fica errado pra menos."
    st_mobile "But Bia logs things on the bus and at the campus cafeteria, which is exactly where the signal disappears. If she can't save it, she forgets the expense, and the total comes out too low."

# game/story/rota_startup/st_13_arquitetura.rpy:98
translate english st_13_arquitetura_1a2e16d2:

    # st_techlead "A gente ia trocar um total alto demais por um baixo demais. Pensa no número do pedido da pizza."
    st_techlead "We'd be trading a total that's too high for one that's too low. Think about the pizza's order number."

# game/story/rota_startup/st_13_arquitetura.rpy:115
translate english st_13_arquitetura_93ae778d_1:

    # st_techlead "Isso! Agora, quando o pedido chega repetido, o servidor reconhece."
    st_techlead "That's it! Now, when a repeated request comes in, the server recognizes it."

# game/story/rota_startup/st_13_arquitetura.rpy:106
translate english st_13_arquitetura_170055e0:

    # st_techlead "Isso tem nome, é idempotência. Pode repetir à vontade, que o resultado é o mesmo."
    st_techlead "That has a name, it's idempotency. Repeat it all you want, the result's the same."

# game/story/rota_startup/st_13_arquitetura.rpy:111
translate english st_13_arquitetura_05b87b9a:

    # st_techlead "E os dois cafés de R$ 5 que a Bia toma no mesmo dia? Viram um só, e o total erra pro outro lado."
    st_techlead "And the two R$ 5 coffees Bia has on the same day? They become one, and the total's wrong the other way."

# game/story/rota_startup/st_13_arquitetura.rpy:112
translate english st_13_arquitetura_02ed70c3:

    # st_mobile "É, valor e data não dizem quem é quem. Tem que ser alguma coisa que só aquele lançamento tenha."
    st_mobile "Yeah, amount and date don't say which is which. It has to be something only that expense has."

# game/story/rota_startup/st_13_arquitetura.rpy:121
translate english st_13_arquitetura_b0ba860f:

    # st_techlead "Isso tem nome, é idempotência. Você pode repetir o pedido quantas vezes quiser, o resultado é o mesmo."
    st_techlead "That has a name, it's idempotency. You can repeat the request as many times as you like, the result's the same."

# game/story/rota_startup/st_13_arquitetura.rpy:122
translate english st_13_arquitetura_dbeeac4e:

    # st_mobile "Tipo o número do pedido da pizza! Fechou, eu monto isso na fila."
    st_mobile "Like the pizza's order number! Deal, I'll build that into the queue."

# game/story/rota_startup/st_13_arquitetura.rpy:131
translate english st_13_arquitetura_5518b0a9:

    # st_techlead "Agora, os dados. Cada Gasto leva o id que nasce no celular, o valor, a data e a categoria. E a gente guarda também a origem, se foi manual ou do banco, e quando ele foi criado e excluído."
    st_techlead "Now, the data. Every Expense carries the id that's created on the phone, the amount, the date and the category. And we also keep the source, manual or from the bank, and when it was created and deleted."

# game/story/rota_startup/st_13_arquitetura.rpy:133
translate english st_13_arquitetura_2d3f417d:

    # st_techlead "Antes de seguir, uma pergunta que parece boba: como é que a gente guarda o valor?"
    st_techlead "Before we go on, a question that seems silly: how do we store the amount?"

# game/story/rota_startup/st_13_arquitetura.rpy:141
translate english st_13_arquitetura_1fadde7b:

    # st_mobile "Aí, pra somar o total, eu tenho que converter tudo de volta. E na hora de ordenar, R$ 100 aparece antes de R$ 20, porque o texto compara letra por letra."
    st_mobile "Then, to add up the total, I have to convert everything back. And when sorting, R$ 100 shows up before R$ 20, because text compares character by character."

# game/story/rota_startup/st_13_arquitetura.rpy:144
translate english st_13_arquitetura_69c3833a:

    # st_techlead "Isso. O banco guarda só o número, e quem põe o “R$” é a tela."
    st_techlead "That's it. The database only keeps the number, and the screen's the one that adds the “R$”."

# game/story/rota_startup/st_13_arquitetura.rpy:148
translate english st_13_arquitetura_98a6832a:

    # st_techlead "Soma 0,10 com 0,20 em float pra você ver. Dá 0,30000000000000004."
    st_techlead "Add 0.10 and 0.20 as floats and see. You get 0.30000000000000004."

# game/story/rota_startup/st_13_arquitetura.rpy:149
translate english st_13_arquitetura_99c1403b:

    # st_techlead "Num lançamento só, ninguém percebe. Só que a sobra vai juntando, e uma hora o arredondamento pode cair pro lado errado. E é justo do total errado que a Bia reclama."
    st_techlead "In a single expense, nobody notices. But the leftovers pile up, and one day the rounding can fall the wrong way. And the wrong total is exactly what Bia complains about."

# game/story/rota_startup/st_13_arquitetura.rpy:152
translate english st_13_arquitetura_b4e71e93:

    # st_techlead "Isso. Com número inteiro não sobra nada na conta."
    st_techlead "That's it. With whole numbers there's nothing left over in the math."

# game/story/rota_startup/st_13_arquitetura.rpy:157
translate english st_13_arquitetura_1b23c578:

    # st_techlead "Exato! Guardar dinheiro em float é que nem medir farinha com régua. Centavo é inteiro."
    st_techlead "Exactly! Storing money as a float is like measuring flour with a ruler. Cents are whole numbers."

# game/story/rota_startup/st_13_arquitetura.rpy:161
translate english st_13_arquitetura_16f6ad2c:

    # st_techlead "Faltam dois detalhes. O “Excluído em” guarda a data em que a Bia apagou o gasto. Assim, se um envio atrasado chegar depois, o servidor não ressuscita o almoço."
    st_techlead "There are two details left. “Deleted at” keeps the date when Bia deleted the expense. That way, if a late request arrives afterwards, the server doesn't bring the lunch back from the dead."

# game/story/rota_startup/st_13_arquitetura.rpy:162
translate english st_13_arquitetura_e0de30ba:

    # st_techlead "E depois de um prazo combinado a gente apaga de vez. Foi o que a Tainá e eu decidimos pro RF08 depois da inspeção, pra não guardar nada pra sempre."
    st_techlead "And after an agreed time we delete it for good. It's what Tainá and I decided for RF08 after the inspection, so we don't keep anything forever."

# game/story/rota_startup/st_13_arquitetura.rpy:163
translate english st_13_arquitetura_2c4c7e5a:

    # st_techlead "O outro é o Consentimento: qual é a instituição, o que a pessoa autorizou, até quando vale e quando ela revogou. Só vai existir se um dia tiver importação."
    st_techlead "The other one's Consent: which institution, what the person authorized, how long it lasts and when they revoked it. It'll only exist if there's an import one day."

# game/story/rota_startup/st_13_arquitetura.rpy:164
translate english st_13_arquitetura_004a189a:

    # st_mobile "Mas precisa desse cuidado todo? A lei nem põe dado financeiro na lista de dado sensível."
    st_mobile "But does it need all that care? The law doesn't even put financial data on the sensitive data list."

# game/story/rota_startup/st_13_arquitetura.rpy:165
translate english st_13_arquitetura_629b908f:

    # st_techlead "Não põe, não. Mas, se vaza, dá pra ver quanto a pessoa ganha, onde ela come e quando atrasa o aluguel. É dado pessoal e é sério, então guarda só o necessário."
    st_techlead "No, it doesn't. But if it leaks, you can see how much people make, where they eat and when they're late on the rent. It's personal data and it's serious, so only keep what you need."

# game/story/rota_startup/st_13_arquitetura.rpy:166
translate english st_13_arquitetura_d2a09e4a:

    # st_techlead "Se a gente não guarda, não tem como vazar."
    st_techlead "If we don't keep it, it can't leak."

# game/story/rota_startup/st_13_arquitetura.rpy:185
translate english st_13_arquitetura_2ab88a1b:

    # st_ceo "Time! Acabei de sair da reunião com o fundo, e eles amaram a história da Bia!"
    st_ceo "Team! I just got out of the meeting with the fund, and they loved Bia's story!"

# game/story/rota_startup/st_13_arquitetura.rpy:187
translate english st_13_arquitetura_3e170a1f:

    # st_ceo "Só que perguntaram da importação bancária. Tá todo mundo falando de Open Finance! Quero isso na 1.0. Imagina a Bia sem precisar lançar nada!"
    st_ceo "But they asked about the bank import. Everybody's talking about Open Finance! I want that in 1.0. Imagine Bia not having to log anything!"

# game/story/rota_startup/st_13_arquitetura.rpy:199
translate english st_13_arquitetura_96ece477:

    # st_mobile "Pô, Vinícius, deixa eu te mostrar o que tem dentro desse pedido."
    st_mobile "Man, Vinícius, let me show you what's inside that request."

# game/story/rota_startup/st_13_arquitetura.rpy:200
translate english st_13_arquitetura_6088a93c:

    # st_mobile "Precisa fechar parceria com uma instituição autorizada e fazer uma tela de consentimento, com prazo e com jeito de revogar. E ainda tratar falha: banco fora do ar, consentimento vencido, gasto que chega repetido do banco."
    st_mobile "We'd need a partnership with an authorized institution and a consent screen, with a time limit and a way to revoke it. And we'd have to handle failures too: bank offline, expired consent, repeated expenses coming from the bank."

# game/story/rota_startup/st_13_arquitetura.rpy:201
translate english st_13_arquitetura_6cd9ed90:

    # st_mobile "Se isso entra agora, a exclusão segura e a correção do duplicado vão pra depois do semestre. Não cabe tudo em quatro semanas com o mesmo time."
    st_mobile "If that goes in now, safe deletion and the duplicate fix get pushed to after the semester. It won't all fit in four weeks with the same team."

# game/story/rota_startup/st_13_arquitetura.rpy:203
translate english st_13_arquitetura_ec505f00:

    # st_ceo "Tá, mas sem novidade eu chego no demo day com o quê?"
    st_ceo "Okay, but with nothing new, what do I show up to demo day with?"

# game/story/rota_startup/st_13_arquitetura.rpy:205
translate english st_13_arquitetura_79f47ba3:

    # st_mentora "Você tava na entrevista com os dois. Como a gente conduz isso?"
    st_mentora "You were in the interview with both of them. How do we handle this?"

# game/story/rota_startup/st_13_arquitetura.rpy:217
translate english st_13_negociacao_5ad4013d:

    # st_mobile "Pra caber, eu tenho que cortar o teste do cancelamento e a correção do duplicado. E a Bia continua vendo o almoço duas vezes."
    st_mobile "To make it fit, I have to cut the cancel test and the duplicate fix. And Bia keeps seeing her lunch twice."

# game/story/rota_startup/st_13_arquitetura.rpy:219
translate english st_13_negociacao_eaf8c56f:

    # st_ceo "Então eu ia mostrar uma novidade em cima de um total errado? Não, assim eu não quero."
    st_ceo "So I'd be showing something new on top of a wrong total? No, I don't want it like that."

# game/story/rota_startup/st_13_arquitetura.rpy:221
translate english st_13_negociacao_1b92eef8:

    # st_mentora "Tenta de novo. Fala pra ele o que vai atrasar e acha um caminho que proteja o que a Bia pediu."
    st_mentora "Try again. Tell him what's going to be delayed and find a way that protects what Bia asked for."

# game/story/rota_startup/st_13_arquitetura.rpy:227
translate english st_13_negociacao_3ea54b05:

    # st_ceo "Ué, o documento virou contrato com o universo? O fundo vai perguntar de novo."
    st_ceo "Wait, did the document turn into a contract with the universe? The fund's going to ask again."

# game/story/rota_startup/st_13_arquitetura.rpy:229
translate english st_13_negociacao_e1e78cef:

    # st_mentora "Mas a necessidade continua aí, gente. Tem seis avaliações pedindo pra digitar menos. O que a gente precisa decidir é quando investigar."
    st_mentora "But the need's still there, everyone. There are six reviews asking to type less. What we need to decide is when to look into it."

# game/story/rota_startup/st_13_arquitetura.rpy:235
translate english st_13_negociacao_8b65970c:

    # st_ceo "Um protótipo do consentimento... Investidor gosta de ver que a gente sabe qual é o próximo passo. E eu não prometo uma data que depois não dá pra cumprir."
    st_ceo "A prototype of the consent... Investors like to see that we know what the next step is. And I don't promise a date we can't keep later."

# game/story/rota_startup/st_13_arquitetura.rpy:247
translate english st_13_negociacao_5f73d555:

    # st_mobile "Em uma semana dá pra saber se o parceiro existe e quanto custa. Construir, não dá, mas a base fica protegida."
    st_mobile "In one week we can find out if the partner exists and how much it costs. We can't build it, but the foundation's protected."

# game/story/rota_startup/st_13_arquitetura.rpy:249
translate english st_13_negociacao_301265a9:

    # st_ceo "A data nova eu converso com o fundo, desde que a gente chegue no semestre com o total certo."
    st_ceo "I'll talk to the fund about the new date, as long as we get to the semester with the right total."

# game/story/rota_startup/st_13_arquitetura.rpy:263
translate english st_13_negociacao_9e37cb37:

    # st_mentora "Fechado! Vou escrever no documento quem pediu, o que a gente combinou e por quê, que daqui a um mês ninguém mais lembra dessa conversa."
    st_mentora "Deal! I'll write in the document who asked for it, what we agreed and why, because a month from now nobody will remember this conversation."

# game/story/rota_startup/st_13_arquitetura.rpy:265
translate english st_13_negociacao_a880e495:

    # st_ceo "Então no demo day eu mostro a Bia confiando no total, e o consentimento como próximo passo. Gostei! Dá pra contar essa história."
    st_ceo "So at demo day I show Bia trusting the total, and the consent as the next step. I like it! That's a story I can tell."

# game/story/rota_startup/st_13_arquitetura.rpy:267
translate english st_13_negociacao_8648d287:

    # st_ceo "Então o Otávio me traz uma resposta em uma semana, e eu ajusto a conversa com o fundo. Combinado."
    st_ceo "So Otávio brings me an answer in a week, and I adjust the conversation with the fund. Agreed."

# game/story/rota_startup/st_13_arquitetura.rpy:268
translate english st_13_negociacao_7c350d80:

    # st_ceo "E, se eu pedir coisa demais de novo, me mostra o que vai atrasar, que nem hoje. Eu escuto."
    st_ceo "And if I ask for too much again, show me what's going to be delayed, like today. I'll listen."

# game/story/rota_startup/st_13_arquitetura.rpy:292
translate english st_13_negociacao_70f7d963:

    # st_techlead "Eu que agradeço, você anotou o horário! Sem isso eu tava procurando até agora."
    st_techlead "Thank you, you wrote down the time! Without it I'd still be searching."

# game/story/rota_startup/st_13_arquitetura.rpy:294
translate english st_13_negociacao_36ac4d2e:

    # st_techlead "A versão certa da história é a seguinte: a gente apanhou três meses, até que cada SMS ganhou um número. Se chegasse de novo, o sistema respondia “já feito”. Igual ao que a gente desenhou hoje de manhã."
    st_techlead "The proper version of the story goes like this: we struggled for three months, until every SMS got a number. If it came in again, the system answered “already done”. Just like what we drew this morning."

# game/story/rota_startup/st_13_arquitetura.rpy:299
translate english st_13_negociacao_126c7fb9:

    # st_mobile "Cada lançamento entra na fila com o id dele, e o app tenta enviar. Se falhar, ele vai esperando um pouco mais a cada tentativa."
    st_mobile "Every expense goes into the queue with its id, and the app tries to send it. If it fails, it waits a little longer before each try."

# game/story/rota_startup/st_13_arquitetura.rpy:300
translate english st_13_negociacao_23429716:

    # st_mobile "E só sai da fila quando o servidor confirma. Amanhã a gente pareia nisso, bora?"
    st_mobile "And it only leaves the queue when the server confirms. We'll pair on that tomorrow, shall we?"

# game/story/rota_startup/st_13_arquitetura.rpy:305
translate english st_13_negociacao_21ec19e4:

    # st_mentora "Já tá registrando? Daqui a seis meses isso vai valer ouro."
    st_mentora "Already recording it? Six months from now that'll be worth gold."

translate english strings:

    # game/story/rota_startup/st_13_arquitetura.rpy:146
    old "Número de ponto flutuante (float), que já aceita os centavos."
    new "A floating-point number (float), which already handles the cents."
