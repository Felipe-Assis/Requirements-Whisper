label scene_9_retorno_casa_sem2:
    # Tempo livre da semana 2 (fim da tarde do dia da entrevista).
    call im_intermissao(2) from _im_saude_s2
    $ time_at_least(18, 0)
    $ set_available('all')
    if im_retorno_apresentado(2):
        "{i}Na volta, você relembrou as conversas com as profissionais e os pontos levantados na entrevista.{/i}"
    else:
        $ time_at_least(21, 0)
        play music music_streets_focused fadein 1.0
        scene bg transito_noite
        with (dissolve if im_animacoes_ligadas() else None)

        $ advance_minutes(35)
        "{i}O dia da entrevista chega ao fim. Você embarca em um ônibus lotado, o cansaço pesando nas costas, mas a mente cheia de ideias.{/i}"
        play sound "audio/effects/bus.ogg"
        pause 1.0

        # Do lado de dentro: a cidade corre nas janelas.
        scene bg onibus_noite
        with corte_de_plano
        "{i}Enquanto olha pela janela e observa as luzes da cidade, você relembra os principais pontos levantados nas conversas com os stakeholders.{/i}"
        "{i}Aos poucos, o trajeto para casa se torna um momento de reflexão silenciosa.{/i}"
        $ advance_minutes(25)
        call cenario_chegada("republica", forcar=True) from _sa_s2_casa_legada


    play music music_home_reflecting fadein 1.5
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}Já no seu quarto, você coloca a mochila sobre a cama, abre o notebook e revisa cada anotação feita ao longo do dia.{/i}"
    scene bg quarto_noite_mesa
    $ cam25_foco(0.35, 0.55, 1.18, t=0, desfoque=3.0)
    with corte_de_plano
    $ cam25_sai(3.5)
    pause 0.7

    "{i}Você lê atentamente:{/i}"
    $ anotacoes_disponiveis.add("sa_doc_anotacoes_sem2")
    window hide
    call screen av_documento_tela(anotacoes_documento("sa_doc_anotacoes_sem2"))
    window show

    "{i}Faz pequenas correções nos requisitos, anotando os exemplos reais que ouviu — como o histórico perdido quando o sistema travou no plantão e o dado alterado sem registro de quem mudou.{/i}"

    "{i}Para não esquecer, decide criar um checklist rápido para as próximas entrevistas: sempre perguntar por situações concretas, explorar não só o que o usuário deseja, mas também o que realmente precisa no dia a dia.{/i}" id scene_9_retorno_casa_sem2_29b26bc1
    $ advance_minutes(10)

    call momento_mudei_de_numero from _momento_numero_saude
    scene bg quarto_noite
    with corte_de_plano
    $ cam25_foco(0.7, 0.4, 1.10, t=6.0, desfoque=0.0)
    "{i}Antes de dormir, abre o celular e lê algumas anotações antigas da disciplina de Engenharia de Software.{/i}"
    $ cam25_sai()
    "Quem será que ainda está online?"

    scene bg quarto_noite
    with corte_de_plano
    call presenca_elenco_conversa(2) from _presenca_saude_s2
    call screen contacts_screen

    window hide
    pause 0.8
    window show

    "Você compara o que viu hoje com o que aprendeu na universidade:\n\n{i}Na teoria, elicitar requisitos parece simples: basta fazer as perguntas certas. Na prática, cada resposta traz novos desafios e pontos de vista. Entender o contexto do usuário faz toda a diferença.{/i}"

    "{i}Contente com o progresso, você fecha o notebook, prepara tudo para o dia seguinte e se permite finalmente descansar.{/i}"

    play music music_home_dreamy fadein 1.0
    scene black
    with fade

    window hide
    pause 1.0
    window show

    "Fim da Semana 2\n\nAprendizado: Técnicas de entrevista são essenciais, mas a empatia e a escuta ativa são o que realmente tornam um bom analista de requisitos."

    return
