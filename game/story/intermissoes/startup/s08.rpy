# s08.rpy
# Tempo livre da rota Startup, semana 8 (quarta, primeiro dia do semestre,
# depois do pico da st_18; véspera do demo day). Fonte:
# docs/design/intermissoes-startup.md, seção 3 (Semana 8). Sem estudar nesta
# semana. Labels por convenção do motor (logic/intermissao.rpy); as
# recompensas são aplicadas pelo motor depois de cada label.

label im_startup_abertura_8:
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    if st_d17_carga:
        "{i}Quarta, uma e meia. O pico do primeiro dia passou sem ninguém notar. Amanhã é o demo day.{/i}"
    else:
        "{i}Quarta, uma e meia. O pico passou depois de vinte minutos de aperto. Amanhã é o demo day.{/i}"
    "{i}É o último tempo livre antes do palco. A cidade está cheia de calouros com mochila nova.{/i}"
    if energia_cansaco():
        "{i}Você boceja antes de abrir o mapa. Hoje o tempo livre vai ser mais curto.{/i}"
    $ cam25_sai(1.0)
    return


# ---------------- mesa ----------------

label im_startup_s8_conversar_st_mobile:
    "{i}Davi não tira o olho do painel. A perna balança embaixo da mesa sem parar.{/i}"
    show st_mobile neutral at planos_posicao(center_zoom)
    with dissolve
    st_mobile "Viu o número? Viu?"
    st_mobile "Já tem três mil pessoas cadastradas, e um botão ali fui eu que fiz. Três mil, mano!"
    if not st_d17_carga:
        show st_mobile thinking
        st_mobile "Tá, teve os vinte minutos de lista lenta, ainda tô digerindo. Mas ninguém perdeu gasto, e isso eu não troco por nada."
        show st_mobile neutral
    st_mobile "Quando eu entrei aqui, eram duzentas pessoas usando. Eu lia tanta avaliação que já sabia o nome de metade."
    $ cam25_foco(0.62, 0.34, 1.12, t=2.0)
    menu (tipo="conversa"):
        "{i}Ele mostra o celular: uma mensagem da mãe, com três pontos de exclamação, perguntando se o app dele é o do jornal da faculdade.{/i}"
        "Conta a verdade pra ela.":
            st_mobile "Que não é o do jornal, é o do grupo da república da Bia? Aí ela vai me ligar perguntando o que é, mano. Tá, eu explico no domingo."
        "Deixa ela achar que é.":
            st_mobile "Vou deixar, sim. A essa hora ela já deve ter contado pra rua toda, e eu não vou estragar."
        "Qual botão é o seu?":
            st_mobile "O de salvar! Eu refiz esse botão umas seis vezes. Hoje eu fiquei vendo o número subir, cada um tocando nele, e quase chorei."
    st_mobile "Hoje o app não travou, trabalhou. Tá, essa foi péssima. Tô com sono demais pra fazer melhor."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.4)
    return

label im_startup_s8_conversar_st_techlead:
    "{i}Otávio está com o painel aberto e a caneca esmaltada na mão, como sempre. Só que hoje ele sorri para o gráfico.{/i}"
    show st_techlead neutral at planos_posicao(center_zoom)
    with dissolve
    if st_d17_carga:
        st_techlead "Sabe o que eu mais gostei? Quase ninguém percebeu que teve um pico hoje."
        st_techlead "Fiquei de olho no grupo da república, e ninguém escreveu nada. Nem o telefone tocou! Quando ninguém lembra que o banco existe, eu fico feliz."
        st_techlead "O teste da semana passada achou o limite de conexões antes dos calouros, e deu tempo de corrigir."
    else:
        show st_techlead thinking
        st_techlead "Foram vinte minutos de gente esperando a lista, com a bandeja na mão."
        st_techlead "O teste achou o problema, e a correção ficou na fila. Aí não adianta ter testado."
        st_techlead "Isso eu já sabia, e fui aprender de novo hoje, aos cinquenta."
        show st_techlead neutral
    $ cam25_foco(0.50, 0.36, 1.08, t=4.0)
    st_techlead "Veja bem: se alguém tem que parar de almoçar pra reclamar do app, é porque alguma coisa já deu errado do nosso lado."
    menu (tipo="conversa"):
        "{i}Ele bebe um gole e olha o horário no canto do painel.{/i}"
        "Amanhã você sobe no palco?":
            st_techlead "Eu? De jeito nenhum! Eu vou ficar lá no fundo, com o painel aberto no colo, caso a demonstração resolva travar."
        "Tá com orgulho?":
            st_techlead "Tô, sim. Do Davi, então, nem se fala! Só não conta pra ele, que ele vai passar a semana inteira me lembrando disso."
        "E a caneca?":
            st_techlead "Essa aqui é de 1998 e nunca me deu problema nenhum. Já mudei de emprego, de casa e de computador, e ela veio junto."
    st_techlead "Hoje eu saio às seis. Amanhã tem palco, e palco eu deixo pro Vinícius."
    hide st_techlead
    with dissolve
    $ cam25_sai(1.2)
    return


