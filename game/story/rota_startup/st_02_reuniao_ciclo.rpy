label st_02_reuniao_ciclo:
    # Equipe inteira na sala; stakeholders ainda não são contatos.
    $ set_available()
    $ set_time(9, 30)
    call cidade_trajeto("republica", "casarao", hora=(10, 0)) from _cv_st_quarta
    $ set_time(10, 0)

    play music music_office_concentrated_1 fadein 1.0
    scene bg casarao_reuniao_dia
    with fade

    "{i}Quarta-feira, dez da manhã. O aquário, como a equipe chama a salinha de vidro do coworking, mal comporta cinco pessoas e um quadro branco.{/i}"
    "{i}Antes que todo mundo se sente, a porta abre. Entra um homem de colete azul-petróleo, com o celular ainda na mão.{/i}"

    show st_ceo neutral at st_anda("porta", "perto", 1.4)
    with dissolve
    st_ceo "Pessoal, dois minutinhos, prometo! E você chegou agora, né? Eu sou o Vinícius, o CEO. Boas-vindas à revolução do trocado!"
    st_ceo "Notícia quente: o fundo da Maré quer ver tração no demo day. Tração! Gente usando, gente voltando, gráfico subindo."
    $ cam25_foco(0.70, 0.34, 1.14, t=2.6)
    st_ceo "Eu era bolsista, sabia? Contava moeda no fim do mês. Meu, esse é o app que eu queria ter tido! Então bora fazer ele voar!"
    play sound "audio/effects/phone_rining.ogg"
    $ cam25_sai(1.2)
    st_ceo "Opa, é o investidor. Tainá, toca aí pra mim? Depois me conta tudo!"
    hide st_ceo
    with dissolve
    stop sound
    $ advance_minutes(5)
    # Do lado de dentro da mesa: Otávio já sentado com a caneca, o quadro no fundo.
    scene bg casarao_reuniao_quadro
    show cenario_meio st_reuniao zorder 40
    show st_techlead sentado at st_lugar("sentado")
    with corte_de_plano
    "{i}A porta de vidro fecha. Por alguns segundos, ninguém fala.{/i}"
    show st_mobile neutral at st_lugar("mesa") behind st_techlead
    with dissolve
    st_mobile "Duas vezes “tração” em dois minutos! Ganhei a aposta, Lorena."
    show st_mentora neutral at st_lugar("quadro")
    with dissolve
    st_mentora "Ele quer o bem dos estudantes, de verdade. É que ele só sabe falar em pitch, e a gente traduz."

    # O ciclo de vida no quadro
    show st_mentora quadro at st_lugar("quadro")
    with None
    $ st_quadro_ciclo()
    with dissolve
    $ cam25_foco(0.47, 0.53, 1.05, t=2.4)  # altura da borda da mesa: mirar acima dela mostra a sobra do recorte no fundo
    "{i}Tainá pega a caneta e escreve seis palavras em círculo no quadro: descobrir, especificar, construir, testar, lançar, medir.{/i}"
    st_mentora "Na faculdade você deve ter visto isso num projeto comprido, uma etapa depois da outra. Aqui o ciclo é o mesmo."
    st_mentora "Só que ele encolhe: cada volta dura uma semana."
    $ cam25_sai()
    st_mentora "Na segunda a gente decide o que entra. Na sexta já tem alguma coisa na mão de estudante, ou pelo menos num teste com alguém de verdade."
    $ advance_minutes(15)

    # O quadro Kanban
    hide st_techlead
    hide st_mobile
    hide st_mentora
    show expression "images/artifacts/st_quadro_kanban.png" as st_kanban at corp_artefato zorder 45
    with dissolve
    st_mentora "Esse é o nosso quadro. São cinco colunas: descoberta, pronto para desenvolver, fazendo, revisão e pronto."
    st_mentora "Repara na coluna Fazendo, que ela tem limite: no máximo duas tarefas por pessoa. Se quiser puxar a terceira, antes termina uma ou pede ajuda."
    st_mobile "Esse limite já me salvou. Se deixar, eu abro seis coisas e não fecho nenhuma!"
    st_mentora "Do Scrum a gente pegou só três rituais: o planejamento na segunda, uma conversa em pé todo dia, de dez minutos, e a revisão na sexta, pra mostrar o que ficou pronto."
    st_mentora "O resto a gente deixou na prateleira. Com sete pessoas, se tiver ritual demais, não sobra tempo pra construir."
    hide st_kanban
    with dissolve
    $ advance_minutes(15)

    # Otávio, Davi e Lorena completam o ciclo
    show st_mentora neutral at st_lugar("quadro")
    show st_techlead sentado at st_lugar("sentado")
    with dissolve
    $ cam25_foco(0.50, 0.53, 1.05, t=2.0)
    st_techlead "Deixa eu pôr o pé no freio um instante. Startup tem fama de pular etapa: especificação ninguém faz, e o teste fica pra depois."
    st_techlead "Veja bem, restaurante pequeno também lava panela. Tem menos panela, mas lava."
    st_techlead "Então não é porque a gente chama de MVP que vai pular etapa. Vai ter todas, cada uma num tamanho que a gente dá conta." id st_02_reuniao_ciclo_9c9eda9b

    show st_mobile thinking at st_lugar("mesa") behind st_techlead
    with dissolve
    $ cam25_sai()
    st_mobile "E tem uma coisa que pega todo mundo que vem da web: app não é site."
    st_mobile "Cada versão passa pela revisão da Apple e do Google, e isso pode levar horas ou dias. Depois cada pessoa ainda tem que atualizar."
    st_mobile "Mano, não dá pra dar F5 no celular de 800 pessoas! Se sair com bug, ele fica lá até a próxima versão passar na loja."
    hide st_mobile
    with dissolve

    show st_qualidade neutral at st_lugar("mesa") behind st_techlead
    with dissolve
    $ cam25_foco(0.50, 0.53, 1.05, t=1.8)
    st_qualidade "E o ciclo só termina quando a gente mede."
    st_qualidade "Lançou? Tá, mas o estudante voltou a usar? Ele confiou no total? Se a gente não sabe responder, só publicou e não aprendeu nada."
    $ advance_minutes(20)

    # Decisão pedagógica: o que é MVP
    show st_mentora neutral at st_lugar("quadro")
    $ cam25_foco(0.28, 0.53, 1.05, t=2.2)
    st_mentora "Aqui todo mundo fala MVP o tempo todo. Quero saber o que você entende por isso."

    $ cam25_sai(1.0)
    menu (tipo="trabalho", questao="st_d02_mvp"):
        st_mentora "E aí, pra gente, o que é um MVP?"
        "A menor versão que resolve um problema real e nos deixa aprender com estudantes de verdade." (ajuda=True, orientacao=_("O MVP precisa resolver um problema confirmado e permitir aprender com o uso. Uma coleção de novidades sem essa relação pode consumir a capacidade sem mostrar se a estudante voltou a confiar no total.")):
            $ st_decidir("st_d02_mvp", True)
            st_mentora "Isso! O “mínimo” é no escopo: a gente faz pouca coisa, mas o que entrar tem que ficar bem feito."
            st_mentora "Se o app só lança gasto e mostra o total, mas mostra o total certo, a gente já aprende um monte. Com vinte telas e o total errado, não aprende nada."
        "O app completo, só que sem acabamento, para lançar logo.":
            $ st_decidir("st_d02_mvp", False)
            st_techlead "Aí a gente entrega tudo meio quebrado e nem sabe qual parte falhou. Foi assim que apareceu o total errado."
            st_techlead "E o estudante nem sabe que é MVP, só sabe que a conta dele não bate. A nota 3,4 vem daí."
        "Um protótipo bonito para impressionar os investidores.":
            $ st_decidir("st_d02_mvp", False)
            show st_qualidade serious at st_lugar("mesa")
            st_qualidade "Mas se ninguém usa o protótipo, a gente não mede nada. E no demo day vão perguntar quem usa e quem voltou."
            st_qualidade "E tela bonita não conserta o total errado de ninguém."
            show st_qualidade neutral at st_lugar("mesa")

    if not st_d02_mvp:
        # Revisão orientada depois de um distrator.
        menu (tipo="trabalho", questao="st_d02_mvp"):
            st_mentora "Agora junta tudo que você ouviu. O que sobra?"
            "Então a gente resolve um problema e vê o que aprende com quem usa o MVP?" (ajuda=True, orientacao=_("O MVP precisa resolver um problema confirmado e permitir aprender com o uso. Uma coleção de novidades sem essa relação pode consumir a capacidade sem mostrar se a estudante voltou a confiar no total.")):
                st_mentora "Exato. Pensa no total do mês."
                st_mentora "Se o MVP só lança gasto e mostra o total certo, já dá pra saber o que interessa: o estudante confia e volta a usar? E isso a gente consegue medir."
                st_mentora "Medalha e tela bonita podem vir depois, se os dados mostrarem que precisa."

    st_mentora "Anota as seis etapas aí, que a gente passa por todas elas toda semana. Se não der tempo de fazer tudo direito, a gente tira alguma coisa do MVP. E cada versão ainda passa pela revisão da loja!"
    $ registrar("st_reg_mvp")
    $ advance_minutes(20)

    # Social: como aprender por aqui
    show st_mobile neutral at st_lugar("meio") behind st_qualidade
    with dissolve
    menu (tipo="conversa"):
        st_mentora "Última pergunta, e essa não tem resposta certa: como você prefere aprender as coisas por aqui?"
        "Fazendo junto, em par.":
            $ add_friendship_point("st_mobile", 1)
            st_mobile "Fechou! Amanhã a gente pareia: eu dirijo, você navega, e depois troca."
        "Observando e anotando primeiro.":
            $ add_friendship_point("st_mentora", 1)
            st_mentora "Boa! Anota tudo e me traz as dúvidas no fim do dia. Pode trazer até a que parecer boba."
        "Vendo os usuários usarem o app.":
            $ add_friendship_point("st_qualidade", 1)
            st_qualidade "Oxe, gostei! Quando eu for ver estudante usando o app, te chamo. Aparece cada coisa que ninguém conta em reunião."
    $ advance_minutes(15)

    hide st_mobile
    hide st_qualidade
    hide st_techlead
    with dissolve
    st_mentora "Por hoje é isso, gente. Segunda tem planejamento, e a coluna de descoberta tá cheia de pergunta sem resposta."
    hide st_mentora
    with dissolve
    $ advance_minutes(30)
    $ cam25_foco(0.51, 0.54, 1.20, t=3.0)
    "{i}Meio-dia. Tainá apaga o quadro, mas deixa as seis palavras em círculo no canto.{/i}"
    "{i}Você sai do aquário pensando que, mesmo com tão poucas telas, o aplicativo precisa funcionar direito. A essa hora, em algum ônibus, alguém deve estar lançando um gasto sem saber se o total vai bater.{/i}"
    $ cam25_sai()

    return
