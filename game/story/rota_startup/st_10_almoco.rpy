# st_10_almoco.rpy
# Rota Startup, semana 3, terça, 12h30 a 13h30. Fonte: docs/rotas/startup.md (st_10).
# Cena social: marmita coletiva, pistas para a arquitetura e para usabilidade.

label st_10_almoco:
    $ renpy.dynamic("foto_detalhe")
    $ foto_detalhe = "bolo"
    $ set_available("st_estudante")
    $ set_time(12, 30)

    play music music_coffee_break_friendly fadein 1.0
    scene bg copa_casarao_almoco
    with fade

    "{i}Terça é dia de marmita coletiva na copa do coworking. Cada pessoa traz um prato, e a mesa comprida vira um bufê improvisado.{/i}"
    $ cam25_foco(0.42, 0.56, 1.14, t=4.0, desfoque=0.6)
    "{i}Tem arroz de forno, farofa de banana, salada de feijão-fradinho e um bolo de cenoura que ninguém assume ter trazido.{/i}"

    show st_mentora neutral at st_lugar("atras")
    with dissolve
    $ cam25_sai(1.4)
    st_mentora "Chegou na hora! Pega um prato antes que o Davi repita pela terceira vez."
    show st_mobile neutral at st_lugar("perto")
    with dissolve
    st_mobile "Segunda! É a segunda vez. E eu tô em fase de crescimento."
    if not st_pareou_confirmacao:
        st_mobile "E aí, revisou os critérios? Depois do almoço a gente liga a confirmação na lista. Falei que eu ia cobrar!"
    hide st_mentora
    hide st_mobile
    with dissolve

    "{i}A mesa se divide sozinha em duas rodas. Numa ponta, Otávio e Davi falam de mensagens de celular. Na outra, Tainá e Lorena riem de alguma avaliação da loja.{/i}"

    menu (tipo="conversa"):
        "Onde você senta?"
        "Com Otávio e Davi.":
            $ add_friendship_point("st_techlead", 1)
            $ add_friendship_point("st_mobile", 1)

            # A outra roda continua à vista, no fundo da mesma mesa.
            scene bg copa_casarao_mesa
            show st_mentora sentada at st_lugar("fundo_esquerda")
            show st_qualidade sentada at st_lugar("fundo_direita")
            show st_techlead sentado at st_lugar("esquerda")
            show st_mobile sentado at st_lugar("direita")
            with corte_de_plano
            st_techlead "Senta aí! O Davi acabou de me dizer que SMS é coisa de museu."
            st_mobile "Eu falei que é coisa de código de verificação! Quem falou em museu foi você."
            $ cam25_foco(0.28, 0.34, 1.10, t=2.4)
            st_techlead "Veja bem, em 2004 eu ajudei a fazer um internet banking que funcionava por SMS. O cliente mandava \"SALDO\" e recebia o saldo de volta."
            st_techlead "Funcionava... quase sempre. Quando a operadora engasgava, a mensagem chegava duas vezes. E o saldo também!"
            $ cam25_foco(0.84, 0.34, 1.10, t=1.6)
            st_mobile "Pera, o banco mandava o saldo duas vezes ou descontava duas vezes?"
            show st_techlead sentado at st_lugar("esquerda")
            st_techlead "O saldo, só mandava de novo. Agora, quando a mensagem era de pagamento... Por isso que eu tenho cabelo branco onde ainda tenho cabelo."
            $ cam25_sai(1.6)
            "{i}Davi ri alto. Você lembra do almoço da Bia aparecendo duas vezes no app.{/i}"

            menu (tipo="conversa"):
                "O que você pergunta?"
                "Como vocês resolviam a mensagem duplicada?":
                    $ add_friendship_point("st_techlead", 1)
                    st_techlead "Mal. A gente comparava o texto e o horário, e torcia."
                    st_techlead "A versão certa eu te conto um dia desses. Tem a ver com o que a Bia viu no ônibus."
                "Davi, você usaria SMS banking hoje?":
                    $ add_friendship_point("st_mobile", 1)
                    st_mobile "Só se o meu celular virasse um tijolo! Mas pensa que rodava em qualquer aparelho, sem precisar de internet boa."
                    st_mobile "É isso que eu tento fazer no GranaGo. Quero ver como ele se vira no aparelho mais simples, com a conexão falhando."

            if get_friendship_point("st_techlead") >= 4:
                show st_techlead sentado at st_lugar("esquerda")
                st_techlead "Sabe que eu gosto de ensinar quem pergunta o porquê? Quase ninguém pergunta."
            if get_friendship_point("st_mobile") >= 4:
                st_mobile "E você já é oficialmente da roda do almoço! Semana que vem vai ter que trazer um prato, hein?"

        "Com Tainá e Lorena.":
            $ add_friendship_point("st_mentora", 1)
            $ add_friendship_point("st_qualidade", 1)

            scene bg copa_casarao_mesa
            show st_techlead sentado at st_lugar("fundo_esquerda")
            show st_mobile sentado at st_lugar("fundo_direita")
            show st_mentora sentada at st_lugar("esquerda")
            show st_qualidade sentada at st_lugar("direita")
            with corte_com_gente
            st_qualidade "Senta aqui. A gente tava lendo uma avaliação: \"o app é bom, mas meu total tem personalidade própria\"."
            st_mentora "Pelo menos essa é engraçada. As reclamações do banco não eram."
            $ cam25_foco(0.28, 0.34, 1.12, t=3.2)
            st_mentora "Eu passei cinco anos no atendimento, e todo dia alguém ligava achando que tinha perdido dinheiro. Igualzinho à Bia."
            show st_mentora sentada at st_lugar("esquerda")
            st_mentora "Quase sempre o dinheiro tava lá, mas a pessoa já não confiava mais. Eu saí porque queria consertar a causa, e não ficar atendendo quem já tinha levado o susto."
            $ cam25_foco(0.84, 0.34, 1.08, t=2.0)
            st_qualidade "E eu saí da sala de aula pelo mesmo motivo, só que com redação."

            $ cam25_sai(1.0)
            menu (tipo="conversa"):
                "O que você pergunta?"
                "O que você aprendeu no atendimento do banco?":
                    $ add_friendship_point("st_mentora", 1)
                    st_mentora "Que ninguém liga pra reclamar de botão. A pessoa liga porque ficou com medo."
                    st_mentora "Por isso eu sempre pergunto: o que essa pessoa tava tentando fazer quando ficou com medo?"
                "Como é um teste de usabilidade na prática?":
                    $ add_friendship_point("st_qualidade", 1)
                    show st_qualidade sentada at st_lugar("direita")
                    st_qualidade "Eu peço pra pessoa fazer uma coisa, tipo \"lança o almoço de hoje e apaga o que saiu errado\". Aí fico quietinha, só olhando, e vou anotando onde ela trava."
                    st_qualidade "O difícil é ficar quieta. Dá uma vontade de apontar o botão! Mas, oxe, se eu fizer isso eu estrago o teste."

            if get_friendship_point("st_mentora") >= 4:
                show st_mentora sentada at st_lugar("esquerda")
                st_mentora "Eu gosto de almoçar com você, sabia? Você pergunta porque quer saber mesmo."
            if get_friendship_point("st_qualidade") >= 4:
                show st_qualidade sentada at st_lugar("direita")
                st_qualidade "No teste com o pessoal do primeiro ano, eu vou guardar uma cadeira pra você na sala de observação."

    $ advance_minutes(35)

    show st_ceo neutral at st_lugar("entre") behind st_mentora, st_mobile, st_techlead, st_qualidade
    with dissolve
    st_ceo "Time! Não posso ficar, só vim pegar farofa."
    $ cam25_foco(0.57, 0.34, 1.12, t=1.4)
    st_ceo "Notícia quente: consegui reunião com um fundo na semana que vem! Eles querem ver tração!"
    $ cam25_sai(2.0)
    "{i}Ele enche o prato, acena com o garfo e sai falando ao telefone antes que alguém responda.{/i}"
    hide st_ceo
    with dissolve

    # As duas rodas viram uma: Tainá e Davi no fundo, Lorena e Otávio perto da gente.
    $ cam25_sai(0)
    scene bg copa_casarao_mesa
    show st_mentora sentada at st_lugar("fundo_esquerda")
    show st_mobile sentado at st_lugar("fundo_direita")
    show st_qualidade sentada at st_lugar("esquerda")
    show st_techlead sentado at st_lugar("direita")
    with corte_com_gente
    "{i}A mesa fica em silêncio por um segundo. As duas rodas se juntam de novo em volta da travessa de farofa, agora vazia.{/i}"

    st_qualidade "Tração, ele diz! E cadê a evidência de que alguém volta a usar o app depois da primeira semana?"
    st_techlead "Calma. Ele vai perguntar isso pra gente antes de o fundo perguntar pra ele. Dá tempo de ter a resposta."
    show st_qualidade sentada at st_lugar("esquerda")
    st_qualidade "Vamos acertar esse total primeiro e ver se o pessoal volta a usar o app. Aí sim a gente tem o que mostrar pro fundo."
    $ cam25_foco(0.80, 0.36, 1.08, t=2.0)
    st_techlead "Essa ordem eu assino. Só não conta pra ele que eu concordei tão rápido."
    $ cam25_foco(0.60, 0.40, 1.12, t=2.0)
    "{i}Tainá ri, e Davi aproveita a distração para cortar mais um pedaço do bolo.{/i}"
    st_techlead "Davi, quem trouxe esse bolo?"
    $ cam25_sai()
    "{i}Davi mastiga devagar e não responde. Ninguém assume de novo.{/i}"
    hide st_qualidade
    hide st_techlead
    hide st_mentora
    hide st_mobile
    with dissolve
    $ advance_minutes(20)
    $ set_time(13, 30)
    "{i}Uma e meia. Os pratos voltam para as mochilas, e a equipe volta para a mesa longa do andar de cima.{/i}"
    if not st_pareou_confirmacao:
        "{i}[NOME_ST_MOBILE] leva o café para a mesa. Você lê os critérios no cartão e ele mexe no protótipo até a confirmação aparecer na lista.{/i}"

    return
