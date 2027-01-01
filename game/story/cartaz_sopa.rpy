# cartaz_sopa.rpy
# "O cartaz da sopa": cena opcional da semana 6, igual nas três rotas, chamada por
# momentos_da_semana(6). Guto pediu à IA flores iguais às do desenho que quem joga tem na geladeira.
# O desenho é de Joice, e quem joga é quem chama os dois para a mesma mesa. É sobre autoria e não
# tem resposta certa: sem registro, sem decisão avaliada e sem parecer jurídico. A conversa é dos três;
# Rafa e Lia só entram na hora de cortar e colar, e podem não aparecer.

# Guto e Joice se conhecem por quem joga, aqui ou em "A conta que não fecha", o que vier antes. Na sopa, só
# se Joice foi: fazer o favor sem ela não apresenta ninguém.
default guto_joice_apresentados = False

init python:
    def guto_conhece_joice():
        return bool(store.guto_joice_apresentados)

    def cartaz_ajudantes(convite_do_rafa):
        """Quem senta para cortar e colar. Rafa: fez o convite ou já se enrolou com a planilha da sopa na
        frente de quem joga. Lia: quem joga cuidou do jantar com ela. Cada um entra lembrando disso."""
        return ((["rafa"] if convite_do_rafa or "retorno" in favor_estado("conta_sopa")["etapas"] else [])
                + (["lia"] if favor_estado("jantar")["concluido"] else []))

