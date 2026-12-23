label scene_13_retorno_casa_sem3:
    # Tempo livre da semana 3 (sexta, 15h; a especificação foi na véspera).
    call im_intermissao(3) from _im_saude_s3
    $ time_at_least(18, 0)
    $ set_available('all')

    if im_retorno_apresentado(3):
        scene bg quarto_noite
        with fade
        "{i}É sexta, fim de tarde. Já em casa, você tira o notebook da mochila.{/i}"
    else:
        play music music_streets_focused fadein 1.0
        scene bg transito_noite
        with (dissolve if im_animacoes_ligadas() else None)

        $ advance_minutes(32)
        "{i}Sexta, fim de tarde. O ônibus está cheio, mas você encontra um assento e coloca os fones de ouvido, olhando as luzes da cidade.{/i}" id scene_13_retorno_casa_sem3_b8360a73
        scene bg onibus_noite
        with corte_de_plano
    "{i}Você ainda pensa na revisão de quinta. Como será que alguém de fora da equipe vai entender a especificação?{/i}" id scene_13_retorno_casa_sem3_406ccac4

    play music music_home_reflecting fadein 1.5
    if not im_retorno_apresentado(3):
        $ advance_minutes(20)
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)

    "{i}No seu quarto, você abre o documento de ontem no notebook.{/i}" id scene_13_retorno_casa_sem3_d7f7994d
    scene bg quarto_noite_mesa
    $ cam25_foco(0.2, 0.45, 1.12, t=0, desfoque=0.0)
    with corte_de_plano
    $ cam25_foco(0.8, 0.45, 1.12, t=9.0, desfoque=0.0)
    pause 0.6

    "{i}Ao reler cada item, você lembra de uma conversa recente com [NOME_DEVELOPER_QUALITY]:{/i}" id scene_13_retorno_casa_sem3_d4782c6f
    window hide
    pause 0.8
    window show

    "\"Requisito bom não é só texto bonito, é clareza para todo mundo. Se o tester e o programador entendem igual, já ganhou metade da batalha!\""

    $ cam25_sai()
    "{i}Você aproveita para anotar algumas dicas práticas daquela conversa.{/i}" id scene_13_retorno_casa_sem3_627b7074
    window hide
    pause 0.7
    window show

    $ anotacoes_disponiveis.add("sa_doc_dicas_sem3")
    window hide
    call screen av_documento_tela(anotacoes_documento("sa_doc_dicas_sem3"))
    window show

    "{i}Abre seu aplicativo de notas e compara com o material da disciplina de Engenharia de Software. Um trecho chama a atenção:{/i}" id scene_13_retorno_casa_sem3_8016b644
    window hide
    pause 0.7
    window show

    $ cam25_foco(0.35, 0.5, 1.16, t=6.0)
    "{i}Documentação não serve só para auditar ou apresentar: ela é memória coletiva, base para testes e para evoluir o sistema sem medo no futuro.{/i}"

    "{i}Você reflete sobre como a prática do projeto faz tudo aquilo fazer sentido — e que, por mais que documentar pareça trabalhoso, é o que torna o desenvolvimento possível em equipe.{/i}"

    $ cam25_sai()
    "{i}Antes de dormir, recebe uma mensagem rápida do grupo da equipe:{/i}"
    call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_13_retorno_casa_sem3_52
    show developer_requirements portrait at retrato_remoto
    developer_requirements "(mensagem no grupo) Pessoal, parabéns pelo empenho nesta semana! Documento ficou ótimo. Semana que vem, seguimos para a próxima etapa juntos!"
    hide developer_requirements

    "{i}O projeto está chegando na parte crítica. Talvez seja bom falar com mais alguém da equipe antes de dormir.{/i}"

    scene bg quarto_noite
    with corte_de_plano
    call presenca_elenco_conversa(3) from _presenca_saude_s3
    call screen contacts_screen


    play music music_home_dreamy fadein 1.0
    scene black
    with fade
    window hide
    pause 1.1
    window show

    "Fim da Semana 3\n\nAprendizado: A clareza na documentação é o elo entre a teoria da engenharia de software e a eficiência da equipe. Especificar bem hoje é evitar retrabalho e garantir qualidade amanhã."

    return
