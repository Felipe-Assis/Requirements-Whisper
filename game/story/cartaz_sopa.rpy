# cartaz_sopa.rpy
# "O cartaz da sopa": cena opcional da semana 6, igual nas três rotas, chamada por
# momentos_da_semana(6). Guto pediu à IA flores iguais às do desenho que quem joga tem na geladeira.
# O desenho é de Joice, e quem joga é quem chama os dois para a mesma mesa. É sobre autoria e não
# tem resposta certa: sem registro, sem decisão avaliada e sem parecer jurídico.

# Guto e Joice se conhecem por quem joga, aqui ou em "A conta que não fecha", o que vier antes.
default guto_joice_apresentados = False
# Só para saves feitos no meio da cena antiga, em que os dois já estavam na cozinha.
default cartaz_ja_se_conhecem = True

init python:
    def guto_conhece_joice():
        # Saves antigos: quem já fez uma das duas histórias viu os dois juntos.
        return bool(store.guto_joice_apresentados or store.cartaz_sopa_pronto
                    or "preparar" in favor_estado("conta_sopa")["etapas"])

label cartaz_sopa:
    $ cartaz_sopa_visto = True
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    # Guto só é apresentado no jantar, que é opcional. Para quem não o conhece, o convite vem de Rafa,
    # que divide a república com quem joga.
    $ renpy.dynamic("cartaz_conhece_guto", "cartaz_ja_se_conhecem")
    $ cartaz_conhece_guto = chat_pessoa_conhecida("favor_guto")
    $ cartaz_ja_se_conhecem = guto_conhece_joice()
    "{i}Domingo à noite. Você está no quarto quando o celular vibra.{/i}"
    if not cartaz_conhece_guto:
        call cartaz_sopa_convite_rafa from _cartaz_sopa_convite_rafa
        if not _return:
            return
        jump .cozinha
    call mensagem_recebida_entrada("favor_guto") from _cartaz_sopa_mensagem
    show favor_guto portrait at retrato_remoto
    with dissolve
    favor_guto "(mensagem) Fala! Fiz o cartaz da sopa. Vem ver aqui na cozinha? Preciso de um olho q não seja o meu 😅"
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
    # Primeiro só Guto e quem joga.
    scene bg favor_republica_cozinha_noite
    show favor_guto neutral at planos_pessoa(1130, 1190, 0.76)
    with corte_de_plano
    $ cam25_foco(0.56, 0.36, 1.08, t=2.4)
    if not cartaz_conhece_guto:
        favor_guto "Oi! Você é [player_name], né? Eu sou o Guto. Faço a sopa de quinta aqui na cozinha, para quem aparecer."
    "{i}O cartaz está aberto em cima da pia. Tem flores grandes, folhas tortas e o horário da sopa.{/i}"
    # Num save da cena antiga, ela já estaria aqui.
    hide joice
    show favor_guto explicando at planos_pessoa(1130, 1190, 0.76)
    favor_guto "Sabe aquele desenho que você prendeu na geladeira? Pedi para a IA fazer flores iguais. Era uma homenagem."
    menu (tipo="conversa"):
        favor_guto "Pode falar. O que você achou?"
        "Está bonito. E essa folha torta é da Joice.":
            show favor_guto reacao at planos_pessoa(1130, 1190, 0.76)
        "Você perguntou para a Joice antes?":
            show favor_guto reacao at planos_pessoa(1130, 1190, 0.76)
            favor_guto "Não perguntei para ninguém. Perguntei para a máquina."
    if cartaz_ja_se_conhecem:
        favor_guto "É da Joice? Eu conheço a Joice e não reconheci a flor. Ficou pior."
    else:
        favor_guto "Joice? O desenho tem dona? Achei que tinha vindo com o ímã."
    "{i}Você conta que ela desenhou aquilo para você, numa folha de caderno.{/i}"
    $ cam25_foco(0.60, 0.34, 1.14, t=2.0)
    favor_guto "Então eu copiei a flor de uma pessoa e nem sabia que tinha pessoa. Não quero pendurar isso sem falar com ela."
    show favor_guto neutral at planos_pessoa(1130, 1190, 0.76)
    menu (tipo="conversa"):
        favor_guto "Você me ajuda? Eu não sei nem como começar."
        "Chamar Joice para ver o cartaz de perto":
            "{i}Você escreve que Guto fez um cartaz e que ela precisa ver uma coisa.{/i}"
        "Mandar uma foto e deixar que ela decida se vem":
            "{i}Você manda a foto do cartaz, sem explicar. Os três pontinhos aparecem, somem e aparecem de novo.{/i}"
    call mensagem_recebida_entrada("joice") from _cartaz_sopa_mensagem_joice_chega
    show joice portrait at retrato_remoto
    with dissolve
    joice "(mensagem) Ué. Essa folha é minha?? Tô indo aí"
    hide joice
    with dissolve
    favor_guto "Ela pôs dois pontos de interrogação. Isso é bom?"

    hide favor_guto
    with dissolve

    # Joice chega porque quem joga chamou.
    $ cam25_sai(0)
    show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
    show joice casa_neutral at planos_pessoa(640, 1190, 0.76)
    with corte_de_plano
    $ cam25_foco(0.44, 0.36, 1.08, t=2.4)
    if cartaz_ja_se_conhecem:
        joice "Oi, [player_name]. Oi, Guto. Vim de chinelo mesmo. Cadê a folha?"
    else:
        menu (tipo="conversa"):
            joice "Oi, [player_name]. Vim de chinelo mesmo. Cadê a folha?"
            "Joice, este é o Guto. O cartaz é dele.":
                favor_guto "Prazer. O cartaz é meu. A folha, pelo visto, não."
            "Guto, esta é a Joice. A folha é dela.":
                favor_guto "Prazer, Joice. Então era com você que eu tinha que ter falado."
    $ guto_joice_apresentados = True
    $ cam25_foco(0.36, 0.34, 1.14, t=2.0)
    joice "Está bonito, Guto. E é a minha folha torta mesmo, ó."
    joice "Sabe por que ela é torta? Porque eu erro essa curva. Faz anos que eu tento acertar."
    joice "A folha está aqui, e o meu nome não está. Pera, não é que eu queira meu nome em tudo. Mas dava para perguntar. [player_name] sabia onde me achar."
    show favor_guto reacao at planos_pessoa(1310, 1190, 0.76)
    $ cam25_foco(0.64, 0.34, 1.14, t=2.0)
    favor_guto "Eu quis fazer surpresa. Nem pensei que a IA aprendeu isso com o desenho dos outros. E aí eu ainda dei o seu para ela copiar."
    favor_guto "Então esse eu não penduro. Desculpa, Joice."
    $ cam25_sai()
    favor_guto "E você, [player_name]? Se o desenho fosse seu, o que você ia querer?"
    menu (tipo="conversa"):
        "Os dois esperam a sua resposta."
        "Que me perguntassem antes":
            joice "É. Uma mensagem já bastava. Eu ia dizer que sim e ainda ia mandar foto."
            show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
            favor_guto "Então eu estou perguntando agora. Pode?"
        "Com o meu nome no canto, eu já ficaria feliz":
            show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
            favor_guto "Isso eu resolvo já. Cadê a caneta?"
            joice "Calma. O nome ajuda, mas essa flor aí não fui eu que fiz."
    joice "Vamos fazer outro, com tesoura e papel. Pode ficar torto. [player_name], você cola?"
    show favor_guto explicando at planos_pessoa(1310, 1190, 0.76)
    favor_guto "Eu escrevo. Minha letra é feia, mas dá para ler."
    hide joice
    hide favor_guto
    $ cg_mostrar("j11")
    "{i}Vocês espalham papel colorido pela mesa. Guto corta com a língua para fora, e Joice empurra a cola para o seu lado.{/i}"
    joice "A cola é com você, [player_name]. Guto, isso aí era para ser o quê?"
    favor_guto "Uma pétala. Faz de conta."
    $ cg_retirar(animar=False)
    call minijogo("cartaz") from _cartaz_sopa_minijogo
    scene bg favor_republica_cozinha_noite
    show joice casa_neutral at planos_pessoa(640, 1190, 0.76)
    show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
    with corte_de_plano
    if cartaz_sopa_pronto:
        joice "Ficou meio torto. Eu gostei assim."
        favor_guto "E tem o nome de quem fez. Os dois."
    else:
        "{i}Guto cola o que falta, e você prende o cartaz na porta do armário. No canto de baixo, com duas letras diferentes, está escrito: Joice e Guto.{/i}"
    favor_guto "Da próxima vez eu pergunto antes. Mesmo se for surpresa."
    joice "Aí deixa de ser surpresa."
    favor_guto "É, essa parte eu ainda não resolvi. Obrigado, [player_name]. Sozinho eu tinha pendurado."
    "{i}Guto lava a tesoura. Você acompanha [NOME_JOICE] até o portão.{/i}"
    hide joice
    hide favor_guto
    scene black
    with dissolve
    return


