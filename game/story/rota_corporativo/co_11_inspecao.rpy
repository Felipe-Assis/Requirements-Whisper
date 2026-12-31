# co_11_inspecao.rpy
# Semana 3, quinta, 14h às 19h25. Inspeção (decisões 10 a 12), conflito com a
# rotina das 72 h decidido pela Rosângela, escrita livre (co_reabrir) e
# conquista co_conq_inspetor. Fonte: docs/rotas/corporativo.md, co_11.

label co_11_inspecao:
    $ rw_audio_direct("social")
    $ set_available("co_legado", "co_dev", "co_supervisora", "co_solicitante")
    $ set_time(14, 0)

    play music music_office_focused_2 fadein 1.0
    scene bg compasso_escritorio_tarde_ocupado
    with fade

    $ corp_foco(0.72, 1.12, t=5.0, y=0.4, desfoque=0)
    "{i}Quinta-feira, duas da tarde. A mesa do canto virou sala de inspeção: o documento de requisitos projetado na parede, três cópias impressas e um pacote de biscoito aberto.{/i}"

    $ cam25_corta()
    scene bg compasso_escritorio_janela_tarde
    show co_qualidade neutral at corp_pos(1240, 0.62)
    with corte_de_plano
    co_qualidade "Boas-vindas! Todo mundo diz que esta parte é chata, mas é a que mais economiza retrabalho."
    show co_mentora mesa_neutral at corp_mesa(720, 225, 0.34)
    with dissolve
    $ corp_foco("co_mentora", 1.12)
    co_mentora "Quem conduz é a [NOME_CO_QUALIDADE]. Eu observo e dou palpite quando ela deixar."

    $ corp_foco("co_qualidade", 1.12)
    show co_qualidade thinking at corp_pos(1240, 0.62)
    $ rw_audio_direct("foco")
    co_qualidade "O checklist é curto. Para cada requisito, a gente faz cinco perguntas:"
    $ cam25_sai()
    $ co_checklist_disponivel = True
    window hide
    call screen av_documento_tela(checklist_outra_rota("corporativo"))
    window show
    co_qualidade "Você começa. Primeiro item."

    "\"RF-05: O solicitante pode reabrir um chamado resolvido.\""

    $ cam25_corta()
    hide co_mentora
    show co_qualidade thinking at corp_pos(1560, 0.62)
    show screen leitura_papel(_("RF-05"), _("O solicitante pode reabrir um chamado resolvido."), largura=CO_PAPEL)
    with corp_corte
    menu (tipo="trabalho", questao="co_ok_insp_ausente", coluna=CO_OPCOES):
        "O que falta no RF-05?"
        "Até quando dá para reabrir." (ajuda=True, orientacao=_("O texto já diz quem reabre e em que estado está o chamado. Faltam prazo, exigência de motivo e destino da solução anterior.")):
            $ co_acerto("co_ok_insp_ausente")
            show co_qualidade neutral at corp_pos(1560, 0.62)
            co_qualidade "Exato, isso é informação ausente. O [NOME_CO_DEV] ia escolher 30 dias, e a [NOME_CO_SUPERVISORA] espera 7."
            co_qualidade "E ainda falta dizer se o motivo é obrigatório e o que acontece com a solução anterior."
        "Quem pode pedir a reabertura.":
            $ co_erro("co_ok_insp_ausente")
            co_qualidade "Isso a frase já diz. Lê o começo dela."
        "Em que estado o chamado está.":
            $ co_erro("co_ok_insp_ausente")
            co_qualidade "Resolvido. Está no fim da frase."

    if not co_ok_insp_ausente:
        call co_caso_rf05 from _co_caso_rf05
    hide screen leitura_papel
    show co_mentora mesa_neutral at corp_mesa(720, 225, 0.34)
    show co_qualidade neutral at corp_pos(1240, 0.62)
    with corp_corte

    $ advance_minutes(25)
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Vamos ao próximo."
    "\"RNF-01: A consulta do chamado deve ser rápida mesmo nos horários de pico.\""

    $ cam25_sai()
    menu (tipo="trabalho", questao="co_ok_insp_ambiguo"):
        "O que fazer com o RNF-01?"
        "Trocar por 'deve ser muito rápida e eficiente'.":
            $ co_erro("co_ok_insp_ambiguo")
            co_qualidade "Continua sem número. Como é que alguém reprova esse teste? Para o [NOME_CO_DEV], dez segundos é rápido. Para o atendente com cliente na linha, é uma eternidade."
        "Tirar o requisito. Desempenho é problema da infraestrutura.":
            $ co_erro("co_ok_insp_ambiguo")
            co_qualidade "O Compasso lê o mesmo Oracle da central. Sem requisito, ninguém testa carga, e no pico das nove a tela do atendente trava junto."
        "Definir tempo, percentual, carga e horário do pico." (ajuda=True, orientacao=_("Rápida e pico admitem interpretações diferentes. Tempo, percentual de consultas, carga e horário estabelecem uma meta de desempenho que pode ser reproduzida e medida.")):
            $ co_acerto("co_ok_insp_ambiguo")
            show co_qualidade neutral at corp_pos(1240, 0.62)
            co_qualidade "Anotado: até 3 s em 95\% das consultas, com 1.500 usuários simultâneos no pico das 9h. Agora dá para testar."

    if not co_ok_insp_ambiguo:
        co_mentora "Procura as palavras que cada pessoa ia ler de um jeito diferente."
        menu (tipo="trabalho", questao="co_ok_insp_ambiguo"):
            "Quais palavras têm mais de uma leitura?"
            "'Rápida' e 'pico': até 3 s para 95\% das consultas, com 1.500 usuários simultâneos no pico das 9h." (ajuda=True, orientacao=_("Rápida e pico admitem interpretações diferentes. Tempo, percentual de consultas, carga e horário estabelecem uma meta de desempenho que pode ser reproduzida e medida.")):
                show co_qualidade neutral at corp_pos(1240, 0.62)
                co_qualidade "Pronto. Ambiguidade a gente resolve assim, com um número que a [NOME_CO_SUPERVISORA] e o [NOME_CO_DEV] leem igual."

    # Eco da caça à ambiguidade da co_09, depois da decisão para não dar a resposta.
    if amb_resultados.get("co_amb_termo", {}).get("concluido"):
        co_qualidade "É o mesmo 'rápida' que vocês caçaram no termo de abertura. Alguém copiou a frase velha, e ela voltou."

    $ advance_minutes(25)
    show co_qualidade serious at corp_pos(1240, 0.62)
    $ corp_foco(0.60, 1.14, t=2.4, y=0.4)
    co_qualidade "Agora, o que a [NOME_CO_MENTORA] anotou na segunda. São dois itens, lado a lado."
    "\"RF-03: O sistema deve impedir que um chamado seja resolvido sem descrição.\""
    "\"RN-07 (herdada do SGC): chamados de Reset de senha são resolvidos automaticamente após 72 h sem retorno.\""

    $ cam25_sai()
    menu (tipo="trabalho", questao="co_ok_insp_inconsistente"):
        "O que fazer com RF-03 e RN-07?"
        "Suspender a RN-07 até que todo chamado tenha uma descrição escrita por uma pessoa.":
            $ co_erro("co_ok_insp_inconsistente")
            co_qualidade "Ela fecha uns 300 chamados de senha por semana. Se ela parar, a fila da central volta a crescer. A regra tem motivo: nasceu de uma greve."
        "Apontar o conflito e levar a decisão, com uma proposta, à [NOME_CO_SUPERVISORA]." (ajuda=True, orientacao=_("Duas regras incompatíveis não podem ser satisfeitas ao mesmo tempo. Mostrar o conflito e consultar a dona do processo permite decidir e registrar qual comportamento deve valer.")):
            $ co_acerto("co_ok_insp_inconsistente")
            show co_qualidade neutral at corp_pos(1240, 0.62)
            co_qualidade "Exatamente. Isso é inconsistência, e a equipe não decide sozinha. A gente leva para a dona do processo, já com uma sugestão."
        "Manter as duas e deixar cada rotina conferir só a sua regra.":
            $ co_erro("co_ok_insp_inconsistente")
            co_qualidade "Aí a rotina das 72 h cumpre a dela e quebra a outra. Um teste aprova, outro reprova, e ninguém sabe qual está certo."

    if not co_ok_insp_inconsistente:
        co_mentora "As duas regras têm motivo para existir. Quem é que tem autoridade para escolher?"
        menu (tipo="trabalho", questao="co_ok_insp_inconsistente"):
            "Quem pode decidir qual regra vale?"
            "Quem é dona do processo: a [NOME_CO_SUPERVISORA]." (ajuda=True, orientacao=_("Duas regras incompatíveis não podem ser satisfeitas ao mesmo tempo. Mostrar o conflito e consultar a dona do processo permite decidir e registrar qual comportamento deve valer.")):
                show co_qualidade neutral at corp_pos(1240, 0.62)
                co_qualidade "Ela mesma. A gente mostra o conflito e leva uma proposta, mas quem decide é quem responde pela central."

    $ corp_foco("co_mentora", 1.14)
    co_mentora "A proposta é a rotina continuar, só que gravando uma descrição padrão e registrando a ação na trilha. Manda para ela."
    "{i}Você escreve para [NOME_CO_SUPERVISORA] com o conflito, a proposta e o motivo. A resposta chega antes do biscoito acabar.{/i}"
    $ papo_responder("co_supervisora", "co_s3_rotina:eu", _("Duas regras brigam: a rotina das 72 h fecha o chamado sem descrição, e a descrição é obrigatória. A proposta é a rotina continuar, gravando uma descrição padrão e deixando a ação na trilha. Pode ser?"))
    $ cam25_sai()

    hide co_mentora
    hide co_qualidade
    call mensagem_recebida_entrada("co_supervisora") from _feedback_co_11_inspecao_118
    show co_supervisora portrait at retrato_remoto
    with dissolve
    co_supervisora "(mensagem) A rotina fica. Sem ela minha fila de senha explode. Mas quero a frase \"Encerrado automaticamente após 72 h sem retorno do solicitante\" no campo Solução."
    $ papo_guardar("co_supervisora", "co_s3_rotina")
    co_supervisora "(mensagem) E na trilha aparece \"sistema\" como autor. Na auditoria, ninguém da minha equipe responde por fechamento que não fez."
    $ papo_guardar("co_supervisora", "co_s3_rotina:2")
    hide co_supervisora
    with dissolve

    # A folha da exceção entra entre as duas, sem cobrir rosto.
    show co_mentora mesa_neutral at corp_mesa(585, 225, 0.34)
    show co_qualidade neutral at corp_pos(1480, 0.62)
    with dissolve
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Registrei a exceção da RF-03, com responsável, motivo e data. Agora as duas regras podem conviver."
    $ cam25_sai()
    call vn_reacao_corporativo from _vn_corporativo_regra

    $ advance_minutes(30)
    show co_qualidade thinking at corp_pos(1480, 0.62)
    $ rw_audio_direct("social")
    co_qualidade "O último é bônus. Apareceu no documento ontem à noite:"
    "\"RF-12: O Compasso deve ter um chatbot com avatar 3D para receber o solicitante.\""
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "O autor é o [NOME_CO_DEV], com o comentário \"brincadeira, mas e se?\". É estranho ao contexto, e ninguém precisa disso. Está cortado."
    $ corp_foco("co_mentora", 1.14)
    co_mentora "Ele vai reclamar no café."
    $ corp_foco("co_qualidade", 1.18, t=1.0)
    co_qualidade "Vou registrar a reclamação. Prioridade baixa."

    $ advance_minutes(20)
    $ cam25_sai()
    show co_mentora mesa_neutral at corp_mesa(585, 225, 0.34)
    co_mentora "Agora é a sua vez de escrever. O [NOME_CO_SOLICITANTE] pediu para reabrir o chamado quando a solução não funciona. Escreve o requisito e um critério de aceitação."
    co_mentora "Depois confere se dá para saber quem pode reabrir, em que situação, o que você espera ver e em que caso o sistema tem que recusar."
    "O jogo não corrige o texto. Ele guarda o que você escrever e a sua autoavaliação."

    hide co_mentora
    hide co_qualidade
    with dissolve

    call exercicio_escrita("co_reabrir", _("A pessoa solicitante precisa reabrir um chamado resolvido quando a solução falhar. Ela deve informar o motivo; o chamado volta a Em atendimento e preserva a solução anterior no histórico."))
    $ co_sincronizar_escrita()

    $ time_at_least(17, 40)
    scene bg compasso_escritorio_janela_poente
    show co_mentora mesa_neutral at corp_mesa(720, 225, 0.34)
    show co_qualidade neutral at corp_pos(1240, 0.62)
    $ corp_foco(0.66, 1.12, t=0, desfoque=0)
    with corte_de_plano
    $ corp_foco("co_mentora", 1.14, t=3.0)
    if co_escrita_status == "rascunho":
        co_mentora "Guardei o rascunho. Quando o [NOME_CO_SOLICITANTE] voltar, quero ouvir o que ele entendeu."
    else:
        co_mentora "Tudo bem deixar em aberto. Outro dia, com mais calma, a gente escreve."

    $ co_registrar("co_reg_inspecao")
    $ rw_app_apresentar("wiki_central", cel_rota(), cel_semana())

    $ cam25_corta()
    scene bg compasso_escritorio_janela_noite
    with fade
    $ set_time(19, 10)
    show co_mentora neutral at corp_pos(700, 0.60)
    show co_qualidade mesa_neutral at corp_mesa(1200, 225, 0.33)
    $ corp_foco(0.30, 1.14, t=0, desfoque=0)
    with dissolve
    $ cam25_sai(3.5)
    "{i}Lá fora, a cidade já acendeu as luzes. O documento tem marcas em quase toda página.{/i}"
    co_qualidade "Cinco horas nessa mesa! Achamos três defeitos, resolvemos aquela regra com a dona do processo e ainda cortamos o avatar 3D. Foi um dia produtivo."

    menu (tipo="conversa"):
        "Como você reage à inspeção?"
        "Agradeço o olhar crítico. Achei coisa que eu não veria por conta própria.":
            $ add_friendship_point("co_qualidade", 1)
            co_qualidade "Pois é, cada um reparou numa coisa. Melhor descobrir agora, antes de começar a programar."
        "Sinto insegurança com tanto detalhe. Será que um dia acerto tudo?":
            $ add_friendship_point("co_mentora", 1)
            show co_mentora serious at corp_pos(700, 0.60)
            $ corp_foco("co_mentora", 1.16, t=2.0, desfoque=4.0)
            co_mentora "Nem eu acerto tudo, por isso a gente inspeciona junto. Em 2009 eu escrevi \"o sistema deve ser ágil\", e ninguém me demitiu."
        "Acho cansativo, mas entendo o motivo.":
            co_qualidade "É cansativo mesmo. Só que agora a gente conversa e corrige o texto aqui na mesa. Se já estivesse no código, eu ia ter que abrir uma RFC."

    $ co_conceder("co_conq_inspetor")

    $ set_time(19, 25)
    $ energia_gastar(1, _("inspeção até 19h25"))
    hide co_mentora
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    "{i}Antes de fechar o notebook, você salva o documento revisado. Pela primeira vez, dá para ler ali o que a equipe combinou com a central.{/i}"

    return


