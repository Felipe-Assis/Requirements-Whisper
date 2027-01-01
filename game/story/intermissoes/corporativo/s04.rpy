# s04.rpy
# Tempo livre da rota Corporativo, semana 4 (sexta, 13h às 16h), entre a
# co_13 e a co_14. Ninguém sabe ainda dos 25 anos do Jorge nem da
# aposentadoria: nada aqui cita março.
# Roteiro: docs/design/intermissoes-corporativo.md, seção 2.5.
# O motor (logic/intermissao.rpy) põe o fundo, cobra tempo e energia e dá a
# recompensa depois do label; aqui ficam só as falas. A mentoria com o Jorge
# fica em im_corporativo_mentoria_<k>. Descansar tem label por semana
# (im_corporativo_s4_descansar_*), como nas semanas 1 e 2.

label im_corporativo_abertura_4:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    "{i}Sexta, uma da tarde. O andar ainda cheira a almoço, e o diagrama de terça continua no quadro, com a figueira desenhada num canto.{/i}"
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Puxa uma cadeira e descansa."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Foi muita discussão para uma semana só. O tempo hoje é curto, então escolhe uma coisa e faz com calma."
        hide co_mentora
        with dissolve
    return

# ---------------- Baia do Compasso ----------------

label im_corporativo_s4_conversar_co_legado:
    "{i}Na baia do Compasso, [NOME_CO_LEGADO] tira uma folha da impressora, lê a primeira linha e vira o papel para baixo quando você chega.{/i}"
    show co_legado neutral at corp_pos(690, 0.72)
    with dissolve
    $ corp_foco(0.38, 1.12)
    co_legado "Não repara, é papelada do RH. Coisa chata."
    co_legado "Senta aí. A reunião de terça foi boa, hein? Até a figueira mata-pau ganhou nome técnico."
    co_legado "Em 2016 a gente chamava de reescrita e prometia entregar tudo num sábado. No fim foram catorze meses e uma caixa de CDs no arquivo."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "O que você achou do desenho do [NOME_CO_DEV]?":
            show co_legado thinking at corp_pos(690, 0.72)
            co_legado "Bonito, de verdade. Ele desenha melhor do que eu."
        "É muita papelada?":
            show co_legado thinking at corp_pos(690, 0.72)
            co_legado "Três vias de tudo. Prefiro falar do desenho do [NOME_CO_DEV], que é bonito."
    co_legado "Só que o desenho não mostra o que está pendurado no sistema. Disso sabe quem já foi acordado por ele às 3h da manhã."
    "{i}Ele olha o relógio de pulso e empilha a papelada, ainda virada para baixo.{/i}"
    show co_legado neutral at corp_pos(690, 0.72)
    $ corp_foco("co_legado", 1.18, t=1.8)
    co_legado "Às quatro eu tenho diretoria. Se eu não voltar, a caneca fica para a Tia Neide."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return


# ---------------- Central de atendimento ----------------