label cartaz_sopa:
    $ cena_dia("domingo")
    $ cena_hora(*domingo_a_noite(20, 0))
    $ cartaz_sopa_visto = True
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    # Guto só é apresentado no jantar, que é opcional. Para quem não o conhece, o convite vem de Rafa,
    # que divide a república com quem joga.
    $ renpy.dynamic("cartaz_conhece_guto", "cartaz_ja_se_conhecem", "cartaz_ajuda", "cartaz_foto")
    $ cartaz_conhece_guto = chat_pessoa_conhecida("favor_guto")
    $ cartaz_ja_se_conhecem = guto_conhece_joice()
    $ cartaz_ajuda = cartaz_ajudantes(not cartaz_conhece_guto)
    "{i}Domingo à noite. Você está no quarto quando o celular vibra.{/i}"
    if not cartaz_conhece_guto:
        call cartaz_sopa_convite_rafa from _cartaz_sopa_convite_rafa
        if not _return:
            return
        jump .cozinha
    call mensagem_recebida_entrada("favor_guto") from _cartaz_sopa_mensagem
    show favor_guto portrait at retrato_remoto
    with dissolve
    favor_guto "(mensagem) fala! Fiz o cartaz da sopa. Vem ver aqui na cozinha? Já olhei tanto q nem sei mais se ficou bom 😅"
    $ papo_guardar("favor_guto", "chega:sopa_cartaz")
    menu (tipo="conversa"):
        "Ir até a cozinha ver o cartaz":
            $ papo_responder("favor_guto", "sopa_cartaz:eu", _("tô descendo"))
        "Responder que hoje você vai dormir cedo":
            $ papo_responder("favor_guto", "sopa_cartaz:eu", _("hoje eu vou dormir cedo"))
            favor_guto "(mensagem) blz, a gente se vira. Quinta tem sopa, hein"
            $ papo_guardar("favor_guto", "sopa_cartaz:2")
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
        favor_guto "Oi! Foi o [NOME_NPC_ROOMMATE] que te chamou, né? Eu sou o Guto. Eu faço a sopa de quinta aqui na cozinha, pra quem aparecer."
    "{i}O cartaz está aberto em cima da pia. Tem flores grandes, folhas tortas e o horário da sopa.{/i}"
    show favor_guto explicando at planos_pessoa(1130, 1190, 0.76)
    favor_guto "Sabe aquele desenho que você prendeu na geladeira? Eu pedi pra IA fazer umas flores iguais. Era uma homenagem."
    menu (tipo="conversa"):
        favor_guto "Pode falar. O que você achou?"
        "Está bonito. E essa folha torta é da Joice.":
            show favor_guto reacao at planos_pessoa(1130, 1190, 0.76)
        "Você perguntou para a Joice antes?":
            show favor_guto reacao at planos_pessoa(1130, 1190, 0.76)
            favor_guto "Não perguntei pra ninguém. Perguntei pra máquina."
    if cartaz_ja_se_conhecem:
        favor_guto "É da Joice? Eu conheço a Joice e nem percebi! Pior ainda."
    elif favor_historia_valor("conta_sopa", "convite_joice") == "vago":
        favor_guto "Joice? Aquela do ‘é urgente’, que tava indo pra aula? Eu achei que o desenho tinha vindo com o ímã!"
    else:
        favor_guto "Joice? O desenho tem dona? Eu achei que tinha vindo com o ímã!"
    "{i}Você conta que ela desenhou aquilo para você, numa folha de caderno.{/i}"
    $ cam25_foco(0.60, 0.34, 1.14, t=2.0)
    favor_guto "Então eu copiei a flor de alguém e nem sabia. Não vou pendurar isso sem falar com ela."
    show favor_guto neutral at planos_pessoa(1130, 1190, 0.76)
    menu (tipo="conversa"):
        favor_guto "Você me ajuda? Eu não sei nem como começar."
        "Chamar Joice para ver o cartaz de perto":
            $ cartaz_foto = False
            "{i}Você escreve que o [NOME_FAVOR_GUTO] fez um cartaz e que uma das folhas é igual à do desenho dela.{/i}"
            $ papo_responder("joice", "joice_cartaz:eu", _("o Guto fez um cartaz pra sopa e tem uma folha tortinha igual à do seu desenho. Vem aqui na cozinha ver de perto?"))
        "Mandar uma foto e deixar que ela decida se vem":
            $ cartaz_foto = True
            "{i}Você manda a foto do cartaz, sem explicar. Os três pontinhos aparecem, somem e aparecem de novo.{/i}"
            $ papo_responder("joice", "joice_cartaz:foto", _("📷 O cartaz da sopa aberto em cima da pia, com flores grandes e folhas tortas"))
    call mensagem_recebida_entrada("joice") from _cartaz_sopa_mensagem_joice_chega
    show joice portrait at retrato_remoto
    with dissolve
    # Quem a chamou "com urgência" para a conta da sopa ouve isso dela agora.
    if favor_historia_valor("conta_sopa", "convite_joice") != "vago":
        joice "(mensagem) ué, essa folha é minha?? Tô indo aí"
    elif cartaz_foto:
        joice "(mensagem) outro dia era urgente, hoje nem legenda tem kkk pera, essa folha é minha?? Tô indo aí"
    else:
        joice "(mensagem) olha, dessa vez vc explicou kkk pera, essa folha é minha?? Tô indo aí"
    $ papo_guardar("joice", "joice_cartaz")
    hide joice
    with dissolve
    favor_guto "Ela botou dois pontos de interrogação. Isso é bom?"

    hide favor_guto
    with dissolve

    # Joice chega porque quem joga chamou.
    $ cam25_sai(0)
    show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
    show joice casa_neutral at planos_pessoa(640, 1190, 0.76)
    with corte_de_plano
    $ cam25_foco(0.44, 0.36, 1.08, t=2.4)
    if cartaz_ja_se_conhecem:
        joice "Oi, gente! Vim de chinelo e sem pão. Cadê a folha?"
    else:
        menu (tipo="conversa"):
            joice "Oi! Vim de chinelo mesmo. Cadê a folha?"
            "Joice, esse é o Guto. O cartaz é dele.":
                favor_guto "Prazer! Eu fiz o cartaz, mas pelo visto a folha eu peguei de você."
            "Guto, essa é a Joice. A folha é dela.":
                favor_guto "Prazer, Joice. Então era com você que eu tinha que ter falado."
    $ guto_joice_apresentados = True
    $ cam25_foco(0.36, 0.34, 1.14, t=2.0)
    joice "Tá bonito, Guto. E é a minha folha torta mesmo, ó."
    joice "Sabe por que ela é torta? Porque eu erro essa curva. Faz anos que eu tento acertar."
    joice "Só não tem o meu nome. Pera, eu nem quero meu nome em tudo. Mas dava pra perguntar, né? Tinha gente aqui que sabia onde me achar."
    show favor_guto reacao at planos_pessoa(1310, 1190, 0.76)
    $ cam25_foco(0.64, 0.34, 1.14, t=2.0)
    favor_guto "Eu dei o seu desenho pra IA copiar. Era pra ser surpresa. Eu podia ter perguntado."
    favor_guto "Então esse eu não penduro. Desculpa, Joice."
    $ cam25_sai()
    favor_guto "E você? Se o desenho fosse seu, o que você ia querer?"
    menu (tipo="conversa"):
        "Os dois esperam a sua resposta."
        "Que me perguntassem antes":
            joice "É. Uma mensagem já bastava. Eu ia dizer que sim e ainda ia mandar foto."
            show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
            favor_guto "Então eu tô perguntando agora. Pode?"
        "Com o meu nome no canto, eu já ficaria feliz":
            show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
            favor_guto "Isso eu resolvo já. Cadê a caneta?"
            joice "Calma. O nome ajuda, mas essa flor aí não fui eu que fiz."
    joice "Vamos fazer outro, com tesoura e papel. E pode ficar torto. Você cola?"
    show favor_guto explicando at planos_pessoa(1310, 1190, 0.76)
    favor_guto "Eu escrevo. Minha letra é feia, mas dá pra ler."
    if cartaz_ajuda:
        call cartaz_sopa_ajuda from _cartaz_sopa_ajuda
    else:
        favor_guto "Hoje é só a gente mesmo. Se eu cortar torto demais, me avisa antes da cola."
    hide joice
    hide favor_guto
    hide npc_roommate
    hide favor_lia
    if cartaz_ajuda:
        with g2_entra
    $ cg_mostrar("_".join(["j11"] + cartaz_ajuda))
    if cartaz_ajuda == ["rafa", "lia"]:
        "{i}Vocês espalham papel colorido pela mesa. Guto corta com a língua para fora, [NOME_NPC_ROOMMATE] ataca o papel verde, Lia dobra os caules, e Joice empurra a cola para o seu lado.{/i}"
    elif cartaz_ajuda == ["rafa"]:
        "{i}Vocês espalham papel colorido pela mesa. Guto corta com a língua para fora, [NOME_NPC_ROOMMATE] ataca o papel verde, e Joice empurra a cola para o seu lado.{/i}"
    elif cartaz_ajuda == ["lia"]:
        "{i}Vocês espalham papel colorido pela mesa. Guto corta com a língua para fora, Lia dobra um caule de papel verde, e Joice empurra a cola para o seu lado.{/i}"
    else:
        "{i}Vocês espalham papel colorido pela mesa. Guto corta com a língua para fora, e Joice empurra a cola para o seu lado.{/i}"
    joice "A cola fica com você. E isso aí, Guto, era pra ser o quê?"
    favor_guto "Uma pétala. Faz de conta."
    if "rafa" in cartaz_ajuda:
        npc_roommate "Faz muito de conta, hein."
    if "lia" in cartaz_ajuda:
        favor_lia "Cola o caule por baixo da flor, tá? Por cima, vira cerca."
    if len(cartaz_ajuda) == 2:
        npc_roommate "O caule da Lia saiu retinho! A minha folha você cola meio escondida."
    $ cg_retirar(animar=False)
    call minijogo("cartaz") from _cartaz_sopa_minijogo
    scene bg favor_republica_cozinha_noite
    if "rafa" in cartaz_ajuda:
        show npc_roommate neutral at planos_pessoa(980, 960, 0.60)
    if "lia" in cartaz_ajuda:
        show favor_lia neutral at planos_pessoa(1640, 960, 0.58)
    show joice casa_neutral at planos_pessoa(640, 1190, 0.76)
    show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)
    with corte_de_plano
    if cartaz_sopa_pronto:
        joice "Ficou meio torto, e eu gostei assim."
        favor_guto "E olha ali no canto, dessa vez tem o nome de quem fez: o da Joice e o meu!"
    else:
        "{i}Guto cola o que falta, e você prende o cartaz na porta do armário. No canto de baixo, com duas letras diferentes, está escrito: Joice e Guto.{/i}"
    if "rafa" in cartaz_ajuda:
        npc_roommate "Meu nome não precisa, não. Eu só cortei, quem fez foram vocês."
    if "lia" in cartaz_ajuda:
        favor_lia "O meu não precisa. Eu só dobrei uns caules, e já vou voltar pro meu livro."
    favor_guto "Da próxima vez eu pergunto antes. Mesmo se for surpresa."
    joice "Aí deixa de ser surpresa."
    favor_guto "É, essa parte eu ainda não resolvi. E obrigado pela ajuda! Sozinho eu tinha pendurado."
    if cartaz_ajuda == ["rafa", "lia"]:
        "{i}[NOME_NPC_ROOMMATE] e Lia juntam os retalhos, Guto lava as tesouras. Você acompanha [NOME_JOICE] até o portão.{/i}"
    elif cartaz_ajuda == ["rafa"]:
        "{i}[NOME_NPC_ROOMMATE] junta os retalhos, Guto lava as tesouras. Você acompanha [NOME_JOICE] até o portão.{/i}"
    elif cartaz_ajuda == ["lia"]:
        "{i}Lia junta os retalhos, Guto lava a tesoura. Você acompanha [NOME_JOICE] até o portão.{/i}"
    else:
        "{i}Guto lava a tesoura. Você acompanha [NOME_JOICE] até o portão.{/i}"
    hide joice
    hide favor_guto
    hide npc_roommate
    hide favor_lia
    scene black
    with dissolve
    return


