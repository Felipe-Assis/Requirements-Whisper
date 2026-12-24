label scene_15_aniversario_surpresa:
    # Tempo livre da semana 4: almoço estendido de sexta (11h30-15h).
    call im_intermissao(4) from _im_saude_s4
    $ set_available()
    play music music_office_relaxed fadein 1.0
    scene bg escritorio_interior_tarde_ocupado
    with dissolve

    $ time_at_least(15, 0)
    "{i}Depois do almoço de sexta, o escritório começa a encher de novo.{/i}"
    "{i}O expediente da tarde segue animado, mas um grupo cochicha ao lado da impressora: hoje é aniversário de [NOME_DEVELOPER_SECURITY].{/i}"
    "{i}Ele está na sala de servidores e só volta no fim da tarde.{/i}"
    "{i}Você percebe que a equipe está querendo organizar algo especial, mas ninguém se prontificou ainda.{/i}"

    show developer_requirements thinking at sa_lugar(left_zoom)
    developer_requirements "Acho que ninguém lembrou de comprar bolo... Se der tempo, dá para improvisar alguma coisa."
    show developer_ai positive at sa_lugar(right_zoom)
    developer_ai "Se cada um trouxer um docinho, já vira festa! Alguém consegue buscar refrigerante?"

    "{i}Você decide assumir a liderança da surpresa. Pode escolher o que organizar:{/i}"
    menu (tipo="conversa"):
        "Como você contribui para o aniversário surpresa?"
        "Fico responsável por comprar o bolo na padaria.":
            $ add_friendship_point("developer_security", 2)
            $ add_friendship_point("developer_requirements", 1)
            play sound "audio/effects/cell_vibration.ogg"
            show developer_quality positive at sa_lugar(center_zoom)
            developer_quality "Genial, [player_name]! Bolo é o mais importante, todo mundo vai adorar."
            $ inventario.append("bolo")
            hide developer_quality with dissolve
            $ advance_minutes(20)
            $ cidade_mostrar("campus")
            with cidade_corte()
            "{i}Você vai à padaria da esquina e volta com o bolo numa caixa sem nome.{/i}"
            scene bg escritorio_interior_tarde_ocupado
            show developer_requirements thinking at sa_lugar(left_zoom)
            show developer_ai positive at sa_lugar(right_zoom)
            with cidade_corte()
        "Faço uma vaquinha rápida pelo chat e compro docinhos e salgadinhos.":
            $ add_friendship_point("developer_security", 1)
            $ add_friendship_point("developer_ai", 1)
            show developer_ai enthusiastic at sa_lugar(right_zoom)
            developer_ai "Gostei! Gente unida até no pix, festa colaborativa é sucesso."
            $ inventario.append("docinhos")
            $ inventario.append("salgadinhos")
            hide developer_ai with dissolve
            $ advance_minutes(20)
            $ cidade_mostrar("campus")
            with cidade_corte()
            "{i}O dinheiro cai em poucos minutos. Você volta da rua com duas sacolas.{/i}"
            scene bg escritorio_interior_tarde_ocupado
            show developer_requirements thinking at sa_lugar(left_zoom)
            with cidade_corte()
        "Sugiro fazer cartões de parabéns assinados por toda a equipe.":
            $ add_friendship_point("developer_security", 2)
            $ add_friendship_point("developer_project", 1)
            show developer_project confident at sa_lugar(center_zoom)
            developer_project "Boa! Gestos simples valem muito. Eu topo ajudar a desenhar algo especial."
            $ inventario.append("cartão")
            hide developer_project

    "{i}Com a comemoração se aproximando, você pode escolher mais uma ação para incrementar a surpresa:{/i}"
    menu (tipo="conversa"):
        "Deseja cuidar de algum detalhe extra?"
        "Baixar uma playlist divertida para animar a sala.":
            play sound "audio/effects/ambiente_reuniao.ogg"
            show developer_test enthusiastic at sa_lugar(center_zoom)
            developer_test "Essa seleção tá top! Já quero dançar comendo brigadeiro."
            $ add_friendship_point("developer_test", 1)
            hide developer_test
        "Providenciar balões e enfeites coloridos.":
            show developer_quality positive at sa_lugar(center_zoom)
            developer_quality "Adorei a decoração! Vai deixar tudo mais alegre."
            $ add_friendship_point("developer_quality", 1)
            hide developer_quality
        "Preparar uma apresentação de slides com fotos engraçadas da equipe.":
            hide developer_requirements
            show developer_coding positive at sa_lugar(left_zoom)
            developer_coding "Que nostalgia, [player_name]! Boa ideia para dar boas risadas juntos."
            $ add_friendship_point("developer_coding", 1)
            hide developer_coding

    show developer_requirements positive at sa_lugar(left_zoom)
    developer_requirements "Vai ficar demais! E tudo feito em equipe, do jeitinho que a gente gosta."
    hide developer_requirements

    # TRANSIÇÃO VISUAL PARA O ESCRITÓRIO DECORADO
    play sound "audio/effects/ambiente_reuniao.ogg"
    scene bg escritorio_interior_festa
    with fade
    "{i}A sala é fechada rapidinho para montar a surpresa. Cada um colabora: bolo, balões, música e cartões tomam conta do ambiente. O escritório, agora decorado, ganha vida com as cores e a expectativa do grupo.{/i}"
    call scene_15_shiu from _jl_scene_15_shiu
    # A mesa do bolo em primeiro plano e a porta lá no fundo, por onde ele chega.
    scene bg escritorio_festa_bolo
    show developer_security serious at festa_porta
    $ cam25_foco(0.1, 0.4, 1.18, t=0)
    with corte_de_plano
    pause 1.3
    $ cam25_sai(2.2)

    # Chegada do aniversariante
    if persistent.vida_movimento:
        show developer_security serious at festa_entra
        pause 2.2
    else:
        show developer_security serious at sa_lugar(center_zoom)
    developer_security "Pessoal, por que está tudo tão quieto por aqui...?"
    play sound "audio/effects/aplausos.ogg"
    "{i}De repente, todos surgem juntos:{/i}"
    $ cg_mostrar("s4")

    show developer_ai positive at sa_lugar(left_zoom_2)
    show developer_test enthusiastic at sa_lugar(right_zoom)
    show developer_quality positive at sa_lugar(right_zoom2)
    show developer_coding positive at sa_lugar(left_zoom)
    developer_ai "Parabéns, [NOME_DEVELOPER_SECURITY]!"
    developer_test "Felicidades, muita segurança nos sistemas e alegria na vida!"
    developer_quality "O checklist de hoje é só felicidade!"
    developer_coding "Hoje ninguém fala de bug, só de brigadeiro!"

    hide developer_ai
    hide developer_test
    hide developer_quality
    hide developer_coding

    show developer_security base_positive at sa_lugar(center_zoom)
    $ cg_retirar()
    $ cam25_foco(0.5, 0.36, 1.20, t=2.5)
    developer_security "Nossa, gente... Nem sei o que dizer. Vocês são demais!"
    if jl_feitos.get("shiu") == "limpo":
        developer_security "E eu juro que olhei para dentro e não vi ninguém."
    elif jl_feitos.get("shiu"):
        developer_security "E eu não vi nada antes da hora. Nada mesmo."
    $ cam25_sai()
    play sound "audio/effects/feedback_positive.ogg"
    # Retorno da conversa "Um dia comum" do tempo livre da semana 4.
    if renpy.has_label("im_saude_s4_conversar_developer_security") and any(acao == "conversar" and alvo == "developer_security" for poi, acao, alvo in im_feitas.get("saude", {}).get(4, {}).get("acoes", [])):
        "{i}Você lembra da mensagem que ele escondeu no almoço: \"Parabéns, filho. Vem jantar?\". Agora o \"dia comum\" faz sentido.{/i}"

    menu (tipo="conversa"):
        "Como você deseja parabenizar [NOME_DEVELOPER_SECURITY]?"
        "Desejo sucesso e agradeço pela parceria no projeto.":
            $ add_friendship_point("developer_security", 1)
            show developer_security enthusiastic at sa_lugar(center_zoom)
            developer_security "Valeu, [player_name]! É uma honra trabalhar contigo."
            hide developer_security
        "Brinco sobre 'testar o bolo' para garantir qualidade.":
            $ add_friendship_point("developer_quality", 1)
            show developer_quality positive at sa_lugar(right_zoom)
            developer_quality "Hahaha, essa foi boa! Pode confiar que o controle de qualidade aqui é sério."
            hide developer_quality
        "Faço um trocadilho sobre bugs e ataques, arrancando risos da equipe.":
            $ add_friendship_point("developer_ai", 1)
            show developer_ai positive at sa_lugar(left_zoom)
            developer_ai "Piada digna de deploy em sexta-feira à noite!"
            hide developer_ai

    "{i}A conversa continua entre copos vazios e farelos na mesa. Alguém pede mais uma foto antes de guardar tudo.{/i}"

    $ flag_festa_seguranca = True

    play music music_home_dreamy fadein 1.2
    $ time_at_least(18, 0)
    scene bg escritorio_noite_bancada
    with fade
    "{i}No fim do dia, todos se despedem com abraços e sorrisos. Você percebe que celebrar juntos é tão importante quanto entregar bons resultados técnicos.{/i}"

    scene expression interior_exploracao_fundo("quarto") as bg
    with fade
    "{i}Mais tarde, em casa, você repousa após um dia cheio de risadas e desafios.{/i}"
    "{i}Revê mentalmente os momentos do evento surpresa, as conversas animadas, os olhares de gratidão e o quanto a equipe cresceu junta.{/i}"
    if renpy.showing("bg quarto_noite"):
        scene bg quarto_noite_mesa
        with corte_de_plano
    "{i}Você abre o notebook e anota a cara de surpresa de [NOME_DEVELOPER_SECURITY]. Foi a parte do dia que mais deu vontade de guardar.{/i}"

    window hide
    pause 0.8
    window show

    "{i}Lembra-se também das discussões técnicas, dos debates construtivos e das decisões tomadas em equipe para definir a arquitetura do sistema.{/i}"
    "{i}Fecha o notebook ainda lembrando das risadas.{/i}"

    scene black
    with fade
    window hide
    pause 1.2
    window show

    "{i}Fim da Semana 4\n\nAprendizado: O trabalho em equipe e a diversidade técnica são a base para a inovação e o sucesso. Saber ouvir, colaborar e celebrar juntos faz toda diferença — no software e na vida.{/i}"

    return

