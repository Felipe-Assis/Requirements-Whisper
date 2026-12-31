# s05.rpy
# Rota Startup, tempo livre da semana 5: segunda, 16h às 19h30, dentro da
# st_15 (depois do planejamento). Design: docs/design/intermissoes-startup.md,
# semana 5. O motor aplica tempo, energia, amizade, pistas e registro extra
# depois de cada label; aqui só as falas.

label im_startup_abertura_5:
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Segunda, quatro da tarde. O plano das três últimas semanas está no quadro: dois itens e três riscos, cada um com dono.{/i}"
    "{i}O resto da tarde é seu.{/i}"
    if energia_cansaco():
        "{i}Você esfrega os olhos antes de abrir o mapa. O planejamento cansou mais do que parecia, e o tempo livre de hoje vai ser mais curto.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Mesa da equipe
# -------------------------------
label im_startup_s5_ajudar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    st_techlead "Puxa uma cadeira. O risco do pico ficou comigo hoje de manhã, e eu prefiro olhar isso antes que comece a doer."
    st_techlead "Vou abrir o painel do banco da noite da festa dos mil. Entrou muita gente de uma vez, e eu quero saber o que o banco achou disso."
    "{i}A tela se enche de gráficos: uso de memória, tempo de resposta, consultas por segundo. Otávio empurra o notebook na sua direção.{/i}"
    show st_techlead thinking at planos_posicao(right_zoom)
    st_techlead "Não vou te dizer onde olhar. Procura o gráfico que subiu junto com a festa."
    "{i}Você passa pelos gráficos devagar. O tempo de resposta sobe um pouco perto das sete da noite e volta. A memória quase não mexe.{/i}"

    "{i}Um gráfico pequeno, no canto, faz uma montanha na mesma hora: conexões abertas. No pico, a linha chega a 80%% do limite.{/i}"
    "{i}Você aponta. Otávio confere o horário com o registro de acessos: umas duzentas pessoas ao mesmo tempo.{/i}"
    st_techlead "Isso. E olha que nem foram duas mil pessoas. Foram duzentas!"

    st_techlead "Veja bem: cada vez que uma função roda na nuvem, ela abre uma conexão só dela com o banco. Naquela hora rodaram duzentas de uma vez, e foram duzentas conexões abertas ao mesmo tempo."
    show st_techlead serious at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_techlead "Agora pensa no primeiro dia de aula. O bandejão abre e todo mundo lança o almoço no mesmo minuto."
    show st_techlead neutral at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        "{i}Você faz a conta de cabeça e não gosta do resultado.{/i}"
        "Não vai caber.":
            st_techlead "Pois é, não vai. E nem precisa vir todo mundo. Se metade lançar o almoço junto, já passa."
        "Você já sabe a solução?":
            st_techlead "Ainda não. Tenho um palpite, mas quero testar antes de falar. Agora pelo menos eu sei o que perguntar."
        "Isso te tira o sono?":
            st_techlead "Tirava mais antes, quando eu não tinha o gráfico. Eu ficava na cama imaginando. Agora eu sei o tamanho do problema."
    st_techlead "Com duzentas pessoas a gente quase bateu no limite. Anota aí, que esse risco é meu."
    "{i}Você anota o número e o horário no caderno, com a palavra “conexões” sublinhada duas vezes.{/i}"
    hide st_techlead
    with dissolve
    $ cam25_sai(1.2)
    return


label im_startup_s5_conversar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    st_techlead "E aí, sobreviveu ao planejamento?"
    st_techlead "O Davi saiu da sala com cara de quem perdeu um cachorro. Ele tava muito apegado àquelas medalhas."
    show st_techlead thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.25, 0.36, 1.09, t=3.0)
    st_techlead "Veja bem: na hora dá uma vontade de dizer que sim, só pra ver todo mundo sair feliz da reunião. Mas aí eu penso na cara do pessoal daqui a três semanas, sem ter dado tempo."
    st_techlead "Eu sei que é difícil dizer pro Davi que as medalhas vão ter que esperar. Mas adiar agora é o que sai mais barato."
    show st_techlead neutral at planos_posicao(right_zoom)
    st_techlead "Você fez a conta com o que cabe, e não com o que a gente queria que coubesse. Isso vai pro meu registro de decisões."
    call im_startup_s5_fatura from _im_startup_s5_fatura
    hide st_techlead
    with dissolve
    $ cam25_sai(1.4)
    return


