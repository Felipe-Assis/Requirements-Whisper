# co_12_casa_sem3.rpy
# Semana 3, sexta, 19h10 às 22h. Releitura do rascunho (co_escrita_*), mensagem
# do Jorge com a foto de 2008, contatos e cartão da semana.
# Fonte: docs/rotas/corporativo.md, co_12.

label co_12_casa_sem3:
    $ set_available('all')
    if im_retorno_apresentado(3):
        $ time_at_least(19, 10)
        # A volta de sexta já foi mostrada ao encerrar o tempo livre.
        play music music_home_reflecting fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        if co_escrita_status == "rascunho":
            "{i}Sexta à noite. Em casa, você abre o rascunho que guardou na quinta, sobre reabrir chamado.{/i}"
        else:
            "{i}Sexta à noite. Em casa, você larga a mochila perto da mesa.{/i}"
    else:
        $ set_time(19, 10)

        play music music_streets_focused fadein 1.0
        scene bg ponto_noite_onibus
        with (fade if im_animacoes_ligadas() else None)

        "{i}Sexta-feira, sete da noite. O ônibus anda devagar pela avenida, e você consegue um lugar na janela.{/i}"
        if co_escrita_status == "rascunho":
            "{i}No celular, você abre o rascunho que guardou na quinta, sobre reabrir chamado. Lido de novo, com a cabeça mais fria:{/i}"

    if co_escrita_status == "rascunho":
        $ narrator(__("Requisito: ") + co_escrita_requisito)
        $ narrator(__("Critério: ") + co_escrita_criterio)
        "{i}Você relê o rascunho de olho em três coisas: quem pode reabrir, o que precisa informar e o que aparece depois. Falta ver se [NOME_CO_SOLICITANTE] lê do mesmo jeito.{/i}"
    else:
        "{i}O exercício de reabrir chamado ficou pendente na quinta. Você ainda pode rascunhar a regra.{/i}"

    if im_retorno_apresentado(3):
        $ advance_minutes(15)
        "{i}Antes de esquecer, você escreve na primeira página da semana:{/i}"
    else:
        "{i}Pela janela, uma fila de caminhões da empresa de energia passa no sentido contrário. Alguém, em algum lugar, vai abrir um chamado hoje à noite.{/i}"

        play music music_home_reflecting fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        $ set_time(20, 15)

        "{i}Em casa, você larga a mochila e abre o notebook. Antes de esquecer, escreve na primeira página da semana:{/i}"
    scene bg quarto_noite_mesa
    with corte_de_plano
    $ cam25_foco(0.35, 0.5, 1.16, t=7.0)
    "Falta alguma coisa? Quem, quando, sob qual condição.\nTem duas leituras? \"Rápida\" não é número."
    "Briga com outra regra? Leva para quem é dona dela."
    $ cam25_sai()
    "{i}Três linhas. Parecem simples, mas pegaram defeitos que iam virar semanas de retrabalho.{/i}"

    $ advance_minutes(40)
    call mensagem_recebida_entrada("co_legado") from _feedback_co_12_casa_sem3_39
    show co_legado portrait at retrato_remoto
    with dissolve
    $ conversa_entregar("grupo_corporativo", "co_s3_foto:foto", "co_legado", __("📷 A equipe do lançamento do SGC em volta de um monitor de tubo, em 2008"), lida=True)
    co_legado "(mensagem no grupo da equipe) Achei no armário uma foto do lançamento do SGC, 2008. Repararam no cabelo? Eu também tinha."
    $ papo_guardar("grupo_corporativo", "co_s3_foto", "co_legado")
    co_legado "(mensagem no grupo da equipe) A gente comemorou com pão de queijo e uma queda do servidor às onze da noite."
    $ papo_guardar("grupo_corporativo", "co_s3_foto:2", "co_legado")

    menu (tipo="conversa"):
        "Como você responde ao [NOME_CO_LEGADO]?"
        "Quem são os outros da foto?":
            $ papo_responder("co_legado", "co_s3_foto_quem:eu", _("Quem são os outros da foto do lançamento?"))
            $ add_friendship_point("co_legado", 1)
            co_legado "(mensagem) O de gravata era o gerente do projeto. Hoje dá aula de violão. Os dois de camiseta preta eram os DBAs. Um deles batizou a Tia Neide."
            $ papo_guardar("co_legado", "co_s3_foto_quem")
            co_legado "(mensagem) E a moça de crachá da central, no canto, testando a primeira tela? É a [NOME_CO_MENTORA]. Não conta que eu contei."
            $ papo_guardar("co_legado", "co_s3_foto_quem:2")
        "Dá para colocar essa foto no wiki do SGC?":
            $ papo_responder("grupo_corporativo", "co_s3_foto:eu", _("Dá para colocar essa foto no wiki do SGC?"))
            $ add_friendship_point("co_qualidade", 1)
            hide co_legado
            call mensagem_recebida_entrada("co_qualidade") from _feedback_co_12_casa_sem3_53
            show co_qualidade portrait at retrato_remoto
            with dissolve
            co_qualidade "(mensagem no grupo da equipe) Boa ideia para a documentação! Põe a data e os nomes, [NOME_CO_LEGADO]. Daqui a dez anos quem vai lembrar quem era todo mundo nessa foto?"
            $ papo_guardar("grupo_corporativo", "co_s3_foto:3", "co_qualidade")
        "Curtir a foto.":
            $ papo_responder("grupo_corporativo", "co_s3_foto:eu", "❤")
            $ conversa_entregar("grupo_corporativo", "co_s3_foto:3", "co_legado", "👍", lida=True)
            "{i}Você deixa um coração na foto. [NOME_CO_LEGADO] responde com um polegar e mais nada, como bom veterano.{/i}"

    hide co_legado
    hide co_qualidade
    with dissolve

    "{i}Você amplia a foto de 2008 para ver quem está no canto. Será que alguém da equipe ainda guarda outras fotos daquele dia?{/i}"

    call presenca_elenco_conversa(3) from _presenca_corporativo_s3
    call recado_chegando from _recado_co_s3
    call screen contacts_screen

    $ set_time(22, 0)
    scene black
    show ultima_imagem co_3
    with fade
    window hide
    pause 1.1
    window show

    "Fim da Semana 3\n\nO [NOME_CO_DEV] vai passar o fim de semana desenhando um sistema novo."
    hide ultima_imagem
    with dissolve

    return
