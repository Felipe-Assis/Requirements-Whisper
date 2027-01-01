# "O robô sou eu": Yasmin escreve as ordens e quem joga é o robô. A sala do Pontes, o largo e o mural.
# O jogo está em scripts/mechanics/jogo_robo.rpy. Aline está em toda cena com criança.

define ROBO_YASMIN = planos_pessoa(700, 1120, 0.62)
define ROBO_ALINE_LADO = planos_pessoa(1400, 1240, 0.82)
# No pé da escada, os olhos de quem vê ficam na altura do balcão: Yasmin na frente, Samuel um passo atrás.
define ROBO_YASMIN_LADO = planos_pessoa(620, 1120, 0.54)
define ROBO_SAMUEL = planos_pessoa(1010, 1060, 0.50)
define ROBO_ALINE_LARGO = planos_pessoa(1480, 1090, 0.60)
# Na mureta da laje, de costas.
define ROBO_SAMUEL_LAJE = planos_pessoa(220, 968, 0.36)
define ROBO_YASMIN_LAJE = planos_pessoa(560, 1009, 0.39)
# Ao lado da rampa, sem cobrir a cortiça.
define ROBO_ALINE_MURAL = planos_pessoa(1500, 1130, 0.72)

label favor_historia_robo(etapa="preparar"):
    # A restrição volta ao que era em qualquer saída desta cena.
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes", foto_restricao=foto_restricao)
    if etapa != "continuidade":
        $ foto_restricao = "pedido"
    $ fh_cena_antes = favor_cena_guardar()
    $ set_available("all")
    if etapa == "preparar":
        call favor_robo_sala from _favor_robo_sala
    elif etapa == "retorno":
        call favor_robo_largo from _favor_robo_largo
    else:
        call favor_robo_mural from _favor_robo_mural
    $ fh_cena_ok = _return
    $ g3_fecha(fh_cena_antes)
    return fh_cena_ok


# ---------------- na sala do Pontes ----------------

label favor_robo_sala:
    if robo_estado and robo_estado["tira"] == "sala":
        $ favor_historia_pessoa("aline", "neutral", lugar=ROBO_ALINE_LADO)
        show yasmin neutral at ROBO_YASMIN
        yasmin "Tu voltou! Olha a fita, ninguém mexeu." id favor_robo_sala_d542c6ee
        jump favor_robo_sala_jogo
    "{i}Ainda falta fechar o quadrado de fita no chão. As cadeiras estão todas contra a parede.{/i}"
    $ favor_historia_pessoa("aline", "faixa", lugar=ALINE_FAIXA)
    $ cam25_foco(0.52, 0.38, 1.10, t=2.2)
    if "preparar" in favor_estado("voluntariado")["etapas"]:
        favor_aline "Me alcança a fita? Dessa vez é pro chão."
    else:
        favor_aline "Oi! Me alcança a fita? É pro chão, tá acabando."
    call convivencia_trocar_contato("favor_aline") from _favor_robo_contato
    $ cam25_sai(0)
    $ favor_historia_pessoa("aline", "neutral", lugar=ROBO_ALINE_LADO)
    show yasmin neutral at ROBO_YASMIN
    with corte_de_plano
    yasmin "Quer brincar de robô? Era pra ser no computador, mas tão usando!" id favor_robo_sala_761353a0
    favor_aline "Só tem um, e hoje é dia de prestação de contas." id favor_robo_sala_e43562ec
    yasmin "Aí vai ser no chão mesmo! Eu escrevo no papel: anda, vira, essas coisas. E tu vai ser o robô, tá?" id favor_robo_sala_4905584b
    $ vn_emote_mostrar("yasmin", "interrogacao")
    yasmin "Tem que pegar os lápis lá na estante e botar na mesa. Tu sabe andar que nem robô?" id favor_robo_sala_8c238aa7
    favor_aline "Você tem meia hora pra brincar com ela? Topa?" id favor_robo_sala_5a6bdbf5
    call favor_historia_convite("robo") from _favor_robo_convite
    if not _return:
        yasmin "Aaah… Aline, tu não quer ser o robô? Vai, por favor!" id favor_robo_sala_2fb68997
        favor_aline "Eu? Com esse joelho?"
        return False
    menu (tipo="conversa"):
        yasmin "Tu já fez um jogo?"
        "Fiz um aplicativo uma vez, mas ninguém chegou a usar.":
            $ favor_escolher("robo", "aplicativo", True)
            yasmin "Era de quê? De bicho?"
            menu (tipo="conversa"):
                "De lavar louça.":
                    show yasmin positive at ROBO_YASMIN
                    yasmin "Eca, louça? Eu é que não ia jogar isso!"
        "Nunca. Esse é o primeiro":
            show yasmin positive at ROBO_YASMIN
            yasmin "O meu também!"
    yasmin "Fica aqui no xis, ó, com os dois pés! A tira eu boto bem aqui na tua frente. E eu sei fazer o barulho, quer ver? Bip, bip!" id favor_robo_sala_f2210105

