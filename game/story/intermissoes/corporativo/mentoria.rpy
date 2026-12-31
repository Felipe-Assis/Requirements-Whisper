# mentoria.rpy
# Arco de mentoria da rota Corporativo: "Causos do SGC", cinco encontros com
# o Jorge (co_legado). Roteiro: docs/design/intermissoes-corporativo.md,
# seção 5. O motor chama im_corporativo_mentoria_<k> antes de avançar o
# arco; depois do label, ele dá a amizade, a pista do passo (co_p_acentos no
# 2, co_p_norte no 3, se a semana ainda permitir) e, no 5, a conquista
# extra. Aqui ficam só as falas.
# Regras de texto: na semana 4 o Jorge está na baia, nas outras no arquivo.
# Antes da co_14 (co_homenagem_jorge == "") nada cita a aposentadoria.
# O ano da história é 2024 (SGC com 16 anos, desde 2008).

label im_corporativo_mentoria_1:
    if im_semana_atual == 4:
        "{i}Na baia do Compasso, [NOME_CO_LEGADO] ocupa a cadeira de visita, com a caneca de 2008 numa mão e um fichário no colo.{/i}"
    else:
        "{i}Na sala do arquivo, [NOME_CO_LEGADO] tira a poeira de uma caixa com a manga da camisa. A caneca de 2008 está na mesa, longe dos papéis.{/i}"
    show co_legado neutral at corp_pos(560, 0.62)
    with dissolve
    $ corp_foco(0.34, 1.12)
    co_legado "Antes de tudo, uma pergunta importante: o seu crachá definitivo chegou?"
    "{i}Você mostra o crachá novo, com foto e tudo.{/i}"
    co_legado "Então já posso te contar a história da Tia Neide. Essa a gente só conta para quem tem crachá definitivo."
    co_legado "A parte do ar-condicionado talvez alguém tenha te contado. Hoje eu conto a outra metade: quem batizou."
    co_legado "Em 2008 a equipe tinha dois DBAs, que andavam de camiseta preta no inverno e no verão."
    co_legado "Um deles chamava todo mundo da limpeza de tia, e a dona Neide era a favorita dele."
    co_legado "Quando a gente descobriu que era ela que desligava o ar às três, ele nem ficou bravo. Fez um cartaz e deu o nome dela para o servidor."
    co_legado "Ele dizia que as duas esquentavam, faziam barulho e nunca iam dormir antes da gente. A dona Neide adorou, pediu até foto!"
    show co_legado thinking at corp_pos(560, 0.62)
    co_legado "Agora a caneca."
    "{i}Ele gira a caneca devagar. Branca, faixa azul, lascada na borda.{/i}"
    co_legado "Esta aqui viu o lançamento, com pão de queijo e o servidor caindo às onze da noite."
    $ corp_foco("co_legado", 1.20, t=2.4, desfoque=4.0)
    co_legado "Viu a greve de 2013, com a fila de senha passando de três mil, e viu a reescrita de 2016 nascer e ser cancelada catorze meses depois."
    co_legado "No código mesmo você só acha metade do SGC. A outra metade é causo que a gente conta no corredor."
    "{i}Você pergunta como alguém de fora tira essa outra metade de dentro de uma pessoa.{/i}"
    show co_legado neutral at corp_pos(560, 0.62)
    co_legado "Do mesmo jeito que você fez com o [NOME_CO_SOLICITANTE] na entrevista: pede para a pessoa contar um episódio."
    co_legado "Se você me pergunta 'quando foi a última vez que isso aconteceu?', eu lembro a data, o nome, até o cheiro da sala."
    co_legado "Agora, se me pergunta 'como funciona a rotina?', eu te dou o manual. E o manual mente, você já viu."
    "{i}Você propõe uma regra simples: toda vez que ele disser \"isso aí tem história\", você anota a data e pede o causo.{/i}"
    co_legado "Fechado! Mas aí eu vou ter que falar menos essa frase, senão não tem caderno que chegue."
    $ cam25_sai()
    menu (tipo="conversa"):
        "Eu compro outro caderno.":
            co_legado "De capa dura, então. Metade eu conto em pé, no corredor."
        "Pode falar igual. Eu escrevo rápido.":
            co_legado "Vamos ver. Tem nome, tem data e tem sobrenome de DBA."
    "{i}No alto de uma página em branco, você escreve “Causos do SGC”. Primeiro a caneca de 2008. Depois, as quedas das três da tarde em 2009 e o DBA que batizou a Tia Neide.{/i}"
    if co_homenagem_jorge == "":
        co_legado "Da próxima vez tem mais. Traz o caderno e uma pergunta boa."
    else:
        co_legado "Até março tem mais. Traz o caderno e uma pergunta boa."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return


