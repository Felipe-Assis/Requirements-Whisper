label foto_retorno(indice_foto, pessoa):
    $ renpy.dynamic("foto_atual", "com_rosto", "pb", "detalhe", "corpo", "conhecido", "foto_hora", "foto_resposta", _window_auto=False)
    $ foto_atual = fotos_minhas.fotos[indice_foto]
    $ foto_resposta = FotoResposta(indice_foto, pessoa)
    $ corpo = foto_atual.get("corpo", foto_atual["tags"])
    $ com_rosto = pessoa in foto_atual["rosto"]
    $ pb = foto_atual["filtro"] == "pb"
    $ detalhe = foto_atual["detalhe"] or ()
    $ conhecido = None if com_rosto else foto_conhecido(foto_atual, pessoa)
    $ foto_hora = foto_atual["hora"]
    show screen foto_na_mao(foto_atual)
    if pessoa not in foto_atual["tags"] or pessoa not in ("joice", "npc_roommate", "st_mobile", "developer_coding", "co_dev"):
        jump expression "foto_mostra_" + pessoa
    # A fala só cita o que a foto comprova: quem aparece, o jeito dela, a legenda, o lugar, a hora ou um gesto de FOTO_GESTOS.
    # A caixa do corpo inclui margem transparente: ela não prova quanto da pessoa ficou de fora.
    # Com interact=False e _window_auto desligado, a última fala continua na tela enquanto as respostas aparecem.
    if pessoa == "joice":
        "{i}Você mostra a foto para a [NOME_JOICE].{/i}"
        if foto_atual.get("so_com"):
            joice "Olha ela aqui! Achei que eu ia enjoar, e ainda gosto." (interact=False)
        elif not com_rosto:
            if foto_atual["lugar"] == __("Orla") and not corpo:
                joice "Ué, você mirou na orla e eu fiquei de fora?" (interact=False)
            else:
                joice "Cadê a minha cara? Ah, ficou do lado de fora." (interact=False)
        elif pb and "muro" in detalhe:
            joice "Olha a mureta ali atrás. Em preto e branco eu reparei nela primeiro." (interact=False)
        elif pb:
            joice "Preto e branco! Aí eu paro de brigar com a cor e olho pra mim. Gostei." (interact=False)
        elif "riso" in detalhe:
            joice "Eu tava rindo de quê? Gostei." (interact=False)
        elif favor_historia_valor("foto_joice", "entrega_confirmada"):
            joice "Olha eu aí de novo! Depois daquele passeio eu fujo menos de foto." (interact=False)
        else:
            joice "Pera, deixa eu ver a minha cara. Gostei dessa." (interact=False)
        menu (tipo="conversa", coluna=FOTO_COLUNA):
            set foto_resposta
            "Só você viu essa" if foto_atual.get("so_com"):
                joice "Eu sei. Foi por isso que eu deixei."
            "Quer que eu te mande?" if not foto_atual.get("so_com"):
                if foto_enviar(indice_foto, pessoa):
                    joice "Quero. E não apaga a sua."
                else:
                    joice "Essa você já me mandou, ó. Tá guardada."
            "Posso pôr de papel de parede?":
                $ foto_usar_papel(indice_foto)
                if com_rosto and "riso" in detalhe:
                    joice "Pode. Mas aí toda vez que você olhar a hora vai me ver rindo de você."
                elif com_rosto:
                    joice "Pode. Vai olhar a hora e dar de cara comigo."
                else:
                    joice "Pode. Meu rosto já ficou de fora mesmo."
    elif pessoa == "npc_roommate":
        "{i}Você vira o celular para o [NOME_NPC_ROOMMATE].{/i}"
        if not com_rosto:
            if foto_atual["lugar"] == __("Cozinha"):
                npc_roommate "Pô, até a cozinha saiu melhor que eu." (interact=False)
            else:
                npc_roommate "Ué, me cortou? E eu crente que tava no meio." (interact=False)
        elif pb:
            npc_roommate "Em preto e branco eu pareço meu avô. E ele se vestia melhor." (interact=False)
        elif "pijama" in detalhe:
            npc_roommate "De pijama? Pô. Isso vai pro grupo da casa, né?" (interact=False)
        else:
            npc_roommate "Pô, isso vai pro grupo da casa, né?" (interact=False)
        menu (tipo="conversa", coluna=FOTO_COLUNA):
            set foto_resposta
            "Fica só aqui":
                npc_roommate "Fechou. Minha avó nem precisa saber."
            "Essa merecia ir pro grupo":
                npc_roommate "Merecia. Ia virar figurinha antes do jantar."
    elif pessoa == "st_mobile":
        "{i}Você mostra a foto para o [NOME_ST_MOBILE].{/i}"
        if not com_rosto and pessoa in corpo:
            st_mobile "Pô, cadê a minha cara?" (interact=False)
        elif not com_rosto:
            if "bolo" in detalhe:
                st_mobile "Cadê eu? Tá, o bolo saiu bem." (interact=False)
            else:
                st_mobile "Cadê eu? Pô, eu tava bem ali!" (interact=False)
        elif pb:
            if "bolo" in detalhe:
                st_mobile "Preto e branco? Aí o bolo perde a graça." (interact=False)
            else:
                st_mobile "Preto e branco? Ficou com cara de foto de banda." (interact=False)
        elif "aceno" in detalhe:
            st_mobile "Pera, eu tô acenando pra quem? Ah, pra câmera. Eu aceno até pra elevador." (interact=False)
        else:
            st_mobile "Pera, dá um zoom aí. Até que eu saí bem!" (interact=False)
        menu (tipo="conversa", coluna=FOTO_COLUNA):
            set foto_resposta
            "Quer uma sem acenar?" if com_rosto and "aceno" in detalhe:
                st_mobile "Não dá. A mão vai sozinha."
            "Quer tirar outra?" if com_rosto and "aceno" not in detalhe:
                st_mobile "Quero! Agora deixa eu apertar."
            "Fica só aqui" if not com_rosto:
                st_mobile "Fechou. Na próxima eu olho se eu tô na tela."
            "Mandar para ele":
                if not foto_enviar(indice_foto, pessoa):
                    st_mobile "Essa já tá aqui! Você me mandou, lembra?"
                elif "bolo" in detalhe and com_rosto:
                    st_mobile "Valeu! Vou pôr no perfil. Eu e o bolo, que ninguém pode saber."
                else:
                    st_mobile "Valeu! Já chegou aqui."
    elif pessoa == "developer_coding":
        "{i}Você mostra a foto para o [NOME_DEVELOPER_CODING].{/i}"
        if not com_rosto and pessoa in corpo:
            developer_coding "E a minha cara? Melhor assim. A olheira ficou de fora." (interact=False)
        elif not com_rosto:
            developer_coding "Eu tava aí. Tenho testemunha." (interact=False)
        elif pb:
            developer_coding "Preto e branco. Dá pra dizer que essa olheira é sombra." (interact=False)
        else:
            developer_coding "De primeira? Eu programo o timer pra tirar vinte e quatro e escolho uma." (interact=False)
        jump foto_responde_developer_coding
    elif pessoa == "co_dev":
        "{i}Você mostra a foto para o [NOME_CO_DEV].{/i}"
        if not com_rosto and pessoa in corpo:
            co_dev "Pra crachá essa não serve, né? Faltou a cara." (interact=False)
        elif not com_rosto:
            co_dev "Pô, eu tava ali o tempo todo e escapei da foto. Que talento." (interact=False)
        elif pb:
            co_dev "Em preto e branco parece que eu já tenho uns dez anos de firma." (interact=False)
        else:
            co_dev "Pera, volta um pouquinho. Essa ficou boa até pra pôr no crachá." (interact=False)
        jump foto_responde_co_dev
