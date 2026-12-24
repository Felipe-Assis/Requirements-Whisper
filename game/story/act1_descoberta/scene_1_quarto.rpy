label scene_1_quarto:
    $ player_gender = ""
    $ player_name = ""
    $ player_age = ""

    scene bg quarto_manha
    show screen quarto_ambiente
    with fade

    play sound "audio/local/sfx/alarm_clock.ogg" volume .20
    play music music_home_dreamy fadein 1.5
    $ cg_mostrar("t1")
    "BIP BIP BIP... O som do alarme ecoa pelo quarto iluminado pela manhã."
    $ advance_minutes(2)
    pause 0.8
    stop sound fadeout .2
    "Ainda com sono, você se senta na cama e logo se lembra: hoje é dia de buscar um estágio!" id scene_1_quarto_7db988bd
    $ advance_minutes(1)
    # Contraplano curto, visto da cabeceira. Os objetos do quarto têm posição fixa e ficam fora do corte.
    hide screen quarto_ambiente
    window hide
    $ cg_retirar(animar=False, restaurar=False)
    scene bg quarto_manha_cabeceira
    with cg_transicao()
    pause 2.4
    scene bg quarto_manha
    show screen quarto_ambiente
    with dissolve
    window auto

    $ show_clock = True

    # O jogador pega o notebook na mesa (inventário)
    "Você olha ao redor do quarto, respira fundo e decide começar o dia. Seu notebook está em cima da escrivaninha, quase te chamando."
    call quarto_pegar("notebook") from _quarto_pegar_notebook
    show item notebook_aberto as notebook at objeto_detalhe
    "Você pega o notebook, sentindo o peso da responsabilidade — e da expectativa."
    $ add_to_inventory("notebook")
    $ advance_minutes(2)
    hide notebook
    with dissolve

    # Pega o celular
    "Seu celular vibra com uma notificação sobre oportunidades de estágio." id scene_1_quarto_7ca58c27
    call quarto_pegar("celular") from _quarto_pegar_celular
    show item celular as celular at objeto_detalhe
    "Você pega o celular, pensando em como a tecnologia pode ser sua aliada na busca de hoje."
    $ add_to_inventory("celular")
    $ advance_minutes(1)
    hide celular
    with dissolve

    # Pega bloco de notas e caneta
    "Na mochila, você encontra seu velho bloco de notas e uma caneta azul — essenciais para anotar qualquer insight durante o processo."
    show item bloco_de_notas as bloco at objeto_detalhe
    "Você adiciona o bloco de notas ao seu kit."
    $ add_to_inventory("bloco_de_notas")
    pause 0.3
    hide bloco
    with dissolve
    show item caneta as caneta at objeto_detalhe
    "A caneta não pode faltar. Afinal, ideias importantes vêm sem avisar!"
    $ add_to_inventory("caneta")
    pause 0.3
    hide caneta
    with dissolve

    show screen inventory_button

    $ advance_minutes(2)
    "Pronto! Tudo à mão. Agora falta o mais importante: garantir que seu currículo esteja em dia."
    with dissolve

    # Preenchendo o currículo
    "Você liga o notebook, conecta à internet e percebe que precisa atualizar seu currículo antes de começar a busca."
    show item notebook_aberto as notebook at notebook_na_mesa
    pause 0.6
    $ advance_minutes(3)

    # Formulário do currículo na janela do notebook (nome opcional: vazio vira Alex).
    call curriculo_preencher from _scene_1_curriculo
    $ advance_minutes(2)

    # A idade não é mais pedida (player_age segue com o default "").
    $ advance_minutes(2)

    hide notebook
    with dissolve

    "Ótimo, [player_name]! Currículo atualizado. Agora sim, hora de procurar vagas de estágio."
    play sound "audio/effects/computer_typing.ogg"
    $ advance_minutes(4)
    # A foto do mural (partida anterior) é uma tela presa ao fundo: com ela, a câmera fica parada.
    if not epi_lembranca():
        $ cam25_foco(0.75, 0.38, z=1.16, t=3.0, desfoque=0.0)
    "Você puxa a cadeira para mais perto da escrivaninha e começa a procurar as melhores vagas." id scene_1_quarto_89391fc9
    $ cam25_sai()
    $ advance_minutes(1)

