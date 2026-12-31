# s07.rpy
# Tempo livre da rota Startup, semana 7 (quarta, almoço, depois da manhã da
# st_17). Fonte: docs/design/intermissoes-startup.md, seção 3 (Semana 7).
# Labels por convenção do motor (logic/intermissao.rpy, im_label_conteudo).
# As recompensas (amizade, pista, registro extra, energia) são aplicadas pelo
# motor depois de cada label; aqui ficam só as falas.

label im_startup_abertura_7:
    $ cam25_foco(0.30, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Quarta, onze e meia. De manhã vocês decidiram o teste de carga, o cofre do token e a exclusão de conta.{/i}"
    "{i}Hoje à tarde a 1.0 vai para as lojas. Até lá, o almoço é seu.{/i}"
    if energia_cansaco():
        "{i}Você boceja antes de abrir o mapa. Hoje o tempo livre vai ser mais curto.{/i}"
    $ cam25_sai(1.0)
    return


# ---------------- mesa ----------------

label im_startup_s7_conversar_st_techlead:
    "{i}Otávio almoça na própria mesa: marmita de vidro de um lado, o gráfico do teste de carga do outro.{/i}"
    show st_techlead neutral at planos_posicao(center_zoom)
    with dissolve
    st_techlead "Senta. Arroz, feijão e um gráfico, o almoço dos campeões."
    st_techlead "Esse gráfico me lembra uma sexta de 2009."
    show st_techlead thinking
    st_techlead "Sexta-feira, seis da tarde. A gente publicou tudo junto: banco de dados novo, tela nova e cobrança nova. "
    st_techlead "Às sete, caiu. A cobrança passou duas vezes pra metade dos clientes, e ninguém sabia qual das três mudanças era a culpada."
    st_techlead "Onze da noite e eu ainda tava lá, sozinho, desfazendo uma coisa de cada vez. O resto da equipe tava num aniversário."
    show st_techlead neutral
    $ cam25_foco(0.50, 0.34, 1.10, t=2.2)
    menu (tipo="conversa"):
        "{i}O garfo dele para no meio do caminho.{/i}"
        "O que ficou daquela noite?":
            st_techlead "O gosto da coxinha das três da manhã. E três regras."
        "Você achou a culpada?":
            st_techlead "A tela nova. A última em que eu fui mexer."
        "Alguém voltou do aniversário?":
            st_techlead "No sábado, com um pedaço de bolo. Aceitei."
    st_techlead "Não publicar na sexta e não publicar tudo junto. Se alguém passa mal, você não sabe qual prato foi."
    st_techlead "E a terceira: depois das nove, ninguém conserta nada. Gente cansada não enxerga erro."
    if energia_cansaco():
        st_techlead "Por isso, come direito hoje e vai cedo pra casa."
    "{i}Ele fecha a marmita e volta o olho para o gráfico. As conexões do banco estão calmas, por enquanto.{/i}"
    call jogos_papo_otavio from _jogos_papo_otavio
    hide st_techlead
    with dissolve
    $ cam25_sai(1.0)
    return


# ---------------- sala de vidro ----------------

label im_startup_s7_ajudar_st_mobile:
    "{i}Na sala de vidro, Davi tem duas abas abertas: o formulário de segurança de dados do Google e o da Apple. Ao lado, um pacote de biscoito pela metade.{/i}"
    show st_mobile neutral at planos_posicao(center_zoom)
    with dissolve
    st_mobile "Que bom que você chegou! A loja quer saber tudo que o app coleta, pra quê e como é que apaga."
    st_mobile "Se a gente responder errado, volta rejeitado. E se responder certo e o app fizer diferente, é pior ainda."
    "{i}Vocês vão campo por campo. E-mail: para entrar na conta. Gastos e categorias: para mostrar o total. Localização e contatos: nada.{/i}"
    show st_mobile thinking
    st_mobile "Pô, e os logs? Eles mandam alguma coisa pessoal?"
    "{i}Você lembra do review da semana passada: o log da sincronização guarda só o id e o status. Vocês marcam \"diagnóstico\" e seguem.{/i}"
    st_mobile "E o \"como apaga\"?"
    "{i}Você escreve: \"Pelo app, em Configurações, Minha conta, Excluir conta. Os dados são apagados em até 15 dias.\" É a mesma resposta que a Bia recebeu de manhã.{/i}"
    show st_mobile neutral
    $ cam25_foco(0.50, 0.36, 1.07, t=5.0)
    st_mobile "Fechou. Agora o link da política de privacidade, que esse eu confiro três vezes."
    if pista_tem("st_p_loja"):
        "{i}No histórico de envios, o mesmo que vocês olharam na semana passada: dois dias de fila na última versão e a rejeição por causa do link.{/i}"
        st_mobile "Esse histórico você já viu comigo. Pô, aquela rejeição eu não quero repetir."
    else:
        "{i}Ele abre o histórico de envios. A última versão do beta ficou dois dias em revisão no Google. Uma anterior voltou rejeitada: faltava o link da política de privacidade.{/i}"
        st_mobile "Dois dias de fila, e ainda rejeitaram a outra por causa de um link! Loja não tem pressa nenhuma."
    "{i}Você abre o link no celular de teste. Carrega. O texto fala dos mesmos 15 dias do formulário.{/i}"
    st_mobile "Então é isso: o link funciona, o formulário bate com o app, e a gente envia hoje. Amanhã, não. Hoje!"
    st_mobile "Só falta o exploratório da Lorena, agora à tarde. Se ela achar alguma coisa, a correção entra antes do envio."

    menu (tipo="conversa"):
        st_mobile "Se fosse só eu aqui, eu ia marcar \"não coleta nada\" só pra acabar logo."
        "Não ia, não.":
            st_mobile "Não ia. Mas eu ia olhar pro botão um tempão."
        "E a loja ia descobrir?":
            st_mobile "A Bia ia. É pior."
        "Todo formulário pede isso da gente.":
            st_mobile "Né? Por isso que é bom fazer em dupla."
    if energia_cansaco():
        "{i}Você esfrega os olhos. Formulário cansa mais do que parece.{/i}"
        st_mobile "Toma, o último biscoito. Hoje você precisa mais do que eu."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s7_conversar_st_mobile:
    show st_mobile thinking at planos_posicao(center_zoom)
    with dissolve
    st_mobile "Fala! Vou ser sincero, eu tô nervoso. É a primeira versão grande que eu mando pra loja aqui na GranaGo."
    st_mobile "Site você conserta, a pessoa dá F5 e pronto. No app, quem instalou fica com o que a gente mandou até a próxima versão passar na revisão."
    "{i}Ele gira o Tijolo na mão, o celular de teste mais antigo da mesa.{/i}"
    show st_mobile neutral
    $ cam25_foco(0.50, 0.34, 1.14, t=1.8, desfoque=3.0)
    menu (tipo="conversa"):
        st_mobile "E se a loja rejeitar?"
        "A gente lê o motivo e manda de novo.":
            st_mobile "É. Eu tô nervoso, mas tem plano."
        "Aí você vai precisar de aprovação.":
            st_mobile "Mano... Essa era minha! Eu tava guardando."
            "{i}Ele ri, e os ombros descem um pouco.{/i}"
        "Que parte te preocupa?":
            st_mobile "O link. Eu sonhei com o link."
    st_mobile "E sábado tem partida online. Pra comemorar ou pra esquecer."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s7_estudar_sala_vidro:
    "{i}Davi preenche formulários na outra ponta. Você abre a documentação das duas lojas.{/i}"
    "{i}No Google, quem envia escolhe a porcentagem: dez, cinquenta, cem. Na Apple, a liberação em fases segue um calendário de sete dias.{/i}"
    "{i}Nas duas, uma versão instalada não volta atrás.{/i}"
    show st_mobile neutral at planos_posicao(right_zoom)
    with dissolve
    st_mobile "Tá lendo sobre liberação em etapas? Pô, melhor coisa já inventada! Deu problema com dez por cento, você para e respira."
    $ cam25_foco(0.75, 0.34, 1.12, t=2.0)
    st_mobile "E o que é novo fica atrás de uma flag. Aí eu desligo de longe, sem mandar outra versão."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.2)
    menu (tipo="vida"):
        "{i}Você desenha no caderno três degraus.{/i}"
        "Pôr um interruptor ao lado.":
            "{i}É a flag. Ele fica maior que a escada, e está certo assim.{/i}"
        "Pôr uma pessoa em cada degrau.":
            "{i}No primeiro, você escreve \"Bia\". Dá vontade de conferir tudo de novo.{/i}"
    return


