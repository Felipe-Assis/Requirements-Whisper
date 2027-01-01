# rafa_louca.rpy
# Rafa e a louça, na cozinha da república. Uma conversa por visita; as que ficaram para trás só se
# quem joga quiser. Ninguém comenta que você não jogou, e nenhuma resposta dá ou tira amizade.

label convivencia_rafa_cozinha:
    $ renpy.dynamic("jogos_rafa_label")
    $ jogos_rafa_label = jogos_rafa_novidade()
    # A visita conta desde já: ao gastar o assunto, a cozinha sairia da agenda antes do registro do fim.
    $ convivencia_registrar("rafa_cozinha")
    show npc_roommate preocupado at g2_passeio_lugar("rafa_cozinha")
    with dissolve
    if jogos_comenta_partida("npc_roommate"):
        $ jogos_conversas.add("depois_npc_roommate")
        npc_roommate "Você viu que eu parei no meio pra atender a porta, né? Foi mal, a bola era minha."
    while jogos_rafa_label:
        $ jogos_conversas.add("rafa" if jogos_rafa_label == "jogos_papo_rafa" else jogos_rafa_label)
        if jogos_rafa_label in ("louca_nivel_1", "louca_nivel_2", "louca_nivel_3", "louca_nivel_5"):
            show npc_roommate retorno_positive
        else:
            show npc_roommate preocupado
        call expression jogos_rafa_label from _jogos_rafa_conversa
        $ jogos_rafa_label = jogos_rafa_mais()
        if jogos_rafa_label:
            menu (tipo="conversa"):
                "Continuar falando do jogo":
                    pass
                "Deixar ele jogar":
                    $ jogos_rafa_label = None
    return

# Quem nunca jogou. Semanas 4 a 6; nas outras duas vem depois da conversa de todo mundo.
label louca_nunca:
    if im_semana_atual == 8:
        "{i}[NOME_NPC_ROOMMATE] enxuga a mão na camisa e pega o celular em cima da geladeira.{/i}"
        npc_roommate "A louça de verdade eu já lavei. Agora sim, deixa eu treinar."
    else:
        "{i}[NOME_NPC_ROOMMATE] está encostado na pia, com o celular na mão. Atrás dele, a pilha de louça de verdade.{/i}"
        npc_roommate "Nem olha pra pia. Eu tô treinando."
    menu (tipo="conversa"):
        "Por que lavar louça no celular é tão melhor?":
            npc_roommate "Porque acaba. A louça daqui não acaba nunca, já reparou?"
            npc_roommate "Em semana de prova eu jogava no ônibus. Chegava em casa e até lavava um prato."
        "Ficar olhando uma rodada":
            "{i}Ele empilha onze peças e perde tudo por causa de um copo.{/i}"
            npc_roommate "O copo. É sempre o copo."
            if not louca_sabe_leo:
                npc_roommate "E o 720 nem é meu, tá? É do Léo, meu primo. Mas não espalha."
                $ louca_sabe_leo = True
        "Lavar a louça de verdade" if im_semana_atual != 8:
            npc_roommate "Pô, assim eu fico mal. Deixa a panela comigo."
            "{i}Vocês terminam em dez minutos. O escorredor fica cheio até a borda.{/i}"
            npc_roommate "Olha isso. Na vida real também cabe mais um."
    return

label louca_nivel_1:
    if jogos.nivel("louca") > 1:
        npc_roommate "Da sua primeira rodada eu lembro. Ouvi prato quebrando lá do quarto."
    else:
        npc_roommate "E aí, jogou? Eu ouvi prato quebrando lá do quarto."
    menu (tipo="conversa"):
        "Quebrei tudo":
            npc_roommate "Todo mundo quebra. A minha primeira pilha tinha dois pratos."
            npc_roommate "Olha a panela: o cabo pesa. Põe ela um pouquinho pro outro lado."
        "Nada para em cima do copo":
            npc_roommate "Não para mesmo. Eu guardo o copo e só ponho no fim."
            npc_roommate "Tem o modo sem pressa também. Eu uso quando tô com sono."
    return

label louca_nivel_2:
    # O nível 2 também chega por três rodadas, sem os 200 pontos.
    if jogos_recorde.get("louca", 0) < 200:
        npc_roommate "Três rodadas já? Dá pra servir o café da manhã."
    elif jogos.nivel("louca") > 2:
        npc_roommate "Lembra quando a pilha chegou na marca dos duzentos? Já dava pra servir o café da manhã."
    else:
        npc_roommate "Já chegou na marca dos duzentos, hein? Com essa pilha aí dá pra servir o café da manhã."
    menu (tipo="conversa"):
        "Como você faz sequência?":
            npc_roommate "Eu miro no prato de baixo. Se eu olho pro que tá caindo, erro."
            npc_roommate "Ficou torto? A próxima vai pro outro lado e pronto."
        "Que peça você odeia?":
            npc_roommate "Tampa. Quando o pote chega, ela já foi."
            npc_roommate "Tem um pote assim em cima do armário, sem tampa faz meses."
    return

label louca_nivel_3:
    npc_roommate "Vamos apostar? Quem perder lava a louça da janta."
    menu (tipo="conversa"):
        "Topar":
            "{i}Cada um joga uma rodada. A pilha do [NOME_NPC_ROOMMATE] cai na décima peça, por causa de um copo.{/i}"
            npc_roommate "Tá, eu lavo. Mas o copo tava molhado."
            "{i}Ele lava. Você seca, porque a panela é grande.{/i}"
        "Melhor cada um lavar a sua":
            npc_roommate "Sem graça, hein? Mas é justo."
            "{i}Vocês lavam lado a lado. Ele guarda o copo por último.{/i}"
    return

