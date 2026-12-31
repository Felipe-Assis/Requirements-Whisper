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
    co_mentora "Na faculdade, o ciclo de vida costuma começar do zero: você levanta, especifica, projeta, codifica, testa e implanta."
    co_mentora "Só que aqui o sistema já existe e atende a empresa inteira todo dia, então o ciclo muda um pouco. Vamos por partes."
    "{i}Ela escreve no quadro, uma etapa embaixo da outra:{/i}"
    $ anotacoes_disponiveis.add("co_doc_ciclo_legado")
    window hide
    call screen av_documento_tela(anotacoes_documento("co_doc_ciclo_legado"))
    window show
    co_mentora "O teste de regressão confere se o que já funcionava continua funcionando depois da mudança."
    $ advance_minutes(20)

    $ cam25_foco(0.36, y=0.30, z=1.14)
    co_mentora "E manutenção tem tipos. A corretiva conserta um defeito. A adaptativa acompanha uma mudança de ambiente, como quando sai uma versão nova do banco de dados."
    co_mentora "A evolutiva acrescenta ou melhora uma função, e a preventiva reduz um risco antes que ele vire defeito."
    co_mentora "E o Compasso? Em qual delas você acha que ele entra?"
    "{i}Você pensa no chamado 48213. Ninguém está consertando um defeito do SGC. O Compasso acrescenta uma coisa que não existia: acompanhar o chamado.{/i}"
    "\"Evolutiva\", você responde."
    co_mentora "Isso. O SGC continua fazendo o que já faz, e a gente acrescenta uma função ao lado dele."
    $ advance_minutes(15)

    $ cam25_corta()
    scene bg torre_reuniao_ilha
    show co_mentora neutral at corp_ponta(760)
    show co_qualidade ilha_neutral at corp_tela
    show co_legado ilha_neutral at corp_tela
    $ cam25_foco(0.40, y=0.40, z=1.10, t=0)
    with corp_corte
    $ cam25_sai(3.0)
    co_qualidade "Agora a minha parte. Aqui a gente usa o ITIL, que é um conjunto de boas práticas para operar serviços de TI. A gente não usa inteiro, só o pedaço que serve."
    co_qualidade "Incidente é quando alguma coisa parou e precisa voltar a funcionar. Problema é a causa, e a mesma causa pode dar em vários incidentes."
    co_qualidade "Mudança é qualquer alteração planejada em produção. Ela começa com uma RFC, o pedido de mudança, que diz o que muda, o impacto, a janela, os testes, o plano de volta e os responsáveis."
    co_qualidade "A RFC vai para o CAB, que se reúne às quintas. Se for aprovada, a mudança entra numa janela, um horário combinado. A nossa é no sábado, da meia-noite às quatro."
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "E se der errado, a gente faz o rollback e volta tudo ao estado anterior. Falando assim, parece chato. Na madrugada de sábado, é o que deixa todo mundo dormir no domingo."
    $ advance_minutes(20)

    show co_dev neutral at corp_ponta(1030)
    with dissolve
    $ cam25_sai()
    co_dev "Posso ser sincero? É muito processo pra mexer num sistema de 2008... Era mais fácil reescrever tudo em microsserviços e começar limpo, sem herdar nada."

    show co_legado ilha_serious at corp_tela
    co_legado "Isso aí tem história, [NOME_CO_DEV]. Em 2016 a diretoria aprovou uma reescrita, com equipe nova, tecnologia nova e uma apresentação muito bonita."
    $ cam25_foco(0.68, y=0.40, z=1.18)
    co_legado "Catorze meses depois, cancelaram tudo. Toda semana alguém descobria uma regra do SGC que não estava em documento nenhum."
    co_legado "Sobrou uma pasta na rede chamada SGC2_NAO_USAR. Está lá até hoje, de luto."
    $ cam25_sai()
    co_dev "Tá, mas aquela equipe não tinha a gente."
    co_legado "Eles também diziam isso."

    show co_qualidade ilha_thinking at corp_tela
    co_mentora "Agora, o Compasso vai depender do fechamento de chamados do SGC. O que você faria primeiro?"
    $ advance_minutes(10)

    menu (tipo="trabalho", questao="co_ok_manutencao"):
        "Antes de mexer no SGC, qual é o primeiro passo?"

        "Reescrever o SGC do zero numa tecnologia nova, para não herdar problemas.":
            $ co_erro("co_ok_manutencao")
            co_legado "A gente ia herdar justo o pior problema, que é não saber o que o velho fazia. Tem regra lá dentro que nenhum documento cita."
            co_legado "Foi isso que matou a reescrita de 2016."

        "Entender o SGC e combinar testes de regressão." (ajuda=True, orientacao=_("Conhecer os fluxos atuais permite identificar o que deve continuar funcionando. Os testes de regressão tornam essa preservação verificável antes de alterar o legado.")):
            $ co_acerto("co_ok_manutencao")
            co_mentora "É por aí mesmo. Primeiro a gente conhece o que existe, depois protege com teste, e só então muda."
            co_mentora "E a regressão avisa se alguma coisa que funcionava parou. Sem ela, quem avisa é a central, às nove da manhã, com a fila cheia."

        "Alterar direto a tela de fechamento. É uma mudança pequena.":
            $ co_erro("co_ok_manutencao")
            co_qualidade "Em 2019 também era uma mudança pequena no fechamento, e ela quebrou o relatório mensal da diretoria."
            co_qualidade "E sabe quantas linhas de código a gente mudou para estragar o relatório inteiro? Só três."

    if not co_ok_manutencao:
        co_mentora "Tudo bem, é para isso que a gente conversa. O que a gente precisa saber antes de mudar qualquer coisa?"
        menu (tipo="trabalho", questao="co_ok_manutencao"):
            "Como você reformula?"

            "Primeiro descobrir o que o sistema faz hoje e como vamos perceber se algo parar de funcionar." (ajuda=True, orientacao=_("Conhecer os fluxos atuais permite identificar o que deve continuar funcionando. Os testes de regressão tornam essa preservação verificável antes de alterar o legado.")):
                co_mentora "Exato. A gente conhece como o sistema funciona hoje e deixa os testes prontos para avisar se alguma coisa quebrar. Só depois disso a gente muda."

    co_dev "Tá bom, tá bom. Eu já tava querendo ir pra fase nova e nem olhei o mapa dessa aqui ainda."
    co_legado "Viu? Já está aprendendo, [NOME_CO_DEV]."
    $ advance_minutes(45)

    "{i}A reunião chega ao fim. Enquanto a equipe recolhe as canecas, você aproveita para fazer uma última pergunta.{/i}"

    menu (tipo="conversa"):
        "No fim da reunião, você pergunta..."

        "Ao [NOME_CO_LEGADO]: \"Como vocês descobrem o que o SGC faz sem documentação?\"":
            $ add_friendship_point("co_legado", 1)
            show co_legado ilha_thinking at corp_tela
            $ corp_foco("co_legado", 1.16, t=2.2)
            co_legado "Tem três jeitos: eu olho os dados, leio o código e pergunto para quem usa. Quando um não bate com o outro, tem coisa escondida."
            co_legado "E tem o quarto, que é a memória deste senhor aqui. É o menos confiável. Pode perguntar para a minha esposa."
            $ cam25_sai()

        "À [NOME_CO_QUALIDADE]: \"Qual mudança já deu mais errado aqui?\"":
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade ilha_serious at corp_tela
            $ corp_foco("co_qualidade", 1.16, t=2.2)
            co_qualidade "Foi numa sexta-feira de 2019. Subiram três linhas no fechamento sem passar pelo CAB, e na segunda o relatório mensal da diretoria saiu zerado."
            co_qualidade "Ninguém foi demitido. Em vez de procurar quem errou, a gente procurou o que no processo deixou aquilo passar. Dali veio a regra: nada sobe sem RFC."
            co_qualidade "E foi assim que eu ganhei a fama de chata do CAB. Registrada e aceita."
            $ cam25_sai()

        "À [NOME_CO_MENTORA]: \"Posso acompanhar você nas conversas com a central?\"":
            $ add_friendship_point("co_mentora", 1)
            $ corp_foco("co_mentora", 1.14)
            co_mentora "Pode e deve! Eu comecei lá, atendendo telefone, em 2004. Quem usa o sistema sabe de coisa que ninguém nunca escreveu."
            co_mentora "Logo a gente passa uma manhã ao lado de uma atendente. Leva o caderno."
            $ cam25_sai()

    $ advance_minutes(10)
    show co_legado ilha_neutral at corp_tela
    co_legado "Antes de todo mundo ir embora, alguém quer conhecer a Tia Neide?"
    co_dev "Ah, não, lá vem!"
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

    show co_legado apoiado at corp_pos(985, 0.62)
    with dissolve
    $ cam25_sai()
    co_legado "Pessoal, esta é a Tia Neide. Rodou o SGC sozinha durante anos. Hoje ela guarda uma réplica do banco, só para consulta."
    $ cam25_foco(0.56, y=0.38, z=1.14)
    co_legado "Uma vez, em 2015, tentaram desligar. Naquela noite choveu dentro do prédio. Coincidência, claro."

    show co_dev serious at corp_chega(610, 0.52)
    with dissolve
    $ cam25_sai()
    co_dev "Ele conta essa pra todo mundo que entra no estágio. Já faz parte do onboarding."

    hide co_dev
    show co_mentora neutral at corp_pos(560, 0.74)
    with dissolve
    co_mentora "Antes que eu esqueça, anota o ciclo de hoje no notebook, com os tipos de manutenção e o caminho de uma mudança."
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