# ---------------- café ----------------

label im_startup_s7_conversar_st_mentora:
    "{i}No café da esquina, Tainá tem o notebook aberto no texto da tela de exclusão de conta.{/i}"
    show st_mentora thinking at planos_posicao(center_zoom)
    with dissolve
    $ cam25_foco(0.50, 0.34, 1.12, t=0)
    st_mentora "Oi! Senta aí, que eu preciso da sua voz."
    st_mentora "Lê isso aqui em voz alta pra mim, do jeito que tá."
    "{i}Você lê: \"A exclusão da conta implica a eliminação irreversível dos dados vinculados, ressalvadas as hipóteses legais de retenção.\" Na palavra \"ressalvadas\", a língua tropeça.{/i}"
    $ cam25_sai(2.6)
    show st_mentora neutral
    st_mentora "Viu? Você tropeçou. A Bia também vai tropeçar."
    st_mentora "Agora lê a minha versão."
    "{i}\"Quando você apaga a conta, a gente apaga seus gastos em até 15 dias. Se você ligou um banco, essa autorização é cancelada junto. Só fica o que a lei manda guardar.\"{/i}"
    menu (tipo="conversa"):
        st_mentora "Melhor, né?"
        "Dá pra ler sem respirar fundo.":
            st_mentora "Frase curta, palavra de todo dia. É só isso."
        "\"O que a lei manda guardar\" é o quê?":
            st_mentora "Ó, você achou a que falta. Vou dar um exemplo ali."
        "A primeira parecia mais séria.":
            st_mentora "Parecia. Séria é a que a pessoa entende."
    st_mentora "No banco, metade das ligações era gente com medo de um texto que ninguém entendia."
    if energia_cansaco():
        st_mentora "E me promete uma coisa: hoje você não fica até tarde. Ainda tem a semana que vem inteira."
    hide st_mentora
    with dissolve
    return


