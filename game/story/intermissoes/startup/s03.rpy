# s03.rpy
# Tempo livre da rota Startup, semana 3 (sexta à tarde, depois da inspeção).
# Fonte: docs/design/intermissoes-startup.md (seção 3, Semana 3). A pista
# st_p_tunel e a amizade com a Bia do "observar" são dadas pelo motor depois
# do return. A mentoria fica em mentoria.rpy.

label im_startup_abertura_3:
    scene bg startup_coworking_tarde
    with dissolve
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Sexta, três da tarde. A especificação passou pela lupa da [NOME_ST_QUALIDADE] na quarta.{/i}"
    "{i}Na parede de vidro, um post-it sozinho na coluna de perguntas abertas: \"e se ela excluir sem internet?\".{/i}"
    if energia_cansaco():
        "{i}Você boceja antes de abrir o mapa. Hoje o tempo livre vai ser mais curto.{/i}"
    $ cam25_sai(1.0)
    return

label im_startup_s3_conversar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    "{i}[NOME_ST_MOBILE] liga o protótipo da confirmação no Tijolo. A pergunta \"Excluir este gasto?\" aparece com um atraso que ele mede no relógio.{/i}"
    st_mobile "Foi bom o pareamento dessa semana, hein?"
    $ cam25_sai(2.6)
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "Quando você navega, eu erro menos. E quando sou eu que navego, você pergunta tudo."
    st_mobile "Teve umas três que eu fingi que sabia responder."
    show st_mobile neutral at planos_posicao(left_zoom)
    st_mobile "Quer saber um segredo? Meu sonho é fazer um jogo. De ritmo, sobre pegar ônibus."
    st_mobile "Você corre no compasso da música, e o motorista fecha a porta no contratempo. Errou a batida, perdeu o ônibus: vinte minutos de tela preta."
    st_mobile "Realismo, mano! O chefão é a fase \"Botafogo às seis da tarde\"."
    menu (tipo="conversa"):
        st_mobile "Falta o nome. Já tenho seis."
        "Último Ônibus.":
            st_mobile "Dramático! Esse é o nome do chefão."
        "Segura a Porta.":
            st_mobile "Mano! Já ouço o motorista. Entrou na lista."
        "Escreve uma linha de código antes.":
            st_mobile "Pô, golpe baixo. Prioridades!"
    hide st_mobile
    with dissolve
    return

label im_startup_s3_conversar_st_mentora:
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    "{i}[NOME_ST_MENTORA] escreve critérios de aceitação no notebook, um por linha, todos com valores.{/i}"
    st_mentora "Viu aquele post-it sozinho no quadro? \"E se ela excluir sem internet?\" Foi o [NOME_ST_MOBILE] que perguntou."
    show st_mentora thinking at planos_posicao(left_zoom)
    st_mentora "Eu até tenho um palpite, mas não vou responder no chute."
    st_mentora "Quem sabe como o gasto anda entre o celular e a nuvem é o [NOME_ST_TECHLEAD], e ele tá olhando os registros. A gente espera."
    menu (tipo="conversa"):
        st_mentora "O cartão fica parado. Isso te incomoda?"
        "Um pouco. Parece atraso.":
            st_mentora "E é, um pouquinho. Prefiro esse ao de refazer tudo."
        "Não. Pior era chutar.":
            st_mentora "Pior ainda é esquecer que chutou."
        "Dá pra adiantar outra parte?":
            st_mentora "Dá, com internet já dá pra testar. Boa."
    show st_mentora neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.10, t=2.2)
    st_mentora "Por isso que existe essa coluna: a dúvida fica à vista até alguém responder de verdade."
    st_mentora "Bora, me ajuda a reler esse critério? Tem um \"rápido\" escondido aqui que a [NOME_ST_QUALIDADE] vai pegar."
    hide st_mentora
    with dissolve
    $ cam25_sai(1.0)
    return

