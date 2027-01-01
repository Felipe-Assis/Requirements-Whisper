# Conversas dentro do período de revisão já reservado pelas cenas de retorno.
label presenca_elenco_conversa(semana):
    $ pe_cid = presenca_elenco_escolher(semana)
    if pe_cid is None:
        return
    $ pe_nome = AMIGOS_DATA[pe_cid]["name"]
    "{i}Uma mensagem de [pe_nome]: ‘Tem um minuto? Se estiver descansando, pode deixar para outra hora.’{/i}"
    $ conversa_entregar(pe_cid, "chega:presenca_s%d" % semana, pe_cid, __("Tem um minuto? Se estiver descansando, pode deixar para outra hora."), lida=True)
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
            developer_coding "Tô fechando o notebook e fiquei com uma dúvida: quando alguém diz que o sistema travou, o que você pergunta primeiro?"
            $ papo_guardar(pe_cid, "presenca_developer_coding:1")
            menu (tipo="conversa"):
                "O que a pessoa estava tentando fazer.":
                    $ papo_responder(pe_cid, "presenca_developer_coding:2", _("O que a pessoa estava tentando fazer."))
                    developer_coding "Isso. Eu já ia pedir o log antes de entender a tarefa. Depois a gente junta as duas coisas"
                    $ papo_guardar(pe_cid, "presenca_developer_coding:3")
                "O que apareceu na tela.":
                    $ papo_responder(pe_cid, "presenca_developer_coding:4", _("O que apareceu na tela."))
                    developer_coding "Ajuda bastante. E eu ia perguntar também o que ela queria terminar. Às vezes eu conserto a mensagem e o problema continua lá"
                    $ papo_guardar(pe_cid, "presenca_developer_coding:5")
            developer_coding "Pronto, anotei pra segunda. Agora vou jantar, antes que vire café da manhã"
            $ papo_guardar(pe_cid, "presenca_developer_coding:6")
        else:
            developer_coding "Li uma frase do documento e entendi de dois jeitos. Melhor levar a dúvida pra equipe do que escolher sozinho no código"
            $ papo_guardar(pe_cid, "presenca_developer_coding:7")
            developer_coding "Não precisa abrir o arquivo agora. Eu é que passei um tempão achando que, se parasse pra perguntar, ia atrasar o projeto"
            $ papo_guardar(pe_cid, "presenca_developer_coding:8")
            developer_coding "Você leva essa comigo na segunda?"
            $ papo_guardar(pe_cid, "presenca_developer_coding:9")
            menu (tipo="conversa"):
                "Levo. Mostra os dois jeitos lado a lado":
                    $ papo_responder(pe_cid, "presenca_developer_coding:10", _("Levo. Mostra os dois jeitos lado a lado"))
                    developer_coding "Boa. Senão cada um responde o que imaginou"
                    $ papo_guardar(pe_cid, "presenca_developer_coding:11")
                "Levo, mas começa você":
                    $ papo_responder(pe_cid, "presenca_developer_coding:12", _("Levo, mas começa você"))
                    developer_coding "Eu começo. Se eu enrolar, vc me corta"
                    $ papo_guardar(pe_cid, "presenca_developer_coding:13")
    elif pe_cid == "developer_test":
        developer_test "Meu caderno tá cheio de seta. Toda vez que eu escrevo ‘funciona’, preciso voltar e perguntar: funciona como?"
        $ papo_guardar(pe_cid, "presenca_developer_test:1")
        menu (tipo="conversa"):
            "às vezes eu fico com medo de perguntar o óbvio. vc não?":
                $ papo_responder(pe_cid, "presenca_developer_test:2", _("às vezes eu fico com medo de perguntar o óbvio. vc não?"))
                developer_test "Eu ainda fico. Mas, quando eu pergunto, quase sempre tem mais alguém querendo saber"
                $ papo_guardar(pe_cid, "presenca_developer_test:3")
            "segunda eu levo um exemplo do que aconteceu":
                $ papo_responder(pe_cid, "presenca_developer_test:4", _("segunda eu levo um exemplo do que aconteceu"))
                developer_test "Leva! Conta como tava no começo e o que aconteceu no fim. Se vc só disser que ficou ótimo, eu vou querer saber o que funcionou"
                $ papo_guardar(pe_cid, "presenca_developer_test:5")
        developer_test "Só não vai transformar o descanso em tarefa, hein? O exemplo pode esperar até segunda"
        $ papo_guardar(pe_cid, "presenca_developer_test:6")
    elif pe_cid == "developer_ai":
        developer_ai "eu tava tentando explicar o projeto pra um amigo. Na terceira sigla ele perguntou se eu tinha engolido um teclado 😅"
        $ papo_guardar(pe_cid, "presenca_developer_ai:1")
        developer_ai "aí eu tentei de novo: é pra ajudar quem atende a achar a informação de que precisa. Finalmente a conversa andou"
        $ papo_guardar(pe_cid, "presenca_developer_ai:2")
        developer_ai "e vc, como é que explicaria o projeto pra ele?"
        $ papo_guardar(pe_cid, "presenca_developer_ai:3")
        menu (tipo="conversa"):
            "é pra achar a ficha sem revirar a recepção toda":
                $ papo_responder(pe_cid, "presenca_developer_ai:4", _("é pra achar a ficha sem revirar a recepção toda"))
                developer_ai "aí sim, sem nenhuma sigla"
                $ papo_guardar(pe_cid, "presenca_developer_ai:5")
            "eu levava ele lá pra ver a fila da recepção":
                $ papo_responder(pe_cid, "presenca_developer_ai:6", _("eu levava ele lá pra ver a fila da recepção"))
                developer_ai "vrdd, isso explica melhor do que eu"
                $ papo_guardar(pe_cid, "presenca_developer_ai:7")
        developer_ai "vou mandar pra ele agora. Boa noite"
        $ papo_guardar(pe_cid, "presenca_developer_ai:8")
    elif pe_cid == "developer_requirements":
        developer_requirements "No escritório tava uma barulheira e acabei não te falando. Se vc ficar com uma dúvida e nem souber direito como perguntar, me conta do jeito que der. A gente pensa junto"
        $ papo_guardar(pe_cid, "presenca_developer_requirements:1")
        developer_requirements "Ficou alguma coisa que você queria perguntar e não sabia como?"
        $ papo_guardar(pe_cid, "presenca_developer_requirements:2")
        menu (tipo="conversa"):
            "ficou, só não sei nem por onde começar":
                $ papo_responder(pe_cid, "presenca_developer_requirements:3", _("ficou, só não sei nem por onde começar"))
                developer_requirements "Traz assim mesmo na segunda"
                $ papo_guardar(pe_cid, "presenca_developer_requirements:4")
            "Hoje não":
                $ papo_responder(pe_cid, "presenca_developer_requirements:5", _("Hoje não"))
                developer_requirements "Então descansa"
                $ papo_guardar(pe_cid, "presenca_developer_requirements:6")
        developer_requirements "Eu também vou fechar minhas anotações"
        $ papo_guardar(pe_cid, "presenca_developer_requirements:7")
    elif pe_cid == "st_mobile":
        st_mobile "fiquei pensando no botão de confirmação. Quem toca ali tem que saber o que vai acontecer, sem adivinhar o que eu programei"
        $ papo_guardar(pe_cid, "presenca_st_mobile:1")
        menu (tipo="conversa"):
            "pergunta pra Bia o que ela espera ver quando tocar ali":
                $ papo_responder(pe_cid, "presenca_st_mobile:2", _("pergunta pra Bia o que ela espera ver quando tocar ali"))
                st_mobile "boa! Vou guardar a pergunta e não vou responder por ela"
                $ papo_guardar(pe_cid, "presenca_st_mobile:3")
            "bota um exemplo no papel antes de mexer na tela":
                $ papo_responder(pe_cid, "presenca_st_mobile:4", _("bota um exemplo no papel antes de mexer na tela"))
                st_mobile "com o valor antes e depois, né? Pq se a gente discordar no papel, ainda dá pra apagar fácil"
                $ papo_guardar(pe_cid, "presenca_st_mobile:5")
        st_mobile "mas só na segunda. Hj o único botão que eu aperto é o do micro-ondas kkk"
        $ papo_guardar(pe_cid, "presenca_st_mobile:6")
    elif pe_cid == "st_techlead":
        st_techlead "Anotar o caminho até o erro ajuda demais. Quem programou nem sempre faz o mesmo caminho de quem usa."
        $ papo_guardar(pe_cid, "presenca_st_techlead:1")
        st_techlead "Quando você acha um erro, o que anota primeiro?"
        $ papo_guardar(pe_cid, "presenca_st_techlead:2")
        menu (tipo="conversa"):
            "Onde eu toquei logo antes de dar erro":
                $ papo_responder(pe_cid, "presenca_st_techlead:3", _("Onde eu toquei logo antes de dar erro"))
                st_techlead "Isso. É a parte que eu nunca consigo adivinhar."
                $ papo_guardar(pe_cid, "presenca_st_techlead:4")
            "Tiro uma foto da tela.":
                $ papo_responder(pe_cid, "presenca_st_techlead:5", _("Tiro uma foto da tela."))
                st_techlead "Ajuda. Só escreve embaixo o que você tava querendo fazer."
                $ papo_guardar(pe_cid, "presenca_st_techlead:6")
        st_techlead "Não tô te passando trabalho pro fim de semana. Eu só queria agradecer o cuidado com o relato. Descansa."
        $ papo_guardar(pe_cid, "presenca_st_techlead:7")
    elif pe_cid == "st_qualidade":
        st_qualidade "Anotei uma dúvida pra segunda. Se eu deixar pra pensar nisso de madrugada, sou capaz de inventar umas quatro soluções antes de perguntar"
        $ papo_guardar(pe_cid, "presenca_st_qualidade:1")
        st_qualidade "E a sua lista, cresceu tb?"
        $ papo_guardar(pe_cid, "presenca_st_qualidade:2")
        menu (tipo="conversa"):
            "Cresceu":
                $ papo_responder(pe_cid, "presenca_st_qualidade:3", _("Cresceu"))
                st_qualidade "Deixa ela quieta aí. Segunda a gente lê junto"
                $ papo_guardar(pe_cid, "presenca_st_qualidade:4")
            "Hoje eu nem abri":
                $ papo_responder(pe_cid, "presenca_st_qualidade:5", _("Hoje eu nem abri"))
                st_qualidade "Melhor ainda. Me ensina"
                $ papo_guardar(pe_cid, "presenca_st_qualidade:6")
    elif pe_cid == "co_dev":
        co_dev "tô tentando explicar uma mudança sem começar pelo desenho da arquitetura. Pô, é mais difícil do que fazer o desenho"
        $ papo_guardar(pe_cid, "presenca_co_dev:1")
        menu (tipo="conversa"):
            "começa pelo que a pessoa vai conseguir fazer":
                $ papo_responder(pe_cid, "presenca_co_dev:2", _("começa pelo que a pessoa vai conseguir fazer"))
                co_dev "o que a pessoa vai conseguir fazer depois da mudança... Tá. O desenho entra quando ajudar a explicar isso"
                $ papo_guardar(pe_cid, "presenca_co_dev:3")
            "o que tem que continuar funcionando de qualquer jeito?":
                $ papo_responder(pe_cid, "presenca_co_dev:4", _("o que tem que continuar funcionando de qualquer jeito?"))
                co_dev "boa, vou anotar isso logo. Eu tava aqui todo empolgado com o desenho e já ia esquecendo que a central não pode parar 😅"
                $ papo_guardar(pe_cid, "presenca_co_dev:5")
        co_dev "valeu! Agora chega de slide por hj"
        $ papo_guardar(pe_cid, "presenca_co_dev:6")
    elif pe_cid == "co_legado":
        co_legado "Fiquei olhando aquela foto que mandei no grupo. Quanta decisão ficou só na conversa... A gente achava que todo mundo ia continuar ali para explicar."
        $ papo_guardar(pe_cid, "presenca_co_legado:1")
        co_legado "Quando você anotar uma regra, põe o motivo junto. E pergunta se ele ainda vale. Não é porque fui eu que escrevi que virou lei."
        $ papo_guardar(pe_cid, "presenca_co_legado:2")
        co_legado "O que você perguntaria para essa turma da foto?"
        $ papo_guardar(pe_cid, "presenca_co_legado:3")
        menu (tipo="conversa"):
            "Por que vocês fizeram assim?":
                $ papo_responder(pe_cid, "presenca_co_legado:4", _("Por que vocês fizeram assim?"))
                co_legado "Metade ia responder ‘porque era sexta’. A outra metade ia lembrar do motivo de verdade."
                $ papo_guardar(pe_cid, "presenca_co_legado:5")
            "O que vocês mudariam?":
                $ papo_responder(pe_cid, "presenca_co_legado:6", _("O que vocês mudariam?"))
                co_legado "Eu mudaria o nome de umas quarenta tabelas. Uma tem o apelido do meu cachorro."
                $ papo_guardar(pe_cid, "presenca_co_legado:7")
        co_legado "Pronto, já batemos o nosso papo de sexta. Vou procurar alguma coisa para jantar."
        $ papo_guardar(pe_cid, "presenca_co_legado:8")
    elif pe_cid == "co_mentora":
        co_mentora "Se você achou alguma regra sem sentido, guarda a pergunta. Tem regra com uma história por trás e tem regra que já perdeu a razão de existir."
        $ papo_guardar(pe_cid, "presenca_co_mentora:1")
        co_mentora "Teve alguma assim esta semana?"
        $ papo_guardar(pe_cid, "presenca_co_mentora:2")
        menu (tipo="conversa"):
            "Teve, e eu não quis perguntar na hora.":
                $ papo_responder(pe_cid, "presenca_co_mentora:3", _("Teve, e eu não quis perguntar na hora."))
                co_mentora "Pergunta. Na pior das hipóteses ninguém sabe, e aí a gente já descobriu uma coisa."
                $ papo_guardar(pe_cid, "presenca_co_mentora:4")
            "Ainda não.":
                $ papo_responder(pe_cid, "presenca_co_mentora:5", _("Ainda não."))
                co_mentora "Vai aparecer. Quando for assim, anota onde você viu."
                $ papo_guardar(pe_cid, "presenca_co_mentora:6")
        co_mentora "E dúvida dessas pode deixar comigo também. Segunda a gente procura quem sabe e descobre qual é qual."
        $ papo_guardar(pe_cid, "presenca_co_mentora:7")

    hide presenca_remota
    with dissolve
    return
