# O largo da Rua da Ladeira em dia comum: duas coisas que acontecem na hora, a birosca aberta e, uma vez por
# semana, alguém do elenco que subiu por um motivo seu. Vale com ou sem o favor da Yasmin.

# Quem ainda não conhece a pessoa vê só o que dá para ver dela.
define ladeira_edson = Character("ladeira_nome('co_solicitante')", dynamic=True, color=COR_CO_SOLICITANTE)
define ladeira_ademar = Character("ladeira_nome('favor_ademar')", dynamic=True, color="#E5C07B")
define ladeira_rayane = Character("ladeira_nome('st_npc_rayane')", dynamic=True, color="#FFB870")

define LADEIRA_BALCAO = planos_pessoa(1180, 1130, 0.55)

# Enquanto o plano fala sozinho. É modal para os avisos (favor, conquista, jogo salvo) esperarem, como nas outras
# chegadas; por isso também fica aberta na troca de plano. O toque segue, e sem tempo marcado só ele segue.
screen ladeira_camera(tempo=None):
    modal True
    if tempo:
        timer tempo action Return()
    key "dismiss" action Return()

label ladeira_olhar(tempo=None):
    if not renpy.is_skipping():
        call screen ladeira_camera(tempo)
        show screen ladeira_camera
    return

# Da primeira vez, a câmera começa na pipa, desce pelo morro e assenta no largo. O toque pula a descida.
label ladeira_chegada(giz=None):
    if ladeira_chegou:
        $ ladeira_corte("favor_ladeira_largo", (0.50, 0.46, 1.05), giz=giz)
        $ cam25_sai(1.6)
        return
    $ ladeira_chegou = True
    $ ar_recomeca()
    window hide
    show screen ladeira_camera
    $ ladeira_corte("favor_ladeira_largo", (0.63, 0.37, 1.35), giz=giz)
    if jl_movimento():
        call ladeira_olhar(0.6) from _ladeira_olhar_pipa
        $ cam25_sai(3.0)
        call ladeira_olhar(2.6) from _ladeira_olhar_largo
    hide screen ladeira_camera
    $ lugar_titulo_chegar("ladeira")
    window auto
    return

label cidade_visita_favor_ladeira_largo:
    $ renpy.dynamic("ld_quem", "ld_coisa", "ld_coisas")
    call ladeira_chegada from _ladeira_chegada_passeio
    # Uma instrução para cada fala: voltar, salvar e o celular valem no meio das duas.
    $ ld_coisas = ladeira_observacoes()
    while ld_coisas:
        $ ld_coisa, ld_coisas = ld_coisas[0], ld_coisas[1:]
        if ld_coisa == LADEIRA_COISAS["manha"][0]:
            $ rw_audio_gesto("trinco")
        elif ld_coisa == LADEIRA_COISAS["tarde"][2]:
            $ rw_audio_gesto("domino_mesa")
        $ renpy.say(None, "{i}" + __(ld_coisa) + "{/i}")
    $ ld_quem = ladeira_visitante()
    if ld_quem:
        call expression "ladeira_encontro_" + ld_quem from _ladeira_encontro
        $ renpy.hide(ld_quem)
        $ ladeira_encontrar(ld_quem)
        $ favor_cena_limpar()
    if ladeira_pombo_pode() or (ladeira_proxima_volta() and ladeira_com_aline()):
        call ladeira_pingo_no_pombo from _ladeira_pingo_no_pombo
        $ favor_cena_limpar()
    elif not ld_quem:
        call ladeira_birosca from _ladeira_birosca
    $ cam25_corta()
    return

label ladeira_birosca:
    menu (tipo="conversa"):
        "Pedir um guaraná no balcão":
            $ ladeira_foco(0.70, 0.62, 1.45, t=1.6)
            "{i}“Copo ou canudo?” Você pede copo. Vem um copo de geleia, gelado.{/i}"
        "Sentar um pouco na mureta":
            "{i}Quem passa cumprimenta e segue. Na terceira vez, você já cumprimenta antes.{/i}"
    return


# ---------------- quem passa por lá ----------------

