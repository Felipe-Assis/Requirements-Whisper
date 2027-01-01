# s01.rpy
# Tempo livre da rota Startup: semana 1 (sexta, 15h-17h, tutorial) e os três
# "descansar", que valem para todas as semanas.
# Fonte: docs/design/intermissoes-startup.md (seção 3). O motor
# (scripts/mechanics/intermissao_fluxo.rpy) mostra o fundo do local, chama
# estes labels pelo nome e aplica a recompensa depois do return.

# A abertura roda antes do mapa, sem fundo de local: mostra a mesa da equipe,
# que é o ponto de partida.
label im_startup_abertura_1:
    scene bg startup_coworking_manha
    with dissolve
    show st_mentora neutral at planos_posicao(center_zoom)
    with dissolve
    st_mentora "Sexta, três da tarde, e a semana já rendeu! Aqui a tarde de sexta é livre, cada um escolhe o que fazer com ela."
    show st_mentora thinking at planos_posicao(center_zoom)
    st_mentora "Esse aqui é o mapa. Cada lugar mostra quem tá lá e o que dá pra fazer. Só que tudo gasta uns minutos, e o relógio não volta."
    st_mentora "Ajudar alguém e observar gente usando o app cansam mais. No mapa, a energia aparece ao lado do relógio. Descansar também é escolha, viu?"
    st_mentora "Às vezes você vai reparar em alguma coisa que vira pista, e ela pode te ajudar numa conversa lá na frente."
    show st_mentora neutral at planos_posicao(center_zoom)
    $ cam25_foco(0.50, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_mentora "E o mais importante: nada aqui é obrigatório pra aprender. O que precisa, a gente faz junto durante a semana. Esse tempo é seu."
    st_mentora "Hoje são duas horas, então não vai dar pra fazer tudo. Começa pelo que te der mais vontade."
    hide st_mentora
    with dissolve
    $ cam25_sai(1.2)
    return


# -------------------------------
# Descansar (todas as semanas)
# -------------------------------
# energia_cansaco() é lido antes do +2 do descanso, que o motor soma depois.

label im_startup_descansar_cafe:
    play sound "audio/effects/xicara_cafe.ogg"
    $ cam25_foco(0.30, 0.42, 1.08, t=6.0, desfoque=0.8)
    "{i}Na esquina, a fornada de pão de queijo acabou de sair. A máquina de espresso chia atrás do balcão.{/i}"
    if energia_cansaco():
        "{i}Você senta perto da janela e fica um tempo olhando para a xícara, sem beber.{/i}"
        "{i}A atendente passa, olha duas vezes e deixa um segundo café na mesa.{/i}"
        "Atendente" "Esse é por conta da casa. Tá com cara de quem precisa."
        menu (tipo="vida"):
            "{i}Você aceita. A cabeça desacelera aos poucos, um gole de cada vez.{/i}"
            "Dá pra ver tanto assim?":
                "Atendente" "Dá, mas não liga, não. Nesse horário, metade de quem entra aqui tá com essa cara."
            "Valeu. Hoje foi puxado.":
                "Atendente" "Imagina! Toma com calma, que ninguém vai te pedir a mesa. E, se quiser, o pão de queijo saiu agora."
    else:
        "{i}Você pega uma mesinha na calçada e olha a rua: bicicleta de entrega, gente voltando da praia, um cachorro dormindo na sombra da amendoeira.{/i}"
        menu (tipo="vida"):
            "{i}No caderno, uma linha só: uma coisa boa da semana. Você pensa um pouco antes de escrever.{/i}"
            "Uma conversa.":
                "{i}Você anota o nome de quem estava nela e, embaixo, a frase que ficou.{/i}"
            "Uma coisa que deu certo.":
                "{i}Você escreve e sublinha duas vezes. No papel, parece maior do que parecia na hora.{/i}"
            "Este café.":
                "{i}Você escreve \"café\" e, para ser justo, põe \"pão de queijo\" ao lado.{/i}"
        "{i}Quando o café acaba, a cabeça está mais leve que a xícara.{/i}"
    $ cam25_sai(1.0)
    return

label im_startup_descansar_terraco:
    $ cam25_foco(0.70, 0.40, 1.10, t=8.0, desfoque=0.6)
    "{i}A escada estreita termina no deck de madeira do terraço. Entre dois prédios, aparece um pedaço do Pão de Açúcar.{/i}"
    if im_semana_atual == 6:
        if game_hour < 19:
            "{i}O varal de lâmpadas ainda está apagado. Uma das pontas balança com o vento.{/i}"
        else:
            "{i}O varal de lâmpadas já está aceso. Lá embaixo, Botafogo troca o barulho de trabalho pelo barulho de bar.{/i}"
    if energia_cansaco():
        "{i}Tem um puff no canto. Você deita só para descansar os olhos.{/i}"
        menu (tipo="vida"):
            "{i}Dez minutos depois, você acorda com um bem-te-vi gritando na grade. Ninguém viu.{/i}"
            "Levantar devagar.":
                "{i}Você estica os braços e espera a tontura passar. O corpo agradece.{/i}"
            "Mais cinco minutos.":
                "{i}O bem-te-vi vai gritar em outro prédio. O corpo agradece.{/i}"
    else:
        "{i}Os vasos de manjericão do [NOME_ST_TECHLEAD] estão com a terra seca. Num deles, um cartãozinho: \"Não arrancar. Assinado: O.\"{/i}"
        menu (tipo="vida"):
            "{i}Tem um regador cheio atrás do vaso maior.{/i}"
            "Regar um por um.":
                "{i}Você rega todos, sem arrancar nada. A terra escurece devagar, e o cheiro sobe com o vento da baía.{/i}"
            "Só olhar a baía.":
                "{i}Você encosta na grade. O vento traz o cheiro do manjericão mesmo com a terra seca.{/i}"
        "{i}Por alguns minutos, ninguém precisa de nada de você.{/i}"
    $ cam25_sai(1.0)
    return

label im_startup_descansar_ponto:
    $ cam25_foco(0.72, 0.42, 1.08, t=0, desfoque=0.6)
    $ cam25_foco(0.28, 0.42, 1.08, t=9.0, desfoque=0.6)
    "{i}Você desce até o calçadão de ondas pretas e brancas e caminha até o ponto, sem fone. Só o barulho do mar e dos ônibus.{/i}"
    if energia_cansaco():
        "{i}No ponto, você senta no banco. Que vontade de ficar aqui até amanhã.{/i}"
        menu (tipo="vida"):
            "{i}Passa um ônibus. Passa outro. Passa o terceiro. Nenhum era o seu, e tudo bem.{/i}"
            "Esperar o quarto.":
                "{i}Ele passa vazio, com as luzes acesas. O motorista acena, e você acena de volta.{/i}"
            "Voltar andando.":
                "{i}Você vai pela orla, parando onde dá vontade, sem olhar a hora.{/i}"
        "{i}Na chegada, as pernas estão pesadas, mas a cabeça parou de girar.{/i}"
    elif im_semana_atual == 1:
        menu (tipo="vida"):
            "{i}Do banco do ponto dá para ver a boca do túnel no morro. Um ônibus entra nele e some no escuro.{/i}"
            "Caminhar até a entrada.":
                "{i}Por curiosidade, você chega perto. O sinal do celular cai de quatro barrinhas para uma.{/i}"
            "Ficar no banco mais um pouco.":
                "{i}Outro ônibus entra no túnel e some do mesmo jeito. No celular, o sinal oscila entre três barrinhas e quatro.{/i}"
        "{i}Você guarda o celular no bolso e volta pela orla, sem pressa, vendo o mar.{/i}"
    else:
        menu (tipo="vida"):
            "{i}Um vendedor de mate passa com os dois galões nas costas: \"Olha o mate, olha o limão!\"{/i}"
            "Metade mate, metade limão.":
                "{i}Ele enche o copo dos dois galões ao mesmo tempo, sem derramar uma gota.{/i}"
            "Só mate.":
                "{i}Vem gelado, até a borda, e ainda ganha um chorinho no fim.{/i}"
        "{i}Na mureta da praia, gente de todo tipo olhando o mar. Você fica ali até o copo esvaziar.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Semana 1
# -------------------------------

label im_startup_s1_conversar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    "{i}[NOME_ST_MOBILE] olha a barra de progresso do build no celular menor do suporte. Ela não anda.{/i}"
    st_mobile "Pô, chegou na hora certa. Deixa eu te apresentar a equipe de verdade."
    st_mobile "Esse grandão é o Foguete, abre tudo em meio segundo. O do meio é o Tartaruga, que chega lá, mas sem pressa nenhuma."
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "E esse aqui é o Tijolo. É pesado, lento, quase não tem memória... E é o modelo que mais aparece nas avaliações do beta."
    st_mobile "Quem descobriu isso foi a [NOME_ST_QUALIDADE]. Ela leu as avaliações uma por uma e foi anotando o aparelho de cada pessoa."
    show st_mobile neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.36, 1.07, t=5.0)
    st_mobile "Então, mano, o Tijolo é meu chefe. Se ele aprova, ninguém reclama."
    menu (tipo="conversa"):
        "{i}O build termina. O app abre no Tijolo depois de uma pausa longa o bastante para você contar até cinco.{/i}"
        "Cinco segundos. Eu contei.":
            st_mobile "Viu? No Foguete eu nem ia perceber. Eu ia achar que tava tudo rápido, e a galera reclamando lá na loja."
        "E se você comprasse um melhor?":
            st_mobile "Aí eu ia achar que tá tudo rápido, entendeu? Esses cinco segundos somem no Foguete. Deixa ele aí!"
        "O Tijolo é seu ou da empresa?":
            st_mobile "Era meu, acredita? Usei uns três anos. Eu ia passar pra frente, aí a [NOME_ST_QUALIDADE] veio com a lista, e ele acabou ficando."
    st_mobile "E fim de semana eles vão comigo no ônibus, viu? Celular de teste não tira férias, no máximo tira print."
    "{i}Ele ri da própria piada. Você ri também, mais da risada dele do que da piada.{/i}"
    hide st_mobile
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s1_ajudar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    st_mobile "Quer ajudar de verdade? Fechou. Primeiro você tem que rodar o projeto no seu notebook, e nessa parte todo mundo sofre."
    play sound "audio/effects/teclado.ogg"
    "{i}Você baixa o código, instala as dependências e espera. Uma barra, outra barra, um aviso amarelo que [NOME_ST_MOBILE] manda ignorar.{/i}"
    "{i}Depois, o cabo no Tijolo. O build leva seis minutos inteiros. [NOME_ST_MOBILE] aproveita para buscar água.{/i}"
    show st_mobile thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_mobile "Rodou? Agora vem o passeio. Lança um gasto de teste e confirma ali embaixo, que a gente vai atrás dele."
    st_mobile "Na hora que você confirma, o app grava no celular e manda pra nuvem. Depois a lista lê tudo de novo e o total faz a soma."
    st_mobile "São cinco paradas, e todo gasto passa por todas. Quando o total sai errado, foi alguma delas que falhou."
    "{i}Você pergunta onde ficam os testes. Ele abre uma pasta. Dentro, três arquivos.{/i}"
    st_mobile "Pois é, três. Um testa se o app abre, o outro testa se o login aparece..."
    st_mobile "O terceiro eu nem lembro. Tá na minha lista de coisas que dão vergonha."
    show st_mobile neutral at planos_posicao(left_zoom)
    st_mobile "Bora pro seu primeiro commit? Separei uma coisa boa pra começar."
    "{i}Na tela de lançamento, o botão diz \"Salva\". [NOME_ST_MOBILE] aponta e espera.{/i}"
    "{i}Você troca para \"Salvar\", escreve a mensagem do commit e envia. Uma letra.{/i}"
    st_mobile "Pronto, você já tá no histórico do GranaGo! Agora roda de novo pra conferir."
    menu (tipo="conversa"):
        "{i}Mais seis minutos. O botão aparece certo no Tijolo, e vocês comemoram como se fosse gol.{/i}"
        "Foi só uma letra, mas eu gostei.":
            st_mobile "E tem que gostar mesmo! No meu primeiro commit aqui eu fui trocar uma cor e errei a cor."
        "Tudo isso por uma letra?":
            st_mobile "Pois é! E hoje até que foi rápido. Tem dia que dá erro no finzinho e eu começo tudo de novo."
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "Seis minutos pra ver uma letra mudar. Agora imagina fazer isso a cada ajuste!"
    st_mobile "Por isso a gente roda os testes antes de sair olhando na tela. Em segundos eu já sei se alguma coisa quebrou, e nem preciso do cabo."
    show st_mobile neutral at planos_posicao(left_zoom)
    st_mobile "Valeu pela tarde. No dia que aquela pasta passar de três arquivos, o primeiro brinde é seu."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s1_conversar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}[NOME_ST_TECHLEAD] revisa um PR com a caneca esmaltada na mão. O esmalte está lascado na borda.{/i}"
    "{i}Você pergunta da caneca. Ele olha para ela como quem olha um cachorro velho.{/i}"
    show st_techlead thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.25, 0.36, 1.09, t=3.0)
    st_techlead "Presente da minha primeira equipe, em 1998. A gente fazia folha de pagamento, com o servidor numa sala sem janela."
    st_techlead "É a única coisa daquela época que nunca deu bug."
    show st_techlead neutral at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        st_techlead "E você, já entendeu como o GranaGo funciona por dentro? Me explica."
        "A pessoa salva, e o gasto vai pra nuvem.":
            st_techlead "É isso mesmo. Só faltou o meio do caminho, que é onde costuma dar problema. Olha aqui."
        "Sei a tela. Depois dela, me perco.":
            st_techlead "É normal, a tela é a parte que a gente vê. O resto eu também só entendi quando desenhei. Olha aqui."
    "{i}Ele puxa um guardanapo do pote e desenha três caixas: celular, nuvem, banco. Duas setas entre elas.{/i}"
    st_techlead "Quando a pessoa lança um gasto, o app guarda primeiro aqui, no celular. Assim que tem sinal, ele manda pra nuvem, e de lá vai pro banco, onde fica guardado."
    st_techlead "Quando alguma coisa dá errado, eu pergunto sempre a mesma coisa: em qual seta ele se perdeu?"
    st_techlead "Depois tenta desenhar você, num guardanapo também. Se não couber, é porque alguma parte ainda tá confusa."
    "{i}Ele empurra o guardanapo para o seu lado. Você guarda no caderno.{/i}"
    hide st_techlead
    with dissolve
    $ cam25_sai(1.4)
    return