# ---------------- sala de vidro ----------------

label im_startup_s8_conversar_st_mentora:
    "{i}Na sala de vidro, Tainá cobriu uma parede inteira com post-its: coral, amarelo e verde. São as oito semanas, da primeira entrevista ao pico de hoje.{/i}"
    show st_mentora neutral at planos_posicao(center_zoom)
    with dissolve
    st_mentora "Chegou bem na hora. Tô rascunhando a retrospectiva das oito semanas."
    st_mentora "Me conta: se a gente começasse tudo de novo amanhã, o que você ia fazer diferente?"
    menu (tipo="conversa"):
        "Pediria ajuda mais cedo, em vez de tentar tudo por conta própria primeiro.":
            show st_mentora thinking
            st_mentora "Boa! Eu sei que dá vergonha de chamar alguém, mas ela passa em cinco minutos. Quando eu tento resolver tudo sem ajuda, lá se vai uma noite."
            st_mentora "Vou pôr isso num post-it verde. Verde é \"já sei\", mas essa a gente vive esquecendo."
        "Ia mais vezes ao bandejão ver a Bia usando o app.":
            show st_mentora thinking
            st_mentora "Também acho. Toda vez que alguém foi lá, voltou com alguma coisa que a entrevista não pegou."
            st_mentora "Tem coisa que a pessoa nem lembra de contar. Só vendo mesmo."
        "Testaria o pico com mais folga, antes de tudo ficar apertado.":
            show st_mentora thinking
            st_mentora "É verdade. A gente fez o teste, mas fez colado no lançamento."
            st_mentora "Da próxima vez, o teste de carga entra no plano junto com a tela, e não no fim."
    show st_mentora neutral
    $ cam25_foco(0.28, 0.36, 1.09, t=3.0)
    st_mentora "E sabe o que eu não mudaria? A gente ter ouvido antes de construir."
    st_mentora "E eu não tô juntando esses papéis pra ver de quem foi a culpa, viu? Eu só quero que a próxima vez seja mais leve."
    if energia_cansaco():
        st_mentora "E que ninguém chegue no fim com essa cara de semana longa. Hoje você sai cedo, combinado?"
    hide st_mentora
    with dissolve
    $ cam25_sai(1.4)
    return


# ---------------- bandejão ----------------