label foto_retorno_fim:
    hide screen foto_na_mao
    return

# Quem não aparece na foto repara no que é do jeito dela ou dele, sempre a partir de alguma coisa da imagem.

label foto_mostra_joice:
    "{i}Você mostra a foto para a [NOME_JOICE].{/i}"
    if conhecido:
        joice "Olha o [conhecido]! Só de ver eu já escuto um ‘pô’." (interact=False)
    elif "npc_roommate" in foto_atual["rosto"]:
        joice "Quem é ele? Tem cara de quem ri antes de acabar a piada." (interact=False)
        menu (tipo="conversa", coluna=FOTO_COLUNA):
            set foto_resposta
            "É o [NOME_NPC_ROOMMATE], mora comigo":
                joice "Ah, então é com ele que você divide a louça!"
            "Ele ri antes, durante e depois":
                joice "Sabia! Já quero conhecer."
        jump foto_retorno_fim
    elif foto_atual["rosto"]:
        joice "É gente do estágio? Pera, deu vontade de desenhar." (interact=False)
    elif pb:
        joice "Sem cor eu fico meio perdida. Aí olho de novo e gosto." (interact=False)
    elif foto_atual["lugar"] == __("Orla"):
        joice "É a orla! Eu passo ali e nunca é da mesma cor." (interact=False)
    elif foto_atual["vertical"]:
        joice "Você tirou em pé. Eu ia começar pelas cores. Por que você parou aí?" (interact=False)
    else:
        joice "Você deitou o celular pra caber mais, né? Por que esse pedaço?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Tirei porque deu vontade":
            joice "É o melhor motivo. Eu demoro meses pra admitir isso."
        "Pode desenhar" if foto_atual["rosto"]:
            joice "Tá, mas eu começo pelo nariz e aí já era."
        "Quer desenhar?" if not foto_atual["rosto"]:
            joice "Quero. Já aviso que a minha sai torta de um jeito diferente."
    jump foto_retorno_fim