label im_corporativo_mentoria_2:
    if im_semana_atual == 4:
        "{i}Na baia do Compasso, [NOME_CO_LEGADO] chega com uma pasta de plástico amarelada debaixo do braço e a abre em cima do teclado de ninguém.{/i}"
    else:
        "{i}Na sala do arquivo, [NOME_CO_LEGADO] está numa escadinha, puxando uma caixa da prateleira mais alta.{/i}"
    show co_legado neutral at (corp_chega(900, 0.52) if im_semana_atual == 4 else corp_pos(900, 0.52))
    with dissolve
    $ corp_foco(0.46, 1.16)
    co_legado "Achei! Eu sabia que estava aqui. Isso aí tem história."
    "{i}Você anota a data no caderno antes que ele continue. Ele percebe e sorri.{/i}"
    co_legado "Boa. A regra está valendo."
    "{i}Ele mostra um relatório impresso de 2014: chamados de manutenção de rede por filial. Na primeira linha, em vez de \"manutenção\", está escrito \"manutenÃ§Ã£o\".{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Lê a primeira linha. Parece palavrão em outra língua, né?" id im_corporativo_mentoria_2_40abce71
        "Manuten... o quê?":
            co_legado "Manutenção! Levei uma tarde para acertar a pronúncia."
        "Parece nome de remédio.":
            co_legado "Remédio pelo menos tem bula."
    co_legado "Isso é de 2014, quando o SGC saiu da Tia Neide e foi para o Oracle novo. Servidor grande, sala refrigerada, e ninguém desligava o ar."
    $ cam25_sai(1.6)
    co_legado "Na migração, o DBA trocou a codificação do banco, que é o jeito de guardar cada letra, principalmente as que têm acento."
    co_legado "O que foi escrito depois ficou certo. Mas o que veio de antes, em alguns campos, passou pela conversão duas vezes."
    co_legado "Aí o 'ç' e o 'ã' viram dois rabiscos cada um."
    "{i}Você pergunta por que ninguém consertou.{/i}"
    show co_legado thinking at corp_pos(900, 0.52)
    co_legado "Porque ninguém lê chamado velho. Era o que se dizia na época."
    co_legado "Até o dia em que a auditoria leu."
    co_legado "Em 2017 pediram os chamados de uma filial, de 2010, e metade dos textos veio assim. Passei um fim de semana explicando acento para auditor!"
    co_legado "Todo dado tem sotaque, sabia? O de 2008 fala até outra língua."
    "{i}No caderno, você escreve a pergunta que fica: antes de mover um dado, por quais mudanças ele já passou?{/i}"
    show co_legado neutral at corp_pos(900, 0.52)
    co_legado "Isso mesmo. E além da codificação tem o formato de data, que aqui dentro já foi dia e mês e já foi mês e dia."
    co_legado "Tem campo reaproveitado, como o 'observação', que em 2012 virou 'número de patrimônio' porque ninguém quis pedir campo novo."
    co_legado "E tem valor mágico. Se você achar um chamado aberto em primeiro de janeiro de 1900, ninguém viajou no tempo. É que alguém não sabia a data."
    if im_semana_atual >= 5:
        co_legado "Lembra da carga do histórico? São duzentas mil descrições, todas com sotaque, e algumas com três!"
    else:
        co_legado "Guarda isso. Um dia alguém vai querer levar essas descrições para um lugar novo, e vai ser bom ter perguntado antes."
    "{i}Ele entrega o relatório para você.{/i}"
    $ corp_foco("co_legado", 1.22, t=1.8)
    co_legado "Fica com ele. Quando alguém duvidar, você mostra a folha."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return