# Convite para o jogo "Shiu!" (scripts/mechanics/jogo_shiu.rpy), com a sala já decorada e vazia.
label scene_15_shiu:
    show developer_quality serious at sa_lugar(left_zoom)
    with dissolve
    $ cam25_foco(0.30, 0.36, 1.10, t=1.6)
    developer_quality "[NOME_DEVELOPER_SECURITY] volta em dez minutos e ninguém se escondeu. Da porta, a sala inteira aparece."
    show developer_coding positive at sa_lugar(right_zoom)
    with dissolve
    $ cam25_sai()
    developer_coding "Eu seguro ele no corredor. Vou perguntar do teclado novo: rende dez minutos, fácil."
    hide developer_coding
    with dissolve
    developer_quality "Me ajuda a esconder todo mundo? Depois a gente olha da porta e do bebedouro pra ver se ele vai enxergar alguém."
    menu (tipo="conversa"):
        "Esconder a equipe com [NOME_DEVELOPER_QUALITY].":
            hide developer_quality
            with dissolve
            call jl_shiu_jogo from _jl_scene_15_shiu_jogo
        "Deixar cada um achar o seu canto.":
            developer_quality "Combinado. Cada um acha um canto e reza para o [NOME_DEVELOPER_AI] não rir."
            hide developer_quality
            with dissolve
    return
