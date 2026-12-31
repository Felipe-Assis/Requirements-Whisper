# co_15_gestao.rpy
# Semana 5. Calendário de mudanças, retomada do acordo da co_13, planejamento
# com capacidade (2 de 4), RFC para o CAB (decisão 15) e risco da carga do
# histórico (decisão 16). Resumo do ensaio de quarta e da sexta.
# Fonte: docs/rotas/corporativo.md, seção co_15.

label co_15_gestao:
    $ set_available("co_supervisora", "co_solicitante")
    $ set_time(9, 0)

    play music music_office_focused fadein 1.0
    scene bg torre_reuniao_dia
    with fade

    "{i}Semana 5, segunda-feira. [NOME_CO_MENTORA] abre a reunião com o calendário de mudanças projetado na parede.{/i}"

    show co_mentora neutral at corp_pos(700, 0.62)
    with dissolve
    co_mentora "Vamos por partes. A nossa janela é no sábado da semana 8, das 0h às 4h."
    co_mentora "O CAB se reúne toda quinta, e a nossa RFC precisa entrar até a quinta da semana 7. Se a gente perder essa, só na janela seguinte."
    scene bg torre_reuniao_mesa
    show co_mentora neutral at torre_mesa_de_pe
    show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)
    $ corp_foco(0.30, 1.12, t=0)
    with corp_corte
    $ corp_foco("co_qualidade", 1.14, t=2.6)
    co_qualidade "É uma semana para código, uma para testes e CAB, e a janela logo depois. Quem quiser mudar de ideia, muda hoje."

    show co_dev mesa_thinking at corp_mesa(930, 270, 0.33)
    with dissolve

    $ corp_foco("co_mentora", 1.10)
    if co_negociacao_opcao == "investigar_agora":
        co_mentora "Antes disso, o acordo da semana passada. [NOME_CO_DEV], como foi a investigação do WhatsApp?"
        $ corp_foco("co_dev", 1.18, t=2.0)
        co_dev "Ainda falta fechar o contrato com o provedor oficial e conseguir o parecer do jurídico sobre o telefone pessoal. Só pra dar o parecer eles pediram 20 dias!"
        co_mentora "Então segue o combinado: na janela da semana 8 entram a central e o piloto da equipe do [NOME_CO_SOLICITANTE], e a liberação para todos fica para a janela seguinte."
    else:
        co_mentora "Antes disso, o acordo da semana passada: a consulta e o bloqueio vêm primeiro, para todos, e o WhatsApp fica para a próxima rodada, sem data."
        show co_dev mesa_neutral at corp_mesa(930, 270, 0.33)
        $ corp_foco("co_dev", 1.18, t=2.0)
        co_dev "O [NOME_CO_SOLICITANTE] já me perguntou quando a gente começa a investigar. Eu falei que é depois da janela, e ele mandou um joinha."
    $ advance_minutes(20)

    $ corp_foco(0.26, 1.14)
    co_mentora "Agora, a capacidade. A camada, a trilha e a reabertura de chamado já estão em andamento. Até a janela só cabem mais dois itens grandes, e a gente tem quatro candidatos."
    co_mentora "Monta o plano, e depois a gente confere junto."

    $ cam25_sai()
    call atividade_planejamento("co_plano", CO_PLANO_ITENS, [0, 1], capacidade=2)
    $ co_plano_cobertura = _return
    $ co_plano_selecionados = list(planejamentos["co_plano"]["selecionados"])
    $ co_plano_completo = True

    if co_plano_cobertura == 2:
        co_mentora "Consulta e bloqueio. É bem o que faltou para o [NOME_CO_SOLICITANTE] no dia do Wellington."
        co_mentora "E o bloqueio, com a exceção das 72 h registrada, foi o que a [NOME_CO_SUPERVISORA] aprovou na inspeção."
        co_qualidade "Vou deixar o tema de cores e o relatório em PDF registrados no backlog. A gente pode voltar a eles depois da janela."
    else:
        if co_plano_cobertura == 1 and 0 in co_plano_selecionados:
            co_mentora "A consulta entrou, mas o bloqueio ficou de fora. Aí o [NOME_CO_SOLICITANTE] consulta e encontra \"Resolvido\" com a Solução vazia, igual a hoje. A [NOME_CO_SUPERVISORA] ia reclamar disso na hora."
        elif co_plano_cobertura == 1:
            co_mentora "O bloqueio entrou, mas a consulta ficou de fora. A solução vai ficar bem escrita num lugar que o [NOME_CO_SOLICITANTE] não consegue ver, e ele continua ligando para a central."
        else:
            co_mentora "Os dois que fazem falta ficaram de fora. O tema de cores ninguém pediu, e o SGC já emite um relatório mensal parecido. O [NOME_CO_SOLICITANTE] e a [NOME_CO_SUPERVISORA] iam continuar com o mesmo problema de antes."
        co_mentora "O comitê de produto fechou com a consulta e o bloqueio, que vieram da entrevista. A gente segue com os dois, e o seu plano fica anotado para a conversa de revisão."
    $ advance_minutes(25)

    show co_qualidade mesa_thinking at corp_mesa(1500, 190, 0.48)
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Próximo ponto, o CAB. Como você levaria a implantação até lá?"

    $ cam25_sai()
    menu (tipo="trabalho", questao="co_ok_cab"):
        "Como levar a implantação ao CAB?"
        "Registrar uma RFC normal, com impacto, janela, testes, plano de rollback e responsáveis." (ajuda=True, orientacao=_("A RFC reúne mudança, impacto, janela, responsáveis, testes e reversão. Esses elementos permitem aprovar uma alteração sabendo como executá-la e como recuperar o serviço se houver falha.")):
            $ co_acerto("co_ok_cab")
            co_qualidade "Isso, uma RFC normal, com tudo o que o comitê precisa para decidir sem adivinhar."
            co_qualidade "O plano de rollback é a primeira coisa que eu leio. Se não tem, eu devolvo antes do CAB. Nada pessoal."
        "Pedir como mudança emergencial, para não esperar a reunião de quinta.":
            $ co_erro("co_ok_cab")
            show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)
            co_qualidade "Mudança emergencial é para restaurar serviço parado. Se a gente usa para furar fila, o CAB passa a desconfiar de todo pedido nosso."
            co_qualidade "Em 2019, uma mudança sem registro zerou o relatório da diretoria. Foram seis meses revisando cada RFC duas vezes, e eu não quero repetir."
        "Publicar numa terça às 15h, com a equipe toda aqui, e avisar a central por e-mail, já que o módulo é separado.":
            $ co_erro("co_ok_cab")
            show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)
            co_qualidade "O módulo é separado, mas lê o mesmo Oracle da central. Você ia mexer nisso no meio do expediente, sem plano de volta combinado."
            co_qualidade "Se travar, 140 atendentes param. E por e-mail você só avisa, ninguém autorizou nada."

    if not co_ok_cab:
        co_mentora "Imagina que você está do outro lado da mesa, no CAB. O que você precisa saber para aprovar uma mudança?"
        menu (tipo="trabalho", questao="co_ok_cab"):
            "Como você reformula?"
            "O que muda, o impacto, quando, como testamos e como voltamos." (ajuda=True, orientacao=_("A RFC reúne mudança, impacto, janela, responsáveis, testes e reversão. Esses elementos permitem aprovar uma alteração sabendo como executá-la e como recuperar o serviço se houver falha.")):
                show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
                co_qualidade "Então é uma RFC normal, com a janela de sábado, os testes de regressão, o plano de rollback e quem responde por cada passo."
                co_qualidade "Te mando o modelo. É menos chato do que parece."

    call co_anexo_comite from _co15_anexo_comite

    "{i}Você abre o notebook na página sobre mudança controlada: RFC, CAB, janela, plano de volta, revisão depois. Pela primeira vez, a lista vira tarefa de verdade.{/i}"
    $ advance_minutes(20)

    $ cam25_corta()
    scene bg torre_reuniao_ilha
    show co_mentora thinking at corp_ponta(900)
    show co_qualidade ilha_neutral at corp_tela
    show co_legado ilha_serious at corp_tela
    $ cam25_foco(0.70, y=0.42, z=1.16, t=0)
    with corp_corte
    $ cam25_sai(2.5)
    co_legado "Agora a parte que me preocupa de verdade, a carga do histórico. São 200 mil descrições do SGC indo para a tabela nova."
    $ corp_foco("co_legado", 1.18, t=2.4, desfoque=4.0)
    co_legado "Tem texto de 2008, tem gente que colou do Word, tem campo com 4 mil caracteres. Isso aí tem história, e nem toda é bonita."

    # Pista do segundo encontro da mentoria (semanas 3 e 4). Fora da contagem.
    $ cam25_sai()
    call pista_lembrar("co_p_acentos") from _pl_co15_risco

    menu (tipo="trabalho", questao="co_ok_risco"):
        "Como tratar o risco da carga do histórico?"
        "Deixar o [NOME_CO_LEGADO] de sobreaviso. Ele resolve se der problema.":
            $ co_erro("co_ok_risco")
            co_legado "Em março eu não estou mais aqui. Quem ficar de plantão vai saber a hora de parar a carga? Já treinou como desfazer?"
            co_legado "Pode até me deixar de sobreaviso. Mas o que você vai escrever na RFC para o caso de eu não atender?"
        "Ensaiar numa cópia, com parada e volta testadas." (ajuda=True, orientacao=_("Ensaiar em uma cópia, definir quando parar e testar a reversão reduz a incerteza da janela. Só listar o risco não demonstra que a equipe consegue detectá-lo e recuperar o sistema.")):
            $ co_acerto("co_ok_risco")
            show co_legado ilha_neutral at corp_tela
            co_legado "Isso. E com dado de verdade, porque aqueles 50 chamados que o [NOME_CO_DEV] escreveu na sexta são muito bonitinhos."
            co_qualidade "E com o critério de parada combinado antes. Às 2h da manhã ninguém decide nada direito."
        "Rodar a carga direto na janela. O script funcionou com 50 chamados de teste.":
            $ co_erro("co_ok_risco")
            co_legado "Os 50 de teste foram escritos na sexta. Os de 2008 têm acento de outro padrão, texto colado do Word e campo com 4 mil caracteres."
            co_legado "Aí o script passa no teste e quebra na janela, com a central esperando."

    if not co_ok_risco:
        co_mentora "Como é que a gente descobre o problema antes da janela, em vez de descobrir no meio dela?"
        menu (tipo="trabalho", questao="co_ok_risco"):
            "Como você reformula?"
            "Ensaiar com dados reais e combinar quando parar e como voltar." (ajuda=True, orientacao=_("Ensaiar em uma cópia, definir quando parar e testar a reversão reduz a incerteza da janela. Só listar o risco não demonstra que a equipe consegue detectá-lo e recuperar o sistema.")):
                show co_legado ilha_neutral at corp_tela
                co_legado "Isso. A gente ensaia numa cópia de produção, combina o critério de parada e testa o script de reversão."
                co_qualidade "Eu ponho na RFC como risco, e o ensaio como resposta."

    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Então tem ensaio na quarta à noite, numa cópia de produção. Quem fica comigo?"
    if energia_cansaco():
        co_qualidade "E você pensa bem antes de ficar, que está com olheira de quem já fez a janela."

    # Energia: o ensaio pesa mais e tira 30 min do tempo livre de sexta; a
    # revisão do rollback pesa menos; descansar não gasta.
    $ cam25_sai()
    menu (tipo="conversa"):
        "Quem fica no ensaio de quarta à noite?"
        "\"Eu fico com você no ensaio.\"":
            $ co_ensaio_papel = "ensaio"
            $ add_friendship_point("co_qualidade", 1)
            $ energia_gastar(2, _("ensaio de quarta até tarde"))
            $ im_hora_extra_somar(30)
            co_qualidade "Ótimo. Eu levo o checklist e você leva a paciência. A pizza é por conta do projeto, já pedi."
        "\"Reviso o roteiro de rollback com o [NOME_CO_LEGADO].\"":
            $ co_ensaio_papel = "rollback"
            $ add_friendship_point("co_legado", 1)
            $ energia_gastar(1, _("revisão do rollback depois do expediente"))
            co_legado "Combinado. Te mostro onde o script costuma escorregar. Traz caneta, que eu falo rápido quando o assunto é PL/SQL."
        "\"Vou descansar. Tenho prova na quinta.\"":
            $ co_ensaio_papel = "descanso"
            co_qualidade "Vai descansar, então. Boa prova na quinta! Pode deixar que eu te mando o resultado do ensaio."

    call ligacao_jorge_segunda from _co15_ligacao_jorge
    hide co_mentora
    hide co_legado
    hide co_qualidade
    with dissolve

    $ set_time(14, 0)
    scene bg compasso_escritorio_tarde_ocupado
    $ corp_foco(0.66, 1.14, t=0, y=0.4, desfoque=0)
    with fade

    $ cam25_sai(5.0)
    "{i}À tarde, a equipe escreve a RFC. Você cuida da seção de impacto: quem usa, quais tabelas o Compasso lê, o que acontece com a central se algo falhar.{/i}"
    show expression "images/artifacts/co_farol_arquitetura.png" as co_diagrama at artefato_tela
    with dissolve
    "{i}O diagrama da semana passada vai como anexo. Cada caixa ganha um responsável e um teste.{/i}"
    hide co_diagrama
    with dissolve
    scene bg compasso_escritorio_janela_tarde
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    $ corp_foco(0.35, 1.12, t=0, desfoque=0)
    with corte_de_plano
    $ corp_foco("co_dev", 1.14, t=3.0)
    co_dev "É a sua primeira RFC? A minha voltou três vezes. Só na terceira eu aprendi o que era plano de rollback."
    hide co_dev
    with dissolve
    $ cam25_sai()

    call evolucao_kaua_salao from _co15_kaua_salao

    # Resumo: ensaio de quarta à noite e sexta.
    $ cena_dia("quarta")
    $ set_time(22, 30)
    scene bg compasso_escritorio_noite
    with fade

    $ corp_foco(0.60, 1.12, t=5.0, y=0.36, desfoque=0)
    if co_ok_risco:
        "{i}Quarta, 22h30. O ensaio estava no plano desde segunda, e a cópia de produção ficou pronta a tempo.{/i}"
    else:
        "{i}Quarta, 22h30. O ensaio entrou no plano depois da revisão de segunda, e a cópia de produção ficou pronta em cima da hora.{/i}"
    # Rodadas, registro da reversão e escolha (quem ficou no ensaio) ou mensagem (quem descansou).
    $ cam25_sai()
    call co_ensaio_registro from _co15_ensaio_registro
    $ cena_dia("sexta")
    $ set_time(15, 0)
    scene bg compasso_escritorio_tarde_ocupado
    with (fade if im_animacoes_ligadas() else None)
    $ corp_foco(0.40, 1.08, t=4.0, y=0.4, desfoque=0)
    "{i}Na sexta, às três da tarde, [NOME_CO_QUALIDADE] devolve a RFC com dois comentários pequenos. Nenhum sobre o plano de volta.{/i}"

    call joice_cel_co_s5 from _jc_gancho_co_s5
    # Tempo livre da semana 5 (gancho B): sexta à tarde, antes do cartão.
    $ cam25_sai()
    $ recados_entregar()
    call im_intermissao(5) from _im_corporativo_s5

    scene black
    show ultima_imagem co_5
    with fade
    window hide
    pause 1.1
    window show

    "Fim da Semana 5\n\nO ensaio está feito e a RFC está escrita. Quem decide é o CAB, na quinta da semana 7."
    hide ultima_imagem
    with dissolve

    return