label im_corporativo_mentoria_3:
    if im_semana_atual == 4:
        "{i}Na baia do Compasso, [NOME_CO_LEGADO] puxa uma cadeira para perto do monitor e abre um fichário de capa verde, escrito à mão: \"Relatórios Norte\".{/i}"
    else:
        "{i}Na sala do arquivo, [NOME_CO_LEGADO] abre na mesa um fichário de capa verde, escrito à mão: \"Relatórios Norte\".{/i}"
    if im_semana_atual != 4:
        scene bg sala_arquivo_mesa
        with corte_de_plano
    show co_legado neutral at corp_pos(800, 0.62)
    with dissolve
    $ corp_foco(0.42, 1.12)
    co_legado "Hoje o causo tem número. A [NOME_CO_QUALIDADE] me disse que você gosta de número."
    co_legado "Lembra da rotina das 72 h, que fecha sozinha chamado de senha sem resposta?"
    co_legado "Em 2014, naquela migração dos acentos, o servidor novo veio no horário de Brasília. Eu desconfio que foi aí que a rotina passou a gravar o fechamento nesse horário."
    co_legado "Manaus está uma hora atrás da gente. O chamado abre às dez, no horário de lá, e 72 horas depois a rotina fecha e grava onze, no horário daqui."
    co_legado "Aí, no relatório das filiais do Norte, chamado de senha leva 73 horas. Uma hora a mais que a regra, sempre."
    "{i}Ele mostra uma folha com a coluna de tempo médio. Manaus: 73. Porto Velho: 73. Belém, que usa o horário de Brasília: 72.{/i}"
    show co_legado thinking at corp_pos(800, 0.62)
    co_legado "Em 2015 a supervisora de Manaus ligou reclamando que a equipe dela parecia mais lenta, e não era. Depois ainda mandou o relatório por malote."
    co_legado "A gente desconfiou do fuso, riu e não foi atrás. Pôs o apelido de 'hora do Norte', e virou piada de corredor."
    $ corp_foco(0.70, 1.12, t=3.2, desfoque=0)
    co_legado "E ninguém registrou, nem por e-mail. Nem eu."
    show co_legado neutral at corp_pos(800, 0.62)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Depois que o bug ganha apelido, ninguém conserta mais." id im_corporativo_mentoria_3_6fcde471
        "Dava para consertar naquele dia?":
            co_legado "Nem precisava consertar naquele dia. Ninguém morre por causa de uma hora a mais num relatório."
        "E a supervisora de Manaus, ficou sem resposta?":
            co_legado "Ficou. A gente riu do apelido e esqueceu de ligar de volta."
    co_legado "Só precisava escrever o que acontece, desde quando, quem sofre com isso e quem decide."
    co_legado "Aí um dia alguém, com tempo e com teste, vai lá e decide."
    "{i}No caderno, você abre três colunas: causa, impacto, dono. Na primeira linha: hora do Norte. Suspeita de fuso gravado errado desde 2014. Relatório das filiais do Norte. Dono: a definir.{/i}"
    $ corp_foco("co_legado", 1.16, t=2.0)
    co_legado "'A definir' já é melhor do que piada. Pelo menos alguém vai perguntar quem."
    if im_semana_atual == 4:
        show co_legado thinking at corp_pos(800, 0.62)
        "{i}Ele olha o relógio da parede. Depois o celular. Depois o relógio de novo.{/i}"
        co_legado "Ainda tenho uma papelada do RH para assinar hoje. Coisa chata, nada de mais."
        co_legado "Tem coisa que eu preciso contar para alguém antes de... bom. Antes de esquecer."
        co_legado "Enfim, me pergunta outra coisa, vai. Qualquer coisa, menos o RH."
    elif im_semana_atual >= 6:
        co_legado "E agora a hora do Norte tem prova! O teste de caracterização de vocês pegou a hora a mais."
        co_legado "A gente passou nove anos brincando com aquilo e vocês foram lá e conferiram."
        co_legado "Até março eu quero ver isso registrado direito. Depois quem decide é quem ficar."
    else:
        co_legado "Até março eu quero contar todos esses. Depois vai depender do caderno."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