# "A fatura da madrugada": conversa opcional, sem recompensa e sem efeito em outra cena.
label im_startup_s5_fatura:
    $ cam25_sai()
    menu (tipo="conversa"):
        "Na tela dele, um gráfico sobe a noite inteira."
        "Perguntar o que é aquele gráfico":
            pass
        "Deixar o Otávio trabalhar":
            st_techlead "Vai lá. Se quiser ver depois, é só me chamar, que esse gráfico ainda vai ficar um tempo aqui na tela."
            return
    show st_techlead serious at planos_posicao(right_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.36, 1.12, t=1.8)
    st_techlead "Isso é a fatura da madrugada. Uma função nossa deu erro e tentou de novo, e de novo, a noite toda."
    "{i}A linha começa quase no chão, à meia-noite, e às seis da manhã está no alto da tela.{/i}"
    st_techlead "A gente em casa, dormindo, e a conta subindo."
    show st_techlead thinking at planos_posicao(right_zoom)
    "{i}Você pergunta se foi alguém de fora.{/i}"
    st_techlead "Foi a primeira coisa que eu olhei, e não foi. Era só a gente mesmo, insistindo no erro."
    $ cam25_foco(0.25, 0.34, 1.18, t=2.2)
    st_techlead "Sabe quem avisou? Cliente não foi, monitor de erro também não. Foi o limite de gasto que eu pus lá no começo do projeto."
    st_techlead "Passou do valor, chega mensagem no meu celular. Consertar, ele não conserta, mas pelo menos eu não descubro só no fim do mês."
    show st_techlead neutral at planos_posicao(right_zoom)
    st_techlead "Agora a função tenta três vezes, espera cada vez mais entre uma e outra, e depois para e chama alguém."
    st_techlead "E você, quantas vezes tenta antes de chamar alguém?"
    menu (tipo="conversa"):
        "O que você responde?"
        "Umas três":
            st_techlead "Olha, é o mesmo número que eu pus na função! Eu também acho que três tá bom."
        "Mais do que devia":
            st_techlead "Eu também. Pra função eu já pus um limite. Pra mim eu vivo prometendo e não ponho."
    return


label im_startup_s5_ajudar_st_mobile:
    show st_mobile serious at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    st_mobile "Mano, chegou na hora! Tem uma falha na fila de sincronização que tá me tirando do sério."
    st_mobile "Se o app fecha no meio do envio, a fila trava. Aí o gasto fica preso no celular e não sobe nunca mais."
    "{i}Ele te passa o Tijolo, o celular de teste mais lento da mesa. Você lança um café de R$ 5, e no meio do envio fecha o app à força.{/i}"
    "{i}Abre de novo. O café está na lista do celular, mas não sobe. Nenhum aviso.{/i}"
    $ cam25_sai(2.6)
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "Reproduziu de primeira! Pô, você tem dedo pra bug."
    st_mobile "Abre o relatório de falhas, que eu quero ver o erro que o app mandou."
    "{i}O relatório lista cada falha que o app enviou para o serviço de monitoramento. A sua está no topo, de dois minutos atrás.{/i}"
    "{i}Ao lado do erro, junto com o modelo do celular e a versão do app, aparece um campo a mais: o e-mail da pessoa.{/i}"
    "{i}Você rola a lista. Todas as falhas da semana levam um e-mail junto, para um serviço de fora da equipe.{/i}"
    show st_mobile serious at planos_posicao(left_zoom)
    st_mobile "É, eu sei... Botei isso lá no começo do beta, pra saber quem tava com problema."
    st_mobile "Pô, depois eu tiro. Anota aí pra me cobrar."
    menu (tipo="conversa"):
        "{i}A caneta já está na sua mão.{/i}"
        "Anoto com a data de hoje.":
            st_mobile "Com data e tudo? Tá, agora eu não tenho como escapar. Põe meu nome também, que fui eu que botei isso lá."
        "Por que não agora?":
            st_mobile "Porque é a fila que tá prendendo o gasto da galera, mano. Mas é justo, esse é o próximo da minha lista."
    "{i}Você anota. Com nome, data e o que precisa sair.{/i}"
    show st_mobile neutral at planos_posicao(left_zoom)
    st_mobile "Agora, a fila. O app marca o gasto como “enviando” e, se ele fecha no meio, nunca mais desmarca."
    "{i}Vocês escrevem juntos a correção: ao abrir, o app procura o que ficou preso e tenta de novo. Você fecha o app à força mais três vezes. O café sobe nas três.{/i}"
    st_mobile "Aê! Agora pode fechar o app, que a fila anda."

    hide st_mobile
    with dissolve
    return