# ---------------- bandejão ----------------

label im_startup_s7_conversar_st_estudante:
    "{i}No bandejão, Bia está na fila com a bandeja numa mão e o celular na outra.{/i}"
    show st_estudante neutral at planos_posicao(center_zoom)
    with dissolve
    st_estudante "Oi! Chegou na hora do feijão. Vem pra fila comigo!"
    st_estudante "Ah, e obrigada pela resposta de hoje de manhã, sobre apagar a conta."
    st_estudante "Eu mostrei pras meninas da república, e a Rayane, que mora comigo, quase chorou de alívio! Ela achava que o app ia guardar tudo pra sempre."
    show st_estudante thinking
    st_estudante "É que uma vez um site de sorteio vazou o CPF dela. Desde então ela desconfia de qualquer cadastro."
    st_estudante "Quando eu falei \"em até 15 dias\", ela anotou no caderno. Com a data."
    show st_estudante neutral
    $ cam25_foco(0.50, 0.34, 1.10, t=2.2)
    "{i}Ela chega ao caixa, paga e lança na hora.{/i}"
    st_estudante "Bandejão, R$ 4,50. Lançado! Uma vez só."
    st_estudante "Semana que vem chegam os calouros. Eu já tô até ensaiando o que dizer quando me perguntarem que app usar."
    call im_startup_s7_conselho from _im_startup_s7_conselho
    hide st_estudante
    with dissolve
    $ cam25_sai(1.0)
    return