label ladeira_encontro_co_solicitante:
    $ ladeira_corte("ladeira_balcao")
    show co_solicitante thinking at LADEIRA_BALCAO
    with dissolve
    "{i}Uma pessoa anda pelo largo de braço erguido, com o celular na mão e uma marmita na outra.{/i}"
    ladeira_edson "Aqui pega? Não pega. Ali pega? Então é ali que eu almoço."
    menu (tipo="conversa"):
        "Perto da escada costuma pegar melhor?":
            show co_solicitante neutral at LADEIRA_BALCAO
            ladeira_edson "No terceiro degrau. No quarto já some. Eu fiz o levantamento."
        "E se ninguém ligar?":
            show co_solicitante neutral at LADEIRA_BALCAO
            ladeira_edson "Aí eu almoço quente, pela primeira vez no ano."
    return

label ladeira_encontro_favor_ademar:
    $ ladeira_corte("ladeira_balcao")
    show favor_ademar neutral at LADEIRA_BALCAO
    with dissolve
    "{i}Debaixo do toldo, um senhor assiste ao dominó em pé, com as mãos para trás.{/i}"
    ladeira_ademar "Eu tô esperando a vez. Ele disse que sai quando perder."
    ladeira_ademar "Eu devia ter perguntado quando foi a última vez."
    menu (tipo="conversa"):
        "Faz tempo que o senhor tá esperando?":
            ladeira_ademar "Cheguei com sol na mesa. Agora o sol tá no poste."
        "Quer jogar uma comigo?":
            ladeira_ademar "Eu quero. Mas as pedras tão todas com ele."
    return

label ladeira_encontro_npc_roommate:
    $ ladeira_corte("ladeira_balcao")
    show npc_roommate retorno at LADEIRA_BALCAO
    with dissolve
    "{i}Quem está no balcão, com um salgado em cada mão, é o [NOME_NPC_ROOMMATE].{/i}"
    npc_roommate "Ih! Me pegaram!" id ladeira_encontro_npc_roommate_9ae36436
    npc_roommate "Dez minutos a pé, e é mais barato que lá embaixo. Não espalha lá em casa, senão vira fila."
    menu (tipo="conversa"):
        "Não conto pra ninguém":
            npc_roommate "Boa. Come esse aqui, que agora tu é cúmplice."
        "Só se você levar um saco pra casa":
            npc_roommate "Um saco inteiro? Aí não é segredo, é entrega."
    return

label ladeira_encontro_st_npc_rayane:
    $ ladeira_corte("ladeira_balcao")
    $ config.show(npc_sprite("st_npc_rayane", "neutral"), at_list=[LADEIRA_BALCAO])
    with dissolve
    "{i}Uma bicicleta está encostada no muro. A dona dela bebe água direto da garrafa, sem pressa.{/i}"
    ladeira_rayane "Subi sem parar até aqui. Agora eu paro o quanto eu quiser."
    menu (tipo="conversa"):
        "Sem parar nem na curva?":
            ladeira_rayane "Na curva eu quase parei. Aí passou uma senhora de sacola, mais rápida que eu."
        "E pra descer?":
            ladeira_rayane "Pra descer? Primeiro eu vou testar esse freio."
    return


# ---------------- o Pingo no jogo do pombo ----------------

label ladeira_pingo_no_pombo:
    $ renpy.dynamic(foto_restricao="pedido", ld_volta=ladeira_proxima_volta(), ld_contou=False, ld_aceitou=False)
    $ ladeira_corte("ladeira_escada", giz="inteiro")
    call favor_robo_turno from _ladeira_robo_turno
    if ladeira_pombo_pode():
        show samuel locutor at ROBO_SAMUEL
        samuel "Olha quem tá aí! Hoje o robô não trabalha?"
        menu (tipo="conversa"):
            "O Pingo fez dez pontos no jogo do pombo.":
                $ ld_contou = True
            "Vim brincar. Cadê as tampinhas?" if ld_volta:
                $ ld_aceitou = True
            "Hoje eu só tô de passagem.":
                pass
        $ ladeira_pombo_falado = True
        if ld_contou:
            show samuel thinking at ROBO_SAMUEL
            samuel "Ahn? De pata? Vale jogar de pata?"
            show yasmin teimando at ROBO_YASMIN_LADO
            yasmin "Vale, ué! Ele ia jogar com o quê se ele só tem pata?" id ladeira_pingo_no_pombo_e7423ee2
            if jogos.recorde("pombo") < 10:
                show samuel rindo at ROBO_SAMUEL
                samuel "E tu fez quanto? Peraí… Hahaha! Tu perdeu pro Pingo?"
            else:
                samuel "Ih, vou contar pra ele! Ele vai querer revanche."
        elif not ld_aceitou:
            favor_aline "Pode passar por aqui, ó. O xis tá sempre no mesmo lugar." id ladeira_pingo_no_pombo_4bebfd08
            return
    if not ld_volta:
        return
    if not ld_aceitou:
        "{i}Aline prende a folha com o pé.{/i}"
        menu (tipo="conversa"):
            favor_aline "Quer brincar? Vai lá, vai! Daqui essa folha não voa." id ladeira_pingo_no_pombo_0254e268
            "Vou brincar! Como é que faz?":
                pass
            "Hoje eu só vim dar uma volta.":
                favor_aline "Tá bom. Dá licença só um pouquinho que eu vou trocar de pé."
                return
    $ renpy.dynamic(ld_vez={"volta": ld_volta, "semana": im_semana_atual})
    call expression "ladeira_volta_" + str(ld_volta) from _ladeira_brincar
    if _return == "parar":
        jump ladeira_despedida
    if not ld_contou:
        call ladeira_desafio from _ladeira_desafiar
    $ favor_escolher("robo", "voltas_largo", _fe("robo", "voltas_largo", []) + [ld_vez])
    return

