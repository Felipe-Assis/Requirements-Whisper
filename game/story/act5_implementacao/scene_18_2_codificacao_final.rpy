label scene_18_2_codificacao_final:
    play music music_office_concentrated_2 fadein 1.0
    $ set_time(7, 50)
    call cidade_passagem("fachada", "predio_projeto") from _cv_sa_manha_seguinte
    scene bg escritorio_interior_manha_ocupado
    with dissolve

    $ set_time(8, 0)
    $ advance_minutes(11)
    play sound "audio/effects/teclado.ogg"
    "{i}Depois de uma boa noite de sono, você chega cedo ao escritório com uma meta: finalizar o módulo de cadastro de pacientes com o máximo de qualidade.{/i}"
    scene bg escritorio_manha_bancada
    show developer_coding mesa serious at sa_lugar(left_zoom)
    show developer_test enthusiastic at sa_lugar(right_zoom)
    with corte_de_plano

    $ cam25_foco(0.33, 0.34, 1.20, t=2.5)
    developer_coding "Foco total agora, [player_name]. Lembre-se: pequenas revisões fazem grande diferença!"
    show developer_test confident at sa_lugar(right_zoom)
    $ cam25_sai(2.0)
    developer_test "Se quiser revisar juntos, estou por aqui. Vários olhos enxergam mais bugs!"

    call sa_oficina_cadastro from _s18_2_oficina_cadastro
    call sa_evo_comparar_fichas from _s18_2_evo_comparar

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
                developer_coding "Excelente! Código limpo facilita a vida de todo mundo, inclusive a sua no futuro."
                $ add_friendship_point("developer_coding", 1)
            "Adiciona validação ao campo." if "validação" in revisoes_restantes:
                $ revisoes_realizadas.append("validação")
                $ revisoes_restantes.remove("validação")
                show developer_test thinking at sa_lugar(right_zoom)
                developer_test "Boa! Validação previne bugs e problemas para o usuário final."
                $ add_friendship_point("developer_test", 1)
            "Chama [NOME_DEVELOPER_QUALITY] para revisar documentação." if "documentação" in revisoes_restantes:
                $ revisoes_realizadas.append("documentação")
                $ revisoes_restantes.remove("documentação")
                show developer_quality positive at sa_lugar(center_zoom)
                developer_quality "Ótima iniciativa! Documentação clara agiliza suporte e facilita onboarding de novos devs."
                $ add_friendship_point("developer_quality", 1)
                hide developer_quality
            "Pede dica para [NOME_DEVELOPER_AI] sobre automação de testes." if "automacao" not in revisoes_realizadas:
                $ revisoes_realizadas.append("automacao")
                show developer_ai positive at sa_lugar(center_zoom)
                developer_ai "Se quiser, te passo um script para rodar cenários de teste automaticamente!"
                developer_ai "Só que o script ajuda a achar bug, não corrige o que já está no diff, viu?"
                hide developer_ai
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
    developer_requirements "Lembrem sempre de alinhar as implementações aos requisitos! Qualquer dúvida, me chama."
    hide developer_requirements with dissolve
    $ cam25_sai()

    # Padding: escolha de entrega
    menu (tipo="trabalho"):
        "Como você encaminha o módulo para a equipe?"
        "Faz uma demo para a equipe antes de dar merge.":
            show developer_coding mesa positive at sa_lugar(left_zoom)
            developer_coding "Ótima prática! Demonstração facilita feedback imediato e fortalece o trabalho em equipe."
            show developer_test positive at sa_lugar(right_zoom)
            developer_test "Assim todo mundo aprende com a solução!"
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
            developer_test "Importante avisar, mas tente sempre garantir uma revisão coletiva antes. Previne sustos!"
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

    # Estatísticas finais e feedback
    "Resumo da revisão:"
    if len(revisoes_realizadas) - revisoes_realizadas.count("automacao") == 2:
        "Você concluiu 2 revisões essenciais!"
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
        "Sua demonstração foi elogiada por todos!"
        $ inventario.append("badge_demo_colaborativa")
    elif entrega_pr == "pr":
        "Documentação detalhada do PR facilita a vida da equipe!"
        $ inventario.append("badge_pr_transparente")

    # Reflexão e recompensa extra para quem não se exauriu
    "Descansar antes de programar fez diferença. Sua mente está mais clara, e os colegas elogiam sua responsabilidade."
    "Você ganha o item 'Mindfulness Dev' no inventário."
    $ inventario.append("mindfulness_dev")

    # Feedback dos membros
    show developer_quality positive at sa_lugar(right_zoom)
    $ cam25_foco(0.76, 0.34, 1.14)
    developer_quality "Parabéns, [player_name]! Seu compromisso com qualidade inspira o time."
    hide developer_quality
    show developer_ai mesa positive at sa_lugar(left_zoom)
    $ cam25_foco(0.33, 0.34, 1.14)
    developer_ai "Bora pensar juntos em automatizar ainda mais o fluxo na próxima sprint!"
    $ cam25_sai()
    hide developer_ai

    play sound "audio/effects/feedback_positive.ogg"
    $ time_at_least(15, 0)
    $ advance_minutes(17)
    scene bg escritorio_interior_tarde_ocupado
    with fade

    "Módulo entregue e feedback recebido. O checklist mostra o que você revisou e o que ficou por fazer." id scene_18_2_codificacao_final_1b511769
    "{i}Você percebe como pequenas melhorias cotidianas levam a grandes resultados no longo prazo.{/i}"

    # Fechamento da semana
    play music music_home_reflecting fadein 1.2
    $ advance_minutes(12)
    scene expression interior_exploracao_fundo("quarto") as bg
    with fade

    $ set_available('all')
    "{i}Em casa, você reflete sobre como descansar, planejar e revisar cada parte do código mudou a forma de encarar o projeto.{/i}"
    "{i}A teoria de boas práticas faz ainda mais sentido após superar um ciclo intenso de codificação.{/i}"

    window hide
    pause 1.1
    window show

    "{i}Fim da Semana 6\n\nAprendizado: Aplicar o que aprendeu na universidade traz confiança para inovar, resolver problemas e crescer na carreira de verdade.{/i}"

    return
