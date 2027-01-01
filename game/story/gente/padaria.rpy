# Padaria da esquina, em Laranjeiras: quem mora ou passa por perto da república.

label convivencia_rafa_padaria:
    $ rw_audio_gesto("cup_place", .36, "<to 0.15>")
    "{i}[NOME_NPC_ROOMMATE] está no balcão com um café pela metade. Do lado, um saco com dois pães e a carteira aberta, sem nada dentro.{/i}"
    call gente_parada("npc_roommate") from _gente_rafa_padaria
    if _return == "passou":
        return "passou"
    if time_period() != "noite":
        $ cam25_corta()
        $ gente_detalhe("balcao", "gente_vapor_pao", 1170, 550)
        with corte_de_plano
        "{i}Sai uma cesta nova do forno. O balcão inteiro fica com cheiro de pão.{/i}"
        hide gente_detalhe
        with corte_de_plano
    npc_roommate "O moço anota pra mim. Ele tem um caderno, e eu já tenho uma página só minha."
    $ g2_passeio_camera("rafa_padaria", 1)
    menu (tipo="conversa"):
        "Deixa que eu pago os dois":
            npc_roommate "Paga, não, que ele fecha a minha página! ... Tá bom, paga. Amanhã eu abro outra."
        "Quanto já deu?":
            npc_roommate "Dezoito pães e um sonho. O sonho foi num dia ruim."
    $ g2_passeio_camera("rafa_padaria", 2)
    if current_route() == "startup":
        "{i}No quadro da parede, o café continua a cinco reais. Foi o primeiro gasto que você lançou no GranaGo.{/i}"
    elif joice_conhece():
        npc_roommate "A [NOME_JOICE] saiu agorinha. Levou o pão mais branquinho da cesta. Diz que o moreno machuca o céu da boca."
    npc_roommate "Vou subir antes que esfrie. Quer dizer, antes que eu coma na escada."
    return


label convivencia_ademar_padaria:
    "{i}[NOME_FAVOR_ADEMAR] acaba de se levantar da mesa da janela para cumprimentar alguém. Quando vê você, cumprimenta também.{/i}"
    call gente_parada("favor_ademar") from _gente_ademar_padaria
    if _return == "passou":
        return "passou"
    if time_period() != "noite":
        $ cam25_corta()
        $ gente_detalhe("mesa", "gente_vapor_cafe", 1195, 540)
        $ rw_audio_gesto("cup_place", .32, "<to 0.15>")
        with corte_de_plano
        "{i}Na mesa dele, um café e um pão na chapa, cortado em dois.{/i}"
        hide gente_detalhe
        with corte_de_plano
    show favor_ademar alternativo_explicando
    with dissolve
    favor_ademar "Todo dia é um café e um pão na chapa. O rapaz nem pergunta mais. Se um dia eu pedir outra coisa, ele chama a ambulância."
    $ g2_passeio_camera("ademar_padaria", 1)
    menu (tipo="conversa"):
        "Nunca deu vontade de mudar?":
            show favor_ademar alternativo_reacao
            favor_ademar "Uma vez eu pedi um sonho. Gostei! No dia seguinte ele já ia trazendo outro sonho, e eu tive que explicar tudo de novo."
        "Posso sentar com o senhor?":
            show favor_ademar alternativo_reacao
            favor_ademar "Senta! Metade do pão é sua. Só não pega a que tem mais manteiga, que essa eu já escolhi."
    $ g2_passeio_camera("ademar_padaria", 2)
    show favor_ademar alternativo_neutral
    favor_ademar "Daqui dá pra ver quem perde o ônibus. Aquele ali, ó. Todo santo dia."
    return


label convivencia_dora_padaria:
    $ rw_audio_gesto("saco_pao")
    "{i}[NOME_FAVOR_DORA] pega um pão de queijo, deixa o dinheiro no balcão e já está virada para a porta.{/i}"
    call gente_parada("favor_dora") from _gente_dora_padaria
    if _return == "passou":
        return "passou"
    show favor_dora alternativo_explicando
    with dissolve
    favor_dora "Anda comigo? Não? Então fala daí, que eu vou mastigando."
    $ g2_passeio_camera("dora_padaria", 1)
    menu (tipo="conversa"):
        "Senta dois minutos":
            "{i}Ela senta, come e levanta antes de você puxar a outra cadeira.{/i}"
            show favor_dora alternativo_reacao
            favor_dora "Pronto, sentei! Gostei. Semana que vem eu sento de novo."
        "Leva outro para o caminho":
            show favor_dora alternativo_reacao
            favor_dora "Já tem um na bolsa. Tá, tem três. É pra dividir! Só não decidi com quem."
    $ g2_passeio_camera("dora_padaria", 2)
    favor_dora "Tchau! Depois a gente conversa direito."
    return