label ladeira_volta_1:
    show yasmin giz at ROBO_YASMIN_LADO
    yasmin "Acabou o papel. Aline, eu posso escrever atrás da tua lista?"
    favor_aline "Na lista de presença? Nem pensar."
    show samuel tampinha at ROBO_SAMUEL
    samuel "Faz que nem no robô, ué! Bota um três aí, ó, do lado da palma!" id ladeira_volta_1_db35c976
    call ladeira_pular() from _ladeira_primeiro_pulo
    if _return == "parar":
        return "parar"
    "{i}PULA • BATE PALMA ×3. Você pula uma vez e bate três palmas.{/i}"
    show yasmin positive at ROBO_YASMIN_LADO
    yasmin "Hahaha! Cadê os outros dois pulos?"
    samuel "Um pulo só tá ótimo. Eu já tô cansado."
    show yasmin apontando at ROBO_YASMIN_LADO
    yasmin "Peraí, o três é pra isso aqui tudo, ó."
    $ rw_audio_gesto("giz_chao")
    "{i}Yasmin cerca PULA e BATE PALMA juntos. Escreve 3 VEZES.{/i}"
    show samuel discutindo at ROBO_SAMUEL
    samuel "De novo! Mas conta pra mim, tá? É que na segunda palma eu já me perco!" id ladeira_volta_1_7fdf810d
    call screen ladeira_chao("conta")
    if _return == "parar":
        return "parar"
    $ ld_vez["conta"] = _return
    call ladeira_pular(ld_vez["conta"]) from _ladeira_tres_pulos
    if _return == "parar":
        return "parar"
    if ld_vez["conta"] == "tampas":
        "{i}A cada pulo e palma, você vira uma das três tampinhas.{/i}"
        show samuel rindo at ROBO_SAMUEL
        samuel "Peraí, essa aqui já tava virada… Mentira, tava não."
    else:
        "{i}Você pula, bate palma e risca uma bolinha. Três vezes.{/i}"
        samuel "Acabou! Me dá o giz, me dá, que eu vou fazer mais três."
    yasmin "Agora é tu, Samuca! Pula alto, hein!"
    "{i}Três palmas bem altas. O tênis mal sai do chão.{/i}"
    return

label ladeira_pular(conta=None):
    $ renpy.dynamic(ld_passo=0)
    while ld_passo < (9 if conta else 4):
        call screen ladeira_chao("pulo", conta, ld_passo)
        if _return == "parar":
            return "parar"
        if conta and ld_passo % 3 == 2:
            if conta == "bolas":
                $ rw_audio_gesto("giz_chao")
            else:
                $ rw_audio_sfx("tapa_lata")
        $ ld_passo += 1
    return

