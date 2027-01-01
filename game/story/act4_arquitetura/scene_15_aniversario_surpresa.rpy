label scene_15_aniversario_surpresa:
    # Tempo livre da semana 4: almoço estendido de sexta (11h30-15h).
    call im_intermissao(4) from _im_saude_s4
    $ set_available()
    scene bg escritorio_interior_tarde_ocupado
    with fade

    $ time_at_least(15, 0)
    "{i}Depois do almoço de sexta, o escritório começa a encher de novo.{/i}"
    "{i}O expediente da tarde segue animado, mas um grupo cochicha ao lado da impressora: hoje é aniversário de [NOME_DEVELOPER_SECURITY].{/i}"
    "{i}Ele está na sala de servidores e só volta no fim da tarde.{/i}"
    "{i}Você percebe que a equipe está querendo organizar algo especial, mas ninguém se prontificou ainda.{/i}"

    show developer_requirements thinking at sa_lugar(left_zoom)
    with dissolve
    developer_requirements "Gente, acho que ninguém lembrou do bolo... Se der tempo, dá pra improvisar alguma coisa." id scene_15_aniversario_surpresa_fc3d49d3
    show developer_ai positive at sa_lugar(right_zoom)
    with dissolve
    developer_ai "Se cada um trouxer um docinho, já vira festa! Quem consegue buscar refrigerante?" id scene_15_aniversario_surpresa_f41995c2

    "{i}Você decide ajudar com a surpresa.{/i}"
    menu (tipo="conversa"):
        "Como você contribui para o aniversário surpresa?"
        "Fico responsável por comprar o bolo na padaria.":
            $ add_friendship_point("developer_security", 2)
            $ add_friendship_point("developer_requirements", 1)
            play sound "audio/effects/cell_vibration.ogg"
            show developer_quality positive at sa_lugar(center_zoom)
            with dissolve
            developer_quality "Ah, que bom! Eu já tava achando que a gente ia cantar parabéns sem bolo. O pessoal vai adorar!" id scene_15_aniversario_surpresa_80875d3c
            $ inventario.append("bolo")
            hide developer_quality with dissolve
            $ advance_minutes(20)
            $ cidade_mostrar("campus")
            with fade
            "{i}Você vai à padaria da esquina e volta com o bolo numa caixa sem nome.{/i}"
            scene bg escritorio_interior_tarde_ocupado
            show developer_requirements thinking at sa_lugar(left_zoom)
            show developer_ai positive at sa_lugar(right_zoom)
            with fade
        "Faço uma vaquinha rápida pelo chat e compro docinhos e salgadinhos.":
            $ add_friendship_point("developer_security", 1)
            $ add_friendship_point("developer_ai", 1)
            show developer_ai enthusiastic at sa_lugar(right_zoom)
            developer_ai "Gostei! Manda a chave do Pix no grupo que todo mundo já pode ajudar." id scene_15_aniversario_surpresa_168b2fee
            $ inventario.append("docinhos")
            $ inventario.append("salgadinhos")
            hide developer_ai with dissolve
            $ advance_minutes(20)
            $ cidade_mostrar("campus")
            with fade
            "{i}O dinheiro cai em poucos minutos. Você volta da rua com duas sacolas.{/i}"
            scene bg escritorio_interior_tarde_ocupado
            show developer_requirements thinking at sa_lugar(left_zoom)
            with fade
        "Sugiro fazer cartões de parabéns assinados por toda a equipe.":
            $ add_friendship_point("developer_security", 2)
            $ add_friendship_point("developer_project", 1)
            show developer_project confident at sa_lugar(center_zoom)
            with dissolve
            developer_project "Boa. Cartão a pessoa guarda. Eu ajudo a desenhar." id scene_15_aniversario_surpresa_63a0e290
            $ inventario.append("cartão")
            hide developer_project
            with dissolve

    "{i}Com a comemoração se aproximando, você pode escolher mais uma ação para incrementar a surpresa:{/i}"
    menu (tipo="conversa"):
        "Deseja cuidar de algum detalhe extra?"
        "Baixar uma playlist divertida para animar a sala.":
            play sound "audio/effects/ambiente_reuniao.ogg"
            show developer_test enthusiastic at sa_lugar(center_zoom)
            with dissolve
            developer_test "Essa música é boa! Agora, como é que eu vou dançar e comer brigadeiro ao mesmo tempo?" id scene_15_aniversario_surpresa_0cdc10ce
            $ add_friendship_point("developer_test", 1)
            hide developer_test
        "Providenciar balões e enfeites coloridos.":
            show developer_quality positive at sa_lugar(center_zoom)
            with dissolve
            developer_quality "Ai, adorei! Com balão já fica com cara de festa." id scene_15_aniversario_surpresa_1d070892
            $ add_friendship_point("developer_quality", 1)
            hide developer_quality
        "Preparar uma apresentação de slides com fotos engraçadas da equipe.":
            hide developer_requirements
            show developer_coding positive at sa_lugar(left_zoom)
            with dissolve
            developer_coding "Nossa, faz tempo que eu não vejo essas fotos! Pode pôr, vai dar pra rir bastante." id scene_15_aniversario_surpresa_3e8d94f5
            $ add_friendship_point("developer_coding", 1)
            hide developer_coding

    show developer_requirements positive at sa_lugar(left_zoom)
    developer_requirements "Vai ficar demais! Olha só, no fim todo mundo achou um jeito de ajudar." id scene_15_aniversario_surpresa_cfa1e7b2
    hide developer_requirements
    with dissolve

    # TRANSIÇÃO VISUAL PARA O ESCRITÓRIO DECORADO
    play sound "audio/effects/ambiente_reuniao.ogg"
    scene bg escritorio_interior_festa
    with passa_o_tempo
    "{i}A sala é fechada rapidinho para montar a surpresa. Cada um cuida de uma coisa: bolo, balões, música, cartões. Em pouco tempo, está tudo pronto.{/i}" id scene_15_aniversario_surpresa_cf020e1e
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
    developer_security "Pessoal? Por que tá tudo tão quieto aqui...?" id scene_15_aniversario_surpresa_750c29c5
    play sound "audio/effects/aplausos.ogg"
    "{i}Uma cadeira raspa no chão. De cada canto da sala salta alguém de braços abertos.{/i}" id scene_15_aniversario_surpresa_66a50a58
    $ cg_mostrar("s4")

    show developer_ai positive at sa_lugar(left_zoom_2)
    show developer_test enthusiastic at sa_lugar(right_zoom)
    show developer_quality positive at sa_lugar(right_zoom2)
    show developer_coding positive at sa_lugar(left_zoom)
    with dissolve
    developer_ai "Parabéns, [NOME_DEVELOPER_SECURITY]!"
    developer_test "Tudo de bom, cara! E nenhum sistema invadido esse ano!" id scene_15_aniversario_surpresa_65ddeecd
    developer_quality "Feliz aniversário! Vem cá, deixa eu te dar um abraço! Muita felicidade, viu?" id scene_15_aniversario_surpresa_23f06b60
    developer_coding "Parabéns! Hoje eu não quero ouvir falar de bug. Quem é que me passa um brigadeiro aí?" id scene_15_aniversario_surpresa_5067200d

    hide developer_ai
    hide developer_test
    hide developer_quality
    hide developer_coding

    show developer_security base_positive at sa_lugar(center_zoom)
    $ cg_retirar()
    $ cam25_foco(0.5, 0.36, 1.20, t=2.5)
    developer_security "Nossa, gente... Eu nem sei o que dizer. Vocês são demais!" id scene_15_aniversario_surpresa_8258b5e3
    if jl_feitos.get("shiu") == "limpo":
        developer_security "E eu juro que olhei pra dentro e não vi ninguém."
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
            developer_security "Valeu, de verdade. É muito bom trabalhar com você." id scene_15_aniversario_surpresa_71fa9fc7
            hide developer_security
            with dissolve
        "Brinco sobre 'testar o bolo' para garantir qualidade.":
            $ add_friendship_point("developer_quality", 1)
            show developer_quality positive at sa_lugar(right_zoom)
            with dissolve
            developer_quality "Haha, boa! Pode testar um pedaço grande, que o controle de qualidade aqui é sério." id scene_15_aniversario_surpresa_9a810cff
            hide developer_quality
            with dissolve
        "Faço um trocadilho sobre bugs e ataques, arrancando risos da equipe.":
            $ add_friendship_point("developer_ai", 1)
            show developer_ai positive at sa_lugar(left_zoom)
            with dissolve
            developer_ai "Nossa, essa é piada de deploy em sexta à noite!" id scene_15_aniversario_surpresa_0db112cd
            hide developer_ai
            with dissolve

    "{i}A conversa continua entre copos vazios e farelos na mesa. Alguém pede mais uma foto antes de guardar tudo.{/i}"

    $ flag_festa_seguranca = True

    $ time_at_least(19, 10)
    scene bg escritorio_noite_bancada
    with passa_o_tempo
    "{i}Na porta, [NOME_DEVELOPER_SECURITY] já abraçou você duas vezes. Na terceira, vocês dois caem na risada.{/i}" id scene_15_aniversario_surpresa_4b7dfeb7

    # Em casa, a equipe volta a poder escrever.
    $ set_available('all')
    scene expression interior_exploracao_fundo("quarto") as bg
    with fade
    "{i}Mais tarde, em casa, você larga a mochila na cadeira e senta.{/i}" id scene_15_aniversario_surpresa_b64932b0
    $ conversa_entregar("grupo_saude", "sa_s4_foto", "developer_requirements", __("Achei a hora do susto! Olhem só a mão no peito."), foto="images/cgs/s4.png")
    $ conversa_entregar("grupo_saude", "sa_s4_foto:2", "developer_security", __("Pode guardar. Só não vale usar no meu crachá."), audio="audio/voz/developer_security/papo_sa_s4_foto_2.ogg")
    $ recados_entregar()
    if renpy.showing("bg quarto_noite"):
        scene bg quarto_noite_mesa
        with corte_de_plano
    "{i}Você abre o notebook e anota a cara de surpresa de [NOME_DEVELOPER_SECURITY]. Foi a parte do dia que mais deu vontade de guardar.{/i}"

    window hide
    pause 0.8
    window show

    "{i}Fecha o notebook ainda lembrando das risadas.{/i}"
    call ligacao_heitor_s4 from _s15_ligacao_heitor

    call fecha_semana("sa_4") from _fecha_scene_15_aniversario_surpresa
    "{i}Fim da Semana 4\n\nA equipe escolheu a arquitetura e ainda deu conta da festa do [NOME_DEVELOPER_SECURITY].{/i}" id scene_15_aniversario_surpresa_cbb316fc
    hide ultima_imagem
    with dissolve

    return