label im_startup_s5_conversar_st_mobile:
    show st_mobile serious at planos_posicao(left_zoom)
    with dissolve
    st_mobile "Não fala comigo. Tô de luto."
    "{i}Na tela dele, uma pasta chamada “medalhas”. Dentro, doze ícones desenhados à mão: um cofrinho, um foguete, um pão de queijo dourado.{/i}"
    st_mobile "Eu fiz doze medalhas. Doze! Tem até uma pra quem lança o bandejão cinco dias seguidos."
    menu (tipo="conversa"):
        "Rio junto: o pão de queijo dourado é bom demais.":
            show st_mobile neutral at planos_posicao(left_zoom)
            st_mobile "Né? Levei uma tarde nesse pão de queijo! Tem até brilho."
        "Lembro que as medalhas não morreram, só foram para depois.":
            show st_mobile thinking at planos_posicao(left_zoom)
            st_mobile "Pra depois, eu sei, eu sei. Eu tava na sala."
    show st_mobile neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.10, t=2.2)
    st_mobile "Tá bom, fica pra depois da 1.0. O que a Bia precisa agora é do total certo."
    st_mobile "Mas quando chegar a hora, o pão de queijo dourado é o primeiro!"
    hide st_mobile
    with dissolve
    $ cam25_sai(1.0)
    return


# -------------------------------
# Sala de vidro
# -------------------------------
label im_startup_s5_conversar_st_mentora:
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    "{i}Tainá está riscando e reescrevendo a lista de riscos no vidro. Os três de hoje de manhã já ganharam datas.{/i}"
    st_mentora "Oi! Senta. Quero te contar por que eu fiz aquela pergunta mais cedo, sobre a pressão."
    show st_mentora thinking at planos_posicao(left_zoom)
    st_mentora "É que eu já fui a pessoa que respondia “tudo bem” com febre."
    st_mentora "No banco, eu trabalhava doente pra bater meta e achava bonito. Chegava antes de todo mundo, saía depois de todo mundo."
    st_mentora "Eu achava que cansaço era prova de dedicação. Era só cansaço."

    show st_mentora neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.36, 1.07, t=5.0)
    st_mentora "As próximas três semanas vão apertar: tem lançamento, loja, demo day. E eu quero todo mundo dormindo direito."
    if energia_cansaco():
        st_mentora "E, olha, você tá com uma cara de cansaço... Quando sair daqui, vai direto pra casa, tá? Tô falando sério."
    menu (tipo="conversa"):
        st_mentora "Se pesar, fala comigo antes de virar a noite. Combinado?"
        "Combinado.":
            st_mentora "Olha que eu vou cobrar, hein? Se chegar mensagem sua de madrugada, eu ligo na mesma hora."
        "E você, fala com quem?":
            st_mentora "Com o Otávio. Ele percebe antes de mim! Para do lado da minha mesa, de mochila nas costas, e não vai embora enquanto eu não for."
        "Às vezes eu só percebo depois.":
            st_mentora "Eu também era assim, só notava quando já tava de cama. Por isso eu vou te perguntando no caminho, tudo bem?"
    hide st_mentora
    with dissolve
    $ cam25_sai(1.2)
    return


