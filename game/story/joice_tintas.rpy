# A tarde das tintas: numa sexta antes do convite, Joice abre os tubos, mistura com você e pergunta a sua cor
# sem dizer para quê. O jogo e as regras estão em scripts/mechanics/joice_tintas.rpy.
image tinta_amarelo = Transform(Solid("#f4bd14"), xysize=(30, 30))
image tinta_vermelho = Transform(Solid("#c8202f"), xysize=(30, 30))
image tinta_azul = Transform(Solid("#1f55b0"), xysize=(30, 30))
image tinta_rosa = Transform(Solid("#dc5088"), xysize=(30, 30))
image tinta_marrom = Transform(Solid("#735028"), xysize=(30, 30))

# Depois do jogo ela fica à direita: as seis respostas da cor cobririam o rosto no meio da tela.
transform tintas_ao_lado:
    campus_sentado
    xpos 1580

# Sexta de tempo livre: entre um lugar e outro, a partir das cinco e dez, ou na saída de quem encerra antes.
label tintas_da_sexta(semana, saindo=False):
    if not tintas_na_sexta(semana):
        return
    if saindo:
        $ time_at_least(17, 10)
    if (17, 10) <= (game_hour, game_minute) <= (18, 30):
        call joice_tintas((game_hour, game_minute)) from _joice_tintas_sexta
    return

label joice_tintas(hora=(17, 10)):
    $ renpy.dynamic("jt_hora", "jt_disponivel", "jt_cor", "jt_mudou", "rw_audio_story")
    $ rw_audio_story = "joice_semana_tintas"
    $ tintas_convites += 1
    # A hora e o dia valem só aqui: o relógio da semana não anda.
    $ cena_dia("sexta")
    $ jt_hora, jt_disponivel = (game_hour, game_minute, show_clock), disponivel_joice
    $ game_hour, game_minute, show_clock = hora[0], hora[1], False
    $ cam25_corta()
    scene bg favor_praca_tarde
    with dissolve
    "{i}Sexta-feira, fim da tarde. Você está atravessando a praça do campus quando o celular vibra.{/i}"
    call mensagem_recebida_entrada("joice") from _joice_tintas_mensagem
    show joice portrait at retrato_remoto
    menu (tipo="conversa"):
        joice "(mensagem) tá no campus? Abri minhas tintas aqui na sala de estudo e metade secou 😅 Vem salvar o resto comigo?"
        "Ir para a sala de estudo":
            $ papo_guardar("joice", "chega:joice_tintas%d" % tintas_convites)
            $ papo_responder("joice", "joice_tintas%d:eu" % tintas_convites, _("tô indo"))
            joice "(mensagem) vem logo que o amarelo tá nas últimas"
            $ papo_guardar("joice", "joice_tintas%d:2" % tintas_convites)
            hide joice
            with dissolve
            call joice_tintas_mesa from _joice_tintas_mesa
        "Dizer que hoje não dá":
            $ papo_guardar("joice", "chega:joice_tintas%d" % tintas_convites)
            $ papo_responder("joice", "joice_tintas%d:eu" % tintas_convites, _("hj não dá"))
            joice "(mensagem) tranquilo! Vou salvando o que der por aqui"
            $ papo_guardar("joice", "joice_tintas%d:2" % tintas_convites)
            hide joice
            with dissolve
    scene black
    with dissolve
    $ cam25_corta()
    $ game_hour, game_minute, show_clock = jt_hora
    $ disponivel_joice = jt_disponivel
    return