# Rafa e Lia chegam com a conversa sobre o desenho já resolvida e só ajudam com o papel.
label cartaz_sopa_ajuda:
    $ cam25_sai(0)
    if "rafa" in cartaz_ajuda:
        show npc_roommate neutral at planos_pessoa(980, 960, 0.60)
        with g2_entra
        if cartaz_conhece_guto:
            npc_roommate "Hoje não tem planilha, né? Então eu ajudo."
            favor_guto "Só papel. Aqui você pode escrever ‘reais’ à vontade."
        else:
            npc_roommate "Sabe quando eu falei que o outro tava bom? Retiro metade. Me dá essa tesoura."
        "{i}[NOME_NPC_ROOMMATE] puxa a terceira cadeira e pega a outra tesoura.{/i}"
    if "lia" in cartaz_ajuda:
        show favor_lia neutral at planos_pessoa(1640, 960, 0.58)
        with g2_entra
        favor_lia "Barulho de tesoura a essa hora? É comida ou é papel?"
        favor_guto "É papel. Hoje ninguém cozinha."
        if favor_historia_valor("jantar", "tarefa") == "lavar":
            favor_lia "Então eu fico. No jantar você lavou a louça e eu comi sentada. Hoje eu faço os caules."
        else:
            favor_lia "Então eu fico. No jantar você pôs a mesa e eu comi sentada. Hoje eu faço os caules."
        call sopa_apresenta_lia from _cartaz_sopa_apresenta_lia
    return


# Devolve True se o jogador vai até a cozinha.
label cartaz_sopa_convite_rafa:
    call mensagem_recebida_entrada("npc_roommate") from _cartaz_sopa_mensagem_rafa
    show npc_roommate portrait at retrato_remoto
    with dissolve
    npc_roommate "(mensagem) ei, desce na cozinha. O Guto, aquele q faz a sopa de quinta, quer opinião num cartaz"
    $ papo_guardar("npc_roommate", "chega:rafa_cartaz")
    npc_roommate "(mensagem) eu disse q tava bom e ele não acreditou 😂"
    $ papo_guardar("npc_roommate", "rafa_cartaz:2")
    menu (tipo="conversa"):
        "Ir até a cozinha ver o cartaz":
            $ papo_responder("npc_roommate", "rafa_cartaz:eu", _("tô descendo"))
            hide npc_roommate
            return True
        "Responder que hoje você vai dormir cedo":
            $ papo_responder("npc_roommate", "rafa_cartaz:eu", _("hoje eu vou dormir cedo"))
            npc_roommate "(mensagem) blz, então ele vai ter q acreditar em mim"
            $ papo_guardar("npc_roommate", "rafa_cartaz:3")
            hide npc_roommate
            scene black
            with dissolve
            return False
