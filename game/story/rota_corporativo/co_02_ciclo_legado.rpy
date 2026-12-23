# co_02_ciclo_legado.rpy
# Rota Corporativo, semana 1, segunda, 14h às 17h30.
# Fonte: docs/rotas/corporativo.md, cena co_02. Decisão 1 (co_ok_manutencao),
# registro co_reg_manutencao. Sem variáveis novas.

label co_02_ciclo_legado:
    $ set_available()
    $ set_time(14, 0)

    play music music_office_concentrated_1 fadein 1.5
    scene bg torre_reuniao_dia
    with fade

    "{i}Depois do almoço, a equipe ocupa a sala de reuniões. [NOME_CO_MENTORA] destampa uma caneta e vai até o quadro branco.{/i}"

    show co_mentora neutral at corp_pos(650, 0.60)
    with dissolve
    co_mentora "Na faculdade, o ciclo de vida costuma começar do zero: levantar, especificar, projetar, codificar, testar, implantar."
    co_mentora "Aqui o sistema já existe e atende a empresa inteira todo dia. Então o ciclo muda um pouco. Vamos por partes."
    "{i}Ela escreve no quadro, uma etapa embaixo da outra:{/i}"
    $ anotacoes_disponiveis.add("co_doc_ciclo_legado")
    window hide
    call screen av_documento_tela(anotacoes_documento("co_doc_ciclo_legado"))
    window show
    co_mentora "Teste de regressão confere que o que já funcionava continua funcionando depois da mudança."
    $ advance_minutes(20)

    $ cam25_foco(0.36, y=0.30, z=1.14)
    co_mentora "Manutenção também tem tipos. Corretiva conserta defeito. Adaptativa acompanha uma mudança de ambiente, como uma versão nova do banco de dados."
    co_mentora "Evolutiva acrescenta ou melhora uma função. Preventiva reduz um risco antes que ele vire defeito."
    co_mentora "E o Compasso, [player_name]? Em qual delas você acha que ele entra?"
    "{i}Você pensa no chamado 48213. Ninguém está consertando um defeito do SGC. O Compasso acrescenta uma coisa que não existia: acompanhar o chamado.{/i}"
    "\"Evolutiva\", você responde."
    co_mentora "Isso. O SGC continua fazendo o que faz. A gente acrescenta uma função ao lado dele."
    $ advance_minutes(15)

    $ cam25_corta()
    scene bg torre_reuniao_ilha
    show co_mentora neutral at corp_ponta(760)
    show co_qualidade ilha_neutral at corp_tela
    show co_legado ilha_neutral at corp_tela
    $ cam25_foco(0.40, y=0.40, z=1.10, t=0)
    with corp_corte
    $ cam25_sai(3.0)
    co_qualidade "Minha parte. A gente usa um pedaço do ITIL, um conjunto de boas práticas para operar serviços de TI. Só o pedaço útil."
    co_qualidade "Incidente: algo parou e precisa voltar a funcionar. Problema: a causa de um ou mais incidentes."
    co_qualidade "Mudança: qualquer alteração planejada em produção. Começa numa RFC, o pedido de mudança: o que muda, impacto, janela, testes, plano de volta e responsáveis."
    co_qualidade "A RFC vai para o CAB, que se reúne às quintas. Aprovada, a mudança entra numa janela, um horário combinado. A nossa é sábado, da meia-noite às quatro."
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Deu errado? Rollback: volta ao estado anterior. Em lista parece chato. Na madrugada de sábado, é o que deixa todo mundo dormir no domingo."
    $ cam25_sai()
    $ advance_minutes(20)

    show co_dev neutral at corp_ponta(1030)
    with dissolve
    co_dev "Posso ser sincero? Tanto processo pra mexer num sistema de 2008... Era mais fácil reescrever tudo em microsserviços. Começa limpo, sem herança."

    show co_legado ilha_serious at corp_tela
    co_legado "Isso aí tem história, [NOME_CO_DEV]. Em 2016 a diretoria aprovou uma reescrita. Equipe nova, tecnologia nova, apresentação bonita."
    $ cam25_foco(0.68, y=0.40, z=1.18)
    co_legado "Catorze meses depois, cancelaram. Toda semana alguém descobria uma regra do SGC que não estava em documento nenhum."
    co_legado "Sobrou uma pasta na rede chamada SGC2_NAO_USAR. Está lá até hoje, de luto."
    $ cam25_sai()
    co_dev "Tá, mas aquela equipe não tinha a gente."
    co_legado "Eles também diziam isso."

    show co_qualidade ilha_thinking at corp_tela
    co_mentora "[player_name], o Compasso vai depender do fechamento de chamados do SGC. O que você faria primeiro?"
    $ advance_minutes(10)

    menu (tipo="trabalho", questao="co_ok_manutencao"):
        "Antes de mexer no SGC, qual é o primeiro passo?"

        "Reescrever o SGC do zero numa tecnologia nova, para não herdar problemas.":
            $ co_erro("co_ok_manutencao")
            co_legado "A gente herdaria o pior problema: não saber o que o velho fazia. Tem regra lá dentro que nenhum documento cita."
            co_legado "Foi isso que matou a reescrita de 2016."

        "Entender o que o sistema faz hoje e combinar testes de regressão para o que o Compasso vai tocar." (ajuda=True, orientacao=_("Conhecer os fluxos atuais permite identificar o que deve continuar funcionando. Os testes de regressão tornam essa preservação verificável antes de alterar o legado.")):
            $ co_acerto("co_ok_manutencao")
            co_mentora "Mudar sem saber o que existe é apostar. Primeiro a gente conhece, depois a gente protege, aí sim a gente muda."
            co_mentora "E a regressão avisa se algo que funcionava parou. Sem ela, quem avisa é a central, às nove da manhã, com a fila cheia."

        "Alterar direto a tela de fechamento; é uma mudança pequena.":
            $ co_erro("co_ok_manutencao")
            co_qualidade "Em 2019 uma mudança pequena no fechamento quebrou o relatório mensal da diretoria."
            co_qualidade "Pequena no código não quer dizer pequena no efeito."

    if not co_ok_manutencao:
        co_mentora "Tudo bem, é para isso que a gente conversa. O que precisamos saber antes de mudar qualquer coisa?"
        menu (tipo="trabalho", questao="co_ok_manutencao"):
            "Como você reformula?"

            "Primeiro descobrir o que o sistema faz hoje e como vamos perceber se algo parar de funcionar." (ajuda=True, orientacao=_("Conhecer os fluxos atuais permite identificar o que deve continuar funcionando. Os testes de regressão tornam essa preservação verificável antes de alterar o legado.")):
                co_mentora "Isso. Conhecer o comportamento atual e ter testes que avisam se ele quebrar. Aí a mudança deixa de ser aposta."

    co_dev "Tá bom, tá bom. Primeiro explora o mapa, depois entra na fase nova."
    co_legado "Viu? Já está aprendendo, [NOME_CO_DEV]."
    $ advance_minutes(45)

    "{i}A reunião chega ao fim. Enquanto a equipe recolhe as canecas, você aproveita para fazer uma última pergunta.{/i}"

    menu (tipo="conversa"):
        "No fim da reunião, você pergunta..."

        "Ao [NOME_CO_LEGADO]: \"Como vocês descobrem o que o SGC faz sem documentação?\"":
            $ add_friendship_point("co_legado", 1)
            show co_legado ilha_thinking at corp_tela
            $ corp_foco("co_legado", 1.16, t=2.2)
            co_legado "Três jeitos. Olho os dados, leio o código e pergunto para quem usa. Quando os três discordam, tem coisa escondida."
            co_legado "E tem o quarto jeito: a memória deste senhor aqui. É o menos confiável. Pergunte à minha esposa, [player_name]."
            $ cam25_sai()

        "À [NOME_CO_QUALIDADE]: \"Qual mudança já deu mais errado aqui?\"":
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade ilha_serious at corp_tela
            $ corp_foco("co_qualidade", 1.16, t=2.2)
            co_qualidade "Uma sexta-feira de 2019. Três linhas no fechamento subiram sem passar pelo CAB. Na segunda, o relatório mensal da diretoria saiu zerado."
            co_qualidade "Ninguém foi demitido. A gente perguntou o que no processo deixou aquilo passar, não quem errou. Dali veio a regra: nada sobe sem RFC."
            co_qualidade "Foi ali que ganhei a fama de chata do CAB. Fama registrada e aceita."
            $ cam25_sai()

        "À [NOME_CO_MENTORA]: \"Posso acompanhar você nas conversas com a central?\"":
            $ add_friendship_point("co_mentora", 1)
            $ corp_foco("co_mentora", 1.14)
            co_mentora "Pode e deve. Eu comecei atendendo telefone lá, em 2004. Quem usa o sistema sabe coisas que nenhum documento sabe."
            co_mentora "Logo a gente senta uma manhã ao lado de uma atendente. Leva o caderno."
            $ cam25_sai()

    $ advance_minutes(10)
    show co_legado ilha_neutral at corp_tela
    co_legado "Antes de vocês irem embora: alguém quer conhecer a Tia Neide?"
    co_dev "Ah, não. Lá vem."
    hide co_mentora
    hide co_qualidade
    hide co_legado
    hide co_dev
    with dissolve

    $ cam25_corta()
    scene bg sala_servidores
    with fade
    $ advance_minutes(30)

    "{i}A sala de servidores é gelada e barulhenta. Racks pretos piscam em azul e verde até o fim do corredor.{/i}"
    scene bg sala_servidores_neide
    $ corp_foco(0.35, 1.12, t=0, y=0.4, desfoque=0)
    with corte_de_plano
    $ corp_foco(0.68, 1.14, t=4.5, y=0.42, desfoque=0)
    "{i}No canto, destoando de tudo, um rack bege com uma etiqueta de papel amarelada.{/i}"
    $ cam25_sai()

    show co_legado apoiado at corp_pos(985, 0.62)
    with dissolve
    co_legado "Pessoal, a Tia Neide. Rodou o SGC sozinha por anos. Hoje guarda uma réplica do banco, só para consulta."
    $ cam25_foco(0.56, y=0.38, z=1.14)
    co_legado "Tentaram desligar uma vez, em 2015. Choveu dentro do prédio naquela noite. Coincidência, claro."

    $ cam25_sai()
    show co_dev serious at corp_chega(610, 0.52)
    with dissolve
    co_dev "Ele conta isso pra todo estagiário. Faz parte do onboarding."

    hide co_dev
    show co_mentora neutral at corp_pos(560, 0.74)
    with dissolve
    co_mentora "[player_name], antes que a gente esqueça: anota o ciclo de hoje no notebook. Os tipos de manutenção e o caminho de uma mudança."
    "{i}Você apoia o notebook na mesa dobrável do canto e escreve enquanto os ventiladores zumbem.{/i}"
    $ co_registrar("co_reg_manutencao")

    show co_qualidade neutral at corp_chega(300, 0.56)
    with dissolve
    co_qualidade "Se não está registrado, não aconteceu. Agora aconteceu."

    $ advance_minutes(60)
    hide co_mentora
    hide co_legado
    hide co_qualidade
    with dissolve
    "{i}Às cinco e meia, a equipe deixa a sala gelada. Você sai com as mãos frias e a cabeça cheia de siglas que, pela primeira vez, fazem sentido.{/i}"

    return
