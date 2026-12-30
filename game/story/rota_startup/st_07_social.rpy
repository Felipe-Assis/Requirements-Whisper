# st_07_social.rpy
# Rota Startup, semana 2, quinta, 17h30 a 19h00. Bíblia: docs/rotas/startup.md (st_07).

label st_07_social:
    $ set_available("st_mentora", "st_techlead", "st_ceo", "st_estudante")
    $ set_time(17, 30)

    play music music_coffee_break_energized fadein 1.0
    scene bg startup_coworking_tarde
    with fade

    "{i}Quinta-feira, fim de expediente. [NOME_ST_MOBILE] fecha o notebook com um estalo e aponta para a escada.{/i}"

    show st_mobile neutral at planos_pessoa(800, 1190, 0.64)
    with dissolve
    $ cam25_foco(0.42, 0.36, 1.08, t=2.4)
    st_mobile "Bora descer? O café do térreo tira o pão de queijo do forno às cinco e meia. Quem chega primeiro pega o quentinho."

    show st_qualidade neutral at planos_pessoa(1150, 1090, 0.52)
    with dissolve
    $ cam25_sai(1.2)
    st_qualidade "Eu vou junto. Li avaliação o dia inteiro, preciso de comida e de gente."

    $ advance_minutes(10)
    play sound "audio/effects/xicara_cafe.ogg"
    hide st_mobile
    hide st_qualidade
    with dissolve
    scene bg cafe_casarao_tarde
    with fade
    "{i}Vocês descem a escada. O cheiro de pão de queijo chega antes do balcão.{/i}"
    scene bg cafe_casarao_mesinha
    show st_mobile sentado at st_lugar("esquerda")
    show st_qualidade sentada at st_lugar("direita")
    with corte_de_plano
    $ cam25_foco(0.72, 0.60, 1.10, t=0)
    $ cam25_foco(0.28, 0.50, 1.10, t=6.0)
    "{i}Vocês sentam numa mesinha perto da janela. Três cafés, uma cesta de pão de queijo e um celular de teste que [NOME_ST_MOBILE] não larga nem aqui.{/i}"

    $ cam25_sai(1.0)
    menu (tipo="conversa"):
        "Sobre o que você puxa conversa?"

        "Como foi seu primeiro app, [NOME_ST_MOBILE]?":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Pô, foi aos 17. Uma calculadora de nota: você botava as provas e ela dizia quanto faltava para passar."
            st_mobile "Três colegas usaram. Três! E um deles achou um bug no primeiro dia: se a prova valia zero, o app travava."
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Foi ali que eu entendi que usuário sempre acha o caminho que você não testou. Até hoje."
            st_qualidade "No meu caso, o primeiro sistema que eu testei foi uma pilha de redação. Eu era professora de Português antes."

        "Como foi sair da sala de aula para a tecnologia, [NOME_ST_QUALIDADE]?":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Eu dava aula de Português em Campina Grande. Corrigia umas oitenta redações por semana."
            st_qualidade "E corrigir redação ensina a ler requisito, sabia? Primeiro: a frase diz o que parece dizer? Segundo: dá para entender de dois jeitos? Terceiro: tem prova do que está afirmando?"
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Quando vi um documento de requisitos pela primeira vez, pensei: oxe, é uma redação com consequência."
            st_mobile "E eu, que fiz meu primeiro app aos 17 sem ler nada disso. Uma calculadora de nota. Três usuários."

        "Qual app de banco mais irrita vocês?":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Mano, o que pede para atualizar toda vez que eu abro. Eu só queria ver o saldo!"
            st_qualidade "O meu esconde o extrato atrás de três menus. Toda vez eu acho que mudaram de lugar."
            "{i}Os dois riem juntos, cada um lembrando de uma tela pior que a outra.{/i}"
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Mas repara: tudo o que a gente acabou de falar é requisito. Reclamação é requisito disfarçado."
            st_mobile "Isso me lembra meu primeiro app, aos 17: uma calculadora de nota. Três usuários. A primeira reclamação virou a primeira correção."

    $ advance_minutes(25)
    show st_mobile sentado at st_lugar("esquerda")
    st_mobile "Falando em bug, amanhã eu abro um PR. Pequeno, prometo."
    st_qualidade "Pequeno de verdade?"
    show st_mobile sentado at st_lugar("esquerda")
    st_mobile "Pequeno de verdade! PR pequeno é PR revisado. PR gigante é PR aprovado sem ler."
    st_qualidade "Anota essa, [player_name]. Ele mesmo vai esquecer daqui a duas semanas."

    show st_mobile sentado at st_lugar("esquerda")
    $ cam25_foco(0.30, 0.34, 1.10, t=2.2)
    st_mobile "Outra coisa que aprendi aqui: testo também no celular mais barato da loja. É nele que os engasgos aparecem primeiro."
    st_mobile "O meu celular é rápido demais. Ele mente para mim."
    $ cam25_foco(0.70, 0.34, 1.10, t=1.8)
    st_qualidade "A [NOME_ST_ESTUDANTE] usa um de 2019. É nele que a gente tem que pensar."

    $ advance_minutes(20)
    show st_qualidade sentada at st_lugar("direita")
    $ cam25_sai()
    st_qualidade "E vocês, vão descansar no fim de semana? Startup tem esse costume ruim de achar que sábado é dia útil."
    st_mobile "Sábado tem partida online. Isso conta como descanso, né?"
    st_qualidade "Depende de quanto você grita no microfone."
    st_qualidade "Ah, e mês que vem eu vou fazer um teste de usabilidade com o pessoal do primeiro ano. São cinco estudantes usando o app na minha frente, e eu sem poder ajudar!"
    st_mobile "E sábado, a partida. Tem vaga no time, [player_name]."

    menu (tipo="conversa"):
        "Os dois esperam sua resposta."

        "Topo assistir ao teste de usabilidade com o pessoal do primeiro ano.":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Oba! Só tem uma regra: a gente não ajuda. Nem um dedinho apontando. O silêncio dói, mas ensina."

        "Topo a partida online de sábado.":
            $ add_friendship_point("st_mobile", 1)
            $ st_partida_combinada = True
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Fechou! Te mando o link. Aviso: eu sou péssimo, mas falo muito."

        "Vou descansar no fim de semana.":
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Justo. Descanso também entra na sprint."
            st_qualidade "Melhor resposta da mesa, inclusive."

    $ advance_minutes(25)
    $ cam25_sai(0)
    scene bg cafe_casarao_mesinha_noite
    show st_mobile sentado at st_lugar("esquerda")
    show st_qualidade sentada at st_lugar("direita")
    with corte_com_gente
    $ cam25_foco(0.50, 0.58, 1.14, t=4.0, desfoque=0.8)
    "{i}A cesta esvazia. Lá fora, os postes de Botafogo acendem um por um.{/i}"
    $ cam25_sai(1.4)
    st_mobile "Bora? Amanhã tem conversa diária às dez, e eu quero chegar antes do café acabar."
    st_qualidade "Até amanhã, [player_name]. Obrigada pela companhia."

    hide st_mobile
    hide st_qualidade
    with dissolve

    $ advance_minutes(10)
    scene expression cenario_cobrir(cenario_fachada("casarao")) as bg
    with fade
    "{i}Você sobe a rua até o ponto de ônibus. A semana foi de post-its, entrevista e números, mas o que fica na cabeça é a risada dos dois na mesinha da janela.{/i}"
    $ cidade_mostrar("calcada", de="casarao", para="casarao")
    with cidade_corte()
    "{i}Na GranaGo, pelo jeito, a equipe também se constrói no intervalo.{/i}"

    return
