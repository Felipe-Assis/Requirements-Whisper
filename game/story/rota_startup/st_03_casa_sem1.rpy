label st_03_casa_sem1:
    $ cam_reset(0)
    # Fora do coworking: a equipe toda pode receber mensagem.
    $ set_available("all")
    if im_retorno_apresentado(1):
        scene bg quarto_noite
        with fade
        "{i}De volta à república, você guarda as coisas e descansa depois da semana.{/i}"
        jump .sabado
    # Um save antigo que pulou a intermissão ainda precisa voltar na sexta.
    jump .volta_pulada_legada
label .retorno_legado:
    $ set_time(19, 30)

    play music music_streets_focused fadein 1.5
    scene bg transito_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}Sexta-feira, sete e meia da noite. O ônibus de volta está cheio, mas você consegue um lugar na janela.{/i}"
    "{i}No colo, um pacote de biscoito comprado na saída do coworking: R$ 7. Hora de cumprir o combinado com a Tainá e lançar tudo no beta.{/i}"
    if not im_retorno_apresentado(1):
        $ advance_minutes(10)
    "{i}Você abre o GranaGo, toca no mais, digita 7,00, escolhe Lanche e toca em Salvar.{/i}"
    play sound "audio/effects/bus.ogg"
    "{i}O ônibus entra no túnel. A tela congela, com a rodinha girando.{/i}"
    "{i}Cinco segundos. Dez. Nada. Você toca em Salvar de novo.{/i}"
    stop sound fadeout 1.0
    "{i}Na saída do túnel, o sinal volta e a lista se atualiza.{/i}"
    "{i}Lanche, R$ 7,00. Logo abaixo, de novo: Lanche, R$ 7,00. O total do mês subiu R$ 14.{/i}"
    "{i}Você tenta apagar o segundo. Arrasta para o lado, segura o dedo em cima, abre o item. Não existe opção de excluir.{/i}"
    "{i}É a avaliação que a Lorena leu na segunda: “lancei o almoço duas vezes e não consigo apagar”. Só que agora o lanche é seu.{/i}"
    $ st_viu_duplicado = True
    "{i}Antes que esqueça, você anota no celular: “Sexta, 19h40, dentro do túnel. Sem sinal, toquei Salvar duas vezes. Lanche duplicado, total R$ 14 a mais.”{/i}"
    if not im_retorno_apresentado(1):
        $ advance_minutes(30)

label .chegou:
    play music music_home_reflecting fadein 2.0
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}Em casa, você larga a mochila na cadeira e abre o notebook para revisar a semana.{/i}"
    show item notebook_aberto as notebook at notebook_na_mesa
    show screen memoria_do_dia
    with dissolve
    pause 0.5
    $ anotacoes_disponiveis.add("st_doc_anotacoes_sem1")
    window hide
    call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem1"))
    window show
    "{i}Embaixo, você cola a anotação do ônibus. Tem horário, lugar e o que você fez. Do jeito que a Tainá pediu.{/i}"
    hide screen memoria_do_dia
    hide notebook
    with dissolve
    $ advance_minutes(15)

    call mensagem_recebida_entrada("st_mentora") from _st_s1_mensagem_mentora
    show st_mentora portrait at retrato_remoto
    with dissolve
    st_mentora "(mensagem) Oi, [player_name]! Primeira semana fechada. Segunda de manhã a gente prepara a entrevista com a Bia, uma estudante que usa o beta desde o começo, e com o Vinícius."
    "{i}Você responde contando o lanche duplicado no túnel, com o horário anotado.{/i}"
    st_mentora "(mensagem) Sério? Então você já sentiu na pele o que a gente leu nas avaliações. Guarda essa anotação, segunda ela vai ser útil. Bom descanso!"
    $ add_friendship_point("st_mentora", 1)
    hide st_mentora
    with dissolve
    $ advance_minutes(5)

    "Tem mais gente da equipe online. Talvez valha mandar uma mensagem para alguém."

    call screen contacts_screen

    scene bg cozinha_noite
    with dissolve
    $ advance_minutes(25)
    "{i}Na cozinha, o colega de república esquenta a janta e olha o celular ao mesmo tempo.{/i}"
    show npc_roommate retorno at right_zoom
    "{i}Seu colega está de moletom verde e calça de malha, com a caneca na mão. Os fones descansam no pescoço.{/i}"
    with dissolve
    npc_roommate "E aí, [player_name]! Sobreviveu à primeira semana na startup?"
    call convivencia_trocar_contato("npc_roommate")
    show npc_roommate retorno_thinking
    "{i}Você conta do app e do lanche que apareceu duas vezes.{/i}"
    show npc_roommate retorno_positive
    npc_roommate "Por isso eu controlo tudo numa planilha. App nenhum acerta. Na planilha, se der errado, pelo menos o erro é meu."
    "{i}Ele mostra a planilha: uma aba por mês, cores para cada categoria e uma fórmula só para dividir o aluguel da república.{/i}"
    "{i}Você pensa nos 800 estudantes do beta. Quantos deles mantêm uma planilha escondida porque não confiam no total?{/i}"
    hide npc_roommate
    with dissolve
    $ advance_minutes(45)

    $ rw_player_pause(end_day=True)
    stop music fadeout 1.5
    scene black
    with fade
    window hide
    pause 1.0
    window show

    "{i}Fim da Semana 1\n\nUm MVP é pequeno no escopo, não na qualidade. E o problema dos estudantes acabou de acontecer com você.{/i}"

    return