label foto_mostra_npc_roommate:
    "{i}Você vira o celular para o [NOME_NPC_ROOMMATE].{/i}"
    if conhecido:
        npc_roommate "Olha a [conhecido]! Ela vem quinta? Avisa que tem sopa." (interact=False)
    elif "joice" in foto_atual["rosto"]:
        npc_roommate "Pô, quem é ela? Também mora por aqui?" (interact=False)
        menu (tipo="conversa", coluna=FOTO_COLUNA):
            set foto_resposta
            "É a [NOME_JOICE]. Ela desenha":
                npc_roommate "Desenha? Podia fazer uma placa pra nossa geladeira."
            "Uma amiga que eu fiz por aqui":
                npc_roommate "Traz ela pra conhecer a cozinha. Num dia que eu tiver lavado."
        jump foto_retorno_fim
    elif foto_atual["rosto"]:
        npc_roommate "É gente do estágio? Não tem cara de quem lava a própria caneca." (interact=False)
    elif foto_atual["lugar"] == __("Cozinha"):
        npc_roommate "A nossa cozinha sem mim. Repara como ela fica triste." (interact=False)
    elif foto_atual["vertical"]:
        npc_roommate "Ficou bonita assim em pé. Eu tiro cem, e a que salva é do meu pé." (interact=False)
    else:
        npc_roommate "Pô, você virou o celular e ficou bonito. Quando eu viro, sai meu dedo." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Vai pra geladeira?":
            npc_roommate "Vai. Do lado das contas, pra dar uma animada."
        "Fica só no celular":
            npc_roommate "Tá, tá. Mas geladeira nunca ficou sem bateria."
    jump foto_retorno_fim

label foto_mostra_developer_ai:
    "{i}Você passa o celular para o [NOME_DEVELOPER_AI].{/i}"
    if com_rosto:
        developer_ai "Olha eu! Aposto que eu tava no meio de uma ideia. Ou de um biscoito." (interact=False)
    elif conhecido:
        developer_ai "Olha [conhecido]! Bora pedir pra fazer uma figurinha?" (interact=False)
    elif pb:
        developer_ai "Bora ver se o meu modelo acerta as cores? Eu aposto que ele erra e ainda insiste." (interact=False)
    else:
        developer_ai "Meu modelo adivinha onde é isso? Deixa eu tapar o lugar aqui embaixo, senão ele cola." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Bora!" if conhecido or pb and not com_rosto:
            developer_ai "Já gostei! Me cobra, que eu tenho três ideias na frente dessa."
        "Quer tirar uma também?" if com_rosto or not (conhecido or pb):
            developer_ai "Bora! Mas eu tiro dez e me apaixono pelas dez."
        "Vou só guardar essa":
            developer_ai "Guarda. Daqui a um mês a gente ri dela de novo."
    jump foto_retorno_fim

