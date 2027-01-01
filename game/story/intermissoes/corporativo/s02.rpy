# s02.rpy
# Tempo livre da rota Corporativo, semana 2 (sexta, 16h30 às 19h30, logo
# depois do café da co_07). Fonte: docs/design/intermissoes-corporativo.md,
# seções 2.1 e 2.3, e o Aterro aceito em docs/design/mapa-cidade.md §2.3.
# O motor aplica tempo, energia, amizade, pista e registro extra; aqui só há
# fala. A mentoria com o Jorge fica em im_corporativo_mentoria_<k>.

label im_corporativo_abertura_2:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    "{i}Sexta, quatro e meia. O expresso do café ainda está na boca, e a torre começa a esvaziar andar por andar.{/i}"
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Vamos sentar um pouquinho? Hoje já não vai dar tempo de fazer muita coisa, mas tudo bem, a semana foi longa."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Dá para ver na sua cara que a semana foi longa. Hoje o tempo livre é mais curto, e se eu fosse você começava pelo café do térreo."
        hide co_mentora
        with dissolve
    return


# -------------------------------
# Baia do Compasso
# -------------------------------
label im_corporativo_s2_conversar_co_dev:
    $ corp_plano("compasso_escritorio_telas")
    with corte_de_plano
    show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
    with dissolve
    $ corp_foco(0.52, 1.16)
    "{i}Na tela de [NOME_CO_DEV], o print do comentário \"NAO MEXER - JT 2010\" ganhou uma moldura dourada desenhada à mão no editor de imagem.{/i}"
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        co_dev "Opinião sincera: a moldura tá exagerada ou tá no ponto?" id im_corporativo_s2_conversar_co_dev_1ac15d00
        "No ponto. Só falta a placa que o [NOME_CO_LEGADO] pediu.":
            co_dev "Viu? Eu sabia!"
        "Exagerada. E o [NOME_CO_LEGADO] ainda pediu placa.":
            co_dev "Exagerada é elogio."
    co_dev "É verdade! Vou botar uma plaquinha embaixo, \"Patrimônio tombado\", e pedir pra [NOME_CO_QUALIDADE] registrar como ativo."
    show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)
    co_dev "Sabe por que eu gosto daqui? Todo arquivo do SGC tem um mistério. Você abre achando que é só uma consulta e dá de cara com uma greve de 2013."
    co_dev "No Compasso tudo faz sentido. No SGC também, só que pra alguém que já saiu da empresa."
    show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
    $ corp_foco("co_dev", 1.22, t=1.8)
    co_dev "Patrimônio tombado! Hoje à noite eu te mando, pode esperar."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s2_conversar_co_qualidade:
    $ corp_plano("compasso_escritorio_janela")
    with corte_de_plano
    show co_qualidade mesa_neutral at corp_mesa(1200, 225, 0.33)
    with dissolve
    $ corp_foco(0.60, 1.12)
    "{i}[NOME_CO_QUALIDADE] passa a limpo, no tablet, o quadro de quatro colunas de ontem: funcional, não funcional, restrição, desejo.{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        co_qualidade "Foto de quadro branco some em duas semanas, e depois ninguém acha mais. Por isso eu passo a limpo." id im_corporativo_s2_conversar_co_qualidade_850f07ee
        "Até o tema escuro com mascote?":
            show co_qualidade mesa_thinking at corp_mesa(1200, 225, 0.33)
            co_qualidade "Até ele. O que fica fora hoje volta na próxima rodada."
        "E quem vai ler depois?":
            show co_qualidade mesa_thinking at corp_mesa(1200, 225, 0.33)
            co_qualidade "Quem pedir a mesma coisa de novo. Sempre alguém pede."
    co_qualidade "Se eu anoto, depois dá para ver quem pediu e por quê. Se não, na próxima reunião a gente vai discutir tudo de novo."
    $ corp_foco(0.30, 1.12, t=3.2, desfoque=0)
    co_qualidade "Desejo eu também registro. Só não ponho data."
    show co_qualidade mesa_neutral at corp_mesa(1200, 225, 0.33)
    "{i}Ela gira o pulso para ajeitar a caneta, e aparece a tatuagem pequena de um sinal de check.{/i}"
    co_qualidade "Fiz em 2019, depois de uma sexta em que uma mudança pequena zerou o relatório da diretoria. Foi para eu não esquecer de conferir tudo."
    $ corp_foco("co_qualidade", 1.16, t=2.0)
    co_qualidade "Agora eu tenho um checklist no pulso e fama de chata. Os dois itens estão marcados."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# -------------------------------