label im_startup_s5_estudar_sala_vidro:
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}O gráfico de retenção da manhã ainda está aberto no telão: uma linha só, de todo mundo, parada em 22%%.{/i}"
    "{i}Você exporta os dados e separa as pessoas pela semana em que entraram. Quem chegou com a festa dos mil ganha uma linha só dela.{/i}"
    "{i}As turmas antigas caem nas primeiras semanas e depois se firmam, baixas mas estáveis. A turma da festa só tem três dias e já caiu rápido: muita gente instalou na sexta e não lançou mais nada.{/i}"
    "{i}No gráfico de cadastros, essa turma era só aquele pico bonito. Separada, dá para ver quem já foi embora.{/i}"

    if energia_cansaco():
        "{i}Os números começam a dançar na tela. Você para, bebe água e confere a conta de novo, devagar. Ela fecha.{/i}"
    menu (tipo="vida"):
        "{i}No canto da folha, você escreve a regra antes de esquecer. O que vem primeiro?{/i}"
        "“Separar por quando a pessoa chegou.”":
            "{i}Você desenha as duas linhas ao lado, uma que cai e outra que se firma. Embaixo, completa: “voltar” é lançar um gasto.{/i}"
        "“Qual ação conta como voltar?”":
            "{i}Lançar um gasto conta. Só abrir o app, não. Embaixo, você completa: separar por quando a pessoa chegou.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Café da esquina
# -------------------------------
label im_startup_s5_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(right_zoom)
    with dissolve
    st_ceo "Olha o slide novo! Antes era a curva de cadastros, subindo até o céu. Agora é esse aqui."
    "{i}No notebook, um slide com uma frase grande e um número: quantos voltam a usar.{/i}"
    st_ceo "É mais feinho, mas é de verdade. O fundo vai gostar. Eu acho... Espero!"
    play sound "audio/effects/cell_vibration.ogg"
    "{i}O celular dele vibra em cima da mesa. Na tela: “Mãe”.{/i}"
    show st_ceo thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.25, 0.36, 1.09, t=3.0)
    st_ceo "Oi, mãe! Tô, tô trabalhando. É, aquele app. Não, não é banco."
    st_ceo "Ela quer saber o que é “retenção”. Me ajuda, uma frase só!"
    menu (tipo="conversa"):
        "{i}Ele tapa o microfone com a mão. Você sussurra uma frase curta, e ele repete no telefone.{/i}"
        "É quantos voltam a usar.":
            st_ceo "Mãe, é quantos voltam a usar. Isso! Não, não é empréstimo!"
        "É freguês que volta na semana seguinte.":
            st_ceo "Mãe, é que nem freguês que volta na semana seguinte. É! Não, mãe, eu não tô vendendo nada na feira!"
    show st_ceo neutral at planos_posicao(right_zoom)
    st_ceo "Ela entendeu! Se a minha mãe entende, o investidor entende. Esse é o meu teste agora."
    hide st_ceo
    with dissolve
    $ cam25_sai(1.4)
    return


# -------------------------------
# Bandejão da universidade
# -------------------------------
label im_startup_s5_conversar_st_estudante:
    show st_estudante thinking at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    if st_bia_revisao and st_bia_revisao["fim"] == "completou":
        st_estudante "Testei o bandejão com a sua frase do lado, viu? Já contei pra Tainá o que deu."
    st_estudante "Égua, saiu a lista da monitoria! Sessenta calouros. Sessenta! Ano passado eram vinte e dois."
    st_estudante "E eu tenho que explicar limite e derivada pra quem acabou de sair do ensino médio."
    $ cam25_sai(2.6)
    show st_estudante neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Ela roda o chaveiro de boto no dedo, sem perceber.{/i}"
        "Eles vão gostar de você.":
            st_estudante "Será? Ano passado gostaram. Teve um que me trouxe bombom no fim do período, e ele nem tinha passado!"
        "Deu medo?":
            st_estudante "Deu um pouquinho, viu? Com vinte e dois eu sabia o nome de todo mundo. Com sessenta eu vou me enrolar toda."
        "Sessenta numa sala só?":
            st_estudante "Pois é! Já pedi outra sala. Enquanto não vem, quem chegar atrasado vai assistir em pé."
    st_estudante "Mas eu ainda lembro de quando a perdida era eu. Na primeira semana, eu não achava nem a sala."
    st_estudante "Talvez por isso eles me entendam. Eu sei onde a gente se perde."
    st_estudante "Vou começar pelo dinheiro. Quanto o saldo caiu hoje? E se amanhã cair mais rápido? Pronto, já tão falando de derivada."
    hide st_estudante
    with dissolve
    return


