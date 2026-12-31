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
    $ renpy.dynamic("ld_quem", "ld_coisa")
    call ladeira_chegada from _ladeira_chegada_passeio
    python:
        for ld_coisa in ladeira_observacoes():
            if ld_coisa == LADEIRA_COISAS["manha"][0]:
                rw_audio_gesto("trinco")
            elif ld_coisa == LADEIRA_COISAS["tarde"][2]:
                rw_audio_gesto("domino_mesa")
            renpy.say(None, "{i}" + __(ld_coisa) + "{/i}")
    $ ld_quem = ladeira_visitante()
    if ld_quem:
        call expression "ladeira_encontro_" + ld_quem from _ladeira_encontro
        $ renpy.hide(ld_quem)
        $ ladeira_encontrar(ld_quem)
        $ favor_cena_limpar()
    elif ladeira_pombo_pode():
        call ladeira_pingo_no_pombo from _ladeira_pingo_no_pombo
        $ ladeira_pombo_falado = True
        $ favor_cena_limpar()
    else:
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
    with g2_entra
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
    with g2_entra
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
    with g2_entra
    "{i}Quem está no balcão, com um salgado em cada mão, é o [NOME_NPC_ROOMMATE].{/i}"
    npc_roommate "Ih. Me pegaram."
    npc_roommate "Dez minutos a pé, e é mais barato que lá embaixo. Não espalha lá em casa, senão vira fila."
    menu (tipo="conversa"):
        "Não conto pra ninguém":
            npc_roommate "Boa. Come esse aqui, que agora tu é cúmplice."
        "Só se você levar um saco pra casa":
            npc_roommate "Um saco inteiro? Aí não é segredo, é entrega."
    return

label ladeira_encontro_st_npc_rayane:
    $ ladeira_corte("ladeira_balcao")
    $ renpy.show(npc_sprite("st_npc_rayane", "neutral"), at_list=[LADEIRA_BALCAO])
    with g2_entra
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
    $ renpy.dynamic(foto_restricao="pedido")
    $ ladeira_corte("ladeira_escada")
    call favor_robo_turno from _ladeira_robo_turno
    show samuel locutor at ROBO_SAMUEL
    samuel "Olha quem tá aí! Hoje o robô não trabalha?"
    menu (tipo="conversa"):
        "O Pingo fez dez pontos no jogo do pombo.":
            show samuel thinking at ROBO_SAMUEL
            samuel "Ahn? De pata? Vale jogar de pata?"
            yasmin "Vale, ué! Ele só tem pata."
            if jogos.recorde("pombo") < 10:
                show samuel rindo at ROBO_SAMUEL
                samuel "E tu fez quanto? Peraí… Hahaha! Tu perdeu pro Pingo?"
            else:
                samuel "Ih, vou contar pra ele! Ele vai querer revanche."
        "Hoje eu só tô de passagem":
            favor_aline "Passa aí. O xis tá sempre no mesmo lugar."
    return