# Central de atendimento
# -------------------------------
label im_corporativo_s2_conversar_co_supervisora:
    show co_supervisora thinking at corp_pos(1110, 0.56)
    with dissolve
    $ corp_foco(0.56, 1.14)
    "{i}[NOME_CO_SUPERVISORA] está com o relatório de SLA do ano passado aberto em cima da mesa, cheio de marcas de caneta.{/i}"
    co_supervisora "Aquele número de quarta não saiu da minha cabeça, então fui puxar o do ano passado."
    co_supervisora "Dezessete! De cada cem ligações, dezessete eram cobrança de andamento."
    co_supervisora "Esse ano, dezoito. Coincidência é que não é."
    show co_supervisora serious at corp_pos(1110, 0.56)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_supervisora "Agora me diz uma coisa, com sinceridade: quanto tempo essa descrição vai custar a mais em cada chamado?" id im_corporativo_s2_conversar_co_supervisora_b952e146
        "Ainda não sei. Depende dos modelos prontos que você pediu.":
            show co_supervisora neutral at corp_pos(1110, 0.56)
            co_supervisora "Gostei. Prefiro ouvir isso do que um número inventado."
        "Quanto tempo a sua equipe aguenta?":
            show co_supervisora neutral at corp_pos(1110, 0.56)
            co_supervisora "No fim do turno, quase nenhum. Por isso eu pedi modelo pronto."
    $ corp_foco("co_supervisora", 1.22, t=2.4, desfoque=4.0)
    co_supervisora "Quando tiver o modelo, eu cronometro com a minha equipe. Aí a gente conversa com número de verdade."
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s2_observar_central:
    show co_supervisora neutral at corp_pos(790, 0.62)
    with dissolve
    $ corp_foco(0.42, 1.10)
    co_supervisora "Você chegou bem na troca de turno. É uma hora péssima pra receber visita, mas fica de olho que dá pra aprender muita coisa agora."
    co_supervisora "Fica aqui do meu lado."
    "{i}O painel de TV mostra as barras subindo. O turno da tarde se despede, o da noite chega com café na mão, e as ligações não param para ninguém trocar de cadeira.{/i}"
    "{i}Na fileira da frente, uma atendente que está desde as oito atende o último chamado do turno: VPN de um técnico de campo.{/i}"
    "{i}Ela passa o procedimento de cor. Reinicia, reconecta, testa. Funcionou.{/i}"
    "{i}Agora é só fechar. Ela clica em Resolver. O SGC abre o campo Solução.{/i}"
    $ cam25_sai(1.6)
    "{i}Ela olha o relógio. Digita três espaços. Clica em Salvar.{/i}"
    "{i}O SGC aceita e marca: Resolvido.{/i}"
    "{i}Você olha a tela de novo. O campo parece vazio.{/i}"
    $ corp_plano("central_atendimento_baia")
    show co_supervisora mesa_thinking at corp_mesa(1050, 155, 0.78)
    "{i}[NOME_CO_SUPERVISORA] também viu. Ela suspira, mas não levanta da cadeira.{/i}"
    co_supervisora "Fim de turno, era disso que eu falava. Ninguém aqui é preguiçoso, a fila é que não acaba."
    co_supervisora "Ela tá aqui desde as oito. Se eu der bronca agora, amanhã ela digita um ponto em vez de três espaços, e não mudou nada."
    co_supervisora "Tem que ser rápido de escrever. Se levar um minuto no fim do turno, alguém vai pular."
    co_supervisora "Só uma coisa: o nome dela não vai pra lugar nenhum. Nem pro caderno, nem pra documento, nem pra conversa lá na TI."
    menu (tipo="conversa"):
        co_supervisora "Eu só deixei você ver porque confio que você vai olhar pro problema, e não vai apontar pra ela." id im_corporativo_s2_observar_central_1822e978
        "Olha aqui. Nem botei o nome dela.":
            show co_supervisora mesa_neutral at corp_mesa(1050, 155, 0.78)
            $ corp_foco("co_supervisora", 1.16, t=1.8)
            co_supervisora "Isso. É assim que a gente trata incidente aqui também."
        "Eu anotei a hora. Tiro também?":
            show co_supervisora mesa_neutral at corp_mesa(1050, 155, 0.78)
            $ corp_foco("co_supervisora", 1.16, t=1.8)
            co_supervisora "Põe \"fim de turno\". Já explica tudo, e podia ser qualquer um."
    $ cam25_sai()
    if energia_cansaco():
        "{i}O barulho da troca de turno ainda ecoa no elevador.{/i}"
    else:
        "{i}No elevador, você pensa na descrição obrigatória que a [NOME_CO_SUPERVISORA] aceitou na quarta. Obrigatória, sim. Mas e se a descrição for só espaço?{/i}"
    hide co_supervisora
    with dissolve
    return