label favor_robo_sala_jogo:
    call robo_jogo("sala") from _favor_robo_sala_jogo
    if _return != "fim":
        $ favor_escolher("robo", "parou", im_semana_atual)
        favor_aline "Pode ir. A fita fica aí até amanhã."
        yasmin "Aline, fala pra ninguém pisar na fita, tá? É que eu quero brincar de novo!" id favor_robo_sala_jogo_779a7b1e
        return False
    $ favor_historia_pessoa("aline", "positive", lugar=ROBO_ALINE_LADO)
    show yasmin positive at ROBO_YASMIN
    $ vn_emote_mostrar("yasmin", "brilho")
    yasmin "Agora eu quero um grandão, maior que essa sala!" id favor_robo_sala_jogo_19656191
    # Quem parou aqui e gastou o dia não ouve um convite que o relógio já fechou. Não há outra semana.
    if ladeira_sem_subida() == "tempo":
        favor_aline "Hoje não dá mais tempo de subir com eles. Mas a tira fica aqui, pra quem quiser ser o robô."
        return True
    if ladeira_sem_subida() == "noite":
        favor_aline "Já escureceu, hoje não dá pra subir com eles. Mas a tira fica aqui, pra quem quiser ser o robô."
        return True
    if im_semana_atual == FAVORES_SEMANA_FINAL:
        favor_aline "Hoje eu levo o giz lá pra cima. A vó dela quer ver esse robô. Vem?"
    else:
        favor_aline "Da próxima vez eu levo o giz lá pra cima. A vó dela quer ver esse robô. Vem?"
    menu (tipo="conversa"):
        "Vou, sim":
            yasmin "Vem de tênis, tá?" id favor_robo_sala_jogo_e12ee4f3
        "Se eu conseguir, eu apareço":
            favor_aline "Combinado! E se não der, tranquilo, a gente se vê depois." id favor_robo_sala_jogo_001beaaa
    return True


# ---------------- no largo ----------------

label favor_robo_largo:
    if robo_estado and robo_estado["tira"] == "largo":
        $ ladeira_corte("ladeira_escada", giz="inteiro")
        call favor_robo_turno from _favor_robo_turno_volta
        yasmin "Aí, tu voltou! Ainda dá pra ver o xis, ó."
        jump favor_robo_largo_jogo
    call ladeira_chegada("metade") from _ladeira_chegada_robo
    "{i}Depois da curva, o largo. O quadriculado de giz ainda tá pela metade.{/i}"
    $ ladeira_corte("ladeira_escada", giz="metade")
    call favor_robo_turno from _favor_robo_turno
    show yasmin apontando at ROBO_YASMIN_LADO
    $ ladeira_foco(0.40, 0.46, 1.10, t=1.6)
    yasmin "Samuca, tu vai riscando aí pra mim? É que eu ainda tô escrevendo!" id favor_robo_largo_aa31f7c8
    show samuel discutindo at ROBO_SAMUEL
    $ rw_audio_gesto("giz_chao")
    samuel "Tô riscando desde que tu nasceu, pô!" id favor_robo_largo_b004205c
    show yasmin teimando at ROBO_YASMIN_LADO
    yasmin "Hahaha! Mentira! Tu só é mais alto, Samuca! Só isso!" id favor_robo_largo_6feded5e
    favor_aline "O [NOME_SAMUEL] mora aqui em cima. A mãe dele é a dona da birosca."
    show samuel thinking at ROBO_SAMUEL
    $ ladeira_foco(0.54, 0.46, 1.10, t=1.6)
    samuel "Tu que é o robô? Então anda aí! Dá uns dois passos aí pra eu ver!" id favor_robo_largo_773669ff
    $ vn_emote_mostrar("yasmin", "bufando")
    yasmin "Uns dois, não, Samuca! Olha aqui o que eu escrevi. É dois!" id favor_robo_largo_96df64d5
    $ ladeira_corte("ladeira_janela", aceno=True)
    "{i}Na janela azul, uma mão afasta a cortina e bate duas vezes no parapeito.{/i}"
    yasmin "Minha vó mandou começar. Já vai, vó!" id favor_robo_largo_dd86c49f
    # Rente ao chão só na largada; daqui o corte é seco para o tabuleiro.
    $ ladeira_corte("ladeira_rente", cair=True)
    "{i}Uma tampinha azul cai do bolso do [NOME_SAMUEL], gira no cimento e para. A vez é sua.{/i}"