label im_startup_s5_observar_bandejao:
    "{i}Fim de tarde no bandejão. A fila do jantar ainda não começou, e as mesas estão cheias de gente estudando.{/i}"
    "{i}A Bia está numa mesa perto da janela, ajudando a Rayane, colega de república dela, com o app. Você senta perto, abre o caderno e não interrompe.{/i}"
    show st_estudante neutral at planos_posicao(left_zoom)
    with dissolve
    st_estudante "Lança o café que você tomou agora. Foi três reais, né?"
    $ npc_encontro_registrar("st_npc_rayane")
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Três e cinquenta. Mas meu 4G acabou. É pré-pago, acaba todo dia 20."
    "{i}Rayane lança mesmo assim. Toca em Salvar. Uma rodinha começa a girar no topo da tela.{/i}"
    "{i}A rodinha gira. Gira mais. Nenhuma mensagem.{/i}"

    show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane
    st_npc_rayane "Salvou ou não salvou? Essa rodinha não me diz nada!"
    show st_estudante thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.10, t=2.2)
    st_estudante "Salvou no celular, eu acho. Quando a internet voltar, ele manda."
    show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane
    st_npc_rayane "Você acha?"
    st_estudante "...Eu acho."
    "{i}As duas olham para a tela. O café aparece na lista, mas sem nenhum sinal diferente dos outros gastos.{/i}"
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
    st_npc_rayane "Ah, tá. Então eu vou anotar no papel também, por garantia."
    hide st_estudante
    with dissolve
    $ cam25_sai(1.0)
    "{i}Ela tira uma caneta da mochila e escreve “café 3,50” no canto do caderno. Exatamente o que a Bia faz com o caderno de capa de flores.{/i}"
    menu (tipo="conversa"):
        "{i}O app guardou o café direitinho. Só faltou mostrar isso para a Rayane.{/i}"
        "O que você queria ler ali?":
            st_npc_rayane "Ah, sei lá. Que tá salvo aqui no celular e que depois sobe sozinho. Aí eu nem pegava a caneta."
        "Posso anotar o que você disse?":
            st_npc_rayane "Pode, pode! O “salvou ou não salvou”, né? Só não põe que eu tava brava, que eu não tava. Eu só não entendi."
    "{i}Você anota “salvou ou não salvou?”. Logo embaixo: “salvo no celular, esperando conexão”.{/i}"
    hide st_npc_rayane
    return


label im_startup_s5_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(right_zoom)
    with dissolve
    st_qualidade "Oxe, o planejamento foi bom, né? Só dois itens! Eu quase chorei de alegria."
    show st_qualidade thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    st_qualidade "Você viu que eu botei o leitor de tela na definição de pronto? Teve gente torcendo o nariz."
    st_qualidade "Mas se o botão não diz o nome, a pessoa não sabe o que vai apagar. Como é que isso é detalhe?"
    if mentoria_feitos() >= 3:
        show st_qualidade neutral at planos_posicao(right_zoom)
        st_qualidade "Quem me convenceu foi a Joana, lá no clube. Depois daquela tarde, eu não consigo mais ver lixeira sem nome."
    else:
        st_qualidade "Tem gente que só usa o celular assim, com o leitor de tela, e usa muito bem."
    show st_qualidade neutral at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        st_qualidade "Agora tá lá, na definição de pronto. Quero ver alguém esquecer."
        "Eu ia achar que era detalhe.":
            st_qualidade "Todo mundo acha, eu também achava! Aí a gente liga o leitor, ouve “botão, botão, botão” e não sabe mais onde tá."
        "Como eu testo isso?":
            st_qualidade "É fácil: liga o leitor de tela, fecha os olhos e tenta apagar um gasto. Se você se perder, já achou o que consertar."
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return