# -------------------------------
# Café do térreo
# -------------------------------
label im_corporativo_s2_conversar_co_solicitante:
    show co_solicitante neutral at corp_pos(1120, 0.54)
    with dissolve
    $ corp_foco(0.56, 1.14)
    "{i}[NOME_CO_SOLICITANTE] está no balcão do café, de colete refletivo, com um notebook embaixo do braço e um pão de queijo na outra mão.{/i}"
    co_solicitante "Fala! Vim deixar o notebook do Wellington na TI, de novo. Aí aproveitei o café, porque o da subestação é um crime."
    show co_solicitante thinking at corp_pos(1120, 0.54)
    co_solicitante "A semana foi dura. Choveu na Baixada, alagou uma subestação, e eu passei a terça inteira com água na canela."
    $ corp_foco("co_solicitante", 1.18, t=1.8)
    co_solicitante "E o técnico lá, sem conseguir abrir ordem de serviço, porque a VPN caiu de novo! Dessa vez eu nem liguei, vim pessoalmente."
    show co_solicitante neutral at corp_pos(1120, 0.54)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_solicitante "E aí, quando é que eu vejo uma tela de verdade? De desenho no quadro eu não entendo quase nada." id im_corporativo_s2_conversar_co_solicitante_05d76f1d
        "O [NOME_CO_DEV] tem um protótipo. Falta escrever o que ele precisa fazer.":
            co_solicitante "Escreve que tem que abrir na chuva!"
        "O que você queria ver nela primeiro?":
            co_solicitante "Se o chamado andou. Só isso já me poupava a viagem."
    show co_solicitante base_positive at corp_pos(1120, 0.54)
    $ corp_foco("co_solicitante", 1.18, t=2.0)
    co_solicitante "Se for pra testar, me chama! Se for pra imaginar, chama a diretoria."
    "{i}Ele ri, termina o pão de queijo em duas mordidas e vai para o elevador com o notebook do Wellington.{/i}"
    hide co_solicitante
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s2_descansar_cafe:
    "{i}O café do térreo está mais calmo no fim da tarde. A máquina de expresso descansa, sem ninguém para dar tapa nela.{/i}"
    "{i}Você pega um café coado e senta perto da porta giratória. Lá fora, a luz do Centro fica laranja e as pessoas andam mais devagar: é sexta.{/i}"
    if energia_cansaco():
        "{i}A porta dá uma volta inteira enquanto você pisca. Pelo menos é o que parece. Na segunda volta, o atendente já pôs água ao lado do café.{/i}"
    else:
        "{i}Ninguém fala de SLA por meia hora. Você nem percebe quando o café acaba.{/i}"
    return


# -------------------------------
# Refeitório
# -------------------------------
label im_corporativo_s2_conversar_co_mentora:
    show co_mentora neutral at corp_pos(760, 0.58)
    with dissolve
    $ corp_foco(0.42, 1.12)
    "{i}[NOME_CO_MENTORA] está no refeitório quase vazio, com um pão de queijo e um chá. Ela empurra o prato para o meio.{/i}"
    co_mentora "Pega um, que lanche de sexta é sagrado."
    $ cam25_sai()
    menu (tipo="conversa"):
        co_mentora "Me conta, o que mais te surpreendeu essa semana?" id im_corporativo_s2_conversar_co_mentora_bd0d871b
        "A [NOME_CO_SUPERVISORA] achar os dezoito por cento no próprio relatório.":
            show co_mentora thinking at corp_pos(760, 0.58)
            $ corp_foco("co_mentora", 1.20, t=2.4, desfoque=4.0)
            co_mentora "Eu também me surpreendi! Fazia anos que ela não olhava o relatório por esse lado."
        "O [NOME_CO_SOLICITANTE] contando a história do Wellington.":
            show co_mentora thinking at corp_pos(760, 0.58)
            "{i}Ela mexe o chá, sem pressa.{/i}"
            $ corp_foco("co_mentora", 1.20, t=2.4, desfoque=4.0)
            co_mentora "Eu também fiquei pensando nele. Sou capaz de esquecer os números todos e ainda lembrar do Wellington."
    co_mentora "Segunda a gente pega o caso do Wellington e põe numa frase só, que a equipe inteira leia do mesmo jeito."
    show co_mentora neutral at corp_pos(760, 0.58)
    co_mentora "Hoje, come."
    hide co_mentora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s2_descansar_refeitorio:
    "{i}O refeitório tem o cheiro do último lanche da tarde. Uma funcionária da limpeza empilha cadeiras no fundo, cantarolando baixinho.{/i}"
    "{i}Você senta perto da janela com um chá de máquina. A baía está cor de cobre.{/i}"
    if energia_cansaco():
        "{i}Você deita a cabeça nos braços. Dez minutos depois, a funcionária já está em outra música.{/i}"
    else:
        "{i}Você não abre o notebook. Só acompanha os barcos voltando antes de escurecer.{/i}"
    return


