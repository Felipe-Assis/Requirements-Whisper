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
    co_legado "Bom dia! Hoje você mexe no coração do fechamento. Sem pressão."
    co_legado "Mentira, tem pressão sim. Mas a gente divide."
    if energia_cansaco():
        co_legado "E você está com uma cara de quem não descansou no fim de semana... Vamos tomar um café antes? Fico até com medo de a gente mexer nessa rotina com sono."
    $ corp_foco("co_dev", 1.14)
    co_dev "Bora! A camada já recebe os chamados do SGC e traduz pro modelo do Compasso. Agora falta a regra de verdade."
    co_dev "Você faz a validação da descrição e a exceção da rotina das 72 h, e eu sigo na tela de consulta."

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
    co_legado "Antes de digitar a primeira linha, me conta: por onde você começa?"

    $ cam25_sai()
    hide co_dev
    show co_legado thinking at corp_pos(1560, 0.58)
    show screen leitura_papel(_("A mudança de hoje"), _("Resolver passa a exigir descrição. A rotina das 72 h continua fechando senha sozinha."), _("4 mil linhas, nenhum teste."), rotulo=_("Tela de fechamento"), largura=CO_PAPEL)
    with corp_corte
    menu (tipo="trabalho", questao="co_ok_abordagem", coluna=CO_OPCOES):
        "Como começar a mudança?"
        "Arrumo a tela antiga e mudo a regra.":
            $ co_erro("co_ok_abordagem")
            show co_legado serious at corp_pos(1560, 0.58)
            co_legado "São 4 mil linhas sem teste. E a RFC que vai para o CAB fala da camada. Mexer na tela antiga é outra mudança, com outro risco."
        "Mudo a regra e confiro o resultado.":
            $ co_erro("co_ok_abordagem")
            show co_legado serious at corp_pos(1560, 0.58)
            co_legado "Aí você confere o que acabou de fazer. Se a rotina das 72 h parar, como é que você sabe que ela funcionava antes?"
        "Testo o que existe e mudo a regra." (ajuda=True, orientacao=_("Testes de caracterização registram o comportamento que o SGC já executa, inclusive as 72 horas. Eles permitem conferir se uma alteração pequena preservou as regras existentes.")):
            $ co_acerto("co_ok_abordagem")
            show co_legado neutral at corp_pos(1560, 0.58)
            co_legado "Isso. Primeiro você tira uma foto do que o sistema faz, certo ou errado, e depois mexe."
            co_legado "Se alguma coisa mudar sem querer, o teste avisa antes da central."

    if not co_ok_abordagem:
        call co_caso_abordagem from _co_caso_abordagem
    hide screen leitura_papel
    show co_legado neutral at corp_pos(620, 0.58)
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    with corp_corte

    $ advance_minutes(90)
    hide co_legado
    with dissolve
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)

    "{i}Você e [NOME_CO_DEV] fazem pair. Quando um escreve o teste, quem está do lado lê em voz alta o que ele confere.{/i}"
    $ corp_foco("co_dev", 1.12, t=2.0)
    co_dev "Primeiro teste: chamado de Reset de senha, aberto há 72 h, sem retorno do solicitante. O SGC resolve sozinho e deixa a Solução vazia."
    co_dev "Passou! A gente acabou de documentar o defeito mais famoso do prédio."
    co_dev "Segundo: a data de fechamento da rotina... Ih, espera aí."

    $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
    play sound "audio/effects/teclado.ogg"
    "{i}O teste falha. Um chamado de Manaus foi aberto no horário local, mas a rotina grava o fechamento sempre no fuso de Brasília, uma hora à frente.{/i}"
    "{i}No relatório das filiais do Norte, os chamados de senha parecem levar 73 horas para fechar, e não 72.{/i}"

    co_dev "Olha isso! É o tal bug de fuso de 2014. Todo mundo desconfiava e ninguém nunca tinha provado. Bora consertar?"

    # Pista do terceiro encontro da mentoria (formato 2): sem ela, a cena segue igual.
    $ cam25_sai()
    if pista_tem("co_p_norte"):
        menu (tipo="conversa"):
            "Contar o causo do [NOME_CO_LEGADO]: a supervisora de Manaus reclamou disso em 2015" (tipo="pista"):
                $ pista_usar("co_p_norte")
                show co_legado neutral at corp_pos(620, 0.58)
                with dissolve
                co_legado "É a hora do Norte. Em 2015 a gente riu, prometeu olhar e não registrou nada."
                co_legado "Desta vez anota o causo junto: desde quando acontece, quem reclamou, em qual relatório e com quem ficou o problema."
                $ add_friendship_point("co_legado", 0.5)
                hide co_legado
                with dissolve
            "Seguir com o [NOME_CO_DEV]":
                pass
    "{i}Você lembra do cartão no quadro. A mudança da RFC é a regra da descrição. O fuso não está lá.{/i}"
    $ corp_foco("co_dev", 1.14)
    co_dev "É, eu sei. Se eu mexer agora, o relatório do Norte muda sem ninguém ter pedido. É tipo chefão escondido no mapa: a gente marca e volta depois, com equipamento."
    "{i}Vocês ajustam o teste para registrar o comportamento atual, fuso fixo e tudo, e abrem um registro de problema para a próxima rodada.{/i}"
    $ cam25_sai()
    co_dev "Se não está registrado, não aconteceu. Nossa, falei igual à [NOME_CO_QUALIDADE]! Não conta pra ela."

    "{i}Com os testes escritos, a mudança cabe em poucas linhas. Sem descrição, o chamado continua Em atendimento. Na rotina das 72 h, entram o texto padrão e o autor \"sistema\".{/i}"

    show co_legado neutral at corp_pos(620, 0.58)
    with dissolve
    co_legado "Antes de mandar, testa com três espaços. Essa eu quero ver."
    call teste_animado("co_espacos") from _co16_teste_espacos
    if _return:
        $ co_farol_escolher_patch(_return)
    co_legado "Agora falta provar na bancada, com calma."
    call co_oficina_resolucao from _co16_oficina_resolucao
    hide co_legado
    with dissolve
    call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)
    $ co_av_mudanca = __(dict(CO_FAROL_PATCHES)[co_farol_patch])
    co_dev "A mudança “[co_av_mudanca]” ficou na bancada. O histórico mostra o que aconteceu nessa amostra, mas no SGC mesmo ainda não mudou nada."

    # Quadro de rastreabilidade (docs/design/intermissoes-corporativo.md, seção 7.1).
    # A lacuna achada aqui decide como o bug aparece na co_17.
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    co_dev "A [NOME_CO_QUALIDADE] pediu o quadro de rastreabilidade do que a gente mexeu, pra antes do almoço. Vai anexado na RFC."
    co_dev "Cada critério tem que ligar num requisito e num teste. Se não ligar, alguém vai perguntar no CAB."
    call rast_atividade("co_rast_farol") from _rast_co16
    call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))
    if rast_lacuna_achada("co_rast_farol"):
        co_dev "Ó, um critério sem teste. Bem achado! Vou escrever agora: o atendente tenta pela URL, leva acesso negado, e a tentativa vai pra trilha."
        "{i}O teste novo entra na suíte. Ele falha, como devia: a verificação ainda está só na tela. O [NOME_CO_DEV] anota para corrigir no servidor.{/i}"
    else:
        co_dev "Quadro fechado. Vou mandar pra [NOME_CO_QUALIDADE]."

    $ set_time(14, 0)
    scene bg compasso_escritorio_telas_tarde
    with dissolve

    show co_dev mesa_neutral at corp_mesa(1010, 375, 0.44)
    with dissolve
    $ corp_foco("co_dev", 1.12)
    co_dev "Abri o pull request da tela de consulta. Revisa pra mim? Quem olha de fora sempre acha alguma coisa."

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
            co_mentora "(mensagem no grupo da equipe) Vi a aprovação aqui no canal. É por isso que a gente pede para outra pessoa revisar também. Os testes passaram porque nenhum deles chama a API."
            $ papo_guardar("grupo_corporativo", "co_s6_revisao", "co_mentora")
            hide co_mentora
            with dissolve

        "Comento nomes de variáveis e formatação.":
            $ co_erro("co_ok_review")
            co_dev "Valeu, vou ajustar. Mas olha, passou batido que a API aceita descrição vazia quando vem da integração."
            co_dev "A tela bloqueia, mas a integração do SGC passa direto."

        "A regra está só na tela. A API também precisa recusar descrição vazia, com um teste para isso." (ajuda=True, orientacao=_("A integração pode chamar a API sem usar a tela. Por isso a descrição obrigatória precisa ser validada no servidor, com teste direto da API, para impedir publicação que contorne a interface.")):
            $ co_acerto("co_ok_review")
            show co_dev mesa_thinking at corp_mesa(1010, 375, 0.44)
            $ corp_foco("co_dev", 1.16)
            co_dev "Boa, pegou! Os testes passavam porque nenhum chamava a API direto."
            co_dev "Eu só bloqueei o botão! A integração nem usa essa tela, ela manda tudo direto pra API."
            $ cam25_sai()

    if not co_ok_review:
        show co_dev mesa_thinking at corp_mesa(1010, 375, 0.44)
        co_dev "Deixa eu fazer a pergunta que a [NOME_CO_QUALIDADE] ia fazer: fora a tela, por onde mais dá pra resolver um chamado?"
        menu (tipo="trabalho", questao="co_ok_review"):
            "Como você reformula o comentário?"

            "Pela API da integração. A validação precisa estar no servidor, com um teste que chame a API com descrição vazia." (ajuda=True, orientacao=_("A integração pode chamar a API sem usar a tela. Por isso a descrição obrigatória precisa ser validada no servidor, com teste direto da API, para impedir publicação que contorne a interface.")):
                co_dev "Isso! Eu só pensei em quem ia apertar o botão e esqueci da integração. Foi mal!"

    $ corp_foco("co_dev", 1.12, t=2.4)
    "{i}[NOME_CO_DEV] escreve o teste novo. Ele falha, como devia. A regra vai para o servidor, e o teste passa.{/i}"
    co_dev "Anotado: validar só na tela não vale, a API tem que recusar também."
    $ cam25_sai()

    $ advance_minutes(120)
    $ cam25_corta()
    $ telas_etapa = "codigo"
    scene bg compasso_escritorio_tarde_ocupado
    show co_dev neutral at corp_pos(1130, 0.42)
    show co_legado neutral at corp_pos(690, 0.72)
    with corp_corte
    $ corp_foco("co_legado", 1.10)
    co_legado "Agora é a sua vez de ouvir. Li o seu pull request e tenho dois comentários."
    co_legado "O primeiro: o teste se chama teste_fechamento_2. Daqui a cinco anos alguém vê isso falhar e não sabe o que quebrou."
    co_legado "Põe o comportamento no nome. Alguma coisa como \"resolver sem descrição mantém Em atendimento\"."
    show co_legado thinking at corp_pos(690, 0.72)
    $ corp_foco("co_legado", 1.18, t=2.4, desfoque=4.0)
    co_legado "O segundo: descrição só com espaços. A gente viu de manhã, e o pull request não tem teste para isso."
    co_legado "Em 2011 um atendente descobriu que o SGC aceitava, e virou moda na central. Põe um teste, senão a moda volta."
    if "co_p_vazio" in pistas:
        "{i}Você lembra do fim de turno na central, na semana 2. Três espaços, e o SGC aceitou.{/i}"

    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você reage à revisão do [NOME_CO_LEGADO]?"

        "Agradecer e corrigir os dois pontos agora.":
            $ add_friendship_point("co_legado", 1)
            show co_legado neutral at corp_pos(690, 0.72)
            $ corp_foco("co_legado", 1.12)
            co_legado "É assim que se faz. Quando subir de novo, me chama que eu olho."

        "Pedir pair ao [NOME_CO_DEV] para o caso dos espaços.":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at corp_vai(1080, 0.52)
            $ corp_foco("co_dev", 1.18, t=1.6)
            co_dev "Bora! Depois dessa da API eu te devo uma. Você escreve o teste e eu tento quebrar."

        "\"Mas funciona.\"":
            show co_legado serious at corp_pos(690, 0.72)
            $ corp_foco("co_legado", 1.18, t=2.0, desfoque=4.0)
            co_legado "Funcionar hoje é o mínimo. Esse teste é para quem for mexer nisso daqui a cinco anos."
            co_legado "Pode ser você, pode ser alguém que não vai ter como me ligar."

    play music music_office_relaxed fadein 1.5
    $ cam25_sai()
    scene bg compasso_escritorio_quadro_tarde
    show quadro_corp equipe_1 at corp_tela
    with fade
    $ cena_dia("quarta")
    $ set_time(16, 30)

    $ corp_foco(0.40, 1.16, t=4.0, y=0.42, desfoque=0)
    "{i}Quarta-feira, fim da tarde. Os testes de caracterização rodam a cada commit. O problema do fuso do Norte continua registrado para a equipe rever na próxima rodada.{/i}"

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
        co_dev "E à noite eu sigo com o WhatsApp. O provedor mandou o contrato, e o jurídico já tá lendo."
    $ corp_foco("co_legado", 1.14)
    co_legado "Mudança pequena e bastante teste em volta. Em 2008 a gente fazia o contrário e chamava de coragem."
    co_legado "Isso até a primeira sexta-feira à noite."

    hide co_legado
    hide co_dev
    with dissolve
    $ cam25_sai()

    # Quinta-feira: o incidente da senha (episódio acrescentado). O dia fica depois da chamada.
    $ cena_dia("quinta")
    call co_16b_incidente from _co_16b_incidente

    # Tempo livre da semana 6 (gancho B): sexta à tarde, antes do cartão.
    $ recados_entregar()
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

    "Fim da Semana 6\n\nUm chamado com três espaços na descrição já é recusado. Falta ver o que acontece quando alguém entra com o perfil errado."

    return