label im_startup_s1_conversar_st_mentora:
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    "{i}Na sala de vidro, [NOME_ST_MENTORA] reorganiza a coluna de descoberta, com o caderno laranja aberto em cima da mesa.{/i}"
    st_mentora "Senta aí. Quer ver meu sistema? É bem sofisticado, viu?"
    "{i}Ela mostra três blocos de post-it, um de cada cor.{/i}"
    $ cam25_sai(2.6)
    show st_mentora thinking at planos_posicao(left_zoom)
    st_mentora "Coral é dúvida de usuário, amarelo é dúvida técnica e verde é \"já sei\". Quanto mais verde na parede, melhor foi a semana."
    menu (tipo="conversa"):
        st_mentora "Me conta, qual foi a sua dúvida da semana? Aquela que ficou martelando."
        "Por que tanta gente desinstala o app.":
            st_mentora "Essa é das boas. Aqui ninguém sabe responder ainda, só tem palpite."
        "Se o total errado acontece sempre ou só às vezes.":
            st_mentora "Ótima. Por enquanto a gente só tem as reclamações, ninguém viu acontecer."
        "Como saber o que o estudante precisa, e não o que a gente acha.":
            st_mentora "Ih, essa é a pergunta do meu trabalho inteiro. Bom começo."
    show st_mentora neutral at planos_posicao(left_zoom)
    call objeto_emprestimo_caneta("st_mentora") from _objeto_caneta_startup
    "{i}Ela anota a dúvida do jeito que você falou e cola o post-it no seu caderno.{/i}"
    st_mentora "Segunda a gente entrevista uma estudante do beta. Leva esse post-it."
    st_mentora "Se a gente não anota, chega na hora e ninguém lembra mais."

    call objeto_devolver_caneta("st_mentora") from _objeto_caneta_startup_volta
    hide st_mentora
    with dissolve
    return

