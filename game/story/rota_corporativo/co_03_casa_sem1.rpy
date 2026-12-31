# co_03_casa_sem1.rpy
# Rota Corporativo, semana 1, sexta, 19h30 às 22h.
# Fonte: docs/rotas/corporativo.md, cena co_03. Sem variáveis novas.

label co_03_casa_sem1:
    $ set_available('all')
    if im_retorno_apresentado(1):
        $ time_at_least(19, 10)
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        "{i}Sexta à noite. Em casa, você pensa no primeiro dia: o crachá provisório, a sala gelada dos servidores e o chamado 48213, marcado como Resolvido sem uma linha sobre o que foi feito.{/i}"
    else:
        $ set_time(19, 30)

        play music music_streets_focused fadein 1.5
        scene bg transito_noite
        with (fade if im_animacoes_ligadas() else None)

        play sound "audio/effects/bus.ogg"
        "{i}Sexta-feira. O ônibus anda devagar pela avenida, e você repassa a semana.{/i}"
        "{i}O crachá provisório ainda no bolso. A sala gelada dos servidores. Um sistema mais velho que alguns colegas de faculdade.{/i}"
        "{i}E o chamado 48213, marcado como Resolvido, sem uma linha sobre o que foi feito.{/i}"
        stop sound fadeout 1.0
        if not im_retorno_apresentado(1):
            $ advance_minutes(50)
            call cenario_chegada("republica", forcar=True) from _co_s1_casa_legada


    play music music_home_reflecting fadein 2.0
    scene bg cozinha_noite
    with fade

    pause 0.8
    scene bg cozinha_noite_mesa
    show npc_roommate mesa at cozinha_mesa_rafa
    with corte_de_plano
    npc_roommate "E aí! Primeira semana em empresa grande, hein? Me conta, é só reunião mesmo?"
    call escolher_nome_rafael from _co03_nome_rafael
    call convivencia_trocar_contato("npc_roommate")
    "\"Tem reunião, sim\", você responde. \"E até mudança tem formulário. Para mexer no sistema, tem pedido, comitê e horário marcado de madrugada.\""
    # Rafa se levanta para o café: volta o plano aberto, com ele de pé perto da geladeira.
    scene bg cozinha_noite
    show npc_roommate base_thinking at compasso_posicao(right_zoom)
    with corte_com_gente
    npc_roommate "De madrugada? Que horror!"
    "\"Uma mudança pequena no fechamento já zerou um relatório da diretoria. O formulário até parece pouco.\""
    show npc_roommate base_positive
    npc_roommate "Tá, me convenceu. Mas se pedirem formulário pra fazer café, você me avisa."
    hide npc_roommate
    with dissolve
    $ advance_minutes(30)

    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}No quarto, você abre o notebook e revisa as anotações da semana.{/i}"
    scene bg quarto_noite_mesa
    $ cam25_foco(0.35, 0.55, 1.18, t=0, desfoque=3.0)
    with corte_de_plano
    show screen memoria_do_dia
    with dissolve
    $ cam25_sai(3.5)
    $ anotacoes_disponiveis.add("co_doc_anotacoes_sem1")
    window hide
    call screen av_documento_tela(anotacoes_documento("co_doc_anotacoes_sem1"))
    window show
    hide screen memoria_do_dia
    scene bg quarto_noite
    with corte_de_plano
    $ advance_minutes(40)

    "{i}O celular vibra em cima da cama.{/i}"
    call mensagem_recebida_entrada("co_mentora") from _feedback_co_03_casa_sem1_62
    show co_mentora portrait at retrato_remoto
    with dissolve
    co_mentora "(mensagem) Oi, [player_name]! Separei 30 chamados reais do mês passado, já sem dados pessoais. Segunda a gente lê junto e procura o que se repete."
    $ papo_guardar("co_mentora", "chega:co_s1_chamados")
    hide co_mentora
    with dissolve

    menu (tipo="conversa"):
        "O que você responde para a [NOME_CO_MENTORA]?"

        "\"Valeu! Vou dar uma olhada e anotar as dúvidas.\"":
            $ papo_responder("co_mentora", "co_s1_chamados:eu", _("Valeu! Vou dar uma olhada e anotar as dúvidas."))
            $ add_friendship_point("co_mentora", 1)
            co_mentora "(mensagem) Ótimo. Traz as dúvidas na segunda, que a gente começa por elas. Bom descanso!"
            $ papo_guardar("co_mentora", "co_s1_chamados:2")

        "\"Preciso ler tudo no fim de semana?\"":
            $ papo_responder("co_mentora", "co_s1_chamados:eu", _("Preciso ler tudo no fim de semana?"))
            co_mentora "(mensagem) Não, segunda a gente lê junto. Aproveita o fim de semana para descansar."
            $ papo_guardar("co_mentora", "co_s1_chamados:2")

        "Só curtir a mensagem.":
            $ papo_responder("co_mentora", "co_s1_chamados:eu", "👍")
            "{i}Você curte a mensagem e deixa o celular de lado por um instante.{/i}"

    $ advance_minutes(10)
    "{i}Ainda tem gente online. Talvez dê para conversar com mais alguém antes de dormir.{/i}"

    call screen contacts_screen

    $ set_time(22, 0)
    "{i}Você apaga a luz pensando em quantas regras um sistema junta em dezesseis anos, e em quantas delas ninguém lembra.{/i}"

    stop music fadeout 1.5
    # A última imagem da semana: Resolvido, com a solução em branco.
    scene black
    show ultima_imagem co_1
    with fade

    window hide
    pause 1.0
    window show

    "Fim da Semana 1"
    scene black
    with dissolve

    return
