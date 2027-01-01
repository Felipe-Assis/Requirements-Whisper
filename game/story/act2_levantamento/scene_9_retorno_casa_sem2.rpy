label scene_9_retorno_casa_sem2:
    # Tempo livre da semana 2 (fim da tarde do dia da entrevista).
    call im_intermissao(2) from _im_saude_s2
    $ renpy.dynamic(chegou_de_dia=time_period() != "noite")
    $ time_at_least(19, 10)
    $ set_available('all')
    if im_retorno_apresentado(2):
        if chegou_de_dia:
            # O relógio passou das 19h depois da chegada: a fachada anoitece junto.
            $ cidade_mostrar("fachada", "republica")
            with fade
        "{i}Na volta, você relembrou o plantão da [NOME_DOUTORA_2] e anotou no celular uma pergunta que ficou faltando na entrevista.{/i}"
    else:
        $ time_at_least(21, 0)
        scene bg ponto_noite_onibus
        with fade

        $ advance_minutes(35)
        "{i}O dia da entrevista chega ao fim. O ônibus vem tão cheio que você precisa tirar a mochila das costas para passar pela roleta.{/i}"
        play sound "audio/effects/bus.ogg"
        pause 1.0

        # Do lado de dentro: a cidade corre nas janelas.
        scene bg onibus_noite
        with fade
        "{i}Pela janela passam as luzes da avenida. Você tenta lembrar as palavras da [NOME_DOUTORA_2] quando contou que perdeu o histórico no plantão.{/i}" id scene_9_retorno_casa_sem2_a08b19ca
        "{i}Quando finalmente sobra um lugar, você se senta e anota no celular uma pergunta que só agora veio à cabeça.{/i}" id scene_9_retorno_casa_sem2_458c45b5
        $ advance_minutes(25)
        call cenario_chegada("republica", forcar=True) from _sa_s2_casa_legada


    scene bg quarto_noite
    with fade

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

    "{i}Você separa os dois relatos que tinha anotado na mesma linha. Num deles, o histórico sumiu quando o sistema travou. No outro, o dado mudou e ninguém sabia quem tinha feito a alteração.{/i}"

    "{i}No alto da página seguinte, você copia a pergunta que anotou na volta. “O que estava na tela quando travou?” E, logo embaixo, acrescenta outra. “Quando abriu de novo, o que ainda estava lá?”{/i}" id scene_9_retorno_casa_sem2_29b26bc1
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

    "Você compara o que viu nesta semana com o que aprendeu na universidade:\n\n{i}Na aula, a entrevista parecia uma lista de perguntas. Aqui, o que mais rendeu foi pedir que elas contassem a última vez em que o sistema atrapalhou.{/i}"

    "{i}Você marca a página do plantão para achar fácil na segunda. Fecha o notebook e só então percebe que ainda está com a mochila em cima da cama.{/i}"

    call fecha_semana("sa_2") from _fecha_scene_9_retorno_casa_sem2
    "{i}Fim da Semana 2\n\nA [NOME_DOUTORA_2] perdeu um histórico inteiro no meio do plantão. Salvar automaticamente foi a primeira coisa que você anotou.{/i}" id scene_9_retorno_casa_sem2_ad4e6b4e
    hide ultima_imagem
    with dissolve

    return