label co_caso_rf05:
    $ leitura_enganos = []
    show screen leitura_papel(_("RF-05, proposta de emenda"), _("O solicitante pode reabrir um chamado resolvido em até 7 dias, informando o motivo."), largura=CO_PAPEL)
    with dissolve

label co_caso_rf05.pergunta:
    menu (tipo="trabalho", questao="co_ok_insp_ausente", coluna=CO_OPCOES):
        co_qualidade "Já melhorou. Se você fosse testar isso amanhã, o que ainda ia ter que perguntar?"
        "Quantos dias a pessoa tem para reabrir.":
            if leitura_errar("prazo"):
                jump co_caso_rf05.outra_vez
            co_qualidade "Sete. A proposta trouxe o prazo."
            jump co_caso_rf05.pergunta
        "Se a pessoa precisa explicar o motivo.":
            if leitura_errar("motivo"):
                jump co_caso_rf05.outra_vez
            co_qualidade "Precisa. Está no fim da frase nova."
            jump co_caso_rf05.pergunta
        "O que acontece com a solução anterior." (ajuda=True, orientacao=_("A proposta já traz prazo e motivo. Ela não diz se a solução anterior some, muda de lugar ou continua no histórico.")):
            $ leitura_certo()
    show co_qualidade neutral at corp_pos(1560, 0.62)
    co_qualidade "Isso! Parecia que a frase já dizia tudo, até você tentar montar o teste. Anota que falta dizer o que acontece com a solução anterior."
    return

label co_caso_rf05.outra_vez:
    if leitura_dica():
        co_qualidade "Imagina o chamado reaberto na sua frente. Ele já tinha uma solução escrita. E agora?"
    else:
        call leitura_lembrar from _co_caso_rf05_lembrar
    jump co_caso_rf05.pergunta
