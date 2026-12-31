# st_12_casa_sem3.rpy
# Rota Startup, semana 3, sexta, 20h30 a 22h30. Fonte: docs/rotas/startup.md (st_12).
# Retorno para casa: releitura do rascunho ou retomada da escrita da st_11.

label st_12_casa_sem3:
    $ set_available("all")
    if im_retorno_apresentado(3):
        $ time_at_least(19, 10)
        # A volta de sexta já foi mostrada ao encerrar o tempo livre.
        play music music_home_reflecting fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        "{i}Sexta à noite. Em casa, você volta ao RF05. Dá para passar no teste de exclusão e deixar o total errado.{/i}"
        "{i}Um requisito pode parecer certo, passar no teste e ainda assim deixar a Bia achando que perdeu dinheiro. Tudo depende do que está escrito.{/i}"
        $ advance_minutes(15)
        "{i}Você abre a especificação no notebook. Dois requisitos corrigidos, um bloqueado esperando o Otávio, dois critérios com valores.{/i}"
    else:
        $ set_time(20, 30)

        play music music_streets_focused fadein 1.0
        scene bg ponto_noite_onibus
        with (fade if im_animacoes_ligadas() else None)

        "{i}Sexta à noite. O ônibus anda devagar pela praia de Botafogo, e as luzes dos prédios tremem no vidro.{/i}"
        $ cam25_foco(0.30, 0.40, 1.08, t=8.0, desfoque=0.8)
        "{i}No ônibus, você volta ao RF05. Dá para passar no teste de exclusão e deixar o total errado.{/i}"
        "{i}Um requisito pode parecer certo, passar no teste e ainda assim deixar a Bia achando que perdeu dinheiro. Tudo depende do que está escrito.{/i}"
        $ cam25_sai(1.4)
        "{i}Quando o ônibus entra no túnel, você nem tenta lançar a passagem. Melhor esperar o sinal voltar. A Bia faz isso há meses.{/i}"
        $ advance_minutes(40)

        play music music_home_reflecting fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        $ advance_minutes(15)

        "{i}Em casa, você larga a mochila na cadeira e abre a especificação no notebook. Dois requisitos corrigidos, um bloqueado esperando o Otávio, dois critérios com valores.{/i}"
    scene bg quarto_noite_mesa
    with corte_de_plano
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0, desfoque=0.0)
    "{i}Na disciplina, inspeção parecia burocracia: uma lista de defeitos para decorar antes da prova.{/i}"
    $ cam25_foco(0.35, 0.5, 1.18, t=3.0)
    "{i}Na GranaGo, você pensa logo na Bia. Quanto é \"muito\" para quem vive com a bolsa dela? E, do jeito que o RF05 estava escrito, o almoço podia sumir mesmo que ela cancelasse.{/i}"
    $ cam25_sai()

    if st_escrita_concluida:
        "{i}No fim do documento está o seu rascunho, do jeito que ficou na quarta. Você relê devagar.{/i}"
        "Seu requisito:"
        $ narrator(st_escrita_requisito)
        "Seu critério de aceitação:"
        $ narrator(st_escrita_criterio)
        "{i}Uma dúvida aparece: e se a Bia corrigir um gasto de um mês que já fechou? O total daquele mês muda também, ou só o do mês atual?{/i}"
        "{i}Você anota a pergunta para levar à Bia na segunda. Melhor perguntar do que adivinhar.{/i}"
    else:
        "{i}No fim do documento, o pedido da Bia continua esperando: corrigir o valor de um gasto. O exercício ficou pendente.{/i}"
        menu (tipo="trabalho"):
            "Retomar o rascunho agora?"
            "Retomar o rascunho agora":
                call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_12_exercicio_escrita
                $ st_sincronizar_escrita()
                if st_escrita_concluida:
                    "{i}Você salva o requisito e o critério para mostrar à Tainá.{/i}"
                    "{i}Uma dúvida fica: e se a Bia corrigir um gasto de um mês que já fechou? Você anota para perguntar na segunda.{/i}"
                else:
                    "{i}Ainda não fechou, mas o rascunho está mais perto. Segunda você mostra para a Tainá do jeito que está.{/i}"
            "Deixar para depois":
                "{i}Hoje não. O pedido continua guardado no notebook, e a semana foi longa.{/i}"

    $ st_checar_conquistas()
    $ advance_minutes(30)

    call mensagem_recebida_entrada("st_qualidade") from _feedback_st_12_casa_sem3_55
    show st_qualidade portrait at retrato_remoto
    with dissolve
    "{i}Junto vem uma foto do monitor dela, com a lista colada na borda.{/i}"
    $ conversa_entregar("grupo_startup", "st_s3_checklist:foto", "st_qualidade", __("📷 A lista de perguntas colada na borda do monitor"), lida=True)
    st_qualidade "(mensagem no grupo) Colei o checklist no monitor. Primeiro: falta algo? Segundo: dá para entender de dois jeitos? Terceiro: contradiz outra regra? Quarto: dá para testar?"
    $ papo_guardar("grupo_startup", "st_s3_checklist", "st_qualidade")
    st_qualidade "(mensagem no grupo) Segunda ninguém escapa. Bom fim de semana, gente!"
    $ papo_guardar("grupo_startup", "st_s3_checklist:2", "st_qualidade")
    hide st_qualidade
    with dissolve
    $ add_friendship_point("st_qualidade", 1)

    "{i}Embaixo da foto, Davi responde com um emoji de lupa, e Tainá com um coração coral.{/i}"
    $ conversa_entregar("grupo_startup", "st_s3_checklist:davi", "st_mobile", "🔍", lida=True)
    $ conversa_entregar("grupo_startup", "st_s3_checklist:taina", "st_mentora", "🧡", lida=True)
    "Semana que vem começa a arquitetura. Talvez valha falar com alguém antes."

    call presenca_elenco_conversa(3) from _presenca_startup_s3
    call recado_chegando from _recado_st_s3
    call screen contacts_screen

    play music music_home_dreamy fadein 1.0
    scene black
    show ultima_imagem st_3
    with fade
    $ set_time(22, 30)
    window hide
    pause 1.1
    window show

    "{i}Fim da Semana 3\n\nO [NOME_ST_TECHLEAD] foi procurar o seu lanche nos registros do servidor. Ainda não disse o que achou.{/i}"
    hide ultima_imagem
    with dissolve

    return