label im_startup_s3_conversar_st_techlead:
    show st_techlead thinking at planos_posicao(right_zoom)
    with dissolve
    "{i}Na sala de vidro, [NOME_ST_TECHLEAD] tem duas janelas lado a lado: a sua mensagem da semana passada e uma lista longa de registros do servidor.{/i}"
    if st_incidente_sabado:
        "{i}Sábado, 19h40, entrando no túnel, lanche de R$ 7. Ele desce a lista até aquele minuto e para.{/i}"
    else:
        "{i}Sexta, 19h40, entrando no túnel, lanche de R$ 7. Ele desce a lista até aquele minuto e para.{/i}"
    st_techlead "Achei uma coisa no registro daquele minuto."
    menu (tipo="conversa"):
        "{i}Ele bebe um gole de café, sem pressa.{/i}"
        "Conta!":
            st_techlead "Se eu contar, você só imagina."
        "Não conta. Quero ver acontecer.":
            st_techlead "Ah, agora a gente se entendeu."
        "Foi culpa do meu dedo?":
            st_techlead "Dedo nenhum tem culpa. Botão é pra ser tocado."
    st_techlead "Segunda eu junto o [NOME_ST_MOBILE] e três celulares, e aí você vê."
    show st_techlead neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    st_techlead "Veja bem: bug a gente tem que reproduzir, fazer acontecer de novo na frente de todo mundo."
    st_techlead "É como provar o molho antes de servir. Você confia em cozinheiro que diz \"tá bom, eu acho\"?"

    "{i}Ele fecha a lista de registros. Na tela, fica só a sua mensagem, com o horário marcado em amarelo.{/i}"
    st_techlead "E obrigado pelo horário. Sem ele, eu ainda tava procurando agulha num palheiro de três semanas."
    hide st_techlead
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s3_estudar_sala_vidro:
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Do outro lado da sala de vidro, [NOME_ST_TECHLEAD] está mergulhado nos registros. Você pega o canto livre e abre as três versões da história de segunda.{/i}"
    "{i}Na tela, a lista INVEST: Independente, Negociável, Valiosa, Estimável, Pequena, Testável. Seis perguntas para cada cartão.{/i}"
    "{i}A de agrupar os gastos iguais é pequena e dá para testar. Só que os dois almoços continuam na soma.{/i}"
    "{i}A de esconder o repetido é menor ainda. E o que a Bia ganha com ela? Uma lista mais curta e a mesma conta errada.{/i}"
    "{i}\"Como estudante, quero confirmar a exclusão de um gasto errado para voltar a confiar no total.\" Tem valor, é pequena, dá para testar. E ainda sobra o que negociar, como o desenho da confirmação.{/i}"
    menu (tipo="vida"):
        "{i}Sobra uma margem ao lado da lista.{/i}"
        "Anotar o que a lista não faz.":
            "{i}\"Não escreve história. Só mostra onde ela manca.\"{/i}"
        "Anotar o que fazer com a primeira.":
            "{i}\"Guardar para quem toma dois cafés por dia. Só não é desta semana.\"{/i}"
    $ cam25_sai(1.0)
    return

label im_startup_s3_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(center_zoom)
    with dissolve
    "{i}No café, [NOME_ST_CEO] lê um livro de métricas de capa laranja. As páginas estão cheias de sublinhado.{/i}"
    st_ceo "Lição de casa! Tá chegando a segunda reunião com o fundo, e dessa vez eu vou entrar sabendo os números."
    show st_ceo thinking at planos_posicao(center_zoom)
    $ cam25_foco(0.28, 0.36, 1.09, t=3.0)
    st_ceo "Olha esse capítulo: métricas de vaidade. É o número que sobe, fica lindo no slide e não diz nada sobre o negócio."
    st_ceo "Downloads, cadastros, seguidores... Eu tinha os três no meu pitch. Em destaque!"

    menu (tipo="conversa"):
        st_ceo "Sublinhei \"vaidade\" três vezes. Acho que o livro tava falando comigo!"
        "Que número você vai levar, então?":
            st_ceo "Ainda não sei. Tô no capítulo quatro de doze."
        "Leva os três e conta o que eles não dizem.":
            st_ceo "Falar mal do meu próprio slide? Pior que isso é bom."
        "O livro tem razão?":
            st_ceo "Tem, e é isso que irrita!"
    show st_ceo neutral at planos_posicao(center_zoom)
    st_ceo "Número bonito no slide não paga o almoço de ninguém. A Bia ia gostar dessa frase!"
    st_ceo "O próximo capítulo é \"Como não se apaixonar pelo próprio gráfico\". Esse vai doer!"
    hide st_ceo
    with dissolve
    $ cam25_sai(1.4)
    return

label im_startup_s3_conversar_st_estudante:
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    $ cam25_foco(0.75, 0.34, 1.12, t=0)
    "{i}No subsolo do bandejão, [NOME_ST_ESTUDANTE] divide a mesa com uma pilha de listas de exercício. Prova na terça.{/i}"
    st_estudante "Oi! Fala baixo, que aqui é minha sala de estudo. Ninguém desce pro subsolo, só eu e esse ar-condicionado barulhento."
    st_estudante "Sabia que eu sou monitora de Cálculo? Explico derivada pra calouro duas vezes por semana."
    $ cam25_sai(2.6)
    show st_estudante thinking at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        st_estudante "E você, se dá bem com derivada?"
        "Nunca entrou direito na minha cabeça.":
            st_estudante "Entra já. Chega mais."
        "Faço a conta. Explicar, não sei.":
            st_estudante "Então você tá igual a mim no segundo período."
        "Me dou bem, mas quero ouvir a sua versão.":
            st_estudante "Olha que eu cobro a sua depois!"
    st_estudante "Pensa na minha bolsa. Ela caiu faz vinte dias, eram R$ 600. Hoje eu tenho R$ 120."
    st_estudante "Derivada é só quanto o saldo tá mudando agora, em reais por dia. O meu muda pra baixo, isso eu entendo bem."
    st_estudante "Caiu R$ 480 em vinte dias, então são menos R$ 24 por dia, em média. Se começa a cair mais rápido, a derivada fica mais negativa, e eu, mais preocupada."
    show st_estudante neutral at planos_posicao(right_zoom)
    st_estudante "Com os calouros funciona na hora."

    hide st_estudante
    with dissolve
    return

