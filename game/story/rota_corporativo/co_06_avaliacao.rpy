# co_06_avaliacao.rpy
# Semana 2, quinta, 14h às 19h10. Classificação dos requisitos em quatro colunas.
# Decisões 6 e 7 (co_ok_class_nf, co_ok_class_restricao) e registro
# co_reg_classificacao. Fonte: docs/rotas/corporativo.md, co_06.

label co_06_avaliacao:
    $ rw_audio_direct("social")
    $ set_available("co_legado", "co_dev", "co_supervisora", "co_solicitante")
    $ set_time(14, 0)

    play music music_office_focused fadein 1.0
    scene bg compasso_escritorio_tarde_ocupado
    with fade

    "{i}Quinta-feira à tarde. [NOME_CO_MENTORA] lê no monitor o resumo da entrevista que você escreveu ontem à noite.{/i}"

    scene bg compasso_escritorio_telas_tarde
    show co_mentora mesa_thinking at corp_mesa(740, 200, 0.46)
    $ corp_foco(0.68, 1.12, t=0)
    with corte_de_plano
    $ corp_foco("co_mentora", 1.12, t=3.0)
    co_mentora "Vamos por partes. Antes de olhar o que eles contaram ontem, eu queria conversar um pouco sobre como você conduziu a entrevista."

    if co_ok_episodio:
        co_mentora "Você começou pedindo um episódio, e foi por isso que o Wellington e o dia perdido apareceram na conversa."
    else:
        co_mentora "Com uma ajuda, você chegou no episódio. Da próxima vez, já começa por ele. A história do Wellington rendeu mais do que qualquer opinião."

    if co_ok_ambiguidade:
        co_mentora "Quando o [NOME_CO_SOLICITANTE] falou \"fácil\", você perguntou o que ele precisava conseguir fazer, e ele mesmo disse o que queria ver."
    else:
        co_mentora "No \"fácil\", você precisou de uma segunda pergunta, e tudo bem. O importante é que a tarefa ficou escrita."

    if co_ok_conflito:
        co_mentora "E no conflito você foi atrás do que os dois queriam evitar. Foi dali que saíram os 18\%."
    else:
        co_mentora "Na hora em que eles discordaram, eu dei uma ajuda e você perguntou o que eles queriam evitar. Reparou que a conversa mudou quando os dois viram o mesmo número?"

    show co_qualidade mesa_neutral at corp_mesa(1200, 232, 0.44)
    with dissolve
    $ cam25_sai()
    "{i}[NOME_CO_QUALIDADE] puxa uma cadeira, tablet na mão.{/i}"
    co_qualidade "Se não está registrado, não aconteceu. E se está registrado sem tipo, vai acontecer errado. Vamos separar?"
    scene bg compasso_escritorio_quadro_tarde
    show quadro_corp colunas_0 at corp_tela
    show co_mentora neutral at corp_pos(1480, 0.50)
    show co_qualidade quadro at corp_pos(1010, 0.62)
    with corp_corte
    $ corp_foco(0.30, 1.16, t=2.0, y=0.42, desfoque=0)
    "{i}Ela desenha quatro colunas no quadro: Funcional, Não funcional, Restrição, Desejo.{/i}"
    co_qualidade "O primeiro eu dou de graça: \"a consulta mostra estado, atendente e solução\". Isso é uma coisa que o sistema faz, então é funcional."
    $ cam25_sai()

    show quadro_corp colunas_1 at corp_tela
    $ advance_minutes(30)
    show co_qualidade thinking at corp_pos(1010, 0.62)
    $ rw_audio_direct("foco")
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Agora é com você. Este aqui veio da [NOME_CO_SUPERVISORA]."
    "\"A consulta do chamado deve responder em até 3 s para 95\% dos acessos, com 1.500 usuários simultâneos no pico das 9h.\""
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_class_nf"):
        "Que tipo de requisito é esse?"

        "Funcional: fala da consulta do chamado.":
            $ co_erro("co_ok_class_nf")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "A consulta em si é funcional. Só que este trecho fala da rapidez com que ela responde, e com que carga."
            co_qualidade "Se entrar como funcional, ninguém planeja teste de carga, e a gente vai descobrir o problema às nove da manhã, em produção."

        "Desejo: seria bom, mas não é necessário.":
            $ co_erro("co_ok_class_nf")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "Se a consulta pesar no Oracle no pico das 9h, a tela do atendente trava junto. São 140 pessoas paradas! Isso não é enfeite."

        "Não funcional: define desempenho, com número, carga e momento." (ajuda=True, orientacao=_("Tempo de resposta sob uma carga e horário definidos descreve como a consulta deve funcionar. É qualidade mensurável, portanto requisito não funcional, e exige medição de desempenho.")):
            $ co_acerto("co_ok_class_nf")
            show co_qualidade neutral at corp_pos(1010, 0.62)
            co_qualidade "Certo. Fala de como o sistema se comporta, e tem número. Dá para medir e dá para reprovar."

    if not co_ok_class_nf:
        co_qualidade "Eu sempre faço a mesma pergunta: isso descreve uma ação ou um jeito de se comportar?"
        menu (tipo="trabalho", questao="co_ok_class_nf"):
            "Esse item descreve o que o sistema faz ou como ele deve se comportar?"
            "Como ele deve se comportar: é não funcional." (ajuda=True, orientacao=_("Tempo de resposta sob uma carga e horário definidos descreve como a consulta deve funcionar. É qualidade mensurável, portanto requisito não funcional, e exige medição de desempenho.")):
                show co_qualidade neutral at corp_pos(1010, 0.62)
                co_qualidade "Pronto, vai para a coluna dois, já com teste de carga marcado."

    show quadro_corp colunas_2 at corp_tela
    with dissolve
    $ advance_minutes(25)
    show co_qualidade thinking at corp_pos(1010, 0.62)
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "O próximo é meu, confesso."
    "\"O Compasso não pode alterar tabelas do SGC sem aprovação do CAB; os dados continuam no Oracle.\""
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_class_restricao"):
        "Que tipo de requisito é esse?"

        "Restrição: limita a solução e vem do ambiente e da gestão de mudanças." (ajuda=True, orientacao=_("O ambiente existente e a aprovação de mudanças limitam as soluções possíveis. São restrições externas ao comportamento da tela e precisam ser respeitadas no planejamento.")):
            $ co_acerto("co_ok_class_restricao")
            show co_qualidade neutral at corp_pos(1010, 0.62)
            co_qualidade "Exato. Quem está na tela não vai clicar nisso. A regra limita o que a nossa equipe pode fazer quando for construir o Compasso."

        "Requisito funcional do Compasso.":
            $ co_erro("co_ok_class_restricao")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "Isso só limita onde a gente pode mexer. Consultar um chamado, por exemplo, é uma coisa que o Compasso faz. Essa, sim, vai na coluna funcional."

        "Desejo da equipe de qualidade.":
            $ co_erro("co_ok_class_restricao")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "Se for desejo, alguém altera a tabela \"só um pouquinho\" numa sexta, e a rotina das 72 h para de funcionar sem ninguém perceber."

    if not co_ok_class_restricao:
        co_qualidade "Pensa em quem mandou e no que isso impede."
        menu (tipo="trabalho", questao="co_ok_class_restricao"):
            "Quem impôs essa regra e o que ela limita?"
            "O ambiente e o CAB. Isso limita a solução, então é restrição." (ajuda=True, orientacao=_("O ambiente existente e a aprovação de mudanças limitam as soluções possíveis. São restrições externas ao comportamento da tela e precisam ser respeitadas no planejamento.")):
                show co_qualidade neutral at corp_pos(1010, 0.62)
                co_qualidade "É restrição, então. Coluna três."

    show quadro_corp colunas_3 at corp_tela
    with dissolve
    $ advance_minutes(20)
    show co_qualidade thinking at corp_pos(1010, 0.62)
    co_qualidade "Agora uma joia que apareceu no grupo da equipe: \"tema escuro com mascote\"."
    co_qualidade "Isso está fora do problema. Ninguém pediu na entrevista, e não diminui nem ligação nem fila. Coluna quatro, desejo."
    show co_mentora neutral at corp_pos(1480, 0.50)
    $ corp_foco("co_mentora", 1.14)
    co_mentora "E o aviso pelo WhatsApp, que o [NOME_CO_SOLICITANTE] pediu? Esse resolve uma necessidade real, mas a gente ainda não sabe quanto custa nem que regra precisa seguir."
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Por enquanto, desejo também. Anota aí que a gente volta nisso, sem data marcada."

    show quadro_corp colunas_4 at corp_tela
    with dissolve
    $ corp_foco(0.30, 1.16, t=2.0, y=0.4, desfoque=0)
    co_qualidade "As colunas servem para isto: cada tipo se confere de um jeito. No funcional, a gente testa se a consulta funciona. O não funcional, como os três segundos no pico, vai para o teste de carga."
    co_qualidade "A restrição a gente confere na revisão de arquitetura. E o desejo, conversando com quem pediu."
    $ cam25_sai()
    $ rw_audio_direct("social")
    co_qualidade "E ninguém acerta tudo de primeira. Uma vez eu classifiquei \"relatório em PDF\" como restrição e passei vergonha no CAB."

    menu (tipo="conversa"):
        "Como você responde?"

        "Quero entender onde acertei e onde errei.":
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at corp_pos(1010, 0.62)
            co_qualidade "Gostei. Senta aqui que eu mostro coluna por coluna. Os erros a gente registra também."

        "[NOME_CO_MENTORA], você lembra do seu primeiro requisito ruim?":
            $ add_friendship_point("co_mentora", 1)
            show co_mentora thinking at corp_pos(1480, 0.50)
            $ corp_foco("co_mentora", 1.16, desfoque=4.0)
            co_mentora "Lembro! Foi em 2009, no meu primeiro mês na TI. Eu escrevi: \"o sistema deve ser ágil\"."
            co_mentora "O desenvolvedor me perguntou \"ágil quanto?\", e eu não sabia responder! Guardo esse papel até hoje."
            $ cam25_sai()

        "Classificação parece burocracia.":
            show co_qualidade thinking at corp_pos(1010, 0.62)
            co_qualidade "Parece mesmo. Mas lembra dos 3 s no pico? Se esse item vai para a coluna errada, o teste de carga nem entra no plano."

    $ co_registrar("co_reg_classificacao")

    $ set_time(19, 10)
    $ cam25_corta()
    scene bg compasso_escritorio_noite
    with fade
    $ corp_foco(0.62, 1.12, t=7.0, y=0.36, desfoque=0)
    "{i}Já passa das sete. O quadro está cheio e o documento está organizado. Quatro colunas, cada item com um jeito de ser conferido.{/i}"
    "{i}Lá fora, as luzes da cidade acendem. Pela primeira vez, o pedido de [NOME_CO_SOLICITANTE] e o de [NOME_CO_SUPERVISORA] cabem no mesmo papel.{/i}"
    $ cam25_sai()

    return