label favor_robo_largo_jogo:
    $ renpy.dynamic("robo_saida")
    call robo_jogo("largo") from _favor_robo_largo_jogo
    $ robo_saida = _return
    if robo_saida == "pausa":
        call favor_robo_laje from _favor_robo_laje
        jump favor_robo_largo_jogo
    $ ladeira_corte("ladeira_escada", giz="inteiro")
    call favor_robo_turno from _favor_robo_turno_fim
    if robo_saida == "sai":
        $ favor_escolher("robo", "parou", im_semana_atual)
        favor_aline "Pode ir, que isso aqui vai ficar. Giz só sai com chuva!" id favor_robo_largo_jogo_e9e31e24
        samuel "Sai com bola também, pô! Quer ver?"
        return False
    samuel "Amanhã eu vou botar uma moto bem no meio, hein! Aí eu quero ver como é que tu vai fazer!" id favor_robo_largo_jogo_a24ec450
    show yasmin positive at ROBO_YASMIN_LADO
    yasmin "Então bota! Me dá um pedacinho desse papel que eu já escrevo a da moto também!" id favor_robo_largo_jogo_90fc62c2
    $ ladeira_corte("ladeira_janela", aceno=True)
    "{i}Da janela azul, a mão dá tchau. Desta vez é para você.{/i}"
    # Uma janela acende no morro enquanto o quadro abre, sem a caixa por cima das tampinhas.
    window hide
    show screen ladeira_camera
    $ ladeira_corte("favor_ladeira_largo", (0.54, 0.65, 1.14), topo=160, fim=True, giz="inteiro", ocultar=("pipa",))
    $ cam25_sai(4.0)
    call ladeira_olhar(4.4 if jl_movimento() else 1.5) from _ladeira_olhar_fim
    hide screen ladeira_camera
    window auto
    "{i}No chão ficam o xis, a amarelinha e as tampinhas.{/i}"
    $ favor_concluir("robo", "tira_passada_adiante")
    return True

# As duas crianças e a Aline no pé da escada.
label favor_robo_turno:
    show yasmin neutral at ROBO_YASMIN_LADO
    show samuel neutral at ROBO_SAMUEL
    $ favor_historia_pessoa("aline", "neutral", lugar=ROBO_ALINE_LARGO)
    with dissolve
    return


# ---------------- a laje, no meio ----------------

label favor_robo_laje:
    $ ladeira_corte("ladeira_escada", giz="inteiro")
    call favor_robo_turno from _favor_robo_turno_laje
    if contato_favor_bento:
        yasmin "O Bento já deve tá na curva. Vamos chamar o Pingo lá de cima?"
    else:
        yasmin "O Bento já deve tá na curva com o cachorro dele, o Pingo. Vamos chamar o Pingo lá de cima?"
    favor_aline "Eu subo com vocês. Vão devagar na escada, tá?" id favor_robo_laje_7bd4253c
    menu (tipo="conversa"):
        samuel "Bora? É na minha laje!"
        "Subir com eles":
            $ favor_escolher("robo", "laje", "subiu")
            call favor_robo_laje_vista from _favor_robo_laje_vista
        "Eu espero aqui embaixo":
            $ favor_escolher("robo", "laje", "ficou")
            $ ladeira_corte("ladeira_balcao")
            "{i}Os passos somem escada acima. Daqui a pouco, dois gritos juntos: “Pingo!”{/i}"
    # Bento chega do mesmo jeito para quem subiu e para quem ficou.
    $ ladeira_corte("ladeira_escada", giz="inteiro")
    # A coleira fica no mosquetão da guia que o Bento segura.
    $ g2_animal("pingo_sentado", 1131, 752, 0.185)
    $ g2_bento("guia_neutral", 1230, 775, 0.42)
    with dissolve
    if game_hour < 17:
        favor_bento "Dei uma fugida. Tenho vinte minutos e um cachorro."
    else:
        favor_bento "Quem foi que chamou? Ele me puxou a subida inteira!"
    $ ladeira_corte("ladeira_rente", (0.50, 0.44, 1.10), pingo=True)
    $ ladeira_foco(0.50, 0.54, 1.10, t=2.0)
    $ rw_audio_sfx("collar", .4)
    "{i}Pingo cheira o giz, roda e se deita no meio do jogo.{/i}"
    return