#     # --- CHAT INTEGRADO ---
#     $ chat_history = []
#     "Talvez seja uma boa hora para tirar uma dúvida com o assistente virtual da universidade sobre os requisitos das vagas na área de TI."
#     call chat_amigo
#     "Conversa finalizada."
#     $ advance_minutes(3)
#     # ----------------------

    call joice_apresentacao from _joice_antes_vagas
    "Após alguns minutos navegando pelos principais sites de recrutamento, três oportunidades chamam sua atenção:"
    with dissolve
    $ advance_minutes(4)

    # Portal: comparar e abrir detalhes não escolhem nada; só a candidatura confirmada.
    call portal_vagas_candidatura from _scene_1_portal_vagas
    if _return == "saude":
        "Você sente um frio na barriga, mas a ideia de contribuir em um projeto que pode impactar a vida das pessoas te anima."
        "{i}Projeto: Desenvolvimento do ByeByeFumo – sistema web para acompanhamento clínico de pacientes do [NOME_INSTITUTO_SAUDE].{/i}" id scene_1_quarto_391c4e45
        "O desafio é grande: envolverá desde a coleta de requisitos com profissionais de saúde até o desenvolvimento de dashboards e integração com um app de celular." id scene_1_quarto_c10a3771
        "A possibilidade de aprendizado técnico e impacto social é ainda maior."
    elif _return == "startup":
        "{i}Vaga: estágio em desenvolvimento mobile na GranaGo, que faz o app de mesmo nome para universitários controlarem os gastos do mês.{/i}"
        "Startups costumam ser ambientes dinâmicos e cheios de desafios."
        "Quem sabe seja a chance de crescer rápido e aprender com um time enxuto e criativo?"
    elif _return == "corporativo":
        "{i}Vaga: estágio no Grupo Vértice, distribuidora de energia, na equipe que mantém o SGC, o sistema de chamados internos usado desde 2008.{/i}"
        "Uma grande empresa, com processos definidos e sistemas que não podem parar."
        "Talvez seja uma boa forma de entender a rotina e os processos de equipes grandes."
    else:
        call scene_1_quarto_vaga_legado from _scene_1_vaga_legado
    $ advance_minutes(4)

    "Você anota todos os detalhes da vaga e finaliza a candidatura pelo notebook."
    play sound "audio/effects/computer_typing.ogg"
    $ advance_minutes(1)

    "Pouco depois, uma resposta chega à sua caixa de entrada."
    call convite_candidatura from _scene_1_convite
    "Depois de ler, você sente que merece um pouco de organização. Hora de preparar tudo para o novo desafio." id scene_1_quarto_a31140ae
    # Adicionando a mochila agora, como gesto simbólico de se preparar para sair
    show item mochila as mochila at objeto_detalhe
    "Você pega sua mochila preferida, pronta para receber todos os itens essenciais."
    $ add_to_inventory("mochila")
    # Guia pulável pelas telas reais; pode ser revisto nas Preferências.
    call tutorial_guiado from _scene_1_guia
    "Você pode rever esse guia de uso nas Preferências, quando quiser."
    pause 0.6
    hide mochila with dissolve

    show item garrafinha as garrafinha at objeto_detalhe
    with dissolve
    "Ah, quase esqueci da minha garrafinha!"
    $ add_to_inventory("garrafinha")
    pause 0.6
    hide garrafinha with dissolve

    "Você troca de roupa, arruma o cabelo e confere no espelho se está apresentável. Chegou a hora." id scene_1_quarto_dfd7546f
    $ advance_minutes(2)

    stop music fadeout 1.5
    "Tudo pronto. Agora é só sair a tempo para o convite." id scene_1_quarto_1cfa7337
    pause 0.8
    hide screen quarto_ambiente
    scene black with fade
    "..."
    pause 1.2

    jump scene_2_escritorio


# Formulário original (input + menu). Fica como alternativa se a tela do
# currículo devolver algo inválido, e preserva o caminho de saves antigos.
label scene_1_quarto_curriculo_legado:
    # Nome opcional (vazio vira Alex). O nome aparece nas falas, então { e [
    # não podem entrar: viram tags ou interpolação do Ren'Py.
    $ player_name = renpy.input(_("Nome do personagem (opcional; tecle Enter para usar Alex):"), length=24, exclude="{}[]\\")
    $ player_name = player_name.replace("{", "").replace("[", "").strip() or "Alex"

    menu:
        "Qual seu gênero?"
        "Feminino":
            $ player_gender = "Feminino"
        "Masculino":
            $ player_gender = "Masculino"
        "Outro":
            $ player_gender = "Outro"
    $ advance_minutes(2)
    return


# Menu original das três vagas. Só roda se o portal não devolver uma rota.
label scene_1_quarto_vaga_legado:
    menu:
        "Para qual vaga deseja se candidatar?"
        "1. Participar do desenvolvimento de um sistema web para a área da saúde, em parceria com uma universidade":
            $ chosen_job = "saude"
            "Você sente um frio na barriga, mas a ideia de contribuir em um projeto que pode impactar a vida das pessoas te anima."
            "{i}Projeto: Desenvolvimento do ByeByeFumo – sistema web para acompanhamento clínico de pacientes do [NOME_INSTITUTO_SAUDE].{/i}"
            "O desafio é grande: envolverá desde a coleta de requisitos com profissionais de saúde até o desenvolvimento de dashboards e integração com um app de celular."
            "A possibilidade de aprendizado técnico e impacto social é ainda maior."
        "2. Desenvolvimento mobile em uma startup de tecnologia voltada para educação financeira":
            $ chosen_job = "startup"
            "{i}Vaga: estágio em desenvolvimento mobile na GranaGo, que faz o app de mesmo nome para universitários controlarem os gastos do mês.{/i}"
            "Startups costumam ser ambientes dinâmicos e cheios de desafios."
            "Quem sabe seja a chance de crescer rápido e aprender com um time enxuto e criativo?"
        "3. Estágio em manutenção de sistemas legados em uma grande corporação nacional":
            $ chosen_job = "corporativo"
            "{i}Vaga: estágio no Grupo Vértice, distribuidora de energia, na equipe que mantém o SGC, o sistema de chamados internos usado desde 2008.{/i}"
            "Estabilidade, benefícios e a experiência de atuar em uma empresa tradicional." id scene_1_quarto_824b7f29
            "Talvez seja uma boa forma de entender a rotina e os processos de equipes grandes."
    return