label foto_mostra_developer_requirements:
    "{i}Você mostra a foto para a [NOME_DEVELOPER_REQUIREMENTS].{/i}"
    if com_rosto:
        developer_requirements "Essa sou eu ouvindo ou esperando a minha vez de falar? Nem eu sei." (interact=False)
    elif conhecido:
        developer_requirements "Olha [conhecido]! O que vocês estavam fazendo nessa hora?" (interact=False)
    elif foto_atual["legenda"]:
        developer_requirements "Gostei da legenda. E o que ficou fora dela?" (interact=False)
    else:
        developer_requirements "Você deixou sem legenda. O que aconteceu um minuto antes?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Nada de mais. Eu só gostei":
            developer_requirements "Então já está respondido. Essa foi fácil."
        "Pergunta, que eu conto":
            developer_requirements "Então conta. Vou tentar fazer uma pergunta só."
    jump foto_retorno_fim

label foto_mostra_developer_coding:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_CODING].{/i}"
    if conhecido:
        developer_coding "[conhecido] saiu bem. Eu costumo piscar na primeira." (interact=False)
    elif pb:
        developer_coding "Em preto e branco. Boa. Já me poupa de acertar as cores." (interact=False)
    elif foto_atual["vertical"]:
        developer_coding "Tirou em pé mesmo. É o que eu faço, por preguiça." (interact=False)
    else:
        developer_coding "Você virou o celular. Eu só ia lembrar disso depois de tirar." (interact=False)
label foto_responde_developer_coding:
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Quer que eu tire outra?" if com_rosto:
            developer_coding "Pode. Conta até três, que no dois eu pisco."
        "Quer que eu tire uma sua?" if not com_rosto:
            developer_coding "Pode. Mas avisa antes, que eu preciso achar uma cara."
        "Vou guardar essa":
            developer_coding "Guarda. Só não usa em slide de reunião."
    jump foto_retorno_fim

label foto_mostra_developer_management:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_MANAGEMENT].{/i}"
    if com_rosto:
        developer_management "Eu aí, às [foto_hora]? Deixa eu conferir a agenda." (interact=False)
    elif conhecido:
        developer_management "Se perguntarem onde [conhecido] estava às [foto_hora], eu já tenho resposta." (interact=False)
    else:
        developer_management "[foto_hora], tudo anotado. Vou chamar você pra cuidar das minhas atas." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Foi rapidinho":
            developer_management "Rapidinho eu conheço. Vira meia hora quando ninguém olha."
        "Põe na agenda: tirar mais fotos":
            developer_management "Já pus. Sexta, às cinco, com lembrete."
    jump foto_retorno_fim

label foto_mostra_developer_quality:
    "{i}Você mostra a foto para a [NOME_DEVELOPER_QUALITY].{/i}"
    if com_rosto:
        developer_quality "O meu cabelo não passou na inspeção. A foto passou." (interact=False)
    elif conhecido:
        developer_quality "Achei [conhecido]! E não achei defeito. Pra mim isso é quase um problema." (interact=False)
    elif foto_atual["vertical"]:
        developer_quality "Essa ficou estreitinha, né? Deixa eu ver o que sobrou nas beiradas." (interact=False)
    else:
        developer_quality "Com a foto deitada tem mais beirada pra eu olhar. Costume, né?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Olha de novo":
            developer_quality "Olhei. Continua boa. Vou parar antes que eu ache alguma coisa."
        "Essa é só pra lembrar":
            developer_quality "Então pronto. Gostou, guardou."
    jump foto_retorno_fim