label im_corporativo_s4_conversar_co_supervisora:
    "{i}Na central, [NOME_CO_SUPERVISORA] está de pé ao lado do painel de filas, com um fichário grosso debaixo do braço.{/i}"
    show co_supervisora retorno at corp_pos(870, 0.60)
    with dissolve
    "{i}[NOME_CO_SUPERVISORA] trocou a camisa verde por um blazer vinho. Os fones continuam no pescoço.{/i}"
    $ corp_foco(0.46, 1.14)
    co_supervisora "Fiquei sabendo da reunião de terça. Vai ter uma tabela que guarda quem mudou o quê, e ninguém consegue apagar. É isso mesmo?"
    "{i}Você confirma: cada mudança vira uma linha nova, com autor, perfil e horário.{/i}"
    co_supervisora "Então olha isso."
    "{i}Ela abre o fichário. É a planilha da auditoria de 2021, impressa. Cada aba tem uma cor e um nome escrito à caneta.{/i}"
    $ corp_foco(0.70, 1.14, t=3.2, desfoque=0)
    co_supervisora "Foi uma semana inteira cruzando e-mail, print e memória de atendente pra conseguir explicar chamado fechado."
    show co_supervisora retorno_thinking at corp_pos(870, 0.60)
    co_supervisora "Agora, essa trilha tem que dar pra ler sem ser da TI. A auditoria vai ler, eu vou ler, a Neusa vai ler."
    show co_supervisora retorno_positive at corp_pos(870, 0.60)
    $ corp_foco("co_supervisora", 1.18, t=2.0)
    co_supervisora "São catorze abas! Se essa trilha funcionar, eu apago essa planilha com o maior prazer."
    $ cam25_sai()
    menu (tipo="conversa"):
        "Guarda uma cópia antes.":
            co_supervisora "Já tá falando igual à [NOME_CO_QUALIDADE]! Guardo. Na última gaveta."
        "Me chama no dia. Quero ver.":
            co_supervisora "Chamo! Uma aba de cada vez, com calma."
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s4_observar_central:
    $ renpy.dynamic("telas_etapa")
    $ telas_etapa = "almoco"
    "{i}A central almoça em turnos, do meio-dia às três. Metade das baias está vazia.{/i}"
    "{i}[NOME_CO_SUPERVISORA] deixa você sentar ao lado da Neusa, com um headset sem microfone, só para ouvir.{/i}"
    $ corp_plano("central_atendimento_baia")
    show co_neusa baia at corp_tela zorder 41
    with corte_de_plano
    show co_supervisora thinking at corp_pos(1070, 0.60) behind co_neusa
    with dissolve
    $ corp_foco(0.50, 1.10)
    co_supervisora "Hoje eu tô com sete atendentes pra catorze posições. Repara no painel."
    "{i}No painel, duas barras crescem ao mesmo tempo: a fila geral e a fila de senha.{/i}"
    "{i}A Neusa fecha uma ligação da fila geral e já puxa outra da fila de senha.{/i}"
    co_supervisora "Paulo, você almoça agora ou no próximo turno?"
    "{i}Lá do fundo, o Paulo levanta um dedo, pensa e levanta dois. Ela olha o relógio de pulso e anota num papel.{/i}"
    $ corp_foco("co_supervisora", 1.18, t=2.4, desfoque=4.0)
    co_supervisora "Então segura até o próximo. A Neusa vai primeiro, que ela já tá na terceira de senha seguida."
    "{i}Em cinco minutos, a barra da fila de senha para de crescer. A da fila geral desce um pouco.{/i}"
    "{i}Você anota no caderno como a espera nas duas filas mudou depois do ajuste na escala do almoço.{/i}"
    show co_supervisora neutral at corp_pos(1070, 0.60) behind co_neusa
    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você soube a hora de trocar?":
            co_supervisora "As duas barras subiram juntas. Quando é uma só, eu espero."
        "O Compasso podia avisar isso.":
            co_supervisora "Avisar, podia. Quem almoça primeiro, eu escolho."
    co_supervisora "Quando o Compasso entrar, eu quero ver se ele me ajuda nisso ou se vai ser só mais uma aba pra abrir."
    co_supervisora "Se eu não planejar direito quem sai pra almoçar e a que horas, é nessa hora que eu estouro o SLA."
    hide co_supervisora
    with dissolve
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# ---------------- Café do térreo ----------------