label im_corporativo_mentoria_4:
    if im_semana_atual == 4:
        "{i}Na baia do Compasso, [NOME_CO_LEGADO] já arrumou a mesa: dois cafés, o notebook aberto numa página em branco do wiki e um bloco de papel.{/i}"
    else:
        "{i}Na sala do arquivo, [NOME_CO_LEGADO] já arrumou a mesa: dois cafés, o notebook aberto numa página em branco do wiki e um bloco de papel.{/i}"
    if im_semana_atual != 4:
        scene bg sala_arquivo_mesa
        with corte_de_plano
    show co_legado neutral at corp_pos(800, 0.62)
    with dissolve
    $ corp_foco(0.42, 1.14)
    co_legado "Março está aí, e eu quero começar pelo causo que mais me preocupa: a rotina das 72 h."
    if co_conq_memoria:
        co_legado "Na quarta depois da festa eu gravei o da Tia Neide com a [NOME_CO_QUALIDADE]. A gente riu muito."
        co_legado "Se a Tia Neide parar amanhã, o causo não diz onde fica o rack, o que roda nela nem para quem ligar."
    else:
        co_legado "Vinte e cinco anos de casa, e quase nada escrito. Não paro de pensar nisso desde a festa."
        co_legado "Chega de adiar. Quero começar hoje, e pelo que dá mais medo."
    show co_legado thinking at corp_pos(800, 0.62)
    co_legado "O causo a pessoa ouve e ri. Já a página tem que responder outra pergunta: o que eu faço com isso?"
    "{i}Você propõe um modelo de seis campos. Ele lê a lista devagar, como quem confere um roteiro.{/i}"
    "{i}Um: o que faz.{/i}"
    co_legado "Ela fecha sozinha o chamado de senha que está há 72 horas sem resposta do solicitante. São uns trezentos por semana."
    "{i}Dois: quando e por que nasceu.{/i}"
    co_legado "Em março de 2013, por causa da greve. A central estava pela metade, e a fila de senha tinha mais de três mil chamados. Escrevi numa quinta e subi na sexta."
    "{i}Três: onde está.{/i}"
    co_legado "No banco, com o nome TRG_FECHA_SENHA_72H. Roda num job de hora em hora e grava a data em que as 72 se completaram. Quem procurar na tela não acha."
    "{i}Quatro: o que mudou depois.{/i}"
    co_legado "Faz poucas semanas, vocês decidiram que a rotina grava uma descrição padrão e que o autor aparece como 'sistema'. Escreve com a data."
    "{i}Cinco: o que quebra se mexer.{/i}"
    $ corp_foco("co_legado", 1.22, t=2.4, desfoque=4.0)
    co_legado "A fila de senha volta a crescer. E o relatório mensal da diretoria conta esses fechamentos, então muda também."
    co_legado "E tem a hora do Norte: mexeu no horário da rotina, mexeu no relatório de Manaus."
    "{i}Seis: quem sabe mais.{/i}"
    show co_legado neutral at corp_pos(800, 0.62)
    co_legado "Aqui eu pus o meu nome. Põe o seu logo embaixo, com a data."
    "{i}Você escreve o seu nome embaixo do dele, com a data de hoje.{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Olha aí. Não tem graça nenhuma, mas agora ajuda." id im_corporativo_mentoria_4_488a4fbe
        "Dava para pôr um pouco de graça.":
            co_legado "No rodapé, então. Lá quem manda sou eu."
        "Sem graça, mas eu entendi tudo.":
            co_legado "Então está pronta. Eu tinha medo de só eu entender."
    co_legado "Se daqui a cinco anos alguém resolver desligar essa rotina numa sexta à tarde, eu espero que pelo menos leia esta página antes."
    "{i}Ele salva a página. O primeiro causo do wiki com os seis campos preenchidos.{/i}"
    co_legado "Da próxima vez a gente olha o resto, tudo o que ainda só existe aqui dentro."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


