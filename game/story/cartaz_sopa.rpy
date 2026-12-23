# cartaz_sopa.rpy
# "O cartaz da sopa": cena opcional da semana 6, igual nas três rotas, chamada por
# momentos_da_semana(6). Guto pediu à IA flores do jeito de Joice, sem falar com ela. É sobre
# autoria e não tem resposta certa: sem registro, sem decisão avaliada e sem parecer jurídico.

label cartaz_sopa:
    $ cartaz_sopa_visto = True
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    # Guto só é apresentado no jantar, que é opcional. Para quem não o conhece, o convite vem de Joice.
    $ renpy.dynamic("cartaz_conhece_guto")
    $ cartaz_conhece_guto = chat_pessoa_conhecida("favor_guto")
    "{i}Domingo à noite. Você está no quarto quando o celular vibra.{/i}"
    if not cartaz_conhece_guto:
        call cartaz_sopa_convite_joice from _cartaz_sopa_convite_joice
        if not _return:
            return
        jump .cozinha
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

label .cozinha:
    scene bg favor_republica_cozinha_noite
    show joice casa_thinking at planos_pessoa(720, 1190, 0.76)
    show favor_guto neutral at planos_pessoa(1230, 1190, 0.76)
    with corte_de_plano
    $ cam25_foco(0.52, 0.36, 1.08, t=2.4)
    if not cartaz_conhece_guto:
        favor_guto "Oi! Você é [player_name], né? Eu sou o Guto. Faço a sopa de quinta aqui na cozinha, para quem aparecer."
        joice "Foi ele que fez o cartaz. Olha sem pressa."
    "{i}O cartaz está aberto em cima da pia. Tem flores grandes, folhas tortas e o horário da sopa.{/i}"
    show favor_guto explicando at planos_pessoa(1230, 1190, 0.76)
    favor_guto "Eu pedi para a IA fazer flores do seu jeito. Era uma homenagem."
    $ cam25_foco(0.36, 0.34, 1.14, t=2.0)
    joice "Está bonito, Guto. Tem até a minha folha torta aqui, ó."
    joice "Sabe por que ela é torta? Porque eu erro essa curva. Faz anos que eu tento acertar."
    joice "E olha só: a minha folha está aqui, e o meu nome não está. Pera, também não é que eu queira meu nome em tudo. Mas você podia ter me perguntado."
    show favor_guto reacao at planos_pessoa(1230, 1190, 0.76)
    $ cam25_foco(0.64, 0.34, 1.14, t=2.0)
    favor_guto "Eu quis fazer surpresa. Nem pensei que a IA aprendeu isso com o desenho dos outros. Com o seu, inclusive."
    favor_guto "Então esse eu não penduro. Desculpa, Joice."
    $ cam25_sai()
    favor_guto "E você, [player_name]? Se o desenho fosse seu, o que você ia querer?"
    menu (tipo="conversa"):
        "Os dois olham para você."
        "Que me perguntassem antes":
            show joice casa_neutral at planos_pessoa(720, 1190, 0.76)
            joice "É. Uma mensagem já bastava. Eu ia dizer que sim e ainda ia mandar foto."
            show favor_guto neutral at planos_pessoa(1230, 1190, 0.76)
            favor_guto "Então eu estou perguntando agora. Pode?"
        "Com o meu nome no canto, eu já ficaria feliz":
            show favor_guto neutral at planos_pessoa(1230, 1190, 0.76)
            favor_guto "Isso eu resolvo já. Cadê a caneta?"
            show joice casa_neutral at planos_pessoa(720, 1190, 0.76)
            joice "Calma. O nome ajuda, mas essa flor aí não fui eu que fiz."
    joice "Vamos fazer outro, com tesoura e papel. Pode ficar torto. [player_name], você cola?"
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
    "{i}Joice lava a tesoura, e Guto a acompanha até o portão.{/i}"
    hide joice
    hide favor_guto
    scene black
    with dissolve
    return


# Devolve True se o jogador vai até a cozinha.
label cartaz_sopa_convite_joice:
    call mensagem_recebida_entrada("joice") from _cartaz_sopa_mensagem_joice
    show joice portrait at retrato_remoto
    with dissolve
    joice "(mensagem) Oii, tô na cozinha da república com o Guto, um amigo meu. Ele cozinha pra todo mundo"
    joice "(mensagem) Ele fez um cartaz pra sopa de quinta e eu queria a opinião de mais alguém. Vc vem? 😅"
    menu (tipo="conversa"):
        "Ir até a cozinha ver o cartaz":
            hide joice
            return True
        "Responder que hoje você vai dormir cedo":
            joice "(mensagem) Blz, descansa! Quinta tem sopa, aparece"
            hide joice
            scene black
            with dissolve
            return False
