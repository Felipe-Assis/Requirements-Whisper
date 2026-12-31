label scene_4_retorno_casa:
    # Tempo livre da semana 1 (16h-18h), antes da volta para casa.
    call im_intermissao(1) from _im_saude_s1
    $ time_at_least(19, 10)
    $ set_available('all')
    if im_retorno_apresentado(1):
        "{i}O caminho para casa passa rápido, com o primeiro dia no escritório ainda na cabeça.{/i}"
    else:
        # Transição: ônibus/cidade à noite
        play music music_streets_focused fadein 1.8
        scene bg transito_noite
        with (dissolve if im_animacoes_ligadas() else None)

        # A câmera anda devagar do ponto para a porta do ônibus.
        $ cam25_foco(0.54, 0.4, z=1.10, t=8.0, desfoque=0.0)
        if not im_retorno_apresentado(1):
            $ advance_minutes(50)
        "{i}O dia chega ao fim e, depois de um longo expediente, você embarca no ônibus para casa.{/i}" id scene_4_retorno_casa_c297cdbb
        "{i}As luzes da cidade passam rápido pela janela enquanto você relembra tudo o que aconteceu hoje no escritório.{/i}" id scene_4_retorno_casa_5f756954
        play sound "audio/effects/bus.ogg"
        $ cam25_sai()
        pause 1.2
        stop sound
        if not im_retorno_apresentado(1):
            call cenario_chegada("republica", forcar=True) from _sa_s1_casa_legada


    # Chegando em casa
    play music music_home_reflecting fadein 2.0
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}De volta ao seu quarto, você senta na cama, tira o notebook da mochila e decide revisar as anotações do dia.{/i}" id scene_4_retorno_casa_4c537678
    # Da cama para a escrivaninha: o notebook, a luminária e o quarto ao fundo.
    scene bg quarto_noite_mesa
    with corte_de_plano
    show screen memoria_do_dia
    pause 0.5

    "{i}Você abre o arquivo de anotações:{/i}" id scene_4_retorno_casa_86be03de
    window hide
    pause 1.0
    window show

    $ anotacoes_disponiveis.add("sa_doc_anotacoes_sem1")
    window hide
    call screen av_documento_tela(anotacoes_documento("sa_doc_anotacoes_sem1"))
    window show

    $ advance_minutes(7)
    # Simulando uso do notebook/celular
    "{i}Enquanto termina de organizar as ideias, seu celular vibra com uma notificação de mensagem.{/i}" id scene_4_retorno_casa_39927bd5
    pause 0.6

    hide screen memoria_do_dia
    call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_4_retorno_casa_52
    show developer_requirements portrait at retrato_remoto
    developer_requirements "(mensagem pelo app) Oi, [player_name]! Parabéns pelo seu primeiro dia 🙂 Se precisar, me chama. Amanhã a gente começa a preparar as entrevistas com os stakeholders. Dá uma olhada no questionário clínico que tá no drive da equipe?" id scene_4_retorno_casa_d61f65c7
    $ papo_guardar("developer_requirements", "chega:sa_s1_emily")
    "{i}Você sorri. É um alívio sentir que a equipe te acolheu bem.{/i}"
    hide developer_requirements
    $ add_friendship_point("developer_requirements", 1)
    $ advance_minutes(2)

    "Tem mais gente online, talvez seja bom eu continuar com o celular e conversar com mais alguém?"

    call screen contacts_screen

    # Pequena transição de tempo
    "{i}Decide tomar um banho rápido e fazer um lanche, refletindo sobre os desafios e aprendizados do dia.{/i}" id scene_4_retorno_casa_815554b9
    play music music_home_dreamy fadein 1.5
    scene bg cozinha_noite
    with dissolve
    $ advance_minutes(20)
    "{i}No caminho para a cozinha, você cruza com seu colega de república.{/i}" id scene_4_retorno_casa_5e3a40e0
    scene bg cozinha_noite_mesa
    show npc_roommate mesa at cozinha_mesa_rafa
    with corte_de_plano
    $ cam25_foco(0.55, 0.34, 1.16)
    npc_roommate "E aí, sobreviveu ao primeiro dia? Se quiser dica de ônibus ou de comida barata perto da empresa, me pergunta, que disso eu entendo!" id scene_4_retorno_casa_d48278f8
    call escolher_nome_rafael from _s4_nome_rafael
    call convivencia_trocar_contato("npc_roommate")
    $ cam25_sai()
    hide npc_roommate
    "{i}Vocês conversam rapidamente e logo você volta para o quarto.{/i}" id scene_4_retorno_casa_054ba4dc

    scene bg quarto_noite
    with dissolve
    $ advance_minutes(5)

    "{i}Já na cama, você pega o celular novamente e faz uma pequena anotação para não esquecer:{/i}"
    "Hoje a equipe me mostrou o caminho inteiro do projeto, da conversa com os usuários até pôr no ar." id scene_4_retorno_casa_a8c8b07c

    # Reflexão do jogador (monólogo)
    "Amanhã eu quero conversar com mais gente da equipe." id scene_4_retorno_casa_6de06bb4
    "Por agora, é hora de descansar."
    $ advance_minutes(10)

    stop music fadeout 1.5
    scene black
    show ultima_imagem sa_1
    with fade
    "Fim da Semana 1\n\nO roteiro da entrevista ainda está em branco." id scene_4_retorno_casa_6320f3ac
    hide ultima_imagem
    with dissolve

    return