label im_corporativo_s4_conversar_co_mentora:
    "{i}No café do térreo, [NOME_CO_MENTORA] tem o caderno vinho aberto ao lado de um pão de queijo pela metade. Ela puxa uma banqueta para você.{/i}"
    show co_mentora neutral at corp_pos(1060, 0.56)
    with dissolve
    $ corp_foco(0.54, 1.12)
    if co_negociacao_opcao == "investigar_agora":
        co_mentora "O [NOME_CO_DEV] já marcou uma conversa com o jurídico sobre o WhatsApp. É a primeira vez que ele pede reunião antes de abrir o editor!"
        co_mentora "E o [NOME_CO_SOLICITANTE] avisou a equipe dele que vai ter piloto."
    else:
        co_mentora "O [NOME_CO_SOLICITANTE] respondeu o acordo de terça com um joinha, e hoje cedo já perguntou quando começa a próxima rodada."
        co_mentora "É um bom sinal."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        co_mentora "E você, o que achou de conduzir aquela conversa?" id im_corporativo_s4_conversar_co_mentora_b394bfb4
        "O difícil foi não prometer antes de saber o tamanho.":
            co_mentora "Eu vi você segurando. Já prometi muita coisa só para a reunião acabar."
        "Fiquei com medo de acharem que era má vontade.":
            co_mentora "Eu ainda tenho. Por isso levo a conta escrita."
    show co_mentora thinking at corp_pos(1060, 0.56)
    co_mentora "Eu aprendi isso como atendente. Tudo o que a gente pedia, a TI dizia que não dava, e ninguém explicava por quê."
    co_mentora "Um dia um analista apareceu com uma folha: para caber o pedido de vocês, sai isso e isso. Foi a primeira vez que a central aceitou esperar."
    show co_mentora neutral at corp_pos(1060, 0.56)
    $ corp_foco("co_mentora", 1.18, t=1.8)
    co_mentora "Se você só disser que não cabe, a conversa acaba ali. Mostra o que teria que sair e vê se eles concordam."
    hide co_mentora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s4_conversar_co_qualidade:
    "{i}Na mesinha da janela, [NOME_CO_QUALIDADE] tem o tablet apoiado no açucareiro. Na tela, um modelo de RFC quase em branco.{/i}"
    show co_qualidade neutral at corp_pos(620, 0.60)
    with dissolve
    $ corp_foco(0.34, 1.14)
    co_qualidade "Já abri a RFC do Compasso. Por enquanto só preenchi o título, mas é um começo."
    co_qualidade "Semana que vem eu vou passar o dia olhando calendário para encaixar a janela, a reunião do CAB e os plantões. Só de pensar nisso já começo a roer a unha."
    "{i}Você pergunta por onde ela começaria, se a RFC fosse dela sozinha.{/i}"
    show co_qualidade thinking at corp_pos(620, 0.60)
    $ corp_foco(0.70, 1.14, t=3.2, desfoque=0)
    co_qualidade "Pelo fim. A primeira coisa que o CAB lê é o plano de volta, e se não tiver, ninguém lê o resto."
    co_qualidade "Depois vem o impacto: quem usa, em que tabela mexe, o que para se der errado."
    show co_qualidade neutral at corp_pos(620, 0.60)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_qualidade "Sabe quando você faz a mala e só lembra do que esqueceu quando já está longe de casa? Com a RFC eu tenho esse mesmo medo." id im_corporativo_s4_conversar_co_qualidade_d26d1dea
        "Eu faço a mala na véspera.":
            co_qualidade "Na véspera! Vou registrar isso como risco alto."
        "Eu sempre levo coisa demais.":
            co_qualidade "Melhor. Casaco sobrando nunca derrubou sistema."
    $ corp_foco("co_qualidade", 1.18, t=2.0)
    co_qualidade "Por isso eu faço lista. Registrada, claro."
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return


# ---------------- Refeitório ----------------

