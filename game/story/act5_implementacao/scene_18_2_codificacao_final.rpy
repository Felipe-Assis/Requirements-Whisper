label scene_18_2_codificacao_final:
    $ cena_dia("quarta")
    $ set_time(7, 50)
    call cidade_passagem("fachada", "predio_projeto") from _cv_sa_manha_seguinte
    scene bg escritorio_interior_manha_ocupado
    with fade

    $ set_time(8, 0)
    $ advance_minutes(11)
    play sound "audio/effects/teclado.ogg"
    "{i}Depois de uma boa noite de sono, você chega cedo ao escritório com uma meta: finalizar o módulo de cadastro de pacientes com o máximo de qualidade.{/i}"
    scene bg escritorio_manha_bancada
    show developer_coding mesa serious at sa_lugar(left_zoom)
    show developer_test enthusiastic at sa_lugar(right_zoom)
    with corte_de_plano

    $ cam25_foco(0.33, 0.34, 1.20, t=2.5)
    developer_coding "Vai com calma agora. Revisa um pedaço de cada vez. Às vezes é um detalhe que faz o cadastro parar de funcionar." id scene_18_2_codificacao_final_282f6f9a
    show developer_test confident at sa_lugar(right_zoom)
    $ cam25_sai(2.0)
    developer_test "Quer revisar junto? Eu tô por aqui. Vai que eu acho um bug que você não viu!" id scene_18_2_codificacao_final_dca0a7f3

    call sa_oficina_cadastro from _s18_2_oficina_cadastro
    call sa_evo_comparar_fichas from _s18_2_evo_comparar
    call sa_recusa_animada from _s18_2_recusa_animada

    # Mini-game visual: revisão/correção final
    "{i}Você abre o PR (Pull Request) no sistema de versionamento para a revisão final.{/i}"
    "{i}No diff, identifica:\n1. Função pouco legível\n2. Campo sem validação\n3. Documentação técnica desatualizada{/i}"

    $ revisoes_realizadas = []
    $ revisoes_restantes = ["função", "validação", "documentação"]

    $ revisoes = 0
    while revisoes < 2:
        menu (tipo="trabalho"):
            "Qual revisão deseja fazer agora?"
            "Refatora a função para código limpo." if "função" in revisoes_restantes:
                $ revisoes_realizadas.append("função")
                $ revisoes_restantes.remove("função")
                show developer_coding mesa positive at sa_lugar(left_zoom)
                developer_coding "Agora sim. Daqui a um ano você abre esse código e ainda entende." id scene_18_2_codificacao_final_ef7e728c
                $ add_friendship_point("developer_coding", 1)
            "Adiciona validação ao campo." if "validação" in revisoes_restantes:
                $ revisoes_realizadas.append("validação")
                $ revisoes_restantes.remove("validação")
                show developer_test thinking at sa_lugar(right_zoom)
                developer_test "Boa! Sem validação, qualquer coisa que a pessoa digita errado passa. Agora não passa mais." id scene_18_2_codificacao_final_ad1a66d2
                $ add_friendship_point("developer_test", 1)
            "Chama [NOME_DEVELOPER_QUALITY] para revisar documentação." if "documentação" in revisoes_restantes:
                $ revisoes_realizadas.append("documentação")
                $ revisoes_restantes.remove("documentação")
                show developer_quality positive at sa_lugar(center_zoom)
                with dissolve
                developer_quality "Que bom que me chamou! Com a documentação clara, o suporte anda mais rápido, e quem chegar na equipe não fica sem saber por onde começar." id scene_18_2_codificacao_final_9c330d32
                $ add_friendship_point("developer_quality", 1)
                hide developer_quality
                with dissolve
            "Pede dica para [NOME_DEVELOPER_AI] sobre automação de testes." if "automacao" not in revisoes_realizadas:
                $ revisoes_realizadas.append("automacao")
                show developer_ai positive at sa_lugar(center_zoom)
                with dissolve
                developer_ai "Se quiser, eu te passo um script que roda os cenários de teste sozinho!" id scene_18_2_codificacao_final_0bb5b41d
                developer_ai "Mas ele só ajuda a achar o bug, tá? Corrigir o que já tá no diff ainda é com você."
                hide developer_ai
                with dissolve
                $ add_friendship_point("developer_ai", 1)
        $ revisoes += 1

    # Visual do checklist de revisão
    "{i}Checklist de revisão preenchido:{/i}"
    if "função" in revisoes_realizadas:
        "✔ Função refatorada"
    else:
        "✖ Falta refatorar a função"
    if "validação" in revisoes_realizadas:
        "✔ Validação implementada"
    else:
        "✖ Falta implementar a validação"
    if "documentação" in revisoes_realizadas:
        "✔ Documentação revisada"
    else:
        "✖ Falta revisar a documentação"
    pause 0.7

    # Feedback de outro NPC para dinâmica
    show developer_requirements positive at sa_lugar(right_zoom2)
    with dissolve
    $ cam25_foco(0.88, 0.32, 1.18)
    developer_requirements "Confere com os requisitos antes de entregar, gente! Qualquer dúvida, me chama." id scene_18_2_codificacao_final_868ff451
    hide developer_requirements with dissolve
    $ cam25_sai()

    # Padding: escolha de entrega
    menu (tipo="trabalho"):
        "Como você encaminha o módulo para a equipe?"
        "Faz uma demo para a equipe antes de dar merge.":
            show developer_coding mesa positive at sa_lugar(left_zoom)
            developer_coding "Boa. Na demo todo mundo vê, e quem tiver reclamação já fala na hora." id scene_18_2_codificacao_final_bd157128
            show developer_test positive at sa_lugar(right_zoom)
            developer_test "Assim a gente ainda aprende como você resolveu!" id scene_18_2_codificacao_final_c9f47bee
            $ add_friendship_point("developer_coding", 1)
            $ add_friendship_point("developer_test", 1)
            $ entrega_pr = "demo"
        "Comenta no pull request e detalha as decisões tomadas.":
            show developer_coding mesa positive at sa_lugar(left_zoom)
            developer_coding "Boa. Quando eu for revisar o código, já vou saber por que você fez assim."
            $ add_friendship_point("developer_coding", 1)
            $ entrega_pr = "pr"
        "Entrega direto, mas deixa um recado avisando no grupo.":
            show developer_test thinking at sa_lugar(right_zoom)
            developer_test "Avisar é bom, mas da próxima chama alguém pra revisar antes. Evita susto!" id scene_18_2_codificacao_final_6b52789d
            $ add_friendship_point("developer_test", 1)
            $ entrega_pr = "direto"

    hide developer_coding
    hide developer_test
    with dissolve

    # Listagem lida do ensaio da bancada após a entrega, sem a captura antiga.
    show screen sa_cadastro_demonstracao("entrega")
    "{i}Após a entrega para revisão, você acessa a listagem do módulo. A bancada conserva a sequência e os testes ensaiados; suas pendências seguem no notebook.{/i}"
    hide screen sa_cadastro_demonstracao
    pause 0.7

    if len(revisoes_realizadas) - revisoes_realizadas.count("automacao") == 2:
        if "função" in revisoes_realizadas and "validação" in revisoes_realizadas:
            "Você refatorou a função e colocou a validação no campo."
            $ inventario.append("badge_codigo_limpo")
            # Com a função refatorada e a validação no lugar, os bugs de ontem
            # foram corrigidos: o caminho do descanso também chega ao selo.
            $ bugs_detectados = 0
            if "selo_codigo_sem_bugs" not in inventario:
                "Os bugs encontrados ontem foram corrigidos na revisão. Você ganhou o selo 'Código sem Bugs' no inventário."
                $ inventario.append("selo_codigo_sem_bugs")
    else:
        "Você fez uma revisão essencial. Ainda ficaram pontos abertos no diff." id scene_18_2_codificacao_final_08ecdfff

    if entrega_pr == "demo":
        show developer_test positive at sa_lugar(right_zoom)
        with dissolve
        developer_test "Volta um passo? Quero anotar como você chegou nisso." id scene_18_2_codificacao_final_b1a74adf
        hide developer_test
        with dissolve
        $ inventario.append("badge_demo_colaborativa")
    elif entrega_pr == "pr":
        show developer_coding mesa positive at sa_lugar(left_zoom)
        with dissolve
        developer_coding "Li no PR por que você fez assim. Nem precisei te procurar pra tirar a dúvida." id scene_18_2_codificacao_final_6a9fa60c
        hide developer_coding
        with dissolve
        $ inventario.append("badge_pr_transparente")

    # Recompensa de quem descansou
    "{i}Você solta os ombros e tira as mãos do teclado por um instante.{/i}" id scene_18_2_codificacao_final_813b1c09
    $ inventario.append("mindfulness_dev")

    # Feedback dos membros
    show developer_quality positive at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.76, 0.34, 1.14)
    developer_quality "Parabéns! Dá gosto de ver o cuidado que você tem com isso." id scene_18_2_codificacao_final_b2ab69bb
    hide developer_quality
    show developer_ai mesa positive at sa_lugar(left_zoom)
    with dissolve
    $ cam25_foco(0.33, 0.34, 1.14)
    developer_ai "Na próxima sprint, bora automatizar mais um pedaço desse fluxo?" id scene_18_2_codificacao_final_c06b73d7
    hide developer_ai
    with dissolve
    $ cam25_sai()

    play sound "audio/effects/feedback_positive.ogg"
    $ time_at_least(15, 0)
    $ advance_minutes(17)
    scene bg escritorio_interior_tarde_ocupado
    with passa_o_tempo

    "Módulo entregue e feedback recebido. O checklist mostra o que você revisou e o que ficou por fazer." id scene_18_2_codificacao_final_1b511769

    # Fechamento da semana
    play music music_home_reflecting fadeout 1.0 fadein 1.2
    $ advance_minutes(12)
    scene expression interior_exploracao_fundo("quarto") as bg
    with fade

    $ set_available('all')
    "{i}Em casa, você fecha o notebook mais cedo do que ontem.{/i}" id scene_18_2_codificacao_final_fa8893ef

    call fecha_semana("sa_6") from _fecha_scene_18_2_codificacao_final
    "{i}Fim da Semana 6\n\nO cadastro de pacientes foi entregue depois de uma noite bem dormida.{/i}" id scene_18_2_codificacao_final_eb34320e
    hide ultima_imagem
    with dissolve

    return