label im_startup_s8_conversar_st_estudante:
    "{i}Bia está numa mesa do canto, cercada de calouros com as listas da monitoria de Cálculo. Quando você chega, ela respira fundo.{/i}"
    show st_estudante thinking at planos_posicao(center_zoom)
    with dissolve
    $ cam25_foco(0.50, 0.34, 1.12, t=0)
    st_estudante "Oi! Pode sentar. Eu tô ensaiando a fala de amanhã de cabeça, e a cada cinco minutos eu esqueço tudo."
    st_estudante "Égua, eu nunca subi num palco! Na escola eu fugia até de apresentação de grupo."
    $ cam25_sai(2.6)
    show st_estudante neutral
    st_estudante "Mas agora há pouco uma caloura me perguntou: \"Esse app aí, o total dele mente?\""
    st_estudante "Dois meses atrás eu ia dizer que sim, por causa daquele almoço de R$ 20 que duplicou no ônibus."
    if st_plantao and st_plantao["decisao"] == "desligar":
        st_estudante "Falei que agora o almoço do ônibus entra uma vez só. E avisei que por enquanto não dá pra apagar."
    elif st_plantao and st_plantao["decisao"] == "esperar":
        st_estudante "Mostrei como eu confiro no caderno. Depois do susto de hoje, eu é que não vou mandar ninguém confiar de olho fechado!"
    elif st_plantao:
        st_estudante "Contei da ligação que eu fiz pra vocês. Falei que hoje à noite vou conferir se dá pra apagar o almoço certo."
    else:
        st_estudante "Aí eu falei: agora não. E é verdade!"

    menu (tipo="conversa"):
        "{i}Ela olha para a folha da fala, toda riscada.{/i}"
        "Conta isso amanhã.":
            st_estudante "Só isso? Ué, isso eu sei contar! Eu tava aqui tentando escrever bonito, e ficou parecendo discurso de formatura."
        "E se você esquecer?":
            st_estudante "Aí eu abro o caderno, que tá tudo escrito lá. Tomara que ninguém ache estranho eu falar de app com um caderno na mão."
        "Quer ensaiar comigo?":
            st_estudante "Quero! Mas faz cara de investidor, tá? O Vinícius ensaiou comigo rindo o tempo todo, e aí não adianta."
    st_estudante "Acho que amanhã eu conto só o que aconteceu, com o valor e tudo."
    hide st_estudante
    with dissolve
    return

label im_startup_s8_observar_bandejao:
    "{i}Primeiro dia do semestre. O bandejão está barulhento, e a fila ainda chega perto da escada, mesmo depois do almoço.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    st_qualidade "Senta aqui do meu lado. É só olhar e anotar, sem ajudar."
    st_estudante "São três calouros da minha monitoria. Eles tão comparando app de finanças desde a fila."
    hide st_qualidade
    hide st_estudante
    with dissolve
    "{i}Na mesa da frente, três calouros com mochila nova põem os celulares lado a lado. Três apps diferentes, três telas de cadastro.{/i}"
    "{i}Um deles desiste do primeiro app na terceira tela: pediu o CPF antes de mostrar qualquer coisa.{/i}"
    "{i}O segundo fica aberto mais tempo. Tem gráfico colorido, mas o calouro não acha onde lançar o almoço.{/i}"
    show st_estudante thinking at planos_posicao(right_zoom)
    with dissolve
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    st_estudante "Ele vai perguntar pra mim, eu sei que vai."
    "{i}E pergunta. [NOME_ST_ESTUDANTE] aponta para o próprio celular. “Eu uso o GranaGo. Tenta lançar o almoço aí e vê se você acha o total.”{/i}"
    hide st_estudante
    with dissolve
    $ cam25_sai(1.0)
    "{i}O calouro abre o GranaGo. Você acompanha cada toque, do cadastro ao primeiro gasto.{/i}"
    "{i}E-mail e senha. Uma tela explicando o que o app guarda e como apagar. Ele lê a frase curta da Tainá até o fim.{/i}"
    "{i}Na tela principal, ele procura alguma coisa com o dedo no ar. Você anota: parou quatro segundos no total do mês, como quem procura um saldo.{/i}"
    "{i}Depois toca no botão de novo gasto. Digita 4,50. Escolhe \"Alimentação\". Salvar.{/i}"
    "{i}O almoço aparece uma vez só, e o total muda na hora. Ele mostra a tela para o amigo, sem dizer nada.{/i}"
    show st_qualidade thinking at planos_posicao(left_zoom)
    with dissolve
    if mentoria_feitos() >= 4:
        st_qualidade "Anota aí: ele usou o app pela primeira vez e conseguiu sozinho, em um minuto e meio! Você viu que ele parou bem onde o Ítalo travou?"
    else:
        st_qualidade "Anota aí: ele usou o app pela primeira vez e conseguiu sozinho, em um minuto e meio! Você viu que ele parou pra procurar um saldo?"
    menu (tipo="conversa"):
        "{i}No caderno, você escreve: \"veterana recomendou\", \"CPF cedo afasta\", \"procurou saldo\". Sem nomes.{/i}"
        "Ele queria saber quanto ainda tem.":
            st_qualidade "Oxe, isso! E a gente mostra quanto já foi. Quem chega não fala \"total do mês\" mesmo. Isso vai pra retrospectiva."
        "Ele leu a frase da Tainá até o fim.":
            st_qualidade "Eu vi! Conta isso pra ela, que ela refez essa frase umas dez vezes. E o saldo eu levo pra retrospectiva."
    hide st_qualidade
    with dissolve
    return