label im_corporativo_s4_conversar_co_dev:
    "{i}No refeitório quase vazio, [NOME_CO_DEV] almoça atrasado, com os fones no pescoço e o celular apoiado no copo de suco.{/i}"
    scene bg refeitorio_torre_mesa_meio
    with corte_de_plano
    show co_dev neutral at corp_pos(1180, 0.58)
    with dissolve
    $ corp_foco(0.60, 1.12)
    co_dev "Senta aí! É o melhor horário, não tem ninguém na fila do bufê."
    if co_negociacao_opcao == "investigar_agora":
        "{i}Na tela do celular, a documentação da API oficial do WhatsApp, cheia de trechos marcados em amarelo.{/i}"
        co_dev "Tô lendo as regras do provedor. Tem mais termo de uso do que código, o jurídico vai se divertir!"
    show co_dev thinking at corp_pos(1180, 0.58)
    co_dev "Vou ser sincero, eu ainda sinto falta da reescrita. Pô, eu já tinha dado nome pra cada serviço!"
    co_dev "Mas pensei nisso a semana toda, e talvez dê pra chegar nos serviços pela figueira do [NOME_CO_LEGADO], um pedaço de cada vez. Um não precisa matar o outro."
    show co_dev neutral at corp_pos(1180, 0.58)
    $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
    co_dev "Primeiro eu vou traduzir estado. O SGC fala código 3 e o Compasso fala Em atendimento. Parece bobo, mas metade dos bugs mora ali."
    co_dev "Passei um tempão pensando em nome pros serviços e agora que eu vou fazer o tradutor nem sei como chamar!"
    $ cam25_sai()
    menu (tipo="conversa"):
        "Chama de Intérprete.":
            co_dev "Chique! Dá até vontade de pôr gravata no commit."
        "Chama de Figueira.":
            co_dev "Aí o [NOME_CO_LEGADO] vai achar que a ideia foi dele. E foi, né?"
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# ---------------- Sala do arquivo ----------------

label im_corporativo_s4_estudar_arquivo:
    "{i}A sala do arquivo está vazia. Na mesa, alguém esqueceu uma impressão do diagrama de terça, com uma mancha de café no canto do SGC.{/i}"
    "{i}Na estante ao lado, um relatório encadernado de 2014. Na coluna de estado, só números: 1, 2, 3, 5, 7.{/i}"
    "{i}Você abre o caderno e faz duas colunas. À esquerda, o código do SGC. À direita, o que o Compasso mostraria para o [NOME_CO_SOLICITANTE].{/i}"
    "{i}O 3 vira Em atendimento. O 5 vira Resolvido. O 7 você não sabe, e escreve isso mesmo: perguntar ao [NOME_CO_LEGADO].{/i}"
    "{i}Com a camada do meio, o Compasso nunca precisa saber que existe um código 7. Se um dia o SGC mudar a tabela, só a tradução muda.{/i}"
    "{i}E é ali que dá para barrar o que chega torto, como uma descrição vazia vinda da integração.{/i}"
    "{i}Você escreve no alto da página: camada anticorrupção. Um tradutor com regras e com teste.{/i}"
    return


# ---------------- Descansar ----------------

label im_corporativo_s4_descansar_cafe:
    "{i}Depois do almoço, o café do térreo vira fila de expresso. Você pega um coado e foge para a banqueta perto da porta giratória.{/i}"
    "{i}Na vitrine da lojinha ao lado, canecas brancas esperam alguém gravar um nome nelas.{/i}"
    if energia_cansaco():
        "{i}Você quase cochila com a xícara na mão. O atendente tira a xícara com cuidado e deixa um copo d'água no lugar.{/i}"
    else:
        "{i}Você vê o Centro passando lá fora e deixa a cabeça desligar.{/i}"
    return

label im_corporativo_s4_descansar_refeitorio:
    "{i}O refeitório esvazia depois das duas. Sobram as bandejas empilhadas e a copa das árvores na janela.{/i}"
    "{i}Você pega um chá de máquina e escolhe a mesa mais longe do balcão.{/i}"
    if energia_cansaco():
        "{i}Um barulho de bandeja acorda você. Já se passaram dez minutos e o chá ainda está morno.{/i}"
    else:
        "{i}Você não abre o notebook. Conta os barcos atravessando a baía e perde a conta no sétimo.{/i}"
    return

label im_corporativo_s4_descansar_aterro:
    $ mar_aterro()
    "{i}Quinze minutos a pé e a torre fica para trás. No começo da tarde, o Aterro é quase só sol, gramado e gente correndo de boné.{/i}"
    if energia_cansaco():
        "{i}Você acha uma árvore de copa larga e senta na grama. O vento da baía faz o que o café não conseguiu.{/i}"
    else:
        "{i}Você anda pelo calçadão até a água. Um ambulante vende mate gelado, e você aceita.{/i}"
    return
