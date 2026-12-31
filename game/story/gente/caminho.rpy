# Encontros no caminho: duas a quatro falas no meio de um trajeto do tempo livre.
# Quem aparece e quando está em gente_caminho_escolher (logic/gente_cidade.rpy).

label gente_caminho(desl):
    if desl["de"] == desl["para"]:
        return
    $ renpy.dynamic("gc_quem", "gc_relogio")
    $ gc_quem = None if renpy.is_skipping() else gente_caminho_escolher(desl)
    $ gente_caminho_anotar(gc_quem)
    if not gc_quem:
        return
    $ gc_relogio = show_clock
    $ show_clock = False
    $ cam25_corta()
    call expression "gente_caminho_" + gc_quem pass (desl) from _gente_caminho_cena
    window hide
    $ cam25_corta()
    scene black
    with cidade_corte()
    window auto
    $ show_clock = gc_relogio
    return


label gente_caminho_sergio(desl):
    scene bg gente_onibus
    show gente_sergio caminho as favor_pessoa at planos_pessoa(1045, 975, 0.55)
    with cidade_corte()
    $ cam25_foco(0.54, 0.40, 1.06, t=3.0)
    "{i}[NOME_FAVOR_SERGIO] está sentado com um abajur no colo. O abajur ocupa mais lugar do que ele.{/i}"
    favor_sergio "Vendi! E a pessoa mora longe, claro. Paguei uma passagem só, mas o motorista ficou olhando pra cúpula."
    menu (tipo="conversa"):
        "Quer que eu segure um pouco?":
            favor_sergio "Quero! Segura pela madeira. Pela cúpula, não, que ela é mais velha que nós dois juntos."
        "Quem comprou?":
            favor_sergio "Uma moça que lê de noite. Levou três dias pra decidir. Eu gosto de gente assim, dá tempo de polir."
    return


label gente_caminho_ademar(desl):
    scene bg gente_onibus
    show gente_ademar caminho as favor_ademar at planos_pessoa(1045, 975, 0.55)
    with cidade_corte()
    $ cam25_foco(0.52, 0.36, 1.06, t=3.0)
    "{i}O ônibus para no sinal. [NOME_FAVOR_ADEMAR] aponta um prédio lá fora.{/i}"
    favor_ademar "Ali era um cinema! Setecentos lugares. Agora é garagem. Toda vez que eu passo, eu aponto. Hoje tem alguém olhando."
    menu (tipo="conversa"):
        "Qual foi o último filme que o senhor viu lá?":
            favor_ademar "Não lembro do filme. Lembro da fila! Dobrava a esquina, choveu, e ninguém foi embora."
        "O prédio ainda tem cara de cinema":
            favor_ademar "Tem, não tem? Olha a curva da fachada. Hoje sai carro por onde saía a gente chorando."
    return


label gente_caminho_italo(desl):
    scene bg gente_onibus
    show gente_italo caminho as st_npc_italo at planos_pessoa(1389, 998, 0.65)
    with cidade_corte()
    $ cam25_foco(0.66, 0.34, 1.06, t=3.0)
    "{i}[NOME_ST_NPC_ITALO] está em pé, com a mochila num ombro só, contando os pontos em voz baixa.{/i}"
    st_npc_italo "Esse vai pra Cidade Universitária, né? Fala que sim. Ontem eu fui estudar e parei no Caju."
    menu (tipo="conversa"):
        "Vai, sim. Eu também desço lá":
            st_npc_italo "Boa! Então eu desço quando você descer. Só não dorme, tá?"
        "Vai. A sua descida é na alameda das palmeiras":
            st_npc_italo "Alameda das palmeiras. Palmeira eu conheço! Agora o negócio é não descer na primeira que aparecer."
    return


label gente_caminho_nara(desl):
    scene bg gente_metro
    show gente_nara caminho as favor_pessoa at planos_pessoa(1335, 971, 0.56)
    with cidade_corte()
    $ cam25_foco(0.68, 0.42, 1.07, t=3.0)
    "{i}[NOME_FAVOR_NARA] desenha no caderno. No fundo do vagão, um homem dorme sentado.{/i}"
    favor_nara "Fala baixo, que falta a mão dele. Dormindo, todo mundo fica com o rosto parecido. A mão, cada um larga de um jeito."
    menu (tipo="conversa"):
        "Posso ver?":
            "{i}Ela vira o caderno. São onze mãos e nenhum rosto.{/i}"
            favor_nara "Mão ninguém reconhece. Assim eu não tenho que pedir desculpa pra ninguém."
        "E se ele acordar?":
            favor_nara "Acorda nada. É a terceira vez que eu pego esse senhor. Ele desce na próxima e nunca perde o ponto."
    return