label ladeira_volta_2:
    show samuel tampinha at ROBO_SAMUEL
    if ladeira_lembranca(1)["conta"] == "tampas":
        "{i}A cada chute, Samuel vira uma das três tampinhas.{/i}"
    else:
        "{i}A cada chute, Samuel risca uma das três bolinhas.{/i}"
    samuel "Um, dois… falta um! Viu? Agora eu não me perco."
    show samuel locutor at ROBO_SAMUEL
    samuel "Último chute da Yasmin… é goool!"
    show yasmin apontando at ROBO_YASMIN_LADO
    yasmin "Espera, não risca ainda! Deixa eu ver de pertinho!" id ladeira_volta_2_29de3790
    $ ladeira_corte("ladeira_rente", cair=True)
    "{i}Samuel já risca o terceiro ponto. Metade da tampa ficou de fora.{/i}"
    samuel "Pô, eu te dei o gol e tu tá reclamando?"
    yasmin "É que daqui a pouco é tu que vai chutar, né?"
    samuel "E aí, valeu ou não valeu?"
    call screen ladeira_chao("gol")
    if _return == "parar":
        return "parar"
    $ ld_vez["gol"] = _return
    $ rw_audio_gesto("giz_chao")
    if ld_vez["gol"] == "toca":
        "{i}Você engrossa a linha. Yasmin escreve ENCOSTOU, VALE. Fica 3.{/i}"
        yasmin "Tá! Mas tira esse pezão daí que eu vou treinar. Hahaha!"
    else:
        "{i}Você apaga um risco. Yasmin escreve SÓ SE ENTRAR TODA. Fica 2.{/i}"
        samuel "Ih, voltou pra dois… Pô, eu já tinha gritado!"
    $ ladeira_corte("ladeira_escada", giz="inteiro")
    call favor_robo_turno from _ladeira_placar
    show samuel thinking at ROBO_SAMUEL
    samuel "E se eu fizer um jogo que nem o Frescobol? Aí a bola cai, pum! Apaga tudo?" id ladeira_volta_2_29ed0ab9
    call screen ladeira_chao("placar", ld_vez["gol"])
    if _return == "parar":
        return "parar"
    $ ld_vez["placar"] = _return
    if ld_vez["placar"] == "pontos":
        samuel "Ufa, ainda bem! Já pensou? Perder tudo, tudo, só por causa de uma bolinha!" id ladeira_volta_2_d8922dc6
        "{i}Você solta a bola de papel. Samuel cobre os pontos com as mãos.{/i}"
    else:
        show yasmin giz at ROBO_YASMIN_LADO
        yasmin "Vou escrever “seguidas” bem aqui… Ô, Samuca, tira esse cotovelo! É bem aí que eu tô escrevendo!" id ladeira_volta_2_b56b5dd0
        "{i}SEGUIDAS mal cabe. Você solta a bola. Só essa linha volta a zero.{/i}"
    return

label ladeira_volta_3:
    show samuel tampinha at ROBO_SAMUEL
    if ladeira_lembranca(2)["gol"] == "toca":
        "{i}Raspou na linha grossa. Samuel comemora.{/i}"
        samuel "Encostou, vale! Ó, foi tu que escreveu, Yasmin!" id ladeira_volta_3_06650734
    else:
        "{i}Na risca. Samuel apaga o ponto.{/i}"
        samuel "Pô… tem que entrar toda, né? Eu sei, eu sei, tá escrito aí." id ladeira_volta_3_6279cbda
    if ladeira_lembranca(2)["placar"] == "pontos":
        "{i}Duas mãos marcadas em volta do placar.{/i}"
        samuel "Ninguém encosta nos meus pontos!"
    else:
        "{i}A bola cai. SEGUIDAS zera.{/i}"
        samuel "Zerou de novo? Eu tava com sete!"
    show yasmin apontando at ROBO_YASMIN_LADO
    yasmin "Quer ir com o um? É que o Samuca só quer jogar com o dois." id ladeira_volta_3_57652398
    samuel "O dois é mais rápido."
    yasmin "Ué, era o um até tu trocar os números."
    $ rw_audio_sfx("tapa_lata")
    "{i}Dois petelecos. Mesma casa. Toc!{/i}"
    show samuel rindo at ROBO_SAMUEL
    samuel "Hahaha! Bateu! De novo, de novo!"
    show yasmin thinking at ROBO_YASMIN_LADO
    yasmin "Pera, se for junto vai bater de novo."
    call screen ladeira_chao("pista")
    if _return == "parar":
        return "parar"
    $ ld_vez["pista"] = _return
    if ld_vez["pista"] == "recuo":
        "{i}O um encosta. O dois passa.{/i}"
        show samuel locutor at ROBO_SAMUEL
        samuel "Licença, licença, tá passando o expresso número dois!"
        yasmin "Peraí, vou fazer uma setinha aqui, ó! Senão depois eu esqueço onde é a vaga." id ladeira_volta_3_adb36c23
    else:
        "{i}Em duas faixas, passam raspando.{/i}"
        yasmin "Hummm… cabe meu dedo aí? Ih, não coube! Faz mais larguinha, vai!" id ladeira_volta_3_02461b68
        samuel "Pronto, ó! Agora passa até a mão da Aline! Aline, bota a mão aqui! Bota, bota!" id ladeira_volta_3_20ad8862
    show yasmin giz at ROBO_YASMIN_LADO
    yasmin "E no jogo do pombo? Como é que ele sabe que a água pegou nele?" id ladeira_volta_3_c83015f4
    call screen ladeira_chao("pombo")
    if _return == "parar":
        return "parar"
    $ ld_vez["pombo"] = _return
    if ld_vez["pombo"] == "tirar":
        yasmin "Então deixa eu ser a água. Xô!"
        "{i}Yasmin encosta o giz no pombo. Samuel tira a tampa.{/i}"
    else:
        samuel "Passou raspando no bico. Valeu?"
        "{i}Gota dentro do retângulo. Samuel tira a tampa.{/i}"
        yasmin "Aaah, pega até aqui do ladinho!"
    return

