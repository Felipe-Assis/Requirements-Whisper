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
        yasmin "Voltou! Ninguém mexeu na fita."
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
    with g3_passagem
    yasmin "É pra fazer um jogo. Só que sem computador."
    favor_aline "O computador daqui é um só, e hoje ele é da prestação de contas."
    yasmin "Aí o robô tem que ser gente. Eu escrevo, a pessoa faz."
    $ vn_emote_mostrar("yasmin", "interrogacao")
    yasmin "Tu sabe ser robô?"
    favor_aline "É meia hora. Topa?"
    call favor_historia_convite("robo") from _favor_robo_convite
    if not _return:
        yasmin "Tá. Aline, é tu."
        favor_aline "Eu? Com esse joelho?"
        return False
    menu (tipo="conversa"):
        yasmin "Tu já fez jogo?"
        "Fiz um aplicativo uma vez. Ninguém usou.":
            $ favor_escolher("robo", "aplicativo", True)
            yasmin "Era de quê?"
            menu (tipo="conversa"):
                "De lavar louça.":
                    show yasmin positive at ROBO_YASMIN
                    yasmin "Aí também, né."
        "Nunca. Esse é o primeiro":
            show yasmin positive at ROBO_YASMIN
            yasmin "O meu também."
    yasmin "Fica no xis. Eu ponho a tira na tua frente."

label favor_robo_sala_jogo:
    call robo_jogo("sala") from _favor_robo_sala_jogo
    if _return != "fim":
        $ favor_escolher("robo", "parou", im_semana_atual)
        favor_aline "Pode ir. A fita fica aí até amanhã."
        yasmin "E ninguém pisa!"
        return False
    $ favor_historia_pessoa("aline", "positive", lugar=ROBO_ALINE_LADO)
    show yasmin positive at ROBO_YASMIN
    $ vn_emote_mostrar("yasmin", "brilho")
    yasmin "Agora eu quero um maior."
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
            yasmin "Vem de tênis."
        "Se eu conseguir, eu apareço":
            favor_aline "Combinado. Se não der, não deu."
    return True


# ---------------- no largo ----------------

label favor_robo_largo:
    if robo_estado and robo_estado["tira"] == "largo":
        $ ladeira_corte("ladeira_escada", giz="inteiro")
        call favor_robo_turno from _favor_robo_turno_volta
        yasmin "Voltou! O giz ainda tá aí."
        jump favor_robo_largo_jogo
    call ladeira_chegada("metade") from _ladeira_chegada_robo
    "{i}Depois da curva, o largo. O quadriculado de giz ainda tá pela metade.{/i}"
    $ ladeira_corte("ladeira_escada", giz="metade")
    call favor_robo_turno from _favor_robo_turno
    $ rw_audio_sfx("pencil", .4)
    show yasmin apontando at ROBO_YASMIN_LADO
    $ ladeira_foco(0.40, 0.46, 1.10, t=1.6)
    yasmin "Risca aí, Samuca. Eu escrevo."
    show samuel discutindo at ROBO_SAMUEL
    samuel "Tô riscando desde que tu nasceu."
    show yasmin teimando at ROBO_YASMIN_LADO
    yasmin "Mentira. Tu só é mais alto."
    favor_aline "O [NOME_SAMUEL] mora aqui em cima. A mãe dele é a dona da birosca."
    show samuel thinking at ROBO_SAMUEL
    $ ladeira_foco(0.54, 0.46, 1.10, t=1.6)
    samuel "Esse que é o robô? Anda uns dois aí, pra eu ver."
    $ vn_emote_mostrar("yasmin", "bufando")
    yasmin "Tá escrito dois. Não tá escrito uns dois."
    $ ladeira_corte("ladeira_janela", aceno=True)
    $ rw_audio_sfx("key_turn", .3)
    "{i}Na janela azul, uma mão afasta a cortina e bate duas vezes no parapeito.{/i}"
    yasmin "É a minha vó. Ela falou pra começar."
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
        favor_aline "Pode ir. Giz só sai com chuva."
        samuel "E com bola."
        return False
    samuel "Amanhã eu ponho uma moto no meio."
    show yasmin positive at ROBO_YASMIN_LADO
    yasmin "Põe. Eu escrevo a moto."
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
    with g2_entra
    return


# ---------------- a laje, no meio ----------------

label favor_robo_laje:
    $ ladeira_corte("ladeira_escada", giz="inteiro")
    call favor_robo_turno from _favor_robo_turno_laje
    if contato_favor_bento:
        yasmin "O Bento já deve tá na curva. Lá de cima dá pra chamar o Pingo."
    else:
        yasmin "O Bento já deve tá na curva, com o cachorro. Lá de cima dá pra chamar o Pingo."
    favor_aline "Subo junto. Só não corre na escada."
    menu (tipo="conversa"):
        samuel "Bora? É a minha laje."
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
    with g2_entra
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
    samuel "Tá vendo a pipa azul na antena? É minha. Era."
    show samuel costas at ROBO_SAMUEL_LAJE
    menu (tipo="conversa"):
        yasmin "Onde é que tu trabalha?"
        "Mostrar":
            $ favor_escolher("robo", "vista", "trabalho")
            if current_route() == "corporativo":
                $ ladeira_foco(0.36, 0.34, 1.20, t=2.0)
                samuel "A do helicóptero? Tu já andou?"
                menu (tipo="conversa"):
                    "Só de elevador. Para em todo andar.":
                        yasmin "Então é ônibus."
            elif current_route() == "saude":
                $ ladeira_foco(0.42, 0.36, 1.20, t=2.0)
                "{i}A ilha é uma linha clara atrás da Torre e do guindaste.{/i}"
                samuel "Vai de barco?"
                menu (tipo="conversa"):
                    "De ônibus, pela ponte.":
                        samuel "Sem graça."
            else:
                samuel "Não dá pra ver nada. Tem um prédio na frente."
                yasmin "Melhor. De lá também ninguém te vê aqui."
        "Só olhar":
            $ favor_escolher("robo", "vista", "olhar")
            $ ladeira_foco(0.70, 0.34, 1.20, t=2.0)
            yasmin "Sumiu o Pão de Açúcar, recolhe a roupa. É assim que a vizinha faz."
    show yasmin costas_apontando at ROBO_YASMIN_LAJE
    yasmin "Olha eles! Pingo!"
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
    samuel "Tu não, Bento!"
    $ cam25_sai(0)
    return


# ---------------- o mural, sem você ----------------

label favor_robo_mural:
    $ favor_historia_pessoa("aline", "neutral", lugar=ROBO_ALINE_MURAL)
    with g2_entra
    favor_aline "Olha o que apareceu hoje. Eu só emprestei a tachinha."
    $ renpy.show("robo_mural", what=robo_mural())
    with g2_troca
    "{i}Na cortiça, a tira da sala, com o cartão do varal riscado. Do lado, um bilhete a caneta.{/i}"
    "{i}[robo_bilhete!ti]{/i}"
    $ renpy.hide("robo_mural")
    with g2_troca
    favor_aline "Já tem gente de outra rua sendo robô. Eu nem fico mais no xis."
    menu (tipo="conversa"):
        "Alguém ainda se perde?":
            favor_aline "Todo dia. Aí ela pega a caneta."
        "E o robô passa por quem deitar?":
            favor_aline "Passa. O Pingo já deitou em cima de três versões."
    return True