# Convite para o jogo "Shiu!" (scripts/mechanics/jogo_shiu.rpy), com a sala já decorada e vazia.
label scene_15_shiu:
    show developer_quality serious at sa_lugar(left_zoom)
    with dissolve
    $ objeto_foco("bandeirinhas", 0.30, 0.36, 1.10, t=1.6)
    developer_quality "O [NOME_DEVELOPER_SECURITY] volta em dez minutos e ninguém se escondeu! Da porta dá pra ver a sala inteira."
    show developer_coding positive at sa_lugar(right_zoom)
    with dissolve
    $ cam25_sai()
    developer_coding "Eu seguro ele no corredor. Vou perguntar do teclado novo, isso rende dez minutos, fácil."
    $ renpy.hide("objeto_perto", layer="frente")
    hide developer_coding
    with dissolve
    developer_quality "Me ajuda a esconder todo mundo? Depois a gente olha da porta e do bebedouro pra ver se ele vai enxergar alguém."
    menu (tipo="conversa"):
        "Esconder a equipe com [NOME_DEVELOPER_QUALITY].":
            hide developer_quality
            with dissolve
            call jl_shiu_jogo from _jl_scene_15_shiu_jogo
        "Deixar cada um achar o seu canto.":
            developer_quality "Combinado. Cada um acha um canto e reza pro [NOME_DEVELOPER_AI] não rir."
            hide developer_quality
            with dissolve
    return
