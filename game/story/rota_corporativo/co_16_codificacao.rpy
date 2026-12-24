# co_16_codificacao.rpy
# Semana 6 da rota Corporativo: testes de caracterização, mudança pequena e
# revisão de pull request. Bíblia: docs/rotas/corporativo.md, co_16.
# Decisões 17 (co_ok_abordagem) e 18 (co_ok_review).

label co_16_codificacao:
    $ set_available("co_mentora", "co_qualidade", "co_supervisora", "co_solicitante")
    $ set_time(9, 0)

    play music music_office_concentrated_1 fadein 1.0
    scene bg compasso_escritorio_quadro_manha
    show quadro_corp equipe_0 at corp_tela
    with fade

    $ corp_foco(0.28, 1.18, t=4.0, y=0.42, desfoque=0)
    "{i}Semana 6, segunda-feira, nove da manhã. O quadro da equipe ganhou uma coluna nova: Implementação.{/i}"
    "{i}No seu nome há um cartão só: \"Camada anticorrupção: resolver exige descrição. A rotina das 72 h grava a descrição padrão e registra 'sistema' na trilha.\"{/i}"

    show co_legado neutral at corp_pos(1050, 0.66)
    show co_dev neutral at corp_pos(1460, 0.52)
    with dissolve

    $ corp_foco("co_legado", 1.12)
    co_legado "Bom dia, [player_name]. Hoje você mexe no coração do fechamento. Sem pressão."
    co_legado "Mentira. Tem pressão, sim. Mas a gente divide."
    if energia_cansaco():
        co_legado "E você chegou com cara de quem não descansou no fim de semana. Café primeiro, código depois. Código com sono vira incidente."
    $ corp_foco("co_dev", 1.14)
    co_dev "Bora! A camada já recebe os chamados do SGC e traduz para o modelo do Compasso. Falta a regra de verdade."
    co_dev "Você implementa a validação da descrição e a exceção da rotina das 72 h. Eu sigo na tela de consulta."

    $ cam25_corta()
    scene bg compasso_escritorio_telas_manha
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    $ corp_foco(0.35, 1.12, t=0)
    with corp_corte
    $ corp_foco("co_dev", 1.12, t=3.0, y=0.4)
    "{i}Você abre o código. De um lado, o Compasso, novo e com testes. Do outro, a ponte para o SGC e dezesseis anos de regras espalhadas.{/i}"

    show co_legado thinking at corp_pos(620, 0.58)
    with dissolve
    $ corp_foco("co_legado", 1.16)
    co_legado "Antes de digitar a primeira linha, me conta. Por onde você começa?"

    $ cam25_sai()
    menu (tipo="trabalho", questao="co_ok_abordagem"):
        "Como começar a mudança?"

        "Aproveitar e refatorar a tela de fechamento do SGC, que é confusa.":
            $ co_erro("co_ok_abordagem")
            show co_legado serious at corp_pos(620, 0.58)
            co_legado "São 4 mil linhas sem teste. Você mudaria o escopo da RFC e o risco de regressão sem ninguém pedir."
            co_legado "A RFC que vai ao CAB fala da camada, não do JSF. Mexer na tela antiga seria outra mudança, com outro risco."

        "Escrever primeiro testes de caracterização do que o SGC faz hoje, inclusive a rotina das 72 h, e depois fazer a mudança pequena na camada." (ajuda=True, orientacao=_("Testes de caracterização registram o comportamento que o SGC já executa, inclusive as 72 horas. Eles permitem conferir se uma alteração pequena preservou as regras existentes.")):
            $ co_acerto("co_ok_abordagem")
            show co_legado neutral at corp_pos(620, 0.58)
            co_legado "Isso. Primeiro você fotografa o que o sistema faz, certo ou errado. Depois mexe."
            co_legado "Se alguma coisa mudar sem querer, o teste avisa antes da central."

        "Copiar a consulta SQL do relatório antigo para ganhar tempo.":
            $ co_erro("co_ok_abordagem")
            show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
            co_dev "Essa consulta varre a tabela inteira e tem o bug de fuso de 2014. Copiar é herdar os dois."
            co_dev "No pico das nove, com 140 atendentes lendo o mesmo Oracle, isso trava a tela de todo mundo."

    if not co_ok_abordagem:
        show co_legado thinking at corp_pos(620, 0.58)
        co_legado "Vamos de novo, com calma. O que você precisa ter nas mãos antes de alterar?"
        menu (tipo="trabalho", questao="co_ok_abordagem"):
            "Como você reformula?"

            "Testes que mostram o comportamento atual, inclusive a rotina das 72 h. Depois, a mudança pequena na camada." (ajuda=True, orientacao=_("Testes de caracterização registram o comportamento que o SGC já executa, inclusive as 72 horas. Eles permitem conferir se uma alteração pequena preservou as regras existentes.")):
                show co_legado neutral at corp_pos(620, 0.58)
                co_legado "Agora sim. Teste de caracterização registra o que o código faz hoje, mesmo que esteja errado."
                co_legado "O errado a gente corrige depois, com RFC. Hoje a gente só não quer surpresa."

    $ advance_minutes(90)
    hide co_legado
    with dissolve
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)

    "{i}Você e [NOME_CO_DEV] fazem pair. Quando um escreve o teste, quem está do lado lê em voz alta o que ele confere.{/i}"
    $ corp_foco("co_dev", 1.12, t=2.0)
    co_dev "Primeiro teste: chamado de Reset de senha, aberto há 72 h, sem retorno do solicitante. O SGC resolve sozinho e deixa a Solução vazia."
    co_dev "Passou. Acabamos de documentar o defeito mais famoso do prédio."
    co_dev "Segundo: a data de fechamento da rotina. Espera aí."

    $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
    play sound "audio/effects/teclado.ogg"
    "{i}O teste falha. Um chamado de Manaus foi aberto no horário local, mas a rotina grava o fechamento sempre no fuso de Brasília, uma hora à frente.{/i}"
    "{i}No relatório das filiais do Norte, os chamados de senha parecem levar 73 horas para fechar, e não 72.{/i}"

    co_dev "Olha isso. É o tal bug de fuso de 2014. Todo mundo desconfiava, ninguém tinha provado. Bora consertar?"

    # Pista do terceiro encontro da mentoria (formato 2): sem ela, a cena segue igual.
    $ cam25_sai()
    if pista_tem("co_p_norte"):
        menu (tipo="conversa"):
            "Contar o causo do [NOME_CO_LEGADO]: a supervisora de Manaus reclamou disso em 2015" (tipo="pista"):
                $ pista_usar("co_p_norte")
                show co_legado neutral at corp_pos(620, 0.58)
                with dissolve
                co_legado "A hora do Norte. Em 2015 a gente riu, prometeu olhar e não registrou nada."
                co_legado "Desta vez anota o causo junto. Desde quando acontece, quem reclamou, qual relatório e com quem ficou o problema."
                $ add_friendship_point("co_legado", 0.5)
                hide co_legado
                with dissolve
            "Seguir com o [NOME_CO_DEV]":
                pass
    "{i}Você lembra do cartão no quadro. A mudança da RFC é a regra da descrição. O fuso não está lá.{/i}"
    $ corp_foco("co_dev", 1.14)
    co_dev "É, eu sei. Se eu mexer agora, o relatório do Norte muda e ninguém pediu. É chefão escondido no mapa: a gente marca e volta depois, com equipamento."
    "{i}Vocês ajustam o teste para registrar o comportamento atual, fuso fixo e tudo, e abrem um registro de problema para a próxima rodada.{/i}"
    $ cam25_sai()
    co_dev "Se não está registrado, não aconteceu. Falei igual à [NOME_CO_QUALIDADE]. Não conta para ela."

    "{i}Com os testes escritos, a mudança cabe em poucas linhas. Sem descrição, o chamado continua Em atendimento. Na rotina das 72 h, entram o texto padrão e o autor \"sistema\".{/i}"

    call co_oficina_resolucao from _co16_oficina_resolucao
    call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)
    $ co_av_mudanca = __(dict(CO_FAROL_PATCHES)[co_farol_patch])
    co_dev "Você deixou a mudança “[co_av_mudanca]” na bancada. O histórico mostra os eventos dessa amostra; isso ainda não publica uma mudança no SGC."

    # Quadro de rastreabilidade (docs/design/intermissoes-corporativo.md, seção 7.1).
    # A lacuna achada aqui decide como o bug aparece na co_17.
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    co_dev "Antes do almoço, a [NOME_CO_QUALIDADE] pediu o quadro de rastreabilidade do que a gente mexeu. Vai anexo na RFC."
    co_dev "Cada critério liga num requisito e num teste. Se não liga, alguém pergunta no CAB."
    call rast_atividade("co_rast_farol") from _rast_co16
    call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))
    if rast_lacuna_achada("co_rast_farol"):
        co_dev "Critério sem teste. Bem achado. Escrevo agora: atendente pela URL, acesso negado, tentativa na trilha."
        "{i}O teste novo entra na suíte. Ele falha, como devia: a verificação ainda está só na tela. O [NOME_CO_DEV] anota para corrigir no servidor.{/i}"
    else:
        co_dev "Quadro fechado. Mando para a [NOME_CO_QUALIDADE]."

    $ set_time(14, 0)
    scene bg compasso_escritorio_telas_tarde
    with dissolve

    show co_dev mesa_neutral at corp_mesa(1010, 375, 0.44)
    with dissolve
    $ corp_foco("co_dev", 1.12)
    co_dev "Abri meu pull request da tela de consulta. Revisa para mim? Segundo olhar sempre acha alguma coisa."

    # Lê a amostra da bancada logo acima; o PNG antigo mostrava outra solicitante e outro estado.
    show screen co_cartao_chamado("homologacao")
    with dissolve
    $ cam25_sai()
    "{i}Na homologação, o Compasso mostra o chamado 48213: linha do tempo, nome do atendente, caixa de solução registrada e o botão Reabrir chamado.{/i}"
    "{i}O título do pull request diz: \"Exibir estado e solução; desabilitar Resolver com descrição vazia.\" Os testes desse pull request estão verdes.{/i}"
    hide screen co_cartao_chamado
    with dissolve

    menu (tipo="trabalho", questao="co_ok_review"):
        "Que comentário você faz no pull request?"

        "Aprovo: os testes passaram e o [NOME_CO_DEV] tem mais experiência.":
            $ co_erro("co_ok_review")
            call mensagem_recebida_entrada("co_mentora") from _feedback_co_16_codificacao_147
            show co_mentora portrait at retrato_remoto
            with dissolve
            co_mentora "(mensagem) Vi a aprovação no canal da equipe. Revisão existe justamente para um segundo olhar. Os testes passaram porque nenhum chama a API."
            hide co_mentora
            with dissolve

        "Comento nomes de variáveis e formatação.":
            $ co_erro("co_ok_review")
            co_dev "Valeu, ajusto. Mas olha: passou batido que a API aceita descrição vazia vinda da integração."
            co_dev "A tela bloqueia, mas a integração do SGC passa direto."

        "A regra está só na tela. A API também precisa recusar descrição vazia, com um teste para isso." (ajuda=True, orientacao=_("A integração pode chamar a API sem usar a tela. Por isso a descrição obrigatória precisa ser validada no servidor, com teste direto da API, para impedir publicação que contorne a interface.")):
            $ co_acerto("co_ok_review")
            show co_dev mesa_thinking at corp_mesa(1010, 375, 0.44)
            $ corp_foco("co_dev", 1.16)
            co_dev "Pegou. Os testes passavam porque nenhum chamava a API direto."
            co_dev "Botão desabilitado é só a porta da frente. A integração entra pela porta dos fundos."
            $ cam25_sai()

    if not co_ok_review:
        show co_dev mesa_thinking at corp_mesa(1010, 375, 0.44)
        co_dev "Deixa eu fazer a pergunta que a [NOME_CO_QUALIDADE] faria. Por onde mais um chamado pode ser resolvido, além da tela?"
        menu (tipo="trabalho", questao="co_ok_review"):
            "Como você reformula o comentário?"

            "Pela API da integração. A validação precisa estar no servidor, com um teste que chame a API com descrição vazia." (ajuda=True, orientacao=_("A integração pode chamar a API sem usar a tela. Por isso a descrição obrigatória precisa ser validada no servidor, com teste direto da API, para impedir publicação que contorne a interface.")):
                co_dev "Isso. Eu escrevi a regra onde eu via o botão. Erro meu, sem drama."

    $ corp_foco("co_dev", 1.12, t=2.4)
    "{i}[NOME_CO_DEV] escreve o teste novo. Ele falha, como devia. A regra vai para o servidor, e o teste passa.{/i}"
    co_dev "Anotado: validação só na tela não vale. A API tem que recusar também."
    $ cam25_sai()

    $ advance_minutes(120)
    $ cam25_corta()
    scene bg compasso_escritorio_tarde_ocupado
    show co_dev neutral at corp_pos(1130, 0.42)
    show co_legado neutral at corp_pos(690, 0.72)
    with corp_corte
    $ corp_foco("co_legado", 1.10)
    co_legado "Sua vez de ouvir, [player_name]. Li seu pull request. Dois comentários."
    co_legado "Primeiro: o teste se chama teste_fechamento_2. Daqui a cinco anos, alguém vê esse nome falhar e não sabe o que quebrou."
    co_legado "Põe o comportamento no nome. Algo como: resolver sem descrição mantém Em atendimento."
    show co_legado thinking at corp_pos(690, 0.72)
    $ corp_foco("co_legado", 1.18, t=2.4, desfoque=4.0)
    co_legado "Segundo: descrição só com espaços. Esse caso eu conheço."
    co_legado "Em 2011 um atendente descobriu que três espaços passavam na validação do SGC. Virou moda na central."
    if "co_p_vazio" in pistas:
        "{i}Você lembra do fim de turno na central, na semana 2. Três espaços, e o SGC aceitou.{/i}"

    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você reage à revisão do [NOME_CO_LEGADO]?"

        "Agradecer e corrigir os dois pontos agora.":
            $ add_friendship_point("co_legado", 1)
            show co_legado neutral at corp_pos(690, 0.72)
            $ corp_foco("co_legado", 1.12)
            co_legado "É assim. Revisão não é nota, é conversa. Me chama quando subir de novo."

        "Pedir pair ao [NOME_CO_DEV] para o caso dos espaços.":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at corp_vai(1080, 0.52)
            $ corp_foco("co_dev", 1.18, t=1.6)
            co_dev "Bora! Fico devendo uma depois da API. Você escreve o teste, eu tento quebrar."

        "\"Mas funciona.\"":
            show co_legado serious at corp_pos(690, 0.72)
            $ corp_foco("co_legado", 1.18, t=2.0, desfoque=4.0)
            co_legado "Funcionar hoje é o mínimo. O teste é para quem mexer aqui daqui a cinco anos."
            co_legado "Pode ser você. Pode ser alguém que nunca vai poder me ligar."

    play music music_office_relaxed fadein 1.5
    $ cam25_sai()
    scene bg compasso_escritorio_quadro_tarde
    show quadro_corp equipe_1 at corp_tela
    with fade
    $ set_time(16, 30)

    $ corp_foco(0.40, 1.16, t=4.0, y=0.42, desfoque=0)
    "{i}Quarta-feira, fim da tarde. Os testes de caracterização rodam a cada commit. O fuso do Norte segue registrado como problema: sem pressa e sem esquecimento.{/i}"

    show screen co_cartao_chamado("corrigido")
    with dissolve
    $ cam25_sai()
    "{i}Na homologação, o chamado 48213 aparece como deveria: Resolvido, com atendente e solução. Um chamado de teste com três espaços na descrição é recusado e fica Em atendimento.{/i}"
    hide screen co_cartao_chamado
    with dissolve

    show co_legado neutral at corp_pos(1430, 0.54)
    show co_dev neutral at corp_pos(1040, 0.66)
    with dissolve
    $ corp_foco("co_dev", 1.12)
    co_dev "Funciona na homologação! Semana que vem é com a [NOME_CO_QUALIDADE]."
    if co_negociacao_opcao == "investigar_agora":
        co_dev "E à noite eu sigo com o WhatsApp. O provedor mandou o contrato, e o jurídico já está lendo."
    $ corp_foco("co_legado", 1.14)
    co_legado "Mudança pequena, rede grande. Em 2008 a gente fazia o contrário e chamava de coragem."
    co_legado "Chamava de coragem até a primeira sexta-feira à noite."

    hide co_legado
    hide co_dev
    with dissolve
    $ cam25_sai()

    # Quinta-feira: o incidente da senha (episódio acrescentado).
    call co_16b_incidente from _co_16b_incidente

    # Tempo livre da semana 6 (gancho B): sexta à tarde, antes do cartão.
    call im_intermissao(6) from _im_corporativo_s6
    call joice_projeto_corporativo from _joice_projeto_corporativo
    # Quem ficou para o café com Joice já foi com ela até o metrô.
    if "corporativo" not in joice_projetos:
        "{i}No fim do dia, você desce até o metrô e vai para casa.{/i}"

    scene black
    with fade
    window hide
    pause 1.0
    window show

    "Fim da Semana 6\n\nAprendizado: no legado, primeiro você testa o que o código faz hoje. Depois você mexe."

    return