label foto_mostra_developer_project:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_PROJECT].{/i}"
    if com_rosto:
        developer_project "Eu saí bem. Confira se não trocaram o arquivo." (interact=False)
    elif conhecido:
        developer_project "Boa foto de [conhecido]. Eu guardaria em dois lugares." (interact=False)
    elif foto_atual["legenda"]:
        developer_project "Pôs legenda. E fez cópia?" (interact=False)
    else:
        developer_project "Sem legenda. E sem cópia, imagino." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Só tem essa":
            developer_project "Então são zero cópias. Uma sozinha não conta."
        "Vou fazer uma cópia":
            developer_project "Faça hoje. Eu já perdi umas três assim."
    jump foto_retorno_fim

label foto_mostra_developer_security:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_SECURITY].{/i}"
    if com_rosto:
        developer_security "Pela minha cara, até parece que eu me distraí." (interact=False)
    elif conhecido:
        developer_security "[conhecido] sabe que está na foto? Se sabe, está ótima." (interact=False)
    elif foto_atual["vertical"]:
        developer_security "Em pé aparece menos dos lados. Bom. É menos coisa para eu conferir." (interact=False)
    else:
        developer_security "Nesse formato cabe muita coisa dos lados. Deixa eu conferir o fundo." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "E ficou bonita?":
            developer_security "Ficou. Demorei, mas cheguei."
        "Fica só no meu celular":
            developer_security "Com senha no aparelho, espero. Não precisa me dizer qual."
    jump foto_retorno_fim

label foto_mostra_developer_test:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_TEST].{/i}"
    if com_rosto:
        developer_test "Esse sou eu? E por que eu tô com cara de quem vai abrir um chamado?" (interact=False)
    elif conhecido:
        developer_test "E se [conhecido] piscasse? E se passasse alguém na frente? Deu sorte, hein." (interact=False)
    elif foto_atual["vertical"]:
        developer_test "E se virasse de lado? O que mais ia aparecer?" (interact=False)
    else:
        developer_test "E se fosse em pé? O que ia sumir primeiro?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Quer testar?":
            developer_test "Quero. Você tira, eu anoto o que mudou."
        "Essa já está boa":
            developer_test "Tá bom. Eu paro na primeira que passa. Mentira, eu não paro."
    jump foto_retorno_fim

label foto_mostra_st_mentora:
    "{i}Você mostra a foto para a [NOME_ST_MENTORA].{/i}"
    if com_rosto:
        st_mentora "Eu tava falando de prazo, né? Conheço essa cara." (interact=False)
    elif conhecido:
        st_mentora "Olha [conhecido]! Essa eu punha no resumo da semana." (interact=False)
    elif foto_atual["legenda"]:
        st_mentora "Já tem até legenda! E por que você guardou justo essa?" (interact=False)
    else:
        st_mentora "Ficou sem legenda. Bora pensar numa?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "A semana passou rápido":
            st_mentora "Passou mesmo. Isso aí já dá uma legenda."
        "Vou guardar" if com_rosto or conhecido:
            st_mentora "Guarda. Na correria a gente quase não tira foto."
        "Ainda não sei" if not (com_rosto or conhecido):
            st_mentora "Também vale. Se daqui a um mês você ainda olhar pra ela, aí você descobre."
    jump foto_retorno_fim

label foto_mostra_st_techlead:
    "{i}Você mostra a foto para o [NOME_ST_TECHLEAD].{/i}"
    if com_rosto:
        st_techlead "Já te contei que eu saí com essa mesma cara no primeiro crachá?" (interact=False)
    elif conhecido:
        st_techlead "Guarda essa de [conhecido]. Foto de trabalho só fica boa uns anos depois." (interact=False)
    elif pb:
        st_techlead "Essa em preto e branco foi de primeira?" (interact=False)
    else:
        st_techlead "Você tirou às [foto_hora]? Quantas tentou antes dessa?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Então vou guardar" if com_rosto or conhecido:
            st_techlead "Guarda. Daqui a dez anos você me mostra."
        "Foi a primeira" if not (com_rosto or conhecido):
            st_techlead "Funcionou de primeira? Eu desconfio. Mas gostei."
        "Apaguei umas três":
            st_techlead "As erradas eu guardo. Um dia eu monto a exposição."
    jump foto_retorno_fim