label favor_robo_laje_vista:
    # Do pé da escada, com a birosca no quadro, até a laje, em dois tempos.
    $ ladeira_corte("favor_ladeira_largo", (0.61, 0.70, 1.50), giz="inteiro", ocultar=("pipa",))
    "{i}Do balcão, a mãe do [NOME_SAMUEL] nem levanta a cabeça: “Terceiro degrau, hein.”{/i}"
    $ rw_audio_sfx("walk_stairs", .5)
    window hide
    show screen ladeira_camera
    if jl_movimento():
        $ ladeira_foco(0.42, 0.52, 1.55, t=1.2)
        call ladeira_olhar(1.35) from _ladeira_olhar_escada
        $ ladeira_foco(0.31, 0.37, 1.60, t=1.2)
        call ladeira_olhar(1.35) from _ladeira_olhar_alto
    # Primeiro a vista, sem fala: abre da Torre até a pipa. O toque seguinte já segue.
    $ ladeira_corte("ladeira_laje", (0.40, 0.45, 1.20), dupla=False, curva=True)
    show samuel costas at ROBO_SAMUEL_LAJE
    show yasmin costas at ROBO_YASMIN_LAJE
    $ ladeira_foco(0.51, 0.49, 1.09, t=8.0)
    call ladeira_olhar from _ladeira_olhar_vista
    hide screen ladeira_camera
    window auto
    show samuel costas_apontando at ROBO_SAMUEL_LAJE
    samuel "Tá vendo a pipa azul, lá na antena? Eu que fiz! Aí agarrou…" id favor_robo_laje_vista_5ab658c3
    show samuel costas at ROBO_SAMUEL_LAJE
    menu (tipo="conversa"):
        yasmin "Daqui dá pra ver onde tu trabalha?"
        "Mostrar":
            $ favor_escolher("robo", "vista", "trabalho")
            if current_route() == "corporativo":
                $ ladeira_foco(0.36, 0.34, 1.20, t=2.0)
                samuel "A do helicóptero? Caraca, tu já andou nele?"
                menu (tipo="conversa"):
                    "Eu só andei de elevador. E olha que ele para em todo andar!":
                        yasmin "Que nem ônibus!"
            elif current_route() == "saude":
                $ ladeira_foco(0.42, 0.36, 1.20, t=2.0)
                "{i}A ilha é uma linha clara atrás da Torre e do guindaste.{/i}"
                samuel "Tu vai de barco pra ilha todo dia?"
                menu (tipo="conversa"):
                    "De ônibus, pela ponte.":
                        samuel "Pô… eu ia querer ir de barco."
            else:
                samuel "Pô, sai da frente, prédio! Não dá pra ver nada!"
                yasmin "Então dá pra tu se esconder aqui! De lá ninguém te vê, ó!" id favor_robo_laje_vista_ed91006a
        "Só olhar":
            $ favor_escolher("robo", "vista", "olhar")
            $ ladeira_foco(0.70, 0.34, 1.20, t=2.0)
            yasmin "Quando o Pão de Açúcar some, chove. Aí a vizinha sai correndo pra pegar a roupa!"
    show yasmin costas_apontando at ROBO_YASMIN_LAJE
    yasmin "Ali, ó, os dois! Piiingo!"
    if jl_movimento():
        $ ladeira_foco(0.86, 0.73, 1.72, t=1.6)
    else:
        $ ladeira_corte("ladeira_laje", dupla=False, curva=True, perto=True)
    $ rw_audio_sfx("pingo_bark", .2)
    "{i}Lá embaixo, na curva, um latido. Mas quem olha para cima é o [NOME_FAVOR_BENTO].{/i}"
    if jl_movimento():
        $ ladeira_foco(0.51, 0.49, 1.09, t=1.0)
    else:
        $ ladeira_corte("ladeira_laje", dupla=False, curva=True)
        show samuel costas at ROBO_SAMUEL_LAJE
        show yasmin costas_apontando at ROBO_YASMIN_LAJE
    $ vn_emote_mostrar("samuel", "exclamacao")
    samuel "Hahaha! Tu não, Bento!"
    $ cam25_sai(0)
    return


# ---------------- o mural, sem você ----------------

label favor_robo_mural:
    $ favor_historia_pessoa("aline", "neutral", lugar=ROBO_ALINE_MURAL)
    with dissolve
    favor_aline "Olha o que apareceu hoje. Eu só emprestei a tachinha."
    $ renpy.show("robo_mural", what=robo_mural())
    with dissolve
    "{i}Na cortiça, a tira da sala, com o cartão do varal riscado. Do lado, um bilhete a caneta.{/i}"
    "{i}[robo_bilhete!ti]{/i}"
    $ renpy.hide("robo_mural")
    with dissolve
    favor_aline "Já tem gente de outra rua sendo robô. Eu nem fico mais no xis."
    menu (tipo="conversa"):
        "Alguém ainda se perde?":
            favor_aline "Todo dia alguém se perde! Aí lá vai ela pegar a caneta de novo." id favor_robo_mural_237b29a1
        "E o robô passa por quem deitar?":
            favor_aline "Passa, sim. Só o Pingo já deitou em cima de três versões desse jogo!" id favor_robo_mural_de4ff577
    return True