label ladeira_volta_4:
    show yasmin giz at ROBO_YASMIN_LADO
    "{i}CORRE, TAMPA! O nome ocupa metade do chão.{/i}"
    if ladeira_lembranca(3):
        if ladeira_lembranca(3)["pista"] == "recuo":
            "{i}Na pista, a vaga com a seta da Yasmin.{/i}"
        else:
            "{i}Agora cabe uma mão inteira em cada faixa.{/i}"
        yasmin "Ó, pode vir os dois! Ninguém bate mais! A gente já jogou um monte de vezes!" id ladeira_volta_4_e59c31d7
        if ladeira_lembranca(3)["pombo"] == "tirar":
            "{i}Num canto, um pombo voando e a marca da tampa.{/i}"
        else:
            "{i}O pombo no canto da folha ainda tem a caixinha de giz.{/i}"
    favor_aline "Tem mais uma menina aqui querendo jogar. Posso dar a folha pra ela?" id ladeira_volta_4_2cf69d8f
    show yasmin teimando at ROBO_YASMIN_LADO
    yasmin "Pode! Mas ela que tem que ler, hein! Samuca… não vai falar como é, tá?" id ladeira_volta_4_364f7e44
    show samuel discutindo at ROBO_SAMUEL
    samuel "Eu nem abri a boca."
    "{i}Na estrela, uma menina lê TROCA. Te dá a tampinha dela e pega a sua.{/i}"
    show yasmin thinking at ROBO_YASMIN_LADO
    yasmin "Ué, cadê a tua?"
    show samuel rindo at ROBO_SAMUEL
    samuel "Hahaha! Ela levou a tua!"
    yasmin "Nãão, era pra trocar de lugar! Ué… mas ficou bom."
    call screen ladeira_chao("troca")
    if _return == "parar":
        return "parar"
    $ ld_vez["troca"] = _return
    $ rw_audio_gesto("giz_chao")
    if ld_vez["troca"] == "peças":
        "{i}TROQUEM AS TAMPINHAS. Ela lê e vocês destrocam.{/i}"
        samuel "E lá vai a minha favorita… Pô, me empresta essa depois?"
        yasmin "Ué, mas a tua favorita não era a outra? Tu muda toda hora, Samuca!" id ladeira_volta_4_8dfdff42
    else:
        "{i}TROQUEM DE LUGAR. Vocês levantam. As tampas ficam.{/i}"
        yasmin "Senta aqui, ó. Ainda tá quentinho."
        samuel "Ih, agora eu vou narrar lá do outro lado."
    favor_aline "Posso soltar a folha?"
    "{i}A menina prende a folha com o próprio tênis.{/i}"
    show yasmin positive at ROBO_YASMIN_LADO
    yasmin "Deixa eu ir uma vez? Eu ainda nem joguei!"
    return