label joice_tintas_mesa:
    $ tintas_feita = True
    $ disponivel_joice = False
    $ campus_corte("mesa")
    show joice mesa_neutral at campus_enquadramento()
    with corte_g1
    $ cam25_foco(0.50, 0.32, z=1.08, t=2.4)
    "{i}[NOME_JOICE] forrou a mesa com jornal velho. Em cima, tubos de tinta espremidos até o fim e uma tigela limpa.{/i}"
    joice "Olha o estado disso. Esse aqui eu abri no dente. Não conta pra ninguém."
    joice "Preciso de verde, laranja e rosa, e não tenho nenhum dos três. Mistura comigo?"
    window hide
    call screen joice_tintas_tela
    window auto
    if _return:
        show joice mesa_laugh at tintas_ao_lado
        joice "Salvamos! Tem tinta até no meu cotovelo. Como é que chegou no cotovelo?"
    else:
        show joice mesa_positive at tintas_ao_lado
        joice "Deixa que eu misturo o resto. Fica aí me fazendo companhia, que já ajuda."
    $ cam25_foco(0.66, 0.32, z=1.08, t=2.0)
    $ jt_cor, jt_mudou = joice_cor(), False
    if jt_cor:
        # Você já respondeu no ateliê dela: ela lembra, e só pergunta outra vez se você quiser trocar.
        $ jt_cor = __(TINTAS_NOMES[jt_cor])
        show joice mesa_positive at tintas_ao_lado
        joice "E esse tubo aqui eu não misturo com nada. É [jt_cor]. A sua cor, lembra?"
        menu (tipo="conversa"):
            "Você lembrou.":
                joice "Ué, claro. Aniversário eu esqueço. Cor, não."
            "O que você vai fazer com ele?":
                joice "Nada. Guardar. Por enquanto."
            "Mudei de ideia desde aquele dia.":
                $ jt_mudou = True
                joice "Ih, pode isso? Pode, vai. Cor não é tatuagem."
    if jt_mudou or not jt_cor:
        show joice mesa_thinking at tintas_ao_lado
        menu (tipo="conversa"):
            joice "Agora me fala uma coisa. Se fosse pra escolher uma cor só, a sua. Qual?"
            "{image=tinta_amarelo} Amarelo":
                $ tintas_cor = "amarelo"
                show joice mesa_positive at tintas_ao_lado
                joice "Amarelo! Justo o que tá acabando. Tá. Esse eu guardo."
            "{image=tinta_vermelho} Vermelho":
                $ tintas_cor = "vermelho"
                show joice mesa_positive at tintas_ao_lado
                joice "Vermelho. Nem piscou! Tá bom, tá bom. Anotei."
            "{image=tinta_azul} Azul":
                $ tintas_cor = "azul"
                show joice mesa_positive at tintas_ao_lado
                joice "Azul! Eu ia chutar azul. Juro. Quer dizer, era azul ou verde."
            "{image=tinta_rosa} Rosa":
                $ tintas_cor = "rosa"
                show joice mesa_positive at tintas_ao_lado
                joice "Rosa? Olha só. Essa eu não esperava, e gostei."
            "{image=tinta_marrom} Marrom":
                $ tintas_cor = "marrom"
                show joice mesa_positive at tintas_ao_lado
                joice "Marrom! Ninguém escolhe marrom. Coitado do tubo, tá cheio até a tampa."
            "Pensando bem, fica a mesma" if jt_mudou:
                show joice mesa_positive at tintas_ao_lado
                joice "Então fica. O tubo nem chegou a sair da minha mão."
            "Não sei escolher uma só" if not jt_mudou:
                show joice mesa_neutral at tintas_ao_lado
                joice "Tudo bem. Eu também mudo toda semana."
        if tintas_cor:
            "{i}Ela separa o tubo dessa cor e guarda no bolso da jaqueta, não na caixa.{/i}"
            menu (tipo="conversa"):
                "Pra que você quer saber?":
                    joice "Pra nada. Curiosidade. Nossa, olha a hora."
                "E a sua, qual é?":
                    joice "Hoje? A que não saiu da minha unha. Me passa o pano?"
    show joice mesa_positive at tintas_ao_lado
    joice "Me ajuda com esse jornal, vai. Se a gente manchar a mesa da faculdade, eu nego tudo."
    return