label im_corporativo_mentoria_5:
    if im_semana_atual == 4:
        "{i}Na baia do Compasso, [NOME_CO_LEGADO] abre uma folha de papel grande sobre duas mesas juntas.{/i}"
    else:
        "{i}Na sala do arquivo, [NOME_CO_LEGADO] abriu uma folha de papel grande na mesa, presa nas pontas por quatro fichários.{/i}"
    if im_semana_atual != 4:
        scene bg sala_arquivo_mesa
        with corte_de_plano
    show co_legado neutral at corp_pos(800, 0.62)
    with dissolve
    $ corp_foco(0.44, 1.10)
    co_legado "Hoje é o último da série, e eu quero fazer uma lista que me assusta: tudo o que hoje só eu sei."
    co_legado "Eu vou falando e você escreve, depois a gente organiza."
    "{i}Ele começa a contar nos dedos.{/i}"
    co_legado "Primeiro, a rotina das 72 h. Essa já tem página, a gente fez."
    co_legado "Depois, o cálculo do SLA, com os feriados escritos à mão. Foi numa sexta à noite, em 2010, com o Carnaval contando como dia útil."
    co_legado "Tem a integração com o RH, que bloqueia o acesso de quem sai da empresa. Dessa ninguém lembra, até o dia em que ela para."
    co_legado "A réplica na Tia Neide, que alimenta pelo menos três relatórios. E eu não juro que são só três."
    co_legado "E os 14 relatórios. Tem um que vai para a diretoria todo dia primeiro."
    $ cam25_sai(1.6)
    "{i}Você desenha uma tabela com três colunas: o que quebra, quem percebe, com que frequência acontece.{/i}"
    show co_legado thinking at corp_pos(800, 0.62)
    co_legado "Se a integração com o RH parar, ninguém bloqueia o acesso de quem saiu. Quem percebe é a auditoria, tarde demais. E acontece a cada desligamento."
    co_legado "Nos feriados, o que quebra é o prazo do SLA, e quem percebe é a [NOME_CO_SUPERVISORA], no relatório. Isso é uma vez por ano, na virada."
    co_legado "Se o relatório não sai, a diretoria fica sem reunião, e todo mundo percebe no dia primeiro. Esse é todo mês."
    co_legado "E se a Tia Neide parar, quebra um relatório ou outro. Quem é que percebe? Ninguém sabe, e esse é o problema."
    "{i}Vocês marcam os cinco assuntos mais arriscados. Para cada um, falta a mesma coisa: uma segunda pessoa.{/i}"
    show co_legado neutral at corp_pos(800, 0.62)
    co_legado "A integração com o RH fica com o [NOME_CO_DEV]. Ele já leu o código e não fugiu!"
    co_legado "Os relatórios e a réplica andam juntos, então vão os dois para a [NOME_CO_QUALIDADE]. Ela vai documentar até a cor da fonte."
    co_legado "As regras da central, com os feriados do SLA, vão para a [NOME_CO_MENTORA]. Ela começou na central, sabe onde dói."
    co_legado "E a página das 72 h fica com você, enquanto durar o estágio. Metade dela você já escreveu."
    co_legado "Eu reviso tudo até março, um assunto por semana."
    "{i}Você lê o mapa inteiro em voz alta. Cinco assuntos, quatro duplas, uma data para cada um.{/i}"
    co_legado "Eu até podia escrever quinhentas páginas sobre o SGC, mas quem ia ler tudo isso? A gente ia continuar com o mesmo problema do fator ônibus."
    "{i}Ele imprime o mapa na impressora do subsolo, que range mas funciona. Pega a caneta e assina embaixo, com a data.{/i}"
    co_legado "Em 2008, quando falavam no SGC, era sempre o meu nome que aparecia. Olha quanta gente aqui no papel comigo agora."
    $ corp_foco("co_legado", 1.16, t=1.8)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Março já não me assusta tanto." id im_corporativo_mentoria_5_6cd7c058
        "A mim, ainda assusta um pouco.":
            co_legado "Então a gente divide. Uma semana você, uma semana eu."
        "Agora quem tem história sou eu.":
            co_legado "Tem mesmo. Anota a data."
    if im_semana_atual == 8:
        co_legado "E hoje à noite tem janela. Vamos ver como é que o nosso mapa se sai."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return