label im_startup_s8_conversar_st_qualidade:
    "{i}Lorena tem o tablet apoiado no copo de suco e lê avaliações em voz baixa, como quem corrige redação.{/i}"
    show st_qualidade neutral at planos_posicao(center_zoom)
    with dissolve
    st_qualidade "Oi! Chegou a melhor hora: saíram as primeiras avaliações da 1.0."
    st_qualidade "Nota 4,6 nas últimas cinquenta. Cinquenta! Semana passada eu comemorava quando chegavam três."
    show st_qualidade thinking
    st_qualidade "E cadê a evidência? Tá aqui: das cinquenta, nenhuma falou de total errado."
    if st_plantao:
        st_qualidade "Mas a ligação da [NOME_ST_ESTUDANTE] não aparece aqui, viu? Se eu lesse só a loja, nem ia saber do problema na hora de apagar."
    if not st_d17_carga:
        st_qualidade "Três falam de lista lenta na hora do almoço. É justo. Foram vinte minutos, eu também ia ficar brava."
    else:
        st_qualidade "A mais crítica reclama da cor do botão. Oxe, essa eu aceito sorrindo!"
    show st_qualidade neutral
    $ cam25_foco(0.50, 0.36, 1.07, t=5.0)
    st_qualidade "Teve uma que eu já copiei pro caderninho: \"o app que não me faz sentir burra com dinheiro\"."
    menu (tipo="conversa"):
        "{i}Ela relê a frase em silêncio.{/i}"
        "Ela fala de vergonha, não do app.":
            st_qualidade "É, ela nem conta o que o app faz. E sabe que eu já me senti assim? Na fila do banco, com o papel na mão."
        "Você vai responder?":
            st_qualidade "Vou, mas ainda não sei o quê. Comecei três vezes, e tudo que eu escrevo parece propaganda. Acho que vou só agradecer."
        "Quantas cabem nesse caderninho?":
            st_qualidade "Faltam três folhas! Já tô escrevendo na capa. O próximo quem vai comprar é a empresa, que eu vou pedir nota."
    st_qualidade "Pra mim é a frase do ano, viu? É por isso que eu gosto de testar com gente."
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return


# ---------------- aceleradora ----------------