label foto_mostra_st_mobile:
    "{i}Você mostra a foto para o [NOME_ST_MOBILE].{/i}"
    if conhecido:
        st_mobile "Olha [conhecido]! Pera, deixa eu dar zoom. Eu sempre dou zoom." (interact=False)
    elif foto_atual["vertical"]:
        st_mobile "Pera, tá em pé. Se eu virar o celular, ela deita? Não deita." (interact=False)
    else:
        st_mobile "Pera, deixa eu arrastar. Eu sempre acho que a foto continua pro lado. Nunca continua." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Pode mexer":
            st_mobile "Mexi. Agora só tem um quadradinho. Volta, volta."
        "Quer tirar uma também?":
            st_mobile "Quero! Mas eu tremo. Meu celular acha que eu tô dançando."
    jump foto_retorno_fim

label foto_mostra_st_qualidade:
    "{i}Você mostra a foto para a [NOME_ST_QUALIDADE].{/i}"
    if com_rosto:
        st_qualidade "Oxe, eu tava com essa cara? É a de quem tá esperando a pessoa achar o botão sozinha." (interact=False)
    elif conhecido:
        st_qualidade "Olha [conhecido]! Já pensei até numa legenda." (interact=False)
    elif foto_atual["legenda"]:
        st_qualidade "Oxe, até legenda você pôs. Deixa eu ler." (interact=False)
    else:
        st_qualidade "E a legenda? Sem legenda eu fico inventando a história sozinha." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Que história você inventaria?":
            st_qualidade "Eu começava por quem tá atrás da câmera. É quem nunca aparece."
        "O que você escreveria embaixo?":
            st_qualidade "Só o dia. O resto a gente lembra olhando."
    jump foto_retorno_fim

label foto_mostra_st_ceo:
    "{i}Você mostra a foto para o [NOME_ST_CEO].{/i}"
    if com_rosto:
        st_ceo "Meu, essa ia no telão! Brincadeira. Quer dizer, só se vocês deixarem." (interact=False)
    elif conhecido:
        st_ceo "Olha [conhecido]! Eu abria a apresentação com essa. Sem gráfico, só gente." (interact=False)
    elif foto_atual["vertical"]:
        st_ceo "Meu, em pé ela não enche o telão. Mas dois minutos eu falo do mesmo jeito." (interact=False)
    else:
        st_ceo "Meu, deitada assim já cabe no telão. Me dá dois minutos?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Pergunta pra todo mundo antes" if com_rosto or conhecido:
            st_ceo "Boa. Eu pergunto. Se alguém disser não, fica o gráfico mesmo."
        "Dois minutos, valendo" if not (com_rosto or conhecido):
            st_ceo "Bom, gente... Ih, deu branco. Quanto tempo eu durei?"
        "Essa não vai pro palco":
            st_ceo "Combinado. No palco já tem coisa demais minha."
    jump foto_retorno_fim

