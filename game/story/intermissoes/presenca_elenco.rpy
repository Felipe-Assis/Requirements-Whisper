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
                    developer_coding "Isso. Eu já ia pedir o log antes de entender a tarefa. Depois a gente junta as duas coisas."
                    $ papo_guardar(pe_cid, "presenca_developer_coding:3")
                "O que apareceu na tela.":
                    $ papo_responder(pe_cid, "presenca_developer_coding:4", _("O que apareceu na tela."))
                    developer_coding "Ajuda bastante. E eu ia perguntar também o que ela queria terminar. Às vezes eu conserto a mensagem e o problema continua lá."
                    $ papo_guardar(pe_cid, "presenca_developer_coding:5")
            developer_coding "Pronto, anotei pra segunda. Agora vou jantar, antes que vire café da manhã."
            $ papo_guardar(pe_cid, "presenca_developer_coding:6")
        else:
            developer_coding "Li uma frase do documento e entendi de dois jeitos. Melhor levar a dúvida pra equipe do que escolher sozinho no código."
            $ papo_guardar(pe_cid, "presenca_developer_coding:7")
            developer_coding "Não precisa abrir o arquivo agora. Eu é que passei um tempão achando que, se parasse pra perguntar, ia atrasar o projeto."
            $ papo_guardar(pe_cid, "presenca_developer_coding:8")
            developer_coding "Você leva essa comigo na segunda?"
            $ papo_guardar(pe_cid, "presenca_developer_coding:9")
            menu (tipo="conversa"):
                "Levo. Mostra os dois jeitos lado a lado":
                    $ papo_responder(pe_cid, "presenca_developer_coding:10", _("Levo. Mostra os dois jeitos lado a lado"))
                    developer_coding "Boa. Senão cada um responde o que imaginou."
                    $ papo_guardar(pe_cid, "presenca_developer_coding:11")
                "Levo, mas começa você":
                    $ papo_responder(pe_cid, "presenca_developer_coding:12", _("Levo, mas começa você"))
                    developer_coding "Eu começo. Se eu enrolar, você me corta."
                    $ papo_guardar(pe_cid, "presenca_developer_coding:13")
    elif pe_cid == "developer_test":
        developer_test "Meu caderno tá cheio de seta. Toda vez que eu escrevo ‘funciona’, preciso voltar e perguntar: funciona como?"
        $ papo_guardar(pe_cid, "presenca_developer_test:1")
        menu (tipo="conversa"):
            "Também fico com medo de perguntar uma coisa óbvia.":
                $ papo_responder(pe_cid, "presenca_developer_test:2", _("Também fico com medo de perguntar uma coisa óbvia."))
                developer_test "Eu ainda fico. Mas, quando eu pergunto, quase sempre tem mais alguém querendo saber."
                $ papo_guardar(pe_cid, "presenca_developer_test:3")
            "Quero levar um exemplo concreto na próxima conversa.":
                $ papo_responder(pe_cid, "presenca_developer_test:4", _("Quero levar um exemplo concreto na próxima conversa."))
                developer_test "Leva! Conta como tava no começo e o que aconteceu no fim. Se você só disser que ficou ótimo, eu vou querer saber o que funcionou."
                $ papo_guardar(pe_cid, "presenca_developer_test:5")
        developer_test "Só não vai transformar o descanso em tarefa, hein? O exemplo pode esperar até segunda."
        $ papo_guardar(pe_cid, "presenca_developer_test:6")
    elif pe_cid == "developer_ai":
        developer_ai "Eu tava tentando explicar o projeto pra um amigo. Na terceira sigla, ele perguntou se eu tinha engolido um teclado!"
        $ papo_guardar(pe_cid, "presenca_developer_ai:1")
        developer_ai "Aí eu tentei de novo: é pra ajudar quem atende a achar a informação de que precisa. Finalmente a conversa andou."
        $ papo_guardar(pe_cid, "presenca_developer_ai:2")
        developer_ai "E você, como é que explicaria o projeto pra ele?"
        $ papo_guardar(pe_cid, "presenca_developer_ai:3")
        menu (tipo="conversa"):
            "Ajuda quem atende a achar a informação":
                $ papo_responder(pe_cid, "presenca_developer_ai:4", _("Ajuda quem atende a achar a informação"))
                developer_ai "Pronto, sem nenhuma sigla."
                $ papo_guardar(pe_cid, "presenca_developer_ai:5")
            "Eu levaria ele para ver a recepção":
                $ papo_responder(pe_cid, "presenca_developer_ai:6", _("Eu levaria ele para ver a recepção"))
                developer_ai "Isso explica melhor do que eu."
                $ papo_guardar(pe_cid, "presenca_developer_ai:7")
        developer_ai "Vou mandar pra ele agora. Boa noite."
        $ papo_guardar(pe_cid, "presenca_developer_ai:8")
    elif pe_cid == "developer_requirements":
        developer_requirements "No escritório tava uma barulheira e acabei não te falando. Se você ficar com uma dúvida e nem souber direito como perguntar, me conta do jeito que der. A gente pensa junto."
        $ papo_guardar(pe_cid, "presenca_developer_requirements:1")
        developer_requirements "Ficou alguma coisa que você queria perguntar e não sabia como?"
        $ papo_guardar(pe_cid, "presenca_developer_requirements:2")
        menu (tipo="conversa"):
            "Ficou":
                $ papo_responder(pe_cid, "presenca_developer_requirements:3", _("Ficou"))
                developer_requirements "Traz assim mesmo na segunda."
                $ papo_guardar(pe_cid, "presenca_developer_requirements:4")
            "Hoje não":
                $ papo_responder(pe_cid, "presenca_developer_requirements:5", _("Hoje não"))
                developer_requirements "Então descansa."
                $ papo_guardar(pe_cid, "presenca_developer_requirements:6")
        developer_requirements "Eu também vou fechar minhas anotações."
        $ papo_guardar(pe_cid, "presenca_developer_requirements:7")
    elif pe_cid == "st_mobile":
        st_mobile "Fiquei pensando no botão de confirmação. Quem toca ali tem que saber o que vai acontecer, sem adivinhar o que eu programei."
        $ papo_guardar(pe_cid, "presenca_st_mobile:1")
        menu (tipo="conversa"):
            "Eu perguntaria à Bia o que ela espera ver.":
                $ papo_responder(pe_cid, "presenca_st_mobile:2", _("Eu perguntaria à Bia o que ela espera ver."))
                st_mobile "Boa. Vou guardar a pergunta e não vou responder por ela."
                $ papo_guardar(pe_cid, "presenca_st_mobile:3")
            "Eu escreveria um exemplo antes de mexer na tela.":
                $ papo_responder(pe_cid, "presenca_st_mobile:4", _("Eu escreveria um exemplo antes de mexer na tela."))
                st_mobile "Com o valor antes e depois. Se a gente discordar no papel, ainda dá pra apagar fácil."
                $ papo_guardar(pe_cid, "presenca_st_mobile:5")
        st_mobile "Mas só na segunda. Hoje o único botão que eu aperto é o do micro-ondas."
        $ papo_guardar(pe_cid, "presenca_st_mobile:6")
    elif pe_cid == "st_techlead":
        st_techlead "Anotar o caminho até o erro ajuda demais. Quem programou nem sempre faz o mesmo caminho de quem usa."
        $ papo_guardar(pe_cid, "presenca_st_techlead:1")
        st_techlead "Quando você acha um erro, o que anota primeiro?"
        $ papo_guardar(pe_cid, "presenca_st_techlead:2")
        menu (tipo="conversa"):
            "O que eu toquei antes de quebrar":
                $ papo_responder(pe_cid, "presenca_st_techlead:3", _("O que eu toquei antes de quebrar"))
                st_techlead "Isso. É a parte que eu nunca consigo adivinhar."
                $ papo_guardar(pe_cid, "presenca_st_techlead:4")
            "Tiro uma foto da tela":
                $ papo_responder(pe_cid, "presenca_st_techlead:5", _("Tiro uma foto da tela"))
                st_techlead "Ajuda. Só escreve embaixo o que você tava querendo fazer."
                $ papo_guardar(pe_cid, "presenca_st_techlead:6")
        st_techlead "Não tô te passando trabalho pro fim de semana. Eu só queria agradecer o cuidado com o relato. Descansa."
        $ papo_guardar(pe_cid, "presenca_st_techlead:7")
    elif pe_cid == "st_qualidade":
        st_qualidade "Anotei uma dúvida pra segunda. Se eu deixar pra pensar nisso de madrugada, sou capaz de inventar umas quatro soluções antes de perguntar."
        $ papo_guardar(pe_cid, "presenca_st_qualidade:1")
        st_qualidade "E a sua lista, cresceu também?"
        $ papo_guardar(pe_cid, "presenca_st_qualidade:2")
        menu (tipo="conversa"):
            "Cresceu":
                $ papo_responder(pe_cid, "presenca_st_qualidade:3", _("Cresceu"))
                st_qualidade "Deixa ela quieta aí. Segunda a gente lê junto."
                $ papo_guardar(pe_cid, "presenca_st_qualidade:4")
            "Hoje eu nem abri":
                $ papo_responder(pe_cid, "presenca_st_qualidade:5", _("Hoje eu nem abri"))
                st_qualidade "Melhor ainda. Me ensina."
                $ papo_guardar(pe_cid, "presenca_st_qualidade:6")
    elif pe_cid == "co_dev":
        co_dev "Tô tentando explicar uma mudança sem começar pelo desenho da arquitetura. É mais difícil do que fazer o desenho."
        $ papo_guardar(pe_cid, "presenca_co_dev:1")
        menu (tipo="conversa"):
            "Começa por quem vai usar.":
                $ papo_responder(pe_cid, "presenca_co_dev:2", _("Começa por quem vai usar."))
                co_dev "O que a pessoa vai conseguir fazer depois da mudança... Tá. O desenho entra quando ajudar a explicar isso."
                $ papo_guardar(pe_cid, "presenca_co_dev:3")
            "Começa pelo que não pode parar.":
                $ papo_responder(pe_cid, "presenca_co_dev:4", _("Começa pelo que não pode parar."))
                co_dev "Boa, vou anotar isso logo. Eu tava aqui todo empolgado com o desenho e já ia esquecendo que a central não pode parar!"
                $ papo_guardar(pe_cid, "presenca_co_dev:5")
        co_dev "Valeu. Agora chega de slide por hoje."
        $ papo_guardar(pe_cid, "presenca_co_dev:6")
    elif pe_cid == "co_legado":
        co_legado "Fiquei olhando aquela foto que mandei no grupo. Quanta decisão ficou só na conversa... A gente achava que todo mundo ia continuar ali para explicar."
        $ papo_guardar(pe_cid, "presenca_co_legado:1")
        co_legado "Quando você anotar uma regra, põe o motivo junto. E pergunta se ele ainda vale. Não é porque fui eu que escrevi que virou lei."
        $ papo_guardar(pe_cid, "presenca_co_legado:2")
        co_legado "O que você perguntaria para essa turma da foto?"
        $ papo_guardar(pe_cid, "presenca_co_legado:3")
        menu (tipo="conversa"):
            "Por que vocês fizeram assim":
                $ papo_responder(pe_cid, "presenca_co_legado:4", _("Por que vocês fizeram assim"))
                co_legado "Metade ia responder ‘porque era sexta’. A outra metade ia lembrar do motivo de verdade."
                $ papo_guardar(pe_cid, "presenca_co_legado:5")
            "O que vocês mudariam":
                $ papo_responder(pe_cid, "presenca_co_legado:6", _("O que vocês mudariam"))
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
            "Teve, e eu não quis perguntar na hora":
                $ papo_responder(pe_cid, "presenca_co_mentora:3", _("Teve, e eu não quis perguntar na hora"))
                co_mentora "Pergunta. Na pior das hipóteses ninguém sabe, e aí a gente já descobriu uma coisa."
                $ papo_guardar(pe_cid, "presenca_co_mentora:4")
            "Ainda não":
                $ papo_responder(pe_cid, "presenca_co_mentora:5", _("Ainda não"))
                co_mentora "Vai aparecer. Quando for assim, anota onde você viu."
                $ papo_guardar(pe_cid, "presenca_co_mentora:6")
        co_mentora "E dúvida dessas pode deixar comigo também. Segunda a gente procura quem sabe e descobre qual é qual."
        $ papo_guardar(pe_cid, "presenca_co_mentora:7")

    hide presenca_remota
    with dissolve
    return
