# cartaz_sopa.rpy
# "O cartaz da sopa": cena opcional da semana 6, igual nas três rotas, chamada por
# momentos_da_semana(6). Guto pediu à IA flores do jeito de Joice, sem falar com ela. É sobre
# autoria e não tem resposta certa: sem registro, sem decisão avaliada e sem parecer jurídico.

label cartaz_sopa:
    $ cartaz_sopa_visto = True
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    call mensagem_recebida_entrada("favor_guto") from _cartaz_sopa_mensagem
    show favor_guto portrait at retrato_remoto
    with dissolve
    favor_guto "(mensagem) Fala! Fiz o cartaz da sopa, vem ver aqui na cozinha. A Joice tb veio. Acho q ela não gostou 😅"
    menu (tipo="conversa"):
        "Ir até a cozinha ver o cartaz":
            pass
        "Responder que hoje você vai dormir cedo":
            favor_guto "(mensagem) Blz, a gente se vira. Quinta tem sopa, hein"
            hide favor_guto
            scene black
            with dissolve
            return
    hide favor_guto
    scene bg favor_republica_cozinha_noite
    show joice casa_thinking at planos_pessoa(720, 1190, 0.76)
    show favor_guto neutral at planos_pessoa(1230, 1190, 0.76)
    with corte_de_plano
    $ cam25_foco(0.52, 0.36, 1.08, t=2.4)
    "{i}O cartaz está aberto em cima da pia. Tem flores grandes, folhas tortas e o horário da sopa.{/i}"
    show favor_guto explicando at planos_pessoa(1230, 1190, 0.76)
    favor_guto "Eu pedi para a IA fazer flores do seu jeito. Era uma homenagem."
    $ cam25_foco(0.36, 0.34, 1.14, t=2.0)
    joice "Está bonito, Guto. Tem até a minha folha torta aqui, ó."
    joice "Sabe por que ela é torta? Porque eu erro essa curva. Faz anos que eu tento acertar."
    joice "E olha só: a minha folha está aqui, e o meu nome não está. Pera, também não é que eu queira meu nome em tudo. Mas você podia ter me perguntado."
    show favor_guto reacao at planos_pessoa(1230, 1190, 0.76)
    $ cam25_foco(0.64, 0.34, 1.14, t=2.0)
    favor_guto "Eu quis fazer surpresa. Nem pensei que ela aprendeu isso com o desenho dos outros. Com o seu, inclusive."
    favor_guto "Então esse eu não penduro. Desculpa, Joice."
    $ cam25_sai()
    menu (tipo="conversa"):
        "Os dois olham para você."
        "Perguntar a Joice o que ela gostaria que acontecesse":
            show joice casa_neutral at planos_pessoa(720, 1190, 0.76)
            joice "Eu queria fazer junto. Tesoura e papel, mesmo que fique torto."
        "Perguntar a Guto o que ele queria dizer com o cartaz":
            show favor_guto neutral at planos_pessoa(1230, 1190, 0.76)
            favor_guto "Que a sopa é de todo mundo. E que o caderno dela é a coisa mais bonita desta casa, me diz se não é."
            show joice casa_neutral at planos_pessoa(720, 1190, 0.76)
            joice "Tá. Então vamos fazer junto, com tesoura. Pode ficar torto."
    show favor_guto explicando at planos_pessoa(1230, 1190, 0.76)
    favor_guto "Eu escrevo. Minha letra é feia, mas dá para ler."
    hide joice
    hide favor_guto
    $ cg_mostrar("j11")
    "{i}Vocês espalham papel colorido pela mesa. Guto corta com a língua para fora, e Joice olha sem dizer nada.{/i}"
    joice "Isso aí era para ser o quê?"
    favor_guto "Uma pétala. Faz de conta."
    $ cg_retirar(animar=False)
    call minijogo("cartaz") from _cartaz_sopa_minijogo
    scene bg favor_republica_cozinha_noite
    show joice casa_positive at planos_pessoa(720, 1190, 0.76)
    show favor_guto neutral at planos_pessoa(1230, 1190, 0.76)
    with corte_de_plano
    if cartaz_sopa_pronto:
        joice "Ficou meio torto. Eu gostei assim."
        favor_guto "E tem o nome de quem fez. Os dois."
    else:
        "{i}Os dois terminam sozinhos e prendem o cartaz na porta do armário. No canto de baixo, com duas letras diferentes, está escrito: Joice e Guto.{/i}"
    favor_guto "Da próxima vez eu pergunto antes. Mesmo se for surpresa."
    joice "Aí deixa de ser surpresa."
    favor_guto "É, essa parte eu ainda não resolvi."
    hide joice
    hide favor_guto
    scene black
    with dissolve
    return