label ladeira_desafio:
    $ renpy.dynamic("ld_jogo", "pontos", "antes")
    if ld_volta in (1, 3):
        show samuel locutor at ROBO_SAMUEL
        samuel "Ei, tu joga no celular, né? Fala um jogo aí, qualquer um, que eu te desafio!" id ladeira_desafio_57768137
    else:
        show yasmin apontando at ROBO_YASMIN_LADO
        yasmin "Agora quem desafia sou eu! Hummm… fala aí, qual que vai ser?" id ladeira_desafio_976afa2b
    menu (tipo="conversa"):
        "Vale alcançar ou passar da meta com o seu recorde."
        "Cabe Mais Um" if "louca" in jogos.lista():
            $ ld_jogo = "louca"
            yasmin "Aquele da louça? Hummm… quatrocentos e cinquenta! Duvido tu fazer! Du-vi-do!" id ladeira_desafio_c010b895
            menu (tipo="conversa"):
                "Vou contar meu recorde.":
                    pass
                "Ah, hoje eu vou guardar segredo!":
                    yasmin "Tá bom. Samuca, me dá a outra tampa?"
                    return
        "Frescobol" if "frescobol" in jogos.lista():
            $ ld_jogo = "frescobol"
            samuel "Seiscentos! Tu e a tua dupla, hein! Quero ver se dá! Tá valendo!" id ladeira_desafio_7415b6a6
            menu (tipo="conversa"):
                "Vou contar meu recorde de dupla.":
                    pass
                "Dessa vez eu passo.":
                    samuel "Aaah, tá bom… Desliguei o microfone, ó. Acabou a transmissão!" id ladeira_desafio_5620d005
                    return
        "Xô, Pombo!" if "pombo" in jogos.lista():
            $ ld_jogo = "pombo"
            yasmin "O do pombo? Novecentos, então! Mas tem que falar a verdade, hein!" id ladeira_desafio_45fa0ddd
            samuel "Eu faço o pombo. Pru, pru!"
            menu (tipo="conversa"):
                "Vou contar meu recorde.":
                    pass
                "Hoje eu vou ficar só com a imitação do pombo!":
                    samuel "Pru."
                    return
        "Vou parar por aqui.":
            jump ladeira_despedida
    $ pontos = jogos.recorde(ld_jogo)
    if pontos is None:
        if ld_jogo == "louca":
            "[player_name]" "Ainda não tenho recorde."
            yasmin "Segura essa de baixo pra mim? Não mexe! Vou botar mais uma em cima!" id ladeira_desafio_061123dd
        elif ld_jogo == "frescobol":
            "[player_name]" "Ainda não tenho recorde de dupla."
            samuel "Quer ver como eu faço o barulho da raquete? Poc, poc!"
        else:
            "[player_name]" "Ainda não tenho recorde nesse."
            yasmin "Quer ser o pombo também? Aí eu fico aqui e faço xô! Xô, xô!" id ladeira_desafio_c45f635c
        return
    $ ld_vez.update(jogo=ld_jogo, pontos=pontos)
    $ antes = ladeira_melhora(ld_jogo, pontos)
    if pontos >= LADEIRA_METAS[ld_jogo]:
        if ld_jogo == "louca":
            "[player_name]" "Fiz [pontos] no Cabe Mais Um."
        elif ld_jogo == "frescobol":
            "[player_name]" "O melhor que a gente conseguiu foi [pontos] pontos."
        else:
            "[player_name]" "No do pombo eu já fiz [pontos] pontos!"
    else:
        if ld_jogo == "louca":
            "[player_name]" "Meu melhor foi [pontos]."
        elif ld_jogo == "frescobol":
            "[player_name]" "O máximo que a gente fez foi [pontos]."
        else:
            "[player_name]" "Meu recorde é [pontos]."
    if antes is not None:
        show samuel thinking at ROBO_SAMUEL
        samuel "Peraí, da outra vez era [antes]! Tu treinou escondido!"
    if pontos >= LADEIRA_METAS[ld_jogo]:
        if ld_jogo == "louca":
            yasmin "Aaah, conseguiu! Empilha uma aqui pra eu ver?"
            "{i}Você põe uma tampa bem no meio da outra.{/i}"
        elif ld_jogo == "frescobol":
            samuel "E a torcida vai à loucura!"
            "{i}Aline e Yasmin batem palma.{/i}"
        else:
            samuel "Ih, perdi!"
            yasmin "Hahaha! Faz de novo, Samuca!"
    elif ld_jogo == "louca":
        yasmin "Hahaha! A minha vó empilha mais que isso!"
    elif ld_jogo == "frescobol":
        samuel "Pô, já tava com a mão pra cima pra comemorar."
    else:
        samuel "Então esse pedacinho de pão é meu. Pru!"
    return

label ladeira_despedida:
    favor_aline "Até mais! Ah, deixa esse pedacinho de giz aqui comigo, por favor?" id ladeira_desafio_7858f020
    return
