# Conversas dentro do período de revisão já reservado pelas cenas de retorno.
label presenca_elenco_conversa(semana):
    $ pe_cid = presenca_elenco_escolher(semana)
    if pe_cid is None:
        return
    $ pe_nome = AMIGOS_DATA[pe_cid]["name"]
    "{i}Uma mensagem de [pe_nome]: ‘Tem um minuto? Se estiver descansando, pode deixar para outra hora.’{/i}"
    menu (tipo="conversa"):
        "Conversar um pouco com [pe_nome]":
            $ presenca_elenco_registrar(semana, pe_cid)
        "Deixar para outra hora":
            "{i}Você deixa o celular de lado. A conversa pode esperar.{/i}"
            return

    show expression Transform(pe_cid + " portrait", xysize=(420, 420), fit="contain") as presenca_remota at retrato_remoto
    with dissolve
    if presenca_elenco_participou(pe_cid, semana):
        "{i}A conversa começa pelo encontro que vocês tiveram nesta semana.{/i}"

    if pe_cid == "developer_coding":
        if semana == 2:
            developer_coding "Estou fechando o notebook. Fiquei com uma dúvida: quando alguém diz que o sistema travou, o que você pergunta primeiro?"
            menu (tipo="conversa"):
                "O que a pessoa estava tentando fazer.":
                    developer_coding "Isso. Eu já ia pedir o log antes de entender a tarefa. Depois a gente junta as duas coisas."
                "O que apareceu na tela.":
                    developer_coding "Ajuda bastante. E vou perguntar o que ela queria terminar. Às vezes eu conserto a mensagem e deixo o problema."
            developer_coding "Pronto, anotei para segunda. Agora vou jantar antes que vire café da manhã."
        else:
            developer_coding "Li uma frase do documento de dois jeitos. Melhor levar a dúvida para a equipe do que escolher sozinho no código."
            developer_coding "Não precisa abrir o arquivo agora. Só queria dizer que perguntar não atrasa o projeto. Eu demorei para aprender isso."
            developer_coding "Você leva essa comigo na segunda, [player_name]?"
            menu (tipo="conversa"):
                "Levo. Mostra os dois jeitos lado a lado":
                    developer_coding "Boa. Assim ninguém responde só ao que imaginou."
                "Levo, mas começa você":
                    developer_coding "Começo. Se eu enrolar, você me corta."
    elif pe_cid == "developer_test":
        developer_test "Meu caderno está cheio de setas. Toda vez que escrevo ‘funciona’, preciso voltar e perguntar: funciona como?"
        menu (tipo="conversa"):
            "Também fico com medo de perguntar uma coisa óbvia.":
                developer_test "Eu ainda fico. Mas, quando pergunto, costuma ter mais alguém esperando a resposta."
            "Quero levar um exemplo concreto na próxima conversa.":
                developer_test "Leva. Uma situação pequena, com começo e resultado, rende mais do que uma lista de adjetivos."
        developer_test "Só não transforma o descanso em tarefa. O exemplo pode esperar até segunda."
    elif pe_cid == "developer_ai":
        developer_ai "Eu estava tentando explicar o projeto para um amigo. Na terceira sigla, ele perguntou se eu tinha engolido um teclado."
        developer_ai "Tentei de novo: ajudar quem atende a encontrar a informação de que precisa. A conversa finalmente andou."
        developer_ai "Como você explicaria o projeto para o meu amigo, [player_name]?"
        menu (tipo="conversa"):
            "Ajuda quem atende a achar a informação":
                developer_ai "Pronto, sem nenhuma sigla."
            "Eu levaria ele para ver a recepção":
                developer_ai "Isso explica melhor do que eu."
        developer_ai "Vou mandar para ele agora. Boa noite."
    elif pe_cid == "developer_requirements":
        developer_requirements "Uma coisa que eu queria te dizer sem o barulho do escritório: pode trazer uma dúvida pela metade. A gente termina de formular junto."
        developer_requirements "Ficou alguma dúvida pela metade, [player_name]?"
        menu (tipo="conversa"):
            "Ficou":
                developer_requirements "Traz assim mesmo na segunda."
            "Hoje não":
                developer_requirements "Então descansa."
        developer_requirements "Eu também vou fechar minhas anotações."
    elif pe_cid == "st_mobile":
        st_mobile "Fiquei pensando no botão de confirmação. Quem toca nele precisa saber o que vai acontecer, sem adivinhar o que eu programei."
        menu (tipo="conversa"):
            "Eu perguntaria à Bia o que ela espera ver.":
                st_mobile "Boa. Vou guardar a pergunta, não inventar a resposta por ela."
            "Eu escreveria um exemplo antes de mexer na tela.":
                st_mobile "Com o valor antes e depois. Se a gente discordar no papel, ainda dá para apagar fácil."
        st_mobile "Mas segunda. Hoje meu próximo botão é o do micro-ondas."
    elif pe_cid == "st_techlead":
        st_techlead "Anotar o caminho até o erro faz diferença. A pessoa que programou nem sempre faz o mesmo caminho de quem usa."
        st_techlead "Quando você acha um erro, [player_name], o que anota primeiro?"
        menu (tipo="conversa"):
            "O que eu toquei antes de quebrar":
                st_techlead "Isso. É a parte que eu nunca consigo adivinhar."
            "Tiro uma foto da tela":
                st_techlead "Ajuda. Só escreve embaixo o que você queria fazer."
        st_techlead "Não estou te passando trabalho para o fim de semana. Só agradecendo pelo cuidado com o relato. Descansa."
    elif pe_cid == "st_qualidade":
        st_qualidade "Guardei uma dúvida para segunda. Melhor uma pergunta anotada do que quatro soluções inventadas de madrugada."
        st_qualidade "E a sua lista, [player_name], cresceu também?"
        menu (tipo="conversa"):
            "Cresceu":
                st_qualidade "Deixa ela ali. Segunda a gente lê junto."
            "Hoje eu nem abri":
                st_qualidade "Melhor ainda. Me ensina."
    elif pe_cid == "co_dev":
        co_dev "Estou tentando explicar uma mudança sem começar pelo desenho da arquitetura. É mais difícil do que fazer o desenho."
        menu (tipo="conversa"):
            "Começa por quem vai usar.":
                co_dev "O que essa pessoa consegue fazer depois da mudança. Tá. O desenho entra quando ajudar a explicar isso."
            "Começa pelo que não pode parar.":
                co_dev "Boa. Se eu esqueço a central funcionando, a proposta nasce faltando metade. Vou anotar."
        co_dev "Obrigado. Agora chega de slide por hoje."
    elif pe_cid == "co_legado":
        co_legado "Achei uma foto antiga da equipe aqui em casa. Quanta decisão ficou só na conversa. A gente achava que todo mundo ia continuar ali para explicar."
        co_legado "Quando você anotar uma regra, põe o motivo junto. E pergunta se o motivo ainda vale. Não é porque fui eu que escrevi que virou lei."
        co_legado "Você perguntaria o quê para essa turma da foto, [player_name]?"
        menu (tipo="conversa"):
            "Por que vocês fizeram assim":
                co_legado "Metade ia responder ‘porque era sexta’. A outra metade ia lembrar do motivo de verdade."
            "O que vocês mudariam":
                co_legado "Eu mudaria o nome de umas quarenta tabelas. Uma tem o apelido do meu cachorro."
        co_legado "Pronto, conversa de sexta entregue. Vou procurar alguma coisa para jantar."
    elif pe_cid == "co_mentora":
        co_mentora "Se alguma regra ficou parecendo sem sentido, guarda a pergunta. Tem regra com uma história por trás e tem regra que já perdeu a razão."
        co_mentora "Teve alguma assim esta semana, [player_name]?"
        menu (tipo="conversa"):
            "Teve, e eu não quis perguntar na hora":
                co_mentora "Pergunta. Na pior das hipóteses, ninguém sabe, e aí a gente descobriu uma coisa."
            "Ainda não":
                co_mentora "Vai aparecer. Quando aparecer, anota onde você viu."
        co_mentora "Pode deixar essa dúvida comigo também. Segunda a gente procura quem sabe e descobre qual é qual."

    hide presenca_remota
    with dissolve
    return
