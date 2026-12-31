# evolucao_kaua.rpy
# -------------------------------
# KAUÃ: a agenda do salão da madrinha, o sistema antigo que ele mesmo escreveu (semanas 5 e 8)
# -------------------------------
# Como ele começou a mexer na agenda. Vazio = save de antes desta cena.
default co_kaua_agenda = ""

label evolucao_kaua_salao:
    # O celular só aparece virado para nós quando ele mostra o código.
    show co_dev serious at corp_pos(700, 0.72)
    with dissolve
    "{i}No meio da RFC, o celular de [NOME_CO_DEV] vibra três vezes. Ele lê, faz uma careta e vira a tela para baixo.{/i}"
    co_dev "É suporte, mas não daqui. É a minha madrinha. Ela tem um salão, e a agenda parou de abrir no sábado."
    show co_dev thinking at corp_pos(700, 0.72)
    co_dev "Fui eu que fiz, com dezesseis anos e duas noites livres. Era pra durar só até ela comprar uma de verdade, e já tem oito anos."
    $ corp_foco("co_dev", 1.14)
    co_dev "Abri o código no almoço. Olha a terceira linha."
    show co_dev celular at corp_pos(700, 0.72)
    "{i}Ele vira o celular para você.{/i}"
    show screen salao_antigo("codigo")
    "{i}Na tela, em letras maiúsculas: NAO MEXER. SE MEXER A TERCA SOME.{/i}"
    co_dev "Eu escrevi isso. Eu! E não faço ideia de por que a terça some."
    "{i}Você lembra do comentário de 2010, do [NOME_CO_LEGADO], que ele quis tombar como patrimônio.{/i}"
    co_dev "Não fala nada. Eu já tô ouvindo ele aqui na minha cabeça: ‘isso aí tem história’."
    hide screen salao_antigo
    show co_dev thinking at corp_pos(700, 0.72)
    $ cam25_sai(1.2)
    menu (tipo="conversa"):
        "O que ele faz primeiro com a agenda?"
        "Guarda uma cópia, testa como ela funciona hoje e muda só o que quebrou":
            $ co_kaua_agenda = "cuidado"
            co_dev "Uma cópia, um teste da terça e uma mudança só. É o que a gente faz aqui com o SGC, e eu nem tinha pensado em fazer com o meu."
        "Reescreve tudo no fim de semana, agora que sabe programar melhor":
            $ co_kaua_agenda = "reescrever"
            co_dev "Bora! Eu faço isso em... Espera. Ela tem quatorze clientes marcados no sábado, e tá tudo dentro do que eu ia jogar fora."
            "{i}Ele fica olhando para a tela. A agenda feia é também a única cópia da semana dela.{/i}"
            co_dev "Tá, primeiro uma cópia, depois um teste da terça. A reescrita espera, né? Igual à outra."
        "Tira a linha que ele mandou deixar e vê o que acontece":
            $ co_kaua_agenda = "apagar"
            show co_dev celular at corp_pos(700, 0.72)
            show screen salao_antigo("sem_terca")
            "{i}Ele testa numa cópia. Sem aquela linha, a agenda abre mais rápido. A terça some.{/i}"
            co_dev "O garoto de dezesseis anos avisou, e eu não acreditei nele!"
            "{i}Pelo menos era uma cópia. Vocês trazem a linha de volta e escrevem um teste que falha quando a terça some.{/i}"
    show co_dev celular at corp_pos(700, 0.72)
    show screen salao_antigo("semana")
    co_dev "Achei! O salão fecha segunda, e eu escondi a segunda tirando um dia da conta. Se alguém mexe na conta, some a terça."
    hide screen salao_antigo
    show co_dev serious at corp_pos(700, 0.72)
    $ corp_foco("co_dev", 1.18, t=2.4, desfoque=4.0)
    co_dev "Sabe o que pega? Eu cheguei aqui rindo do SGC, e tem uma mulher de sessenta anos que abre o meu SGC toda manhã."
    co_dev "Vou trocar o comentário. ‘Não mexer’ não ajuda ninguém. Vou escrever o porquê."
    show co_dev neutral at corp_pos(700, 0.72)
    $ cam25_sai(1.6)
    co_dev "E não conta pro [NOME_CO_LEGADO]. Ele ia ficar tão feliz que eu não ia aguentar."
    $ add_friendship_point("co_dev", 1)
    hide co_dev
    with dissolve
    return


label evolucao_kaua_saida:
    show co_dev neutral at planos_pessoa(900, 1025, 0.40)
    with dissolve
    $ corp_foco("co_dev", 1.10, t=2.0)
    if co_kaua_agenda:
        co_dev "O salão tá de pé, e a terça também. Troquei o ‘não mexer’ por quatro linhas explicando a segunda-feira."
        co_dev "E eu contei pro [NOME_CO_LEGADO]. Ele nem riu, só perguntou pra quem a pessoa liga se der problema."
        show co_legado neutral at planos_pessoa(1320, 1025, 0.40)
        with dissolve
        $ corp_foco(0.60, 1.08, t=1.8)
        co_legado "Ele deixou o próprio telefone, igual eu fiz em 2010. O meu toca até hoje."
        hide co_legado
        with dissolve
    else:
        co_dev "Sabe o que eu descobri nessas semanas? Todo sistema novo que eu escrever vai ser o legado de alguém. Tomara que a pessoa tenha paciência."
    $ cam25_sai(2.0)
    co_dev "O desenho da reescrita tá na gaveta. No verso eu anotei seis pessoas pra perguntar antes de mexer. Seu nome tá lá, se você voltar."
    hide co_dev
    with dissolve
    return
