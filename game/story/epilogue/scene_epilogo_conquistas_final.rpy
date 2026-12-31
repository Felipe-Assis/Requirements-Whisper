label scene_epilogo_conquistas_final:
    scene bg tela_conquistas
    show screen epilogo_titulo
    with fade

    # Chegar ao fim das oito semanas é fato; aprovação técnica fica no cartão ao lado.
    "Parabéns por chegar ao fim das oito semanas, [player_name]."
    hide screen epilogo_titulo

    $ projeto_registrar_resultado_historico(current_route())
    $ autosave_solicitar(_("Semana {n} concluída").format(n=8))
    # A demonstração completa (projeto_painel) é consulta no notebook do quarto.

    call favores_epilogo_oferecer from _epilogo_favores_oferecer

    # O dia seguinte: finais de carreira e de vida, e a retrospectiva com o ranking
    # (desfecho.rpy e scripts/mechanics/finais_tela.rpy). O notebook do quarto a reabre.
    call finais_desfecho from _epilogo_finais_desfecho

#     # Tela de conquistas/troféus
#     "Veja algumas das conquistas desbloqueadas ao longo do jogo:"
#
#     if "badge_devops" in inventario:
#         "🏅 DevOps Visionário — Você liderou a adoção de automação, Docker e pipelines modernos!"
#     if "badge_bug_buster" in inventario:
#         "🔎 Caçador(a) de Bugs — Detectou e solucionou bugs críticos sob pressão."
#     if "badge_team_work" in inventario:
#         "🤝 Trabalho em Equipe — Você buscou colaboração nas horas decisivas."
#     if "badge_resiliencia" in inventario:
#         "🛡️ Resiliência — Priorizou segurança, preferindo rollback seguro a deploy apressado."
#     if "selo_codigo_sem_bugs" in inventario:
#         "✅ Código sem Bugs — Seu código passou nos testes sem falhas críticas."
#     if "conquista_bug_vuln" in inventario:
#         "🔐 Segurança de Verdade — Identificou vulnerabilidades e fortaleceu o sistema."
#     if "mindfulness_dev" in inventario:
#         "🧘 Mindfulness Dev — Soube equilibrar saúde, descanso e produtividade."
#     if "badge_pr_transparente" in inventario:
#         "📝 PR Transparente — Explicou suas decisões técnicas de modo claro para toda a equipe."
#     if "badge_demo_colaborativa" in inventario:
#         "🎤 Demo Colaborativa — Apresentou suas soluções e envolveu toda a equipe nas decisões."
#     if "checklist_qualidade" in inventario:
#         "📋 Mestre dos Checklists — Garantiu qualidade do início ao fim."
#
#     "Se não desbloqueou todos os troféus, que tal jogar novamente e buscar caminhos diferentes?"
#
#     window hide
#     pause 1.2
#     window show
#
#     # Depoimentos dos NPCs (personalizados, educativos, curtos)
#     show developer_coding positive at left_zoom
#     developer_coding "Orgulho do seu código, [player_name]! Continue buscando padrões sólidos e clareza."
#     hide developer_coding
#
#     show developer_requirements positive at right_zoom
#     developer_requirements "Ver você evoluir em requisitos e colaboração me inspira. Que venham mais projetos juntos!"
#     hide developer_requirements
#
#     show developer_ai enthusiastic at center_zoom
#     developer_ai "Adorei suas ideias inovadoras! Lembre: criatividade com responsabilidade transforma equipes e sistemas."
#     hide developer_ai
#
#     show developer_quality positive at left_zoom
#     developer_quality "Você mostrou que qualidade é hábito, não exceção. Mantenha esse espírito na sua carreira!"
#     hide developer_quality
#
#     show developer_test enthusiastic at right_zoom
#     developer_test "Aprender testando é o caminho! Espero encontrar seus códigos bem testados por aí."
#     hide developer_test
#
#     show developer_management positive at left_zoom
#     developer_management "Gestão é sobre pessoas e processos — e você mostrou maturidade em ambos. Sucesso!"
#     hide developer_management
#
#     show developer_project thinking at right_zoom
#     developer_project "Documentação, arquitetura, deploy... Você venceu cada etapa. Torcendo pelo seu próximo desafio."
#     hide developer_project
#
#     show developer_security positive at center_zoom
#     developer_security "Você nunca esqueceu da segurança. O mundo precisa de devs assim. Parabéns!"
#     hide developer_security

    $ epi_relogio = show_clock
    if papel_louca is not None:
        $ cozinha_no_epilogo_hora()
        scene bg cozinha_noite
        $ geladeira_prende("noite", "nova")
        with fade
    if "numero" in momentos_vistos and finais_vida() == "turma":
        "{i}Quando a última pessoa vai embora, [NOME_NPC_ROOMMATE] liga para a avó. Desde o susto com o número novo, ele liga de volta para todo mundo, até para ela.{/i}"
    elif "numero" in momentos_vistos:
        "{i}Quando você chega em casa, [NOME_NPC_ROOMMATE] está na cozinha, ao telefone com a avó. Desde o susto com o número novo, ele liga de volta para todo mundo, até para ela.{/i}"
    call papel_no_epilogo from _papel_no_epilogo
    $ show_clock = epi_relogio

    # O quarto à noite: objetos opcionais e "Apagar a luz" (scripts/mechanics/epilogo_vivo.rpy).
    call epilogo_quarto from _epilogo_quarto
    call bastao_dias_depois from _epilogo_bastao_dias_depois

    # No escuro, a vaga que ficou para trás. Recomeçar é uma candidatura nova.
    $ epi_vaga = epi_outra_vaga()
    $ rw_audio_sfx("cell_vibration")
    show screen epilogo_convite(epi_vaga)
    "No escuro, o celular acende uma vez. É o portal de vagas."
    # O cartão sai antes do menu para nunca cobrir as opções; a pergunta fica na fala.
    hide screen epilogo_convite

label epilogo_menu_final:
    $ epi_vaga_fala = "{}: {}".format(epi_vaga["nome"], epi_vaga["pergunta"]) if epi_vaga else ""
    menu:
        "[epi_vaga_fala]"
        "Começar nova partida":
            "Uma nova partida começa na manhã do primeiro dia. O portal mostra as três vagas outra vez, e a candidatura é feita como da primeira vez." id epilogo_menu_final_733607ed
            $ renpy.full_restart()
        "Ver os créditos":
            call creditos_finais from _epilogo_creditos
            if epi_mural_cg:
                # Com foto na parede, o quarto volta aceso. Se ela foi mandada, o coração já está lá.
                $ curta_voltou = True
                scene bg quarto_noite
                with fade
                window hide
                call epilogo_quarto_ficar from _epilogo_quarto_volta
                jump epilogo_menu_final
            scene bg quarto_noite
            show epi_escuro
            with fade
            jump epilogo_menu_final
        "Encerrar por hoje":
            return

label creditos_finais:
    scene bg creditos
    with fade
    "Projeto desenvolvido como Visual Novel Educacional em Engenharia de Software."
    "Roteiro: Felipe Assis| Arte: IA | Programação: Felipe Assis | Personagens e história inspirados em vivências reais."
    "As imagens deste jogo (personagens, cenários e ilustrações) foram geradas com ferramentas de inteligência artificial, a partir de descrições e referências escolhidas para o projeto."
    "Agradecimentos especiais aos colegas, professores e todos que colaboraram direta ou indiretamente."
    "Obrigado por jogar!"
    return