label im_startup_s3_observar_bandejao:
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    st_qualidade "A [NOME_ST_ESTUDANTE] chamou a gente pra descer. O combinado é o mesmo: a gente olha, anota e deixa ela mexer sozinha."
    hide st_qualidade
    with dissolve
    "{i}A escada desce para uma sala de luz fria, com um ar-condicionado barulhento. No meio da escada, o 4G do seu celular some.{/i}"
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}[NOME_ST_ESTUDANTE] divide a mesa com a Rayane, colega de república, e com dois sucos da lanchonete.{/i}"
    st_estudante "Rayane, vou lançar os dois sucos agora, o meu e o seu. Depois a gente acerta."
    "{i}Ela lança dois sucos de R$ 6, um depois do outro. De propósito: um dela, um da Rayane. A rodinha gira um tempo em cada um, mas salva.{/i}"
    "{i}Você anota: dois sucos de R$ 6, iguais, os dois verdadeiros.{/i}"
    "{i}Quando a fila do jantar abre lá em cima, ela sobe, volta com a bandeja e lança o bandejão: R$ 4,50.{/i}"
    "{i}Desta vez a tela trava. A rodinha gira, gira, e não sai do lugar. Ela espera cinco segundos e toca em Salvar de novo.{/i}"
    "{i}A tela destrava. Na lista, dois bandejões de R$ 4,50.{/i}"
    show st_estudante thinking at planos_posicao(right_zoom)
    st_estudante "Égua, de novo!"
    "{i}Ela não reclama mais do que isso. Puxa o caderno de capa de flores e escreve, com letra firme: \"duplicou no subsolo\".{/i}"
    show st_qualidade thinking at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.10, t=2.2)
    menu (tipo="conversa"):
        st_qualidade "Oxe! Dois sucos e dois bandejões. Só pela lista, o que você diria?"
        "Que tem dois pares repetidos.":
            st_estudante "Um par só! Os sucos são meu e da Rayane. Mas eu só sei porque eu lembro."
        "Que eu não sei dizer.":
            st_estudante "Nem eu, se não lembrasse. Um suco é meu, o outro é da Rayane."
    st_estudante "Na lista, um suco é igualzinho ao outro. Quem lembra a diferença é o caderno."
    "{i}Você anota o horário, o lugar, o que ela fez e o que apareceu na tela. Do jeito que o [NOME_ST_TECHLEAD] gosta.{/i}"
    hide st_estudante
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.0)
    return

label im_startup_s3_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    "{i}[NOME_ST_QUALIDADE] espera a fila do suco diminuir, batendo o pé num ritmo que não é de samba.{/i}"
    st_qualidade "Percebeu? É forró, o pé não esquece."
    show st_qualidade thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.36, 1.07, t=5.0)
    st_qualidade "Em Campina Grande, o São João é o maior do mundo. E a gente fala isso sem modéstia nenhuma!"
    st_qualidade "Com quinze anos eu organizei a quadrilha da escola. Eram trinta pares, um sanfoneiro e uma professora de Geografia gritando \"anarriê\"!"
    st_qualidade "Lá da frente dá pra ver tudo: quem sabe o passo, quem copia o vizinho, quem finge."
    show st_qualidade neutral at planos_posicao(left_zoom)
    st_qualidade "Oxe, quem organiza quadrilha sabe testar fluxo. Sempre tem um par que entra na hora errada."
    st_qualidade "E não adianta brigar com o par. Você muda a marcação, e da próxima vez ele entra certo."
    menu (tipo="conversa"):
        "{i}O pé dela recomeça.{/i}"
        "Você ainda dança?":
            st_qualidade "Todo ano! Tiro férias em junho, ninguém marca reunião comigo."
        "Eu seria o par que entra errado.":
            st_qualidade "Então eu mudava a marcação. Já te falei!"
        "Me ensina o passo.":
            st_qualidade "Aqui na fila? Dois pra lá, dois pra cá. Pronto, olha o suco."
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return
