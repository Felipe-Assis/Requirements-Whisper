# st_08_casa_sem2.rpy
# Rota Startup, semana 2, sexta, 20h00 a 22h00. Bíblia: docs/rotas/startup.md (st_08).

label st_08_casa_sem2:
    $ set_available("all")
    if im_retorno_apresentado(2):
        $ time_at_least(19, 10)
        play music music_home_dreamy fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        "{i}Sexta à noite. Em casa, você confere as anotações: o almoço duplicado da [NOME_ST_ESTUDANTE], a exclusão com confirmação, o total confiável e as quatro colunas da parede de vidro.{/i}"
        $ anotacoes_disponiveis.add("st_doc_anotacoes_sem2")
        window hide
        call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem2"))
        window show
        "{i}O celular vibra antes de você fechar o caderno.{/i}"
    else:
        $ set_time(20, 0)

        play music music_streets_focused fadein 1.0
        scene bg ponto_noite_onibus
        with (fade if im_animacoes_ligadas() else None)

        play sound "audio/effects/bus.ogg"
        "{i}Sexta-feira, oito da noite. O ônibus sai de Botafogo devagar, preso no trânsito da praia. Você abre o notebook no colo.{/i}"
        "{i}As anotações da semana estão ali, em ordem:{/i}"
        $ anotacoes_disponiveis.add("st_doc_anotacoes_sem2")
        window hide
        call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem2"))
        window show
        $ cam25_foco(0.36, 0.42, 1.10, t=4.0)
        "{i}Quando o ônibus entra no túnel, você olha o celular por reflexo. O app está quieto. Desta vez, nada para lançar.{/i}"

        $ cam25_sai(1.0)
        if not im_retorno_apresentado(2):
            $ advance_minutes(50)
            call cenario_chegada("republica", forcar=True) from _st_s2_casa_legada

        play music music_home_dreamy fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)

        "{i}Em casa, mochila na cadeira, tênis largados no canto. O celular vibra antes de você sentar.{/i}"
    call mensagem_recebida_entrada("st_estudante") from _feedback_st_08_casa_sem2_35
    show st_estudante portrait at retrato_remoto
    with dissolve
    if im_ja_feita(2, "conversar", None, "st_estudante", "startup"):
        st_estudante "(mensagem) lembra do caderno que vc viu hj? Achei a página do almoço duplicado"
        $ papo_guardar("st_estudante", "chega:st_s2_caderno")
    else:
        st_estudante "(mensagem) oi! Lembrei de uma coisa depois da entrevista. Olha isso aqui"
        $ papo_guardar("st_estudante", "chega:st_s2_caderno")
    "{i}Chega uma foto: um caderno de papel com capa de flores, cada página dividida em data, gasto e valor. Bandejão, R$ 4,50. Ônibus, R$ 4,30. Xerox, R$ 3.{/i}"
    st_estudante "(mensagem) é aqui que eu confiro quando o app erra, toda noite. Minha colega de república tb faz isso"
    $ conversa_entregar("st_estudante", "st_s2_caderno:foto", "st_estudante", __("📷 Bandejão, R$ 4,50. Ônibus, R$ 4,30. Xerox, R$ 3"), lida=True)
    $ papo_guardar("st_estudante", "st_s2_caderno:2")
    hide st_estudante
    with dissolve
    $ cam25_foco(0.64, 0.46, 1.10, t=4.0)
    "{i}Ela lança no app e toda noite confere tudo de novo no caderno. Solução de contorno: o que a pessoa inventa quando o sistema não dá conta.{/i}"

    $ cam25_sai(1.0)
    $ advance_minutes(15)
    if not st_horario_ao_vivo:
        call mensagem_recebida_entrada("st_techlead") from _feedback_st_08_casa_sem2_46
        show st_techlead portrait at retrato_remoto
        with dissolve
        st_techlead "(mensagem) Boa noite, [player_name]. A [NOME_ST_QUALIDADE] me contou do gasto duplicado no túnel."
        $ papo_guardar("st_techlead", "chega:st_s2_horario")
        st_techlead "(mensagem) Fiquei curioso com uma coisa. Você lembra a hora exata em que isso aconteceu? Queria cruzar o horário com os registros do servidor."
        $ papo_guardar("st_techlead", "st_s2_horario:2")
        if st_incidente_sabado:
            "{i}Você confere a anotação da semana passada e responde: sábado, por volta das 19h40, entrando no túnel, lanche de R$ 7, dois toques em Salvar.{/i}"
            $ papo_responder("st_techlead", "st_s2_horario:eu", _("Sábado, por volta das 19h40, entrando no túnel. Lanche de R$ 7, dois toques em Salvar."))
        else:
            "{i}Você confere a anotação da semana passada e responde: sexta, por volta das 19h40, entrando no túnel, lanche de R$ 7, dois toques em Salvar.{/i}"
            $ papo_responder("st_techlead", "st_s2_horario:eu", _("Sexta, por volta das 19h40, entrando no túnel. Lanche de R$ 7, dois toques em Salvar."))
        st_techlead "(mensagem) Perfeito. Com o horário eu já sei onde procurar. Vou cruzar com os registros e te chamo quando tiver uma resposta."
        $ papo_guardar("st_techlead", "st_s2_horario:3")
        $ add_friendship_point("st_techlead", 1)
    hide st_techlead
    with dissolve

    $ advance_minutes(20)
    "{i}Você abre os slides da disciplina de Engenharia de Software. Na aula de elicitação, a lista de técnicas parecia simples: entrevista, questionário, observação, análise de documentos.{/i}"
    "{i}Na prática, elas se misturaram na mesma semana. As 37 avaliações apontaram onde cavar. A entrevista explicou por quê. E o caderno da [NOME_ST_ESTUDANTE] mostrou o que ela faz quando ninguém está olhando.{/i}"
    call momento_mudei_de_numero from _momento_numero_startup
    "A foto do caderno da [NOME_ST_ESTUDANTE] ficou no Papo. São duas na mesma república conferindo as contas do app no papel."

    call screen contacts_screen

    window hide
    pause 0.8
    window show

    $ advance_minutes(35)
    "{i}Você fecha o notebook e pega o seu caderno de papel. Na última página, anota à mão a pergunta para a próxima entrevista. “Posso ver onde você anota?”{/i}"

    scene black
    show ultima_imagem st_2
    with fade

    window hide
    pause 1.0
    window show

    "{i}Fim da Semana 2\n\nA [NOME_ST_ESTUDANTE] lança tudo no app e confere no caderno. Toda noite.{/i}"
    hide ultima_imagem
    with dissolve

    return