label gente_caminho_renato(desl):
    scene bg gente_metro
    show copa_renato b_conversa at planos_pessoa(1080, 1035, 0.60)
    with cidade_corte()
    $ cam25_foco(0.56, 0.36, 1.07, t=3.0)
    "{i}A porta do metrô apita. [NOME_COPA_RENATO] abre a boca e fecha de novo.{/i}"
    copa_renato "Apostei que ficava uma viagem inteira sem narrar. Faltam duas estações."
    menu (tipo="conversa"):
        "E está difícil?":
            copa_renato "Entrou uma moça com um bolo, em pé, bem na curva! Você não tem ideia do que eu tô passando."
        "Pode narrar só para mim":
            copa_renato "Baixinho, então. E lá vem o rapaz da mochila, procura um lugar, olha pra direita... Sentou! Sentou! Pronto, perdi a aposta."
    return


label gente_caminho_tomas(desl):
    scene bg gente_metro
    show copa_tomas a_aberto at planos_pessoa(1080, 1035, 0.60)
    with cidade_corte()
    $ cam25_foco(0.56, 0.36, 1.07, t=3.0)
    "{i}[NOME_COPA_TOMAS] olha o relógio, olha o mapa das estações e abre os braços.{/i}"
    copa_tomas "Dois minutos de atraso. Eu não vou falar nada. Esse campeonato não é meu."
    menu (tipo="conversa"):
        "Dois minutos é pouco":
            copa_tomas "É pouco, né? É pouco. Agora são dois e meio."
        "Reclama só comigo":
            copa_tomas "Dois minutos! E ninguém avisa! ... Pronto, passou. Valeu."
    return


label gente_caminho_nair(desl):
    scene black
    $ gente_calcada(desl)
    show gente_nair caminho as favor_nair at planos_pessoa(1650, 1060, 0.55)
    with cidade_corte()
    $ cam25_foco(0.76, 0.44, 1.06, t=3.0)
    "{i}[NOME_FAVOR_NAIR] vem puxando o carrinho de feira. A roda da esquerda insiste em ir para o outro lado.{/i}"
    favor_nair "Esse carrinho só anda torto. Quando eu quero ir em frente, eu miro na farmácia."
    menu (tipo="conversa"):
        "Deixa que eu puxo um pouco":
            "{i}Você puxa e vai direto para a parede.{/i}"
            favor_nair "Eu falei! Mira na farmácia!"
        "Essa roda tem conserto?":
            favor_nair "Tem. O rapaz disse que era coisa de cinco minutos. Isso foi em novembro. Agora eu já peguei o jeito."
    return


label gente_caminho_dora(desl):
    scene black
    $ gente_calcada(desl)
    show favor_dora alternativo_explicando at planos_pessoa(1650, 1060, 0.55)
    with cidade_corte()
    $ cam25_foco(0.76, 0.42, 1.06, t=3.0)
    "{i}[NOME_FAVOR_DORA] passa por você, vira a cabeça e continua andando.{/i}"
    favor_dora "Tô atrasada! Anda comigo até a esquina que eu te conto tudo!"
    menu (tipo="conversa"):
        "Andar com ela":
            "{i}Você quase corre para acompanhar.{/i}"
            favor_dora "Tudo é: acordei tarde. Contei! Tchau!"
        "Atrasada para quê?":
            favor_dora "Pra minha pausa! Separei dez minutos pra um café e já gastei oito. Tchau!"
    return


label gente_caminho_iara(desl):
    scene black
    $ gente_calcada(desl, chuva=True)
    show gente_iara caminho as favor_iara at planos_pessoa(1650, 1060, 0.60)
    with cidade_corte()
    $ cam25_foco(0.76, 0.42, 1.06, t=3.0)
    "{i}A chuva cai de uma vez. [NOME_FAVOR_IARA] abre espaço para você debaixo do guarda-chuva amarelo.{/i}"
    favor_iara "Entra aqui! Eu queria uma foto dessa rua molhada, mas é uma mão no guarda-chuva e outra na bolsa."
    menu (tipo="conversa"):
        "Eu seguro. Vai lá":
            "{i}Você segura o guarda-chuva. Ela se abaixa perto da poça e volta com a manga pingando.{/i}"
            favor_iara "Tremeu tudo, mas olha o farol do táxi aqui! Até valeu a pena molhar a manga."
        "Como ia ser a foto?":
            favor_iara "O táxi amarelo no chão molhado. Até eu achar o celular, ele já virou a esquina. Pelo menos agora você também viu."
    "{i}Na esquina seguinte a chuva para, do mesmo jeito que começou.{/i}"
    return