label im_startup_s7_observar_bandejao:
    "{i}Hora do almoço no bandejão. A fila sai pela porta e vai até a escada do subsolo.{/i}"
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    st_estudante "Senta aqui, que dá pra ver a fila inteira. É o melhor camarote do campus."

    "{i}Na saída do caixa, um grupo de cinco paga e lança o almoço no GranaGo. Quarenta pessoas fazem o mesmo nos dez minutos seguintes.{/i}"
    if st_d17_carga:
        "{i}É o horário que você simulou de manhã. Agora ele tem rosto, bandeja e pressa.{/i}"
    else:
        "{i}É o horário que a Lorena te ajudou a escolher de manhã. Agora ele tem rosto, bandeja e pressa.{/i}"
    show st_estudante thinking
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    st_estudante "E isso é uma quarta qualquer, sem aula. Semana que vem já é o primeiro dia do semestre."
    st_estudante "No primeiro dia a fila dobra, vai até lá fora, no ipê. E todo calouro baixa um app de finanças ali mesmo, porque o veterano mandou."
    "{i}Na mesa ao lado, um rapaz lança o almoço, espera, olha a tela e lança de novo.{/i}"
    st_estudante "Viu? Na hora do almoço, ninguém espera dois segundos."
    show st_estudante neutral
    menu (tipo="conversa"):
        "{i}Você anota o horário e o gesto de tocar de novo. Sem nomes.{/i}"
        "Você também não esperava?":
            st_estudante "Eu? Foi assim que eu ganhei dois almoços!"
        "E se a fila dobrar?":
            st_estudante "Se o app aguentar, ele aguenta qualquer coisa."
        "Seu feijão esfriou.":
            st_estudante "Esfriou. Pela ciência."
    hide st_estudante
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s7_conversar_st_qualidade:
    "{i}Lorena almoça devagar, com o caderninho de frases aberto ao lado do prato.{/i}"
    show st_qualidade pesquisa_neutral at planos_posicao(center_zoom)
    with dissolve
    st_qualidade "Oi! Senta, que eu quero te mostrar uma coisa antes de me emocionar aqui sozinha."
    st_qualidade "Lembra do caderninho? Aquele das frases estranhas de avaliação, das queixas de total errado..."
    show st_qualidade pesquisa_thinking
    $ cam25_foco(0.50, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_qualidade "Hoje entrou a primeira avaliação de cinco estrelas de uma tester do beta. Escuta: \"Agora eu confio no total.\""
    st_qualidade "Cinco palavras! Ela podia falar do botão, da cor, e foi falar de confiança."
    "{i}Ela copia a frase com a letra mais caprichada da página. Na folha anterior, da primeira semana: \"o app me julgou pelo café\".{/i}"

    show st_qualidade pesquisa_positive
    menu (tipo="conversa"):
        st_qualidade "Essa eu guardei pra reler no dia ruim."
        "Que dia ruim?":
            st_qualidade "O que vem! Toda versão tem um. Oxe, pessimismo nada, é plano de testes!"
        "Lê de novo.":
            st_qualidade "\"Agora eu confio no total.\" ...Pronto, borrei a página."
        "Qual é a sua preferida?":
            st_qualidade "A do café. Ninguém nunca me fez rir tanto reclamando."
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return


# ---------------- aceleradora ----------------

label im_startup_s7_ajudar_st_ceo:
    "{i}No auditório da Aceleradora Maré, o palco está aceso e a plateia, vazia. Na primeira fila, a mentora da aceleradora espera.{/i}"
    show st_ceo neutral at planos_posicao(center_zoom)
    with dissolve
    st_ceo "Chegou! Hoje é o segundo ensaio, só de perguntas e respostas. Nada de slide."
    st_ceo "Você anota o que eu responder, palavra por palavra. Eu sempre acho que fui melhor do que eu fui."
    if pista_tem("st_p_retencao"):
        st_ceo "E torce pra ela não fazer aquela mesma pergunta do primeiro ensaio. Spoiler: ela vai fazer."
    else:
        st_ceo "No primeiro ensaio ela ouviu tudo e me perguntou uma coisa só. Uma! Tô curioso pra saber se muda."
    hide st_ceo
    with dissolve
    "{i}A mentora levanta a mão. A voz é calma, sem pressa nenhuma.{/i}"
    "{i}\"Dos estudantes que entraram há um mês, quantos ainda usam?\"{/i}"
    "{i}E abaixa a mão. Não pergunta mais nada.{/i}"
    show st_ceo thinking at planos_posicao(center_zoom)
    with dissolve
    st_ceo "Então! Olha, a gente cresceu muito, a festa dos mil foi um marco, o boca a boca nas repúblicas é incrível, e..."
    "{i}Você marca um minuto e vinte. Só no fim vem o número: no beta, 57 por cento voltam a lançar gastos toda semana. Eram 41 antes da correção do lançamento duplicado. Dos que entraram há um mês, nada.{/i}"
    "{i}A mentora agradece e sai para atender o telefone.{/i}"

    show st_ceo serious
    $ cam25_foco(0.28, 0.36, 1.09, t=3.0)
    menu (tipo="conversa"):
        "{i}No caderno, a pergunta dela está sublinhada.{/i}"
        "O número só veio no fim.":
            st_ceo "Um minuto e vinte? Putz."
        "Ela perguntou outra coisa.":
            st_ceo "De quem fica. E eu respondi de quem chega!"
        "Lê você. Eu anotei tudo.":
            st_ceo "...Eu falei \"incrível\" quatro vezes?"
    show st_ceo neutral
    st_ceo "Tá, número primeiro. Amanhã eu treino com o cronômetro."

    if energia_cansaco():
        "{i}Você sente o peso da manhã nos ombros. Vinícius repara.{/i}"
        st_ceo "Vai comer alguma coisa, que o pitch eu ensaio no espelho."
    hide st_ceo
    with dissolve
    $ cam25_sai(1.4)
    return

label im_startup_s7_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(center_zoom)
    with dissolve
    $ cam25_foco(0.50, 0.34, 1.12, t=0)
    menu (tipo="conversa"):
        st_ceo "Ei! Pausa no ensaio. Me diz uma coisa: você fica pro demo day, né?"
        "Claro. Onde eu sento?":
            st_ceo "Atrás da minha mãe. Ela filma com o braço aberto."
        "Fico, se você falar o número primeiro.":
            st_ceo "Golpe baixo! Combinado."
        "Você quer que eu fique?":
            st_ceo "Quero. Preciso de um rosto que já me viu errar."
    st_ceo "É quinta que vem, e a gente é o quarto da fila. Já decorei a ordem de todas as startups."
    $ cam25_sai(2.6)
    show st_ceo thinking
    st_ceo "Eu vou levar a minha mãe. Ela pegou dois ônibus pra me ver formar, então essa ela também não perde."
    st_ceo "Ela vai sentar na primeira fila e filmar na vertical. Já aceitei."

    show st_ceo neutral
    st_ceo "Quando eu quase larguei a faculdade, foi ela que fez a conta do que faltava no mês. À mão, num caderno."
    st_ceo "Quando eu volto a Campinas, ela ainda me mostra o caderno."
    st_ceo "No fundo, o GranaGo é aquele caderno. Só que não perde a página!"
    hide st_ceo
    with dissolve
    return