label im_startup_s8_ajudar_st_ceo:
    "{i}Ensaio geral na Aceleradora Maré. Hoje o telão está ligado de verdade, e a logo da GranaGo ocupa a parede inteira.{/i}"
    show st_ceo neutral at planos_posicao(center_zoom)
    with dissolve
    st_ceo "Que bom que você veio! Eu preciso de alguém sem medo de me corrigir."
    st_ceo "São duas tarefas. Você confere os números do slide com o painel, e depois me faz as perguntas mais chatas que conseguir."
    hide st_ceo
    with dissolve
    "{i}Você abre o painel no celular e vai slide por slide.{/i}"
    "{i}Cadastros: mais de três mil, depois de hoje. Bate. Estudantes que fecharam o mês com o total conferido: 312. Bate.{/i}"
    "{i}Retenção semanal: no slide, 75 por cento. No painel, 57.{/i}"
    show st_ceo serious at planos_posicao(center_zoom)
    with dissolve
    st_ceo "Não. Não, não, não! Eu inverti os dígitos?"
    menu (tipo="conversa"):
        "{i}Você põe o celular ao lado do slide.{/i}"
        "Cinquenta e sete. Confere comigo.":
            st_ceo "Cinquenta e sete. É, tá certo aí. Eu digitei isso à uma da manhã, só pode ter sido."
        "57 também é bom.":
            st_ceo "É bom, né? E eu nem ia saber responder se me perguntassem de onde saiu o 75."
        "Quem mais viu esse slide?":
            st_ceo "Só a minha mãe. Ela achou lindo, mas ela acha tudo lindo! Ainda bem que ela não mandou no grupo da família."
    st_ceo "Meu, imagina eu falando 75 no palco e alguém da primeira fila abrindo o nosso painel. Fim de carreira!"
    show st_ceo neutral
    $ cam25_foco(0.50, 0.34, 1.14, t=1.8, desfoque=3.0)
    "{i}Ele corrige o slide na hora. Depois, você faz as perguntas chatas: de onde vem o número, quantas pessoas são, o que acontece se a internet cair na demo.{/i}"
    "{i}No fim do ensaio, a mentora da aceleradora levanta a mão de novo.{/i}"
    "{i}\"Dos estudantes que entraram há um mês, quantos ainda usam?\"{/i}"
    if pista_tem("st_p_retencao"):
        st_ceo "No beta, cinquenta e sete por cento voltam toda semana. Em trinta dias eram vinte e dois, mas isso é de todo mundo. De quem entrou depois do conserto eu ainda não sei, e dos calouros de hoje eu te digo em trinta dias."
        "{i}A mentora acena e baixa a mão.{/i}"
        st_ceo "Viu? Número primeiro! Treinei com o cronômetro, como a gente combinou."
    else:
        show st_ceo thinking
        st_ceo "Então, a gente teve a festa dos mil, depois os cadastros subiram muito, e hoje..."
        "{i}Você mostra o caderno com uma palavra escrita: \"número\". Ele para no meio da frase.{/i}"
        st_ceo "Desse grupo de um mês atrás eu ainda não tenho o número. O que eu tenho é do beta: cinquenta e sete por cento voltam toda semana."
        "{i}A mentora acena. Vinícius solta o ar devagar.{/i}"
        show st_ceo neutral
        st_ceo "Ela só pergunta isso, né? Sempre a mesma coisa! Amanhã eu já vou subir com a resposta pronta."
    st_ceo "Valeu. Sem você, eu subia amanhã com um 75 no telão e um sorriso no rosto."

    if energia_cansaco():
        "{i}Você boceja no meio do aplauso de mentira. Vinícius ri.{/i}"
        st_ceo "Vai pra casa dormir! Amanhã eu quero você na plateia, de cabeça descansada."
    hide st_ceo
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s8_conversar_st_ceo:
    "{i}Vinícius anda de um lado para o outro do palco vazio, falando sozinho.{/i}"
    show st_ceo thinking at planos_posicao(center_zoom)
    with dissolve
    st_ceo "Me ajuda com a frase de abertura? Eu mudo ela a cada dez minutos."
    st_ceo "Escuta essa."
    show st_ceo neutral
    $ cam25_foco(0.28, 0.36, 1.09, t=3.0)
    st_ceo "\"Eu quase larguei a faculdade por falta de dinheiro.\""
    "{i}Ele faz uma pausa longa, olhando para a plateia vazia.{/i}"
    show st_ceo thinking
    menu (tipo="conversa"):
        st_ceo "...Muito dramático?"
        "Não. Fica.":
            st_ceo "Então fica! Pronto, parei de mudar. Se eu vier com outra daqui a dez minutos, você não deixa."
        "Um pouco. Fala mais rápido.":
            st_ceo "Sem a pausa? Poxa, eu ensaiei essa pausa a manhã toda! Tá, eu diminuo. Mas eu vou olhar pra plateia."
        "É verdade?":
            st_ceo "É, sim. Eu tava devendo dois meses de aluguel, e já tinha até olhado o preço da passagem pra Campinas."
    show st_ceo neutral
    st_ceo "De doze slides a gente já tinha ido pra oito. Cada um que eu cortei me deixou mais calmo."
    st_ceo "E essa história nem precisa enfeitar. A Tainá vive dizendo isso da Bia, acho que vale pra mim também."

    st_ceo "Amanhã a gente é o quarto da fila, com a minha mãe lá na frente, filmando na vertical. Tô pronto. Tô pronto, né?"
    hide st_ceo
    with dissolve
    $ cam25_sai(1.4)
    return
