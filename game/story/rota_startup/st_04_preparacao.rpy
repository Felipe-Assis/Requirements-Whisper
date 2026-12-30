# st_04_preparacao.rpy
# Rota Startup, semana 2, segunda, 9h30 a 11h30. Bíblia: docs/rotas/startup.md (st_04).

label st_04_preparacao:
    $ set_available("st_techlead", "st_mobile")
    $ set_time(9, 30)

    play music music_office_relaxed fadein 1.0
    scene bg startup_coworking_manha
    with fade

    show st_qualidade postit at st_lugar("longe")
    with dissolve
    "{i}Segunda-feira, semana 2. O coworking ainda está meio vazio. Tem cheiro de café passado e alguém encostando a bicicleta perto do sofá.{/i}"
    $ cam25_foco(0.32, 0.42, 1.12, t=4.0)
    "{i}Na parede de vidro, [NOME_ST_QUALIDADE] colou dezenas de post-its em montinhos de cores diferentes. Cada montinho tem um número escrito à caneta.{/i}"

    # A parede de perto: os montinhos no tamanho de quem está na frente deles.
    hide st_qualidade
    with dissolve
    $ cam25_corta()
    scene bg startup_coworking_parede
    $ st_montinhos()
    show st_qualidade postit at st_lugar("vidro")
    with corte_de_plano
    $ cam25_foco(0.25, 0.45, 1.10, t=2.4)
    st_qualidade "Bom dia, [player_name]! Juntei tudo o que o beta mandou até agora: avaliações da loja e mensagens do suporte. São 37."
    st_qualidade "Tem 14 falando de total errado e 9 que não conseguem apagar um gasto. Depois vêm 6 pedindo pra conectar o banco e 3 querendo modo escuro. E cinco são elogio, que eu guardei."
    st_qualidade "Oxe, o modo escuro sempre aparece. Mas reparou no tamanho dos dois primeiros montinhos?"

    $ advance_minutes(10)
    show st_mentora neutral at st_lugar("perto")
    with dissolve
    $ cam25_foco(0.80, 0.40, 1.08, t=2.0)
    st_mentora "Bom dia, gente! Olha só essa parede. Só de bater o olho já dá pra ver onde dói."
    st_mentora "[player_name], hoje à tarde tem a entrevista. Vai ser conjunta: a [NOME_ST_ESTUDANTE], que usa o app todo dia, e o [NOME_ST_CEO], que decide o que vai para o demo day."
    show st_mentora serious at st_lugar("perto")
    st_mentora "Já te aviso: os dois vão discordar. Faz parte. A gente não está lá para escolher um lado, e sim para entender o que cada um precisa."

    show st_mentora thinking at st_lugar("perto")
    st_mentora "E outra coisa. Entrevista é uma técnica entre várias. Essas avaliações contam, o painel de métricas conta, ver alguém usando o app no bandejão também conta."
    $ cam25_sai()
    st_qualidade "Cada fonte mostra um pedaço. A avaliação diz o que irritou. A métrica diz quantos foram embora. A conversa diz por quê."

    if st_incidente_sabado:
        "{i}Você lembra do sábado no ônibus e conta o que aconteceu: o lanche de R$ 7, o túnel, o toque repetido em Salvar e o total subindo R$ 14.{/i}"
    else:
        "{i}Você lembra da sexta-feira no ônibus e conta o que aconteceu: o lanche de R$ 7, o túnel, o toque repetido em Salvar e o total subindo R$ 14.{/i}"

    show st_qualidade neutral at st_lugar("vidro")
    st_qualidade "Oxe! Aconteceu com você também? Então é mais uma evidência. E com horário e lugar, que é o que quase nenhuma avaliação traz."
    show st_qualidade postit at st_lugar("vidro")
    with None
    $ st_montinhos(15)
    with dissolve
    $ cam25_foco(0.20, 0.46, 1.16, t=2.2)
    "{i}[NOME_ST_QUALIDADE] escreve um post-it novo e cola no montinho do total errado. Agora são 15.{/i}"
    $ cam25_sai(1.4)
    st_mentora "Viu? Você já é fonte de dado. Agora bora montar o roteiro da tarde."

    # À mesa: Tainá escreve ao lado, Lorena acompanha de pé.
    hide st_mentora
    hide st_qualidade
    with dissolve
    $ advance_minutes(40)
    scene bg startup_coworking_chegada
    show st_qualidade thinking at st_lugar("atras")
    show st_mentora sentada at st_lugar("lado")
    with corte_de_plano
    "{i}Vocês sentam na ponta da mesa comprida. [NOME_ST_MENTORA] abre o caderno numa página em branco e passa a caneta para você.{/i}"

    menu (tipo="trabalho", questao="st_d04_roteiro"):
        "Como você prepara o roteiro?"

        "Perguntas abertas sobre situações recentes, com os dados das avaliações para confirmar o que ouvirmos." (ajuda=True, orientacao=_("Perguntas abertas sobre episódios recentes revelam o que aconteceu sem sugerir a resposta. Cruzar o relato com as avaliações permite conferir a recorrência e investigar divergências.")):
            $ st_decidir("st_d04_roteiro", True)
            st_mentora "Isso. Os dados dizem onde cavar; a conversa diz por quê."
            st_mentora "Se a [NOME_ST_ESTUDANTE] contar algo que bate com os post-its, ótimo. Se trouxer outra coisa, a gente vai atrás."

        "Levar o desenho da tela nova para eles aprovarem.":
            $ st_decidir("st_d04_roteiro", False)
            show st_qualidade serious at st_lugar("atras")
            st_qualidade "Eles vão opinar sobre o seu desenho, não sobre o problema deles. A conversa fica presa na sua ideia."
            st_qualidade "E se o desenho resolver a coisa errada, a gente só descobre depois de construir."
            menu (tipo="trabalho", questao="st_d04_roteiro"):
                "Como você ajusta o roteiro?"
                "Troco por perguntas sobre a última vez que o problema aconteceu e levo os números como apoio." (ajuda=True, orientacao=_("Perguntas abertas sobre episódios recentes revelam o que aconteceu sem sugerir a resposta. Cruzar o relato com as avaliações permite conferir a recorrência e investigar divergências.")):
                    st_mentora "Agora sim. Desenho vem depois, quando a gente souber o que ele precisa resolver."

        "Um questionário de sim ou não com a lista de funcionalidades.":
            $ st_decidir("st_d04_roteiro", False)
            st_mentora "Todo mundo responde sim para tudo. Saímos com 20 prioridades e nenhuma razão."
            st_mentora "Pergunta de sim ou não fecha a conversa. A gente quer que ela abra."
            menu (tipo="trabalho", questao="st_d04_roteiro"):
                "Como você ajusta o roteiro?"
                "Troco por perguntas sobre a última vez que o problema aconteceu e levo os números como apoio." (ajuda=True, orientacao=_("Perguntas abertas sobre episódios recentes revelam o que aconteceu sem sugerir a resposta. Cruzar o relato com as avaliações permite conferir a recorrência e investigar divergências.")):
                    st_mentora "Perfeito. Com uma história de verdade, os números ganham sentido."

    $ cam25_foco(0.34, 0.40, 1.10, t=4.0, desfoque=3.0)
    "{i}O roteiro fica curto: pedir um episódio recente, entender o que a pessoa tentava fazer, o que aconteceu e o que esperava. Os números da parede vão numa folha à parte, só para conferir.{/i}"

    $ advance_minutes(45)
    play sound "audio/effects/xicara_cafe.ogg"
    hide st_mentora
    hide st_qualidade
    with dissolve
    $ cam25_corta()
    scene bg startup_coworking_manha
    show st_qualidade neutral at planos_posicao(right_zoom)
    show st_mentora neutral at st_lugar("corredor")
    with corte_de_plano
    "{i}Perto das onze, a cafeteira da copa apita. [NOME_ST_MENTORA] e [NOME_ST_QUALIDADE] se levantam para uma pausa.{/i}"

    menu (tipo="conversa"):
        "Na copa, o que você faz?"

        "Ofereço um café para a [NOME_ST_MENTORA] antes da entrevista.":
            $ add_friendship_point("st_mentora", 1)
            st_mentora "Ah, obrigada! Sem açúcar, por favor. Quem trabalhou em atendimento de banco aprende a tomar café de qualquer jeito."

        "Pergunto à [NOME_ST_QUALIDADE] qual avaliação mais a marcou.":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade thinking at planos_posicao(right_zoom)
            st_qualidade "Uma estudante que desinstalou porque achou que tinha perdido dinheiro. Ela não tinha perdido nada. O app é que mostrou o gasto duas vezes."
            st_qualidade "Mas, para ela, o susto foi real. Essa eu leio toda vez que alguém diz que é só um detalhe."

        "Fico revisando o roteiro em silêncio.":
            st_mentora "Concentração também vale. Só não esquece de beber água antes da tarde."

    $ advance_minutes(25)
    st_mentora "Bora almoçar cedo. Às duas a [NOME_ST_ESTUDANTE] chega do campus, e ela tem monitoria logo depois."
    hide st_mentora
    hide st_qualidade
    with dissolve

    call joice_cel_st_s2 from _jc_gancho_st_s2
    "{i}Você guarda a folha do roteiro no notebook. Uma pergunta fica sublinhada duas vezes: \"Me conta a última vez em que isso aconteceu?\"{/i}"

    return