label im_startup_s1_estudar_sala_vidro:
    "{i}Na parede da sala de vidro, o quadro da equipe: descoberta, pronto para desenvolver, fazendo, revisão, pronto.{/i}"
    "{i}Você conta os cartões em \"Fazendo\": seis. Em \"Revisão\", quatro, dois deles com a data de segunda.{/i}"
    "{i}No notebook, você abre um texto sobre limite de trabalho em andamento. A ideia é simples: um teto de cartões na coluna, e ninguém puxa um novo enquanto ela estiver cheia.{/i}"
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    st_mentora "Estudando o quadro? Vou dar só uma dica, sem entregar a resposta."
    $ cam25_foco(0.25, 0.34, 1.10, t=2.4)
    st_mentora "Repara em quantos cartões tão parados, esperando alguém."
    hide st_mentora
    with dissolve
    $ cam25_sai(1.2)
    menu (tipo="vida"):
        "{i}Você volta à parede. Dos seis em \"Fazendo\", três esperam uma resposta. Ninguém está trabalhando neles agora.{/i}"
        "Anotar de quem é cada resposta.":
            "{i}Dois são do [NOME_ST_TECHLEAD]. Ele nem deve saber.{/i}"
        "Anotar há quantos dias esperam.":
            "{i}O mais velho espera há nove.{/i}"
    return

