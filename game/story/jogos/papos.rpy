# papos.rpy
# Os joguinhos no meio das conversas de quem trabalha e passeia com você. Cada cena chama uma linha
# daqui, e cada assunto acontece uma vez, também para quem nunca baixou nada.

# Semana 5, na praça.
label jogos_papo_mateus:
    if im_semana_atual != 5 or jogos_ja_falou("mateus"):
        return
    $ jogos_conversas.add("mateus")
    show developer_security serious at sa_lugar(center_zoom)
    with dissolve
    developer_security "Baixei aquele jogo da louça. A primeira coisa que ele pede é a sua agenda. Pra empilhar prato!"
    menu (tipo="conversa"):
        "Acho que eu aceitei sem ler" if "louca" in jogos_tem:
            developer_security "Quase todo mundo aceita. Por isso a lista vem cheia."
        "E você jogou mesmo assim?":
            developer_security "Joguei. Ele pede a agenda, mas funciona mesmo se você recusar."
        "Eu teria fechado na hora" if "louca" not in jogos_tem:
            developer_security "Eu quase fechei. Aí vi que dava pra dizer não. Ele pede a agenda, mas funciona mesmo se você recusar."
    "{i}Ele tira um papel dobrado da carteira. Está escrito 810, com a data e a hora.{/i}"
    developer_security "Meu recorde. Não aparece em lista nenhuma, então eu anotei."
    hide developer_security
    with dissolve
    return

# Da semana 5 em diante, no banco da praça.
label jogos_papo_ivo:
    if im_semana_atual < 5 or jogos_ja_falou("ivo"):
        return
    $ jogos_conversas.add("ivo")
    "{i}O celular dele acende no banco. Na tela tem um pão, uma fila de pombos e um nome: SOMBRA BOA.{/i}"
    menu (tipo="conversa"):
        "SOMBRA BOA é o senhor?":
            saude_npc_ivo "Sou eu. Não contei pra ninguém porque ninguém perguntou."
        "O senhor não gosta de pombo?":
            saude_npc_ivo "Gosto. Com esses daqui eu me dou bem. É só no telefone que a gente briga."
    if jogos_passou_do_ivo():
        saude_npc_ivo "Ih, você passou de mim. E eu aqui no banco achando que ainda tava na frente!"
    else:
        saude_npc_ivo "Pus esse nome por causa da árvore. Achei que ninguém ia juntar uma coisa com a outra."
    $ jogos_segredo = True
    "{i}Um pombo de verdade pousa perto do sapato dele. Seu Ivo encolhe o pé para dar passagem.{/i}"
    return

# Semana 7, no ambulatório.
label jogos_papo_michelle:
    if jogos_ja_falou("michelle"):
        return
    $ jogos_conversas.add("michelle")
    doutora_1 "Ah, e trinta e quatro trocas sem cair. É o nosso recorde no frescobol do celular, meu e da [NOME_DOUTORA_2]."
    doutora_1 "Semana passada ela não jogou. Estava escrevendo resumo à mão até tarde, e eu não chamei."
    menu (tipo="conversa"):
        "Quem das duas erra primeiro?":
            doutora_1 "Eu. Ela corre atrás até da bola que eu mandei errado."
        "Vocês conversam enquanto jogam?":
            doutora_1 "Conversamos. Só não vale falar dos avisos do sistema. Foi o que a gente combinou."
    doutora_1 "Ela quer chegar a cinquenta. Eu disse que cinquenta é muito, e ela já marcou para quinta."
    return

# Da semana 5 em diante, no café da esquina.
label jogos_papo_joana:
    if im_semana_atual < 5 or jogos_ja_falou("joana"):
        return
    $ jogos_conversas.add("joana")
    "{i}Do celular dela sai uma voz muito rápida: ‘Pombo, coluna três. Pombo, coluna quatro. Pão inteiro.’{/i}"
    st_npc_joana "É jogo. O capítulo pode esperar, que eu tô quase no meu recorde."
    menu (tipo="conversa"):
        "Pera. NO DOBRO é você?" if "pombo" in jogos_tem:
            st_npc_joana "Ué. Quem mais ia ouvir pombo no dobro da velocidade?"
        "Você entende o que ele fala?":
            st_npc_joana "Entendo. No começo eu ouvia devagar, igual vocês."
            st_npc_joana "Meu nome no jogo é NO DOBRO por causa disso. É a velocidade da voz."
        "Dá para jogar só de ouvido?":
            st_npc_joana "No modo sem pressa dá. Ele fala a coluna, eu molho. Nem tiro o celular da bolsa."
            st_npc_joana "Pode me procurar lá: NO DOBRO. É a velocidade da voz."
    $ jogos_segredo = True
    st_npc_joana "A [NOME_ST_NPC_RAYANE] jura que tem truque. Deixa ela procurar."
    return