label st_03_casa_sem1.volta_pulada_legada:
    $ time_at_least(19, 15)
    scene bg transito_noite
    with (fade if im_animacoes_ligadas() else None)
    "{i}Na sexta, você pega o ônibus para voltar do coworking à república.{/i}"
    $ advance_minutes(15)
    call cenario_chegada("republica", forcar=True) from _st_s1_casa_legada
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)
    "{i}Em casa, você guarda as coisas e descansa depois da semana.{/i}"
    jump st_03_casa_sem1.sabado

label st_03_casa_sem1.sabado:
    if not st_viu_duplicado:
        $ cam_reset(0)
        $ set_time(9, 0)
        scene bg quarto_manha
        with (Dissolve(0.8) if im_animacoes_ligadas() else None)
        call im_indicador_dia("sabado", 1) from _st_s1_dia_sabado
        "{i}Sábado · Semana 1. Você acorda na república e sai para resolver assuntos pessoais em Botafogo.{/i}"
        $ set_time(19, 0)
        scene expression cenario_cobrir(cenario_fachada("casarao")) as bg
        with fade
        "{i}Ao anoitecer, depois da saída, você compra um pacote de biscoito e deixa o casarão para pegar o ônibus de volta.{/i}"
        $ renpy.dynamic("st_sabado_desl", "st_sabado_minutos", "st_sabado_meio")
        $ st_sabado_minutos, st_sabado_meio = im_trajeto_lugares("casarao", "republica")
        $ set_time(*_im_hm(19 * 60 + 40 - st_sabado_minutos))
        $ st_sabado_desl = _im_desl_info({"minutos": st_sabado_minutos, "meio": st_sabado_meio, "de": "casarao", "para": "republica"}, __(MAPA_LUGARES["casarao"]["nome"]), __(MAPA_LUGARES["republica"]["nome"]), None, cobra=True)
        $ st_sabado_desl["marcador"] = False
        call im_trajeto_telas(st_sabado_desl) from _st_sabado_trajeto
        $ advance_minutes(st_sabado_minutos)
        scene expression im_transicao_fundo(st_sabado_desl) as bg
        call st_incidente_onibus from _st_sabado_incidente
        call cenario_chegada("republica", forcar=True) from _st_sabado_chegada
    jump st_03_casa_sem1.chegou

label st_incidente_onibus:
    "{i}No ônibus, você abre o GranaGo para lançar o pacote de biscoito de R$ 7 que comprou nessa saída pessoal.{/i}"
    "{i}Você toca no mais, digita 7,00, escolhe Lanche e toca em Salvar. No túnel, a tela congela; depois de esperar, você toca em Salvar outra vez.{/i}"
    "{i}Quando o sinal volta, o lanche aparece duas vezes e o total subiu R$ 14. Arrastar, segurar e abrir o item não revela uma opção de excluir.{/i}"
    "{i}É a avaliação que a Lorena leu na segunda, agora com o seu próprio lanche. Você anota: sábado, 19h40, no túnel, sem sinal, dois toques em Salvar e gasto duplicado.{/i}"
    $ st_incidente_sabado = True
    $ st_viu_duplicado = True
    return