label louca_nivel_4:
    if im_semana_atual == 7:
        # Rafa acabou de descobrir. A volta do Léo fica para a semana 8.
        $ jogos_conversas.add("rafa_volta")
    npc_roommate "Pera. Você passou de 720? Deixa eu ver isso."
    "{i}Ele olha a tela, olha para você e puxa uma cadeira.{/i}"
    if louca_sabe_leo and jogos_diante_do_leo() > 0:
        npc_roommate "O Léo vai passar mal. Ele fez 720 de primeira, no meu celular, no meio de um almoço."
    elif not louca_sabe_leo:
        npc_roommate "Preciso contar uma coisa. O 720 não é meu."
        npc_roommate "É do Léo, meu primo. Ele pegou meu celular num almoço e fez de primeira."
        $ louca_sabe_leo = True
    menu (tipo="conversa"):
        "E o seu, de verdade?":
            npc_roommate "Quinhentos e dez. Num dia muito bom."
            if jogos_diante_do_leo() > 0:
                npc_roommate "Agora você passou o Léo. Eu vou ligar pra ele só pra ouvir o silêncio."
            elif jogos_ja_falou("rafa_volta"):
                pass
            elif jogos_diante_do_leo() == 0:
                npc_roommate "Só que o Léo jogou de novo. Vocês dois estão com [leo_revanche]. Empate!"
            else:
                npc_roommate "Só que o Léo jogou de novo. Agora ele tá com [leo_revanche]. Ele não aguentou."
        "Eu não conto para ninguém":
            npc_roommate "Valeu. Eu já falei 720 pra metade do prédio."
            npc_roommate "Me ensina a não derrubar o copo? Mas de porta fechada."
    return

label louca_nivel_5:
    npc_roommate "O Léo viu sua pontuação. Mandou um áudio de quarenta segundos. E trinta é ele calado."
    npc_roommate "Ele perguntou quem é você. Eu falei: mora comigo e deixa caneca na pia."
    menu (tipo="conversa"):
        "Jogar junto com ele":
            "{i}Você aponta e ele solta. Prato, prato, panela, prato. A pilha passa do teto.{/i}"
            npc_roommate "Passou! Você viu? Não respira, eu vou tirar foto."
            npc_roommate "Essa vai pro Léo. Sem legenda."
        "Mandar um áudio para o Léo":
            "{i}Você grava: ‘Guarda o copo pro fim.’{/i}"
            npc_roommate "Ele respondeu. É a foto de um copo. Só isso, um copo."
            npc_roommate "Acho que ele gostou de você."
    return

# Semana 8, para todo mundo, com ou sem jogo.
label louca_escorredor:
    show npc_roommate retorno at g2_passeio_lugar("rafa_cozinha")
    with dissolve
    "{i}No escorredor, a louça da semana chega até o armário. Tem um papel preso na torneira: ‘Não encosta. Cabe mais um.’{/i}"
    npc_roommate "Quarenta minutos. Era mais rápido secar, eu sei. Mas olha que bonito."
    menu (tipo="conversa"):
        "Pôr sua caneca em cima":
            "{i}A pilha balança e fica.{/i}"
            npc_roommate "Coube. Eu não acredito que coube."
        "Pegar um pano e secar":
            npc_roommate "Tá certo. Mas começa por cima, pelo amor de Deus."
    return

# Semana 7, uma vez; na 8, só para quem ouviu a surpresa do 720 na 7. leo_revanche já foi fixado na virada da semana; aqui, só para quem carregou antes dela.
label jogos_papo_rafa:
    $ jogos_fixar_revanche()
    if not louca_sabe_leo:
        npc_roommate "Vou te contar, mas não espalha. O 720 é do Léo, meu primo. O meu é 510."
        $ louca_sabe_leo = True
    if jogos_diante_do_leo() > 0:
        $ jogos_conversas.add("rafa_leo")
        npc_roommate "O Léo viu seu número e foi lavar louça de verdade. Minha tia mandou foto."
        menu (tipo="conversa"):
            "Ele desistiu?":
                npc_roommate "Ele falou que se aposentou. Ele tem duas panelas pra lavar ainda."
            "Manda um abraço para ele":
                npc_roommate "Mando. Vai doer mais."
    elif leo_revanche:
        $ jogos_conversas.add("rafa_leo")
        if jogos_diante_do_leo() == 0:
            npc_roommate "O Léo voltou. Fez [leo_revanche]. Igualzinho a você."
        else:
            npc_roommate "O Léo voltou. Fez [leo_revanche]. Passou você por pouquinho."
        npc_roommate "Ele não escreveu nada. Só mandou a foto, com o dedão em cima do seu nome."
        menu (tipo="conversa"):
            "Eu passo ele hoje":
                npc_roommate "Ele tá esperando isso. Tá com o celular na tomada desde o almoço."
            "Deixa ele ganhar essa" if jogos_diante_do_leo() < 0:
                npc_roommate "Posso contar que você deixou? Não, né? Aí ele não dorme."
            "Deixa empatado" if jogos_diante_do_leo() == 0:
                npc_roommate "Vou tirar uma foto desse empate. Se eu conheço meu primo, daqui a cinco minutos ele já tá jogando de novo."
            "E você, quanto fez?":
                npc_roommate "Hoje, quatrocentos e trinta. Caiu um copo de verdade no meio. Não valeu."
    else:
        npc_roommate "Ele ligou pra saber se alguém já tinha passado dele. Eu falei que tá quase."
        menu (tipo="conversa"):
            "Quase quem?":
                npc_roommate "Eu, pô. Faltam duzentos e dez pontos. É quase."
            "Podia ter falado que ninguém chegou perto":
                npc_roommate "Aí ele para de ligar."
    return
