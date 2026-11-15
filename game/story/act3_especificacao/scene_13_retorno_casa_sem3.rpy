label scene_13_retorno_casa_sem3:
    # Tempo livre da semana 3 (sexta, 15h; a especificação foi na véspera).
    call im_intermissao(3) from _im_saude_s3
    $ time_at_least(18, 0)
    $ set_available('all')

    play music music_streets_focused fadein 1.0
    scene bg transito_noite
    with (dissolve if im_animacoes_ligadas() else None)

    $ advance_minutes(32)
    "{i}Mais um fim de tarde. O ônibus está cheio, mas você encontra um assento e coloca os fones de ouvido, olhando as luzes da cidade.{/i}"
    "{i}A cabeça ainda gira com as revisões feitas na especificação dos requisitos, as dicas dos colegas e as pequenas conquistas do dia.{/i}"

    play music music_home_reflecting fadein 1.5
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)
    $ advance_minutes(20)

    "{i}De volta ao seu quarto, você larga a mochila e liga o notebook para revisar o documento finalizado durante o expediente.{/i}"
    show item notebook_aberto as notebook at notebook_na_mesa
    pause 0.6

    "{i}Ao reler cada item, você lembra de uma conversa recente com [NOME_DEVELOPER_QUALITY]:{/i}" id scene_13_retorno_casa_sem3_d4782c6f
    window hide
    pause 0.8
    window show

    "\"Requisito bom não é só texto bonito, é clareza para todo mundo. Se o tester e o programador entendem igual, já ganhou metade da batalha!\""

    "{i}Você aproveita para anotar algumas dicas práticas que ouviu hoje:{/i}" id scene_13_retorno_casa_sem3_627b7074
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

    "{i}Documentação não serve só para auditar ou apresentar: ela é memória coletiva, base para testes e para evoluir o sistema sem medo no futuro.{/i}"

    "{i}Você reflete sobre como a prática do projeto faz tudo aquilo fazer sentido — e que, por mais que documentar pareça trabalhoso, é o que torna o desenvolvimento possível em equipe.{/i}"

    "{i}Antes de dormir, recebe uma mensagem rápida do grupo da equipe:{/i}"
    call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_13_retorno_casa_sem3_52
    show developer_requirements portrait at retrato_remoto
    developer_requirements "(mensagem no grupo) Pessoal, parabéns pelo empenho nesta semana! Documento ficou ótimo. Semana que vem, seguimos para a próxima etapa juntos!"
    hide developer_requirements

    "{i}O projeto está chegando na parte crítica. Talvez seja bom falar com mais alguém da equipe antes de dormir.{/i}"

    hide notebook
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