label foto_mostra_st_estudante:
    "{i}Você mostra a foto para a [NOME_ST_ESTUDANTE].{/i}"
    if com_rosto:
        st_estudante "Égua, eu saí bem! E de graça. Tira outra." (interact=False)
    elif foto_atual["vertical"]:
        st_estudante "Em pé cabe direitinho na tela. Se eu quiser uma, pago só a impressão, né?" (interact=False)
    else:
        st_estudante "Deitada assim, dá pra imprimir duas numa folha só, né?" (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Por enquanto só gastou bateria":
            st_estudante "Bateria eu carrego na biblioteca. Também de graça."
        "Quer tirar uma também?":
            st_estudante "Quero, mas o meu celular tá cheio. Metade é foto de recibo."
    jump foto_retorno_fim

label foto_mostra_co_mentora:
    "{i}Você mostra a foto para a [NOME_CO_MENTORA].{/i}"
    if com_rosto:
        co_mentora "Eu estou com cara de quem vai perguntar pela ata. Provavelmente eu ia." (interact=False)
    elif conhecido:
        co_mentora "Gostei dessa de [conhecido]. Aqui a gente quase só tem foto de crachá." (interact=False)
    elif foto_atual["vertical"]:
        co_mentora "Você preferiu em pé. O que ficou de fora?" (interact=False)
    else:
        co_mentora "Mesmo deitada, alguma coisa ficou de fora. Sempre fica." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Ficou com cara de chefe" if com_rosto:
            co_mentora "Vou aceitar como elogio. Por enquanto."
        "Dá para tirar mais" if conhecido:
            co_mentora "Dá. Só pergunta antes para cada um."
        "O resto não cabia" if not (com_rosto or conhecido):
            co_mentora "Eu também teria cortado."
        "Vou guardar essa" if com_rosto or conhecido:
            co_mentora "Guarda, sim. Daqui a um ano ela vale mais."
        "Depois eu conto, no café" if not (com_rosto or conhecido):
            co_mentora "Combinado. Com calma, então."
    jump foto_retorno_fim

label foto_mostra_co_legado:
    "{i}Você mostra a foto para o [NOME_CO_LEGADO].{/i}"
    if com_rosto:
        co_legado "Olha eu aí. Mais um pouco e eu viro foto de corredor, daquelas com plaquinha." (interact=False)
    elif conhecido:
        co_legado "[conhecido]. Escreve o nome atrás. No celular não tem atrás, né? Então escreve em algum lugar." (interact=False)
    else:
        co_legado "Aqui diz até a hora. Lá em casa a gente briga até pelo ano." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "O celular anota sozinho":
            co_legado "Ah, se eu tivesse isso nas minhas..."
        "Você guarda muita foto?":
            co_legado "Uma gaveta. Cada uma leva meia hora pra contar, já aviso."
    jump foto_retorno_fim

label foto_mostra_co_dev:
    "{i}Você mostra a foto para o [NOME_CO_DEV].{/i}"
    if conhecido:
        co_dev "Essa de [conhecido] ficou boa! A minha ia sair tremida, certeza." (interact=False)
    elif foto_atual["filtro"] == "normal":
        co_dev "E sem filtro! Eu ia passar duas noites escolhendo um." (interact=False)
    else:
        co_dev "Pô, gostei desse filtro. Eu ia levar duas horas pra escolher." (interact=False)
label foto_responde_co_dev:
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Foi no chute":
            co_dev "Os meus chutes vão na trave, pô."
        "Quer tirar uma também?":
            co_dev "Não me dá isso na mão, que eu não trabalho mais hoje."
    jump foto_retorno_fim

label foto_mostra_co_qualidade:
    "{i}Você mostra a foto para a [NOME_CO_QUALIDADE].{/i}"
    if com_rosto:
        co_qualidade "Dá para ver na minha cara que eu ia pedir tudo por escrito." (interact=False)
    elif conhecido:
        co_qualidade "[conhecido], com lugar e hora. Já dá para conferir." (interact=False)
    else:
        co_qualidade "Lugar, semana e hora. Já vi chamado com menos." (interact=False)
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        set foto_resposta
        "Faltou alguma coisa?":
            co_qualidade "O nome de quem tirou. Esse eu já sei."
        "É só de lembrança":
            co_qualidade "Lembrança também se guarda direito. Pronto, sem ressalva."
    jump foto_retorno_fim

label foto_aviso(motivo):
    if motivo == "pedido":
        "{i}Você abaixa o celular e espera a pessoa passar.{/i}"
    elif motivo == "ficha":
        doutora_1 "Aqui não, por favor. A ficha está aberta na mesa."
    elif motivo == "restrita" and current_route() == "corporativo":
        co_solicitante "Foto aqui não pode. Tem senha colada em tudo que é canto. Isso também não podia."
    return
