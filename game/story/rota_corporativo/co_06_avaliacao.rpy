# co_06_avaliacao.rpy
# Semana 2, quinta, 14h às 18h. Classificação dos requisitos em quatro colunas.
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
    co_mentora "Vamos por partes. Quero comentar o que você fez ontem, não só o que a gente ouviu."

    if co_ok_episodio:
        co_mentora "Você começou pelo episódio. Foi isso que trouxe o Wellington e o dia perdido para a mesa."
    else:
        co_mentora "Com apoio, você chegou ao episódio. Da próxima vez, comece por ele: a história do Wellington valeu mais que qualquer opinião."

    if co_ok_ambiguidade:
        co_mentora "Quando apareceu o \"fácil\", você perguntou pela tarefa. O [NOME_CO_SOLICITANTE] mesmo disse o que precisava ver."
    else:
        co_mentora "No \"fácil\", você precisou de uma segunda pergunta. Tudo bem. O importante é que a tarefa ficou escrita."

    if co_ok_conflito:
        co_mentora "E no conflito você foi atrás do que os dois queriam evitar. O 18\% saiu dali."
    else:
        co_mentora "No conflito, com apoio, você chegou ao que os dois queriam evitar. Guarde isso: dado que os dois aceitam desarma a briga."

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
    co_qualidade "Primeiro exemplo, de graça: \"a consulta mostra estado, atendente e solução\". Isso é o que o sistema faz. Funcional."
    $ cam25_sai()

    show quadro_corp colunas_1 at corp_tela
    $ advance_minutes(30)
    show co_qualidade thinking at corp_pos(1010, 0.62)
    $ rw_audio_direct("foco")
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Agora você. Este aqui veio da [NOME_CO_SUPERVISORA]."
    "\"A consulta do chamado deve responder em até 3 s para 95\% dos acessos, com 1.500 usuários simultâneos no pico das 9h.\""
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_class_nf"):
        "Que tipo de requisito é esse?"

        "Funcional: fala da consulta do chamado.":
            $ co_erro("co_ok_class_nf")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "A consulta é funcional. Este trecho fala de quão rápido ela responde e sob qual carga."
            co_qualidade "Se entrar como funcional, ninguém planeja teste de carga. Aí a gente descobre o problema às nove da manhã, em produção."

        "Desejo: seria bom, mas não é necessário.":
            $ co_erro("co_ok_class_nf")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "No pico das 9h, se a consulta pesar no Oracle, a tela do atendente trava junto. São 140 pessoas paradas. Isso não é enfeite."

        "Não funcional: define desempenho, com número, carga e momento." (ajuda=True, orientacao=_("Tempo de resposta sob uma carga e horário definidos descreve como a consulta deve funcionar. É qualidade mensurável, portanto requisito não funcional, e exige medição de desempenho.")):
            $ co_acerto("co_ok_class_nf")
            show co_qualidade neutral at corp_pos(1010, 0.62)
            co_qualidade "Isso. Fala de como o sistema se comporta, e tem número. Dá para medir e dá para reprovar."

    if not co_ok_class_nf:
        co_qualidade "Pergunta que eu faço sempre: descreve uma ação ou um jeito de se comportar?"
        menu (tipo="trabalho", questao="co_ok_class_nf"):
            "Esse item descreve o que o sistema faz ou como ele deve se comportar?"
            "Como ele deve se comportar: é não funcional." (ajuda=True, orientacao=_("Tempo de resposta sob uma carga e horário definidos descreve como a consulta deve funcionar. É qualidade mensurável, portanto requisito não funcional, e exige medição de desempenho.")):
                show co_qualidade neutral at corp_pos(1010, 0.62)
                co_qualidade "Pronto. Vai para a coluna dois, com teste de carga marcado."

    show quadro_corp colunas_2 at corp_tela
    with dissolve
    $ advance_minutes(25)
    show co_qualidade thinking at corp_pos(1010, 0.62)
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Próximo. Este é meu, confesso."
    "\"O Compasso não pode alterar tabelas do SGC sem aprovação do CAB; os dados continuam no Oracle.\""
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_class_restricao"):
        "Que tipo de requisito é esse?"

        "Restrição: limita a solução e vem do ambiente e da gestão de mudanças." (ajuda=True, orientacao=_("O ambiente existente e a aprovação de mudanças limitam as soluções possíveis. São restrições externas ao comportamento da tela e precisam ser respeitadas no planejamento.")):
            $ co_acerto("co_ok_class_restricao")
            show co_qualidade neutral at corp_pos(1010, 0.62)
            co_qualidade "Exato. Ninguém usa isso na tela. É uma cerca em volta de como a gente pode construir."

        "Requisito funcional do Compasso.":
            $ co_erro("co_ok_class_restricao")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "Isso limita onde a gente pode mexer. Consultar um chamado, por exemplo, é coisa que o Compasso faz. Aí sim vai na coluna funcional."

        "Desejo da equipe de qualidade.":
            $ co_erro("co_ok_class_restricao")
            show co_qualidade serious at corp_pos(1010, 0.62)
            co_qualidade "Se for desejo, alguém altera a tabela \"só um pouquinho\" numa sexta. E a rotina das 72 h para de funcionar sem ninguém perceber."

    if not co_ok_class_restricao:
        co_qualidade "Pensa em quem mandou e no que isso impede."
        menu (tipo="trabalho", questao="co_ok_class_restricao"):
            "Quem impôs essa regra e o que ela limita?"
            "O ambiente e o CAB; limita a solução, então é restrição." (ajuda=True, orientacao=_("O ambiente existente e a aprovação de mudanças limitam as soluções possíveis. São restrições externas ao comportamento da tela e precisam ser respeitadas no planejamento.")):
                show co_qualidade neutral at corp_pos(1010, 0.62)
                co_qualidade "Isso. Coluna três."

    show quadro_corp colunas_3 at corp_tela
    with dissolve
    $ advance_minutes(20)
    show co_qualidade thinking at corp_pos(1010, 0.62)
    co_qualidade "Agora uma joia que apareceu no grupo da equipe: \"tema escuro com mascote\"."
    co_qualidade "Ninguém na entrevista pediu isso. Não resolve ligação nem fila. Coluna quatro: desejo. Fica fora do problema."
    show co_mentora neutral at corp_pos(1480, 0.50)
    $ corp_foco("co_mentora", 1.14)
    co_mentora "E o aviso pelo WhatsApp do [NOME_CO_SOLICITANTE]? Tem necessidade real por trás, mas ainda não sabemos custo nem regra."
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Desejo também. Anota aí. A gente volta nisso depois, sem marcar data."

    show quadro_corp colunas_4 at corp_tela
    with dissolve
    $ corp_foco(0.30, 1.16, t=2.0, y=0.4, desfoque=0)
    co_qualidade "As colunas servem pra isto: cada tipo se confere de um jeito. Funcional, a gente testa se a consulta funciona. Não funcional, tipo os três segundos no pico, vai pro teste de carga."
    co_qualidade "Restrição, com revisão de arquitetura. Desejo, com conversa com quem pediu."
    $ cam25_sai()
    $ rw_audio_direct("social")
    co_qualidade "E olha, ninguém acerta tudo de primeira. Uma vez eu classifiquei \"relatório em PDF\" como restrição. Passei vergonha no CAB."

    menu (tipo="conversa"):
        "Como você responde?"

        "Quero entender onde acertei e onde errei.":
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at corp_pos(1010, 0.62)
            co_qualidade "Gostei. Senta aqui que eu mostro coluna por coluna. Erro registrado é erro que não se repete."

        "[NOME_CO_MENTORA], você lembra do seu primeiro requisito ruim?":
            $ add_friendship_point("co_mentora", 1)
            show co_mentora thinking at corp_pos(1480, 0.50)
            $ corp_foco("co_mentora", 1.16, desfoque=4.0)
            co_mentora "Lembro. 2009, meu primeiro mês na TI. Escrevi: \"o sistema deve ser ágil\"."
            co_mentora "O desenvolvedor me perguntou: ágil quanto? Eu não sabia. Guardo esse papel até hoje."
            $ cam25_sai()

        "Classificação parece burocracia.":
            show co_qualidade thinking at corp_pos(1010, 0.62)
            co_qualidade "Parece. Mas lembra dos 3 s no pico? Se a gente põe esse item na coluna errada, o teste de carga nem entra no plano."

    $ co_registrar("co_reg_classificacao")

    $ set_time(18, 0)
    $ cam25_corta()
    scene bg compasso_escritorio_noite
    with fade
    $ corp_foco(0.62, 1.12, t=7.0, y=0.36, desfoque=0)
    "{i}Às seis, o quadro está cheio e o documento está organizado. Quatro colunas, cada item com um jeito de ser conferido.{/i}"
    "{i}Lá fora, as luzes da cidade acendem. Pela primeira vez, o pedido de [NOME_CO_SOLICITANTE] e o de [NOME_CO_SUPERVISORA] cabem no mesmo papel.{/i}"
    $ cam25_sai()

    return