# -------------------------------
# Parque do Aterro (descansar, S2+)
# -------------------------------
label im_corporativo_s2_descansar_aterro:
    $ mar_aterro()
    "{i}Quinze minutos a pé e a torre fica para trás. O Aterro abre em gramado, árvores largas e o calçadão à beira da baía.{/i}"
    "{i}Gente correndo, uma criança aprendendo a andar de bicicleta, um senhor pescando sem pressa nenhuma de pegar peixe.{/i}"
    if energia_cansaco():
        "{i}Você senta num banco à sombra e fecha os olhos. O vento da baía faz o trabalho que o café não fez.{/i}"
    else:
        "{i}Você anda até a água. O Pão de Açúcar está ali, meio enevoado, e por uma hora nenhum chamado parece urgente.{/i}"
    return


# -------------------------------
# Sala do arquivo
# -------------------------------
label im_corporativo_s2_conversar_co_legado:
    show co_legado neutral at corp_pos(900, 0.50)
    with dissolve
    $ corp_foco(0.46, 1.18)
    "{i}[NOME_CO_LEGADO] guarda caixas com a calma de quem já fez isso mil vezes. A caneca de 2008 está em cima de uma pilha de fichários.{/i}"
    co_legado "Ainda pensando na figueira? Eu também. O [NOME_CO_DEV] me deixou com isso na cabeça."
    show co_legado thinking at corp_pos(900, 0.50)
    $ cam25_sai(1.6)
    co_legado "Eu vi a reescrita de 2016 morrer. A tecnologia nem era o problema. O que matou foi regra que ninguém tinha escrito."
    menu (tipo="conversa"):
        co_legado "Toda semana alguém achava mais uma: feriado no código, rotina de madrugada, campo que guardava duas coisas. E cada uma custava um mês." id im_corporativo_s2_conversar_co_legado_4115e0ae
        "E a equipe nova?":
            co_legado "No fim, tinha medo de apagar qualquer linha. E com razão."
        "Por que ninguém tinha escrito?":
            co_legado "Quem sabia achava que todo mundo sabia. Eu também achava."
    show co_legado neutral at corp_pos(900, 0.50)
    co_legado "Por isso eu fico feliz quando alguém pergunta antes de apagar, como vocês fizeram com a rotina das 72 h."
    $ corp_foco("co_legado", 1.24, t=1.8)
    co_legado "Se achar uma regra esquisita, antes de tirar, pergunta o que aconteceu na época."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s2_estudar_arquivo:
    "{i}Numa pasta de capa dura, entre fichários de 2010, você acha uma folha A3 dobrada em quatro: um mapa do banco do SGC, desenhado à mão.{/i}"
    "{i}A letra é do [NOME_CO_LEGADO]. Caixas para as tabelas, setas a caneta azul, e no canto uma lista com o título \"gatilhos\", cada um com uma data.{/i}"
    "{i}Gatilho é código que roda sozinho dentro do banco quando um dado muda. Ninguém clica, e mesmo assim alguma coisa acontece.{/i}"
    "{i}Você compara com o que vocês acharam no banco na segunda. Metade da lista bate. A outra metade já não existe, ou mudou de nome.{/i}"
    "{i}Embaixo da lista, com outra caneta, a mesma letra acrescentou depois: \"TRG_FECHA_SENHA_72H - job de hora em hora - 2013\". O mapa continuou crescendo depois de pronto.{/i}"
    "{i}O nome começa com TRG, de gatilho, mas ela roda por horário, numa rotina agendada.{/i}"
    if energia_cansaco():
        "{i}As letras pequenas começam a dançar. Você para, respira e termina devagar.{/i}"
    "{i}O mapa é de 2010 e já está velho. Mesmo assim, ele diz onde procurar. Você anota no notebook um jeito de ler um banco sem documentação.{/i}"
    return
