# st_07_social.rpy
# Rota Startup, semana 2, quinta, 17h30 a 19h15. Bíblia: docs/rotas/startup.md (st_07).

# Otávio perguntou o horário do gasto repetido pessoalmente, porque o celular já tinha três conversas.
default st_horario_ao_vivo = False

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
    st_mobile "Bora descer? O café do térreo tira o pão de queijo do forno às cinco e meia, e quem chega primeiro pega quentinho!"

    show st_qualidade neutral at planos_pessoa(1150, 1090, 0.52)
    with dissolve
    $ cam25_sai(1.2)
    st_qualidade "Vou junto! Eu li avaliação o dia inteiro, tô precisando de comida e de gente."

    $ advance_minutes(10)
    hide st_mobile
    hide st_qualidade
    with dissolve
    # A mesma pergunta que ele faria por mensagem na sexta (st_08).
    if not recados_cabe("horario"):
        $ st_horario_ao_vivo = True
        show st_techlead neutral at planos_pessoa(960, 1150, 0.58)
        with dissolve
        "{i}[NOME_ST_TECHLEAD] alcança você antes da escada, com um bloquinho na mão.{/i}"
        st_techlead "Um minuto só. A [NOME_ST_QUALIDADE] me contou do gasto duplicado no túnel, e eu fiquei curioso com uma coisa."
        st_techlead "Você lembra a hora exata em que isso aconteceu? Queria cruzar o horário com os registros do servidor."
        if st_incidente_sabado:
            "{i}Você confere a anotação da semana passada e responde: sábado, por volta das 19h40, entrando no túnel, lanche de R$ 7, dois toques em Salvar.{/i}"
        else:
            "{i}Você confere a anotação da semana passada e responde: sexta, por volta das 19h40, entrando no túnel, lanche de R$ 7, dois toques em Salvar.{/i}"
        st_techlead "Perfeito. Com o horário eu já sei onde procurar. Vou cruzar com os registros e te chamo quando tiver uma resposta."
        $ add_friendship_point("st_techlead", 1)
        hide st_techlead
        with dissolve
    play sound "audio/effects/xicara_cafe.ogg"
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
            st_mobile "Pô, eu tinha 17 anos. Era uma calculadora de nota: você botava as provas e ela dizia quanto faltava pra passar."
            st_mobile "Três colegas usaram. Três! E um deles achou um bug no primeiro dia: se a prova valia zero, o app travava."
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Nem me passou pela cabeça testar com zero! Até hoje tem gente que usa meus apps de um jeito que eu nunca testei."
            st_qualidade "Já eu, a primeira coisa que testei na vida foi uma pilha de redação. Eu era professora de Português antes daqui."

        "Como foi sair da sala de aula para a tecnologia, [NOME_ST_QUALIDADE]?":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Eu dava aula de Português em Campina Grande e corrigia umas oitenta redações por semana."
            st_qualidade "E sabe que corrigir redação ensina a ler requisito? Eu lia e pensava, será que essa frase diz mesmo o que parece? Dá pra entender de dois jeitos? E cadê a prova do que a pessoa tá dizendo?"
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Quando eu vi um documento de requisitos pela primeira vez, pensei: oxe, mas isso é uma redação! Só que com consequência."
            st_mobile "E eu fiz meu primeiro app aos 17, sem nunca ter lido um requisito. Era uma calculadora de nota. Teve três usuários."

        "Qual app de banco mais irrita vocês?":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Mano, o que pede pra atualizar toda vez que eu abro. Eu só queria ver o saldo!"
            st_qualidade "O meu esconde o extrato atrás de três menus! Toda vez eu acho que mudaram de lugar."
            "{i}Os dois riem juntos, cada um lembrando de uma tela pior que a outra.{/i}"
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Mas repara: tudo isso que a gente reclamou agora dava pra virar requisito."
            st_mobile "Pô, isso me lembra meu primeiro app, uma calculadora de nota que eu fiz aos 17. Tinha três usuários. Um reclamou, e foi a primeira correção que eu fiz na vida."

    $ advance_minutes(25)
    show st_mobile sentado at st_lugar("esquerda")
    st_mobile "Falando em bug, amanhã eu abro um PR. Pequeno, prometo."
    st_qualidade "Pequeno de verdade?"
    show st_mobile sentado at st_lugar("esquerda")
    st_mobile "Pequeno de verdade! PR pequeno o pessoal revisa, PR gigante o pessoal aprova sem ler."
    st_qualidade "Anota essa, que daqui a duas semanas ele mesmo vai esquecer."

    show st_mobile sentado at st_lugar("esquerda")
    $ cam25_foco(0.30, 0.34, 1.10, t=2.2)
    st_mobile "Outra coisa que eu aprendi aqui foi testar também no celular mais barato da loja. É nele que o app engasga primeiro."
    st_mobile "O meu é rápido demais, ele mente pra mim."
    $ cam25_foco(0.70, 0.34, 1.10, t=1.8)
    st_qualidade "E a [NOME_ST_ESTUDANTE] usa um de 2019. É nesse que a gente tem que pensar."

    $ advance_minutes(20)
    show st_qualidade sentada at st_lugar("direita")
    $ cam25_sai()
    st_qualidade "E vocês, vão descansar no fim de semana? Porque startup tem essa mania de achar que sábado é dia útil."
    st_mobile "Sábado tem partida online. Isso conta como descanso, né?"
    st_qualidade "Depende de quanto você grita no microfone."
    st_qualidade "Ah, e mês que vem eu vou fazer um teste de usabilidade com o pessoal do primeiro ano. São cinco estudantes usando o app na minha frente, e eu sem poder ajudar!"
    st_mobile "E sábado tem a partida, hein? Ainda tem vaga no time."

    menu (tipo="conversa"):
        "Os dois esperam sua resposta."

        "Topo assistir ao teste de usabilidade com o pessoal do primeiro ano.":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade sentada at st_lugar("direita")
            st_qualidade "Oba! Só tem uma regra: a gente não ajuda, nem apontando com o dedinho. Dá uma agonia, mas vale a pena."

        "Topo a partida online de sábado.":
            $ add_friendship_point("st_mobile", 1)
            $ st_partida_combinada = True
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Fechou! Te mando o link. Só te aviso que eu sou péssimo, mas falo muito."

        "Vou descansar no fim de semana.":
            show st_mobile sentado at st_lugar("esquerda")
            st_mobile "Tá certo! Do jeito que foi essa semana, eu também tô precisando."
            st_qualidade "Melhor resposta da mesa, inclusive."

    $ advance_minutes(40)
    $ cam25_sai(0)
    scene bg cafe_casarao_mesinha_noite
    show st_mobile sentado at st_lugar("esquerda")
    show st_qualidade sentada at st_lugar("direita")
    with corte_com_gente
    $ cam25_foco(0.50, 0.58, 1.14, t=4.0, desfoque=0.8)
    "{i}A cesta esvazia. Lá fora, os postes de Botafogo acendem um por um.{/i}"
    $ cam25_sai(1.4)
    st_mobile "Bora? Amanhã tem conversa diária às dez, e eu quero chegar antes do café acabar."
    st_qualidade "Até amanhã, gente! Obrigada pela companhia."

    hide st_mobile
    hide st_qualidade
    with dissolve

    $ advance_minutes(10)
    scene expression cenario_cobrir(cenario_fachada("casarao")) as bg
    with fade
    "{i}Você sobe a rua até o ponto de ônibus ainda lembrando da risada dos dois na mesinha da janela.{/i}"
    $ cidade_mostrar("calcada", de="casarao", para="casarao")
    with cidade_corte()
    pause 1.2

    return