label im_startup_s1_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}[NOME_ST_QUALIDADE] lê avaliações no celular, com um café pela metade e um caderninho de capa azul aberto ao lado.{/i}"
    st_qualidade "Senta, senta. Olha essa: \"o app me julgou pelo café\". Seis palavras, e eu aqui na mesa, rindo sozinha."
    st_qualidade "Eu guardo as mais estranhas nesse caderninho. Já são vinte e três."
    show st_qualidade thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    st_qualidade "Mas eu faço uma brincadeira com elas. Em cada queixa eu procuro o verbo: o que a pessoa queria fazer e não conseguiu?"
    st_qualidade "\"Meu total está errado\", por exemplo, tem um \"conferir\" escondido. Ela queria conferir o mês e não conseguiu."
    st_qualidade "Depois eu quero saber quando foi. Queixa sem dia eu nem sei por onde começar. Com o dia, já dá pra investigar."
    "{i}Ela passa o celular para você. A próxima avaliação: \"lancei e sumiu, app inútil\".{/i}"
    show st_qualidade neutral at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        st_qualidade "E aí, qual é o verbo escondido nessa?"
        "Guardar.":
            st_qualidade "Oxe, que rápido! Isso mesmo, ela queria guardar o gasto e achou que tinha guardado."
        "Achar de novo.":
            st_qualidade "Olha, nesse eu não tinha pensado! Então pode ser que o gasto nem tenha sumido, e ela só não achou."
        "Desistir.":
            st_qualidade "Ai! Esse aí veio logo depois, né? Mas antes de desistir ela queria guardar o gasto, tadinha."
    st_qualidade "E o \"quando\"? Não diz. Então essa vai pra pilha das que a gente precisa perguntar."
    st_qualidade "Agora me diz: qual é o verbo de \"o app me julgou pelo café\"?"
    "{i}Você não faz ideia. Ela também não. As duas risadas saem juntas.{/i}"
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s1_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(center_zoom)
    with dissolve
    "{i}No terraço, [NOME_ST_CEO] ensaia para os vasos de manjericão, com o celular marcando o tempo. Você chega na parte em que ele contava moeda no fim do mês.{/i}"
    st_ceo "...e por isso o GranaGo vai ser o app de dinheiro de um milhão de estudantes! Obrigado!"
    st_ceo "Ah! Plateia de verdade, finalmente! Os vasos não reagem muito."
    menu (tipo="conversa"):
        st_ceo "São três minutos de pitch. Com sinceridade: o que ficou na cabeça?"
        "\"Um milhão de estudantes.\"":
            st_ceo "Ótimo! Número redondo gruda, era essa a ideia!"
            "{i}Ele anota alguma coisa no celular. Depois apaga.{/i}"
        "\"Que é um app de dinheiro. Não sei bem para quê.\"":
            show st_ceo thinking at planos_posicao(center_zoom)
            st_ceo "Ai. Justo, muito justo. Eu falo de mercado antes de falar de quem usa."
        "\"A parte em que você contava moeda no fim do mês.\"":
            st_ceo "Sério? Mas essa parte só dura quinze segundos! Talvez devesse durar mais..."
    show st_ceo thinking at planos_posicao(center_zoom)
    $ cam25_foco(0.50, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_ceo "Sabe meu primeiro investidor? Me disse não em quatro minutos. Quatro, cronometrados!"
    st_ceo "Ele só me fez uma pergunta: quem voltava a usar o app. E eu fiquei ali, sorrindo pra ele, sem número nenhum."
    show st_ceo base_positive at planos_posicao(center_zoom)
    st_ceo "Eu não sabia, acredita? Mas nessa ninguém me pega mais!"
    "{i}Ele volta para os vasos e recomeça do início. Desta vez, a parte da moeda dura um pouco mais.{/i}"
    hide st_ceo
    with dissolve
    $ cam25_sai(1.2)
    return