# Devolve True se o jogador vai até a cozinha.
label cartaz_sopa_convite_rafa:
    call mensagem_recebida_entrada("npc_roommate") from _cartaz_sopa_mensagem_rafa
    show npc_roommate portrait at retrato_remoto
    with dissolve
    npc_roommate "(mensagem) Ei, desce na cozinha. O Guto, aquele q faz a sopa de quinta, quer opinião num cartaz"
    npc_roommate "(mensagem) Eu disse q tava bom e ele não acreditou"
    menu (tipo="conversa"):
        "Ir até a cozinha ver o cartaz":
            hide npc_roommate
            return True
        "Responder que hoje você vai dormir cedo":
            npc_roommate "(mensagem) Blz. Então ele vai ter q acreditar em mim"
            hide npc_roommate
            scene black
            with dissolve
            return False


# Só para saves feitos quando o convite vinha de Joice: o jogo novo não passa por aqui, mas esses saves guardam
# estes três rótulos na pilha. Ela não diz mais que já está na cozinha, porque agora quem joga é quem a chama.
label cartaz_sopa_convite_antigo:
    call cartaz_sopa_convite_joice from _cartaz_sopa_convite_joice
    if not _return:
        return
    jump cartaz_sopa.cozinha

label cartaz_sopa_convite_joice:
    call mensagem_recebida_entrada("joice") from _cartaz_sopa_mensagem_joice
    show joice portrait at retrato_remoto
    with dissolve
    joice "(mensagem) Oii, sabe o Guto, aquele meu amigo q cozinha pra todo mundo? Ele tá aí na cozinha da república"
    joice "(mensagem) Fez um cartaz pra sopa de quinta e quer a opinião de mais alguém. Vc passa lá? 😅"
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