# Semana 7, no almoço.
label jogos_papo_otavio:
    if jogos_ja_falou("otavio"):
        return
    $ jogos_conversas.add("otavio")
    st_techlead "Minha filha me pôs num jogo de frescobol. Sexta a gente ficou quarenta minutos no telefone, e metade foi ela rindo de mim."
    menu (tipo="conversa"):
        "Quem erra mais?":
            st_techlead "Eu. Ela diz que eu olho pra bola como quem lê log."
        "Ela joga bem?":
            st_techlead "Muito melhor do que eu. Aí ela me espera e finge que não tá esperando."
    st_techlead "Antes era só o manjericão e tchau. Agora ela fica, a gente joga."
    return

# Semana 6, na sala do arquivo.
label jogos_papo_jorge:
    if jogos_ja_falou("jorge"):
        return
    $ jogos_conversas.add("jorge")
    co_legado "Me explica uma coisa. O [NOME_CO_DEV] veio me dar parabéns por um recorde num jogo de pombo. Recorde da TIA NEIDE, ele disse."
    co_legado "Eu jogo com o meu nome. Estou com quinhentos e vinte, e não tenho vergonha."
    menu (tipo="conversa"):
        "Todo mundo acha que é você":
            co_legado "Eu sei. Alguém pegou o nome da minha máquina. E está usando bem, o que é pior."
        "Será que não é a própria?":
            co_legado "A máquina? Ligada a noite toda ela fica. Só não tem dedo, né?"
    co_legado "O último recorde foi às onze e dez da noite. Às onze e dez eu já dormi e já acordei uma vez."
    return

# Semana 7, na sala de servidores.
label jogos_papo_ingrid:
    if jogos_ja_falou("ingrid"):
        return
    $ jogos_conversas.add("ingrid")
    "{i}O celular dela acende ao lado do teclado. Um pão na chapa, nenhum pombo e um nome no alto: TIA NEIDE.{/i}"
    co_qualidade "Você não viu isso."
    menu (tipo="conversa"):
        "Vi, e o [NOME_CO_LEGADO] está levando a fama":
            co_qualidade "Eu sei. Ele veio me perguntar quem era. Eu disse que ia apurar."
        "Por que esse apelido?":
            co_qualidade "Porque eu só jogo aqui embaixo, ao lado dela, enquanto a cópia termina."
    $ jogos_segredo = True
    co_qualidade "Mas pode conferir o pão. Nenhum pombo encostou nele. Nenhum."
    return

# Semana 7, no refeitório.
label jogos_papo_edson:
    if jogos_ja_falou("edson"):
        return
    $ jogos_conversas.add("edson")
    co_solicitante "Ah, e eu e a [NOME_CO_SUPERVISORA] fizemos trinta e uma trocas no frescobol do celular. Sem deixar cair!"
    menu (tipo="conversa"):
        "Vocês dois? Jogando?":
            co_solicitante "Pois é. Eu só ligava pra cobrar chamado. Agora ela atende e pergunta se eu tô com sinal."
        "Quem chamou quem?":
            co_solicitante "Ela. Mandou o convite no meio de uma cobrança minha. Achei que era pra eu calar a boca."
    co_solicitante "A gente passou duas semanas parado em nove. Eu mandava a bola e o sinal sumia."
    return


# ---------------- quem jogou Frescobol com você comenta depois ----------------
# Uma fala só, uma vez, antes da próxima conversa com a pessoa. Rafa fala na cozinha, e Joice no encontro.
label jogos_depois(op):
    if op["acao"] != "conversar" or op["alvo"] == "joice" or not jogos_comenta_partida(op["alvo"]):
        return
    $ jogos_conversas.add("depois_" + op["alvo"])
    if op["alvo"] == "developer_management":
        show developer_management positive at sa_lugar(center_zoom)
        with dissolve
        developer_management "Aquela partida foi boa. Deixei marcado de novo, se você puder."
        hide developer_management
    elif op["alvo"] == "developer_ai":
        show developer_ai positive at sa_lugar(center_zoom)
        with dissolve
        developer_ai "Eu juro que aquela última eu ia pegar!"
        hide developer_ai
    elif op["alvo"] == "st_estudante":
        show st_estudante neutral at planos_posicao(center_zoom)
        with dissolve
        st_estudante "Eu corri tanto atrás daquela bola que passei do ponto do ônibus!"
        hide st_estudante
    elif op["alvo"] == "st_ceo":
        show st_ceo neutral at planos_posicao(center_zoom)
        with dissolve
        st_ceo "Meu, desculpa aquela bolada. Eu me empolgo."
        hide st_ceo
    elif op["alvo"] == "co_qualidade":
        show co_qualidade neutral at corp_pos(760, 0.58)
        with dissolve
        co_qualidade "Você manda sempre para o mesmo lado. Não estou reclamando."
        hide co_qualidade
    elif op["alvo"] == "co_dev":
        show co_dev neutral at corp_pos(760, 0.58)
        with dissolve
        co_dev "Foi mal, acelerei, né? A [NOME_CO_QUALIDADE] já tinha me falado."
        hide co_dev
    with dissolve
    return