label co_caso_abordagem:
    $ leitura_enganos = []
    show co_legado thinking at corp_pos(1560, 0.58)
    co_legado "Vamos de novo, com calma. O que você precisa ter na mão antes de mexer?"
    show screen leitura_papel(_("A mudança de hoje"), _("Resolver passa a exigir descrição. A rotina das 72 h continua fechando senha sozinha."), _("Você esperava: Em atendimento.\nO SGC fez: Resolvido, sem descrição."), rotulo=_("Teste: senha, 72 h sem retorno"), largura=CO_PAPEL)
    with dissolve

label co_caso_abordagem.pergunta:
    menu (tipo="trabalho", questao="co_ok_abordagem", coluna=CO_OPCOES):
        co_legado "Faz de conta que deu isto. Ninguém mexeu em nada ainda, e o teste ficou vermelho. E agora?"
        "Corrijo a rotina até o teste passar.":
            if leitura_errar("corrige"):
                jump co_caso_abordagem.outra_vez
            co_legado "Isso já é mudar o sistema, e a central nem sabe. A mudança vem depois."
            jump co_caso_abordagem.pergunta
        "Troco o esperado pelo que o SGC fez." (ajuda=True, orientacao=_("Antes da mudança, o teste registra o comportamento atual, mesmo que pareça estranho. O resultado observado vira o esperado, e qualquer diferença depois chama atenção.")):
            $ leitura_certo()
        "Tiro o teste, que a rotina é exceção.":
            if leitura_errar("tira"):
                jump co_caso_abordagem.outra_vez
            co_legado "É justo a exceção que quebra quando alguém mexe do lado."
            jump co_caso_abordagem.pergunta
    show co_legado neutral at corp_pos(1560, 0.58)
    co_legado "Pronto. Você tirou uma foto do que o sistema faz hoje, certo ou errado. Se amanhã sair diferente, você sabe antes da central."
    co_legado "Isso se chama teste de caracterização."
    return

label co_caso_abordagem.outra_vez:
    if leitura_dica():
        co_legado "Esse teste é para contar o que o sistema faz hoje. O que foi que ele fez?"
    else:
        call leitura_lembrar from _co_caso_abordagem_lembrar
    jump co_caso_abordagem.pergunta
