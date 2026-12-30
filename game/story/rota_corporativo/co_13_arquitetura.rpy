# co_13_arquitetura.rpy
# Semana 4, terça. Arquitetura de transição (decisão 13), trilha de auditoria
# (decisão 14), menu social com Kauã e negociação do pedido do WhatsApp.
# Fonte: docs/rotas/corporativo.md, seção co_13.

label co_13_arquitetura:
    # Manhã: equipe na sala; Edson ainda não chegou.
    $ set_available("co_supervisora", "co_solicitante")
    $ set_time(9, 0)

    play music music_office_concentrated_2 fadein 1.0
    scene bg torre_reuniao_dia
    with fade

    "{i}Semana 4, terça-feira. No quadro da sala de reuniões, alguém escreveu em letras grandes: ARQUITETURA DO COMPASSO.{/i}"
    "{i}[NOME_CO_DEV] já está de pé ao lado da tela, com o notebook cheio de adesivos aberto e a cara de quem dormiu pouco.{/i}"

    show co_dev neutral at corp_pos(730, 0.62)
    with dissolve
    $ corp_foco("co_dev", 1.10, t=2.0)
    co_dev "Bora! Fiz uma proposta no fim de semana. Um microsserviço para cada parte: chamados, perfis, histórico, notificações."
    co_dev "A gente reescreve o SGC inteiro, liga tudo num sábado e aposenta o Java 6 de vez. Código limpo e teste desde o primeiro dia."

    $ cam25_corta()
    scene bg torre_reuniao_ilha
    show co_dev neutral at corp_ponta(730)
    show co_qualidade ilha_neutral at corp_tela
    show co_legado ilha_thinking at corp_tela
    $ cam25_foco(0.70, y=0.42, z=1.14, t=0)
    with corp_corte
    co_legado "Isso aí tem história, [NOME_CO_DEV]. Deixa eu contar o que está pendurado no SGC hoje."
    $ corp_foco("co_legado", 1.22, t=3.0, desfoque=4.0)
    co_legado "São 14 relatórios. Um deles vai para a diretoria todo dia primeiro. Tem a rotina das 72 h, que fecha uns 300 chamados de senha por semana."
    co_legado "E tem a integração com o RH, que bloqueia o acesso de quem sai da empresa. Essa ninguém lembra até o dia em que ela para."
    $ advance_minutes(20)

    show co_mentora neutral at corp_ponta(1030)
    with dissolve
    $ corp_foco("co_mentora", 1.12)
    co_mentora "Vamos por partes. Ninguém aqui discorda de que o SGC precisa mudar. A pergunta é como mudar sem parar a central."
    co_mentora "[player_name], você ouviu os dois. Qual estratégia faz sentido para o Compasso?"
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_arquitetura"):
        "Qual estratégia para o Compasso?"
        "Construir o Compasso dentro do SGC, acrescentando telas no JSF antigo.":
            $ co_erro("co_ok_arquitetura")
            show co_qualidade ilha_serious at corp_tela
            co_qualidade "Sem testes automatizados, cada tela nova mexe em código que ninguém entende inteiro."
            co_qualidade "E cada ajuste vira RFC no coração do sistema. A gente passaria as oito semanas na fila do CAB."
            show co_qualidade ilha_neutral at corp_tela
        "Construir o Compasso ao lado do SGC, atrás de uma camada que traduz os dados, e assumir uma função por vez." (ajuda=True, orientacao=_("A camada de tradução separa o módulo novo das particularidades do SGC. Migrar uma função por vez permite comparar os resultados e reduz o alcance de uma falha no legado.")):
            $ co_acerto("co_ok_arquitetura")
            show co_legado ilha_neutral at corp_tela
            co_legado "A figueira mata-pau. Agora tem nome técnico: estrangulamento."
            co_mentora "O sistema novo cresce em volta do velho e assume uma função de cada vez. Se uma parte der errado, o resto continua de pé."
        "Reescrever tudo em microsserviços e desligar o SGC num grande dia de virada.":
            $ co_erro("co_ok_arquitetura")
            show co_legado ilha_serious at corp_tela
            co_legado "São 16 anos de regra, 14 relatórios e a rotina das 72 h. Num único dia de virada, qualquer esquecimento para a central inteira."
            co_legado "E oito semanas não dão nem para listar tudo. A reescrita de 2016 morreu assim, depois de 14 meses."

    if not co_ok_arquitetura:
        co_mentora "Vamos olhar por outro lado. A central atende 1.300 chamados por dia e não pode parar nem um sábado inteiro. Como trocar uma parte sem parar o resto?"
        menu (tipo="trabalho", questao="co_ok_arquitetura"):
            "Como você reformula?"
            "Uma parte por vez, ao lado do sistema velho, com um tradutor no meio." (ajuda=True, orientacao=_("A camada de tradução separa o módulo novo das particularidades do SGC. Migrar uma função por vez permite comparar os resultados e reduz o alcance de uma falha no legado.")):
                show co_legado ilha_neutral at corp_tela
                co_legado "Isso. Lembra da figueira mata-pau? Agora tem nome técnico: estrangulamento."
                co_mentora "O Compasso cresce ao lado do SGC e assume uma função por vez. Se algo falhar, a central continua no sistema de sempre."

    show co_dev thinking at corp_ponta(730)
    $ corp_foco("co_dev", 1.12)
    co_dev "Tá, e esse tradutor no meio?"
    $ corp_foco("co_mentora", 1.14)
    co_mentora "É a camada anticorrupção. Ela conversa com o SGC na língua dele e entrega para o Compasso os dados já arrumados."
    $ corp_foco("co_dev", 1.14)
    co_dev "Nome de série policial. Mas entendi: o Compasso nem precisa saber que o SGC chama \"Em atendimento\" de código 3."
    $ advance_minutes(25)
    $ corp_foco("co_mentora", 1.14)
    co_mentora "Se o [NOME_CO_SOLICITANTE] voltar ao assunto do WhatsApp, você conduz, [player_name]: mostra o impacto, combina a prioridade e registra o acordo."

    hide co_legado
    hide co_mentora
    hide co_dev
    hide co_qualidade
    $ cam25_corta()
    scene bg torre_reuniao_dia
    with dissolve
    show expression "images/artifacts/co_farol_arquitetura.png" as co_diagrama at artefato_tela
    with dissolve
    "{i}[NOME_CO_MENTORA] projeta o diagrama. À esquerda, o SGC com o JSF e o Oracle. No meio, a camada anticorrupção e a API de chamados. À direita, o módulo Compasso.{/i}"
    "{i}Uma seta tracejada leva ao aviso por WhatsApp, o desejo do [NOME_CO_SOLICITANTE] que ficou registrado sem data. Embaixo, uma tabela nova: historico_chamado.{/i}"
    hide co_diagrama
    with dissolve

    show co_qualidade thinking at corp_pos(800, 0.62)
    with dissolve
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Agora os dados. O chamado continua no SGC: o Compasso manda o pedido, e quem grava é o SGC. Ninguém escreve no banco dele por fora."
    co_qualidade "Depois vêm solicitante, atendente, perfil e usuario_perfil, que liga cada pessoa aos perfis dela. E a tabela nova de histórico."
    co_qualidade "A [NOME_CO_SUPERVISORA] quer saber quem mudou o quê em cada chamado. A auditoria interna também. Como a gente guarda isso?"
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_auditoria"):
        "Como guardar quem mudou o quê no chamado?"
        "Gravar num arquivo de log no servidor.":
            $ co_erro("co_ok_auditoria")
            show co_legado serious at corp_pos(430, 0.52)
            with dissolve
            co_legado "Arquivo de log gira e some. Não dá para consultar por chamado, e qualquer administrador edita."
            co_legado "Em 2017 a gente perdeu três meses de log numa troca de disco. Ninguém percebeu até a auditoria pedir."
        "Uma coluna \"última alteração\" na tabela de chamados.":
            $ co_erro("co_ok_auditoria")
            co_qualidade "Guarda só a última. Se o chamado mudou cinco vezes, perdemos quatro."
            co_qualidade "E a tabela é do SGC. Mexer nela precisaria de RFC, que é justamente o que combinamos evitar."
        "Uma tabela de histórico só de inclusão: quem, perfil, quando, ação, valor anterior e novo; ninguém altera nem apaga." (ajuda=True, orientacao=_("Um histórico só de inclusão conserva quem alterou, quando e quais valores mudaram. Permitir editar ou apagar a trilha destruiria a evidência necessária para auditar o chamado.")):
            $ co_acerto("co_ok_auditoria")
            co_qualidade "Isso. Cada mudança vira uma linha nova. Se alguém errar, corrige com outra linha, e as duas ficam lá."
            co_qualidade "Registro que dá para apagar não serve para auditoria."

    if not co_ok_auditoria:
        co_qualidade "Pensa na [NOME_CO_SUPERVISORA] sentada com a auditoria interna, como em 2021. O que ela precisaria mostrar?"
        menu (tipo="trabalho", questao="co_ok_auditoria"):
            "Como você reformula?"
            "Cada mudança, com autor e horário, sem possibilidade de edição." (ajuda=True, orientacao=_("Um histórico só de inclusão conserva quem alterou, quando e quais valores mudaram. Permitir editar ou apagar a trilha destruiria a evidência necessária para auditar o chamado.")):
                co_qualidade "Então é uma tabela de histórico só de inclusão: quem, perfil, quando, ação, valor anterior e novo."
                co_qualidade "Ninguém altera, ninguém apaga. Erro se corrige com uma linha nova."

    $ cam25_foco(0.42, y=0.30, z=1.12)
    co_qualidade "A rotina das 72 h também grava ali, com o usuário \"sistema\". Do jeito que a [NOME_CO_SUPERVISORA] decidiu na inspeção."
    $ advance_minutes(40)

    hide co_qualidade
    hide co_legado
    with dissolve
    $ cam25_sai()
    "{i}A reunião termina. Todo mundo recolhe as canecas, menos [NOME_CO_DEV], que fica olhando o slide dos microsserviços.{/i}"
    show co_dev serious at corp_pos(820, 0.64)
    show co_legado neutral at corp_pos(430, 0.52)
    with dissolve
    $ corp_foco("co_dev", 1.18, t=2.0, desfoque=4.0)
    co_dev "Passei o domingo desenhando aquilo. Eu entendi o motivo, de verdade. Mas dá uma pena."

    $ cam25_sai()
    menu (tipo="conversa"):
        "O que você diz?"
        "\"Sua ideia de serviços pode ser o destino. O estrangulamento é o caminho até lá.\"":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at corp_pos(820, 0.64)
            co_dev "Destino e caminho. Gostei. Então eu guardo o desenho para daqui a uns anos."
            co_dev "E faço a primeira parte direito, para o resto ter onde se apoiar."
        "\"[NOME_CO_LEGADO], valeu por mostrar as dependências antes de a gente começar.\"":
            $ add_friendship_point("co_legado", 1)
            $ corp_foco("co_legado", 1.18)
            co_legado "Alguém tinha que estragar a festa. Melhor hoje do que num sábado às 3h da manhã."
            $ corp_foco("co_legado", 1.14)
            co_legado "E, [NOME_CO_DEV], seu desenho não foi à toa. Metade daquelas caixas vai existir um dia."
        "Deixar o assunto morrer e voltar para a mesa.":
            co_dev "Tá. Bora almoçar, que eu tô com fome de microsserviço."

    hide co_dev
    hide co_legado
    with dissolve
    $ cam25_sai()

    # Tarde: Edson e Kauã com o jogador; o resto da equipe fora.
    $ set_available("co_mentora", "co_legado", "co_qualidade", "co_supervisora")
    $ set_time(14, 30)
    scene bg compasso_escritorio_tarde_ocupado
    with fade
    scene bg compasso_escritorio_telas_tarde
    show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
    with corte_de_plano

    "{i}À tarde, você ajuda [NOME_CO_DEV] a passar o diagrama a limpo quando um colete refletivo aparece no corredor.{/i}"
    show co_solicitante neutral at corp_chega(640, 0.57)
    with dissolve
    $ corp_foco("co_solicitante", 1.12)
    co_solicitante "Fala! Vim entregar um relatório na diretoria e aproveitei para passar aqui."
    co_solicitante "Vou direto: dá para colocar o aviso por WhatsApp na primeira entrega? Meu técnico não abre a intranet. Abre o celular."

    show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)
    $ corp_foco("co_dev", 1.12)
    co_dev "Dá para fazer, [NOME_CO_SOLICITANTE], mas não é só um botão."
    co_dev "Precisa de contrato com um provedor oficial da API. Precisa de parecer do jurídico, porque é telefone pessoal do funcionário, dado pessoal na LGPD. E precisa de teste de segurança."
    co_dev "Se entrar agora, a consulta e o bloqueio da descrição vazia atrasam. Não cabe tudo em oito semanas."
    show co_solicitante thinking at corp_pos(640, 0.57)
    $ cam25_foco(0.36, y=0.32, z=1.14)
    co_solicitante "Entendi o tamanho. Mas meu problema continua lá na Baixada."
    $ cam25_sai()
    "{i}Os dois olham para você. De manhã, [NOME_CO_MENTORA] pediu que você conduzisse essa conversa se ela aparecesse: mostrar o impacto, combinar a prioridade e registrar o acordo.{/i}"
    $ co_negociacao_sem_atalho = True

label .negociar:
    menu (tipo="negociacao", questao="co_13_arquitetura_negociacao"):
        "Como você conduz o pedido do WhatsApp?"
        "Incluir o WhatsApp e manter o prazo sem falar de capacidade.":
            $ co_negociacao_sem_atalho = False
            co_dev "Eu teria de cortar o bloqueio da descrição vazia. Não sobra semana para os dois."
            $ corp_foco("co_solicitante", 1.14)
            co_solicitante "Aí eu recebo aviso de um chamado que diz \"Resolvido\" sem dizer nada. Isso eu já tenho hoje."
            "{i}Prometer tudo no mesmo prazo só esconde o corte. Vale tentar outro caminho.{/i}"
            $ cam25_sai()
            jump .negociar
        "Entregar consulta e bloqueio primeiro; investigar o WhatsApp na próxima rodada, sem data." (ajuda=True, orientacao=_("Entregar consulta e bloqueio primeiro protege a base já combinada. O aviso por WhatsApp fica para investigação posterior; o custo desta opção é adiar essa melhoria sem inventar uma data.")):
            $ co_negociacao_opcao = "base_primeiro"
            $ co_negociacao_acordo = __("Entregar primeiro a consulta e o bloqueio sem descrição para todos. {solicitante} e {dev} investigam o aviso por WhatsApp na próxima rodada, antes de estimar uma data.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)
            co_solicitante "Então primeiro eu vejo o que fizeram no chamado. O aviso vem depois, quando souberem o tamanho."
            co_dev "E sem data inventada. A gente investiga junto e só depois estima."
        "Recusar porque o escopo já foi escrito.":
            $ co_negociacao_sem_atalho = False
            co_solicitante "Meu técnico continua sem abrir a intranet."
            co_dev "O registro pode mudar. A gente precisa é mostrar o efeito de cada escolha."
            "{i}Escopo escrito não é muro. O pedido merece uma resposta com o impacto, não um não seco.{/i}"
            jump .negociar
        "Investigar o WhatsApp agora e renegociar a data de liberação." (ajuda=True, orientacao=_("Investigar o aviso agora atende mais cedo à necessidade de uso fora da intranet. O custo é renegociar a liberação para todos, mantendo consulta e bloqueio e começando com um piloto explícito.")):
            $ co_negociacao_opcao = "investigar_agora"
            $ co_negociacao_acordo = __("{dev} investiga agora o aviso por WhatsApp. Na janela da semana 8, o Compasso entra para a central e para o piloto da equipe de {solicitante}; a liberação para todos fica para a janela seguinte, preservando a consulta e o bloqueio.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)
            co_solicitante "Piloto com a minha equipe? Melhor ainda. A gente testa na rua, não na imaginação."
            co_dev "E a consulta e o bloqueio continuam no plano. Só a liberação para todos espera uma janela."

    "{i}Você escreve o acordo no quadro e lê em voz alta:{/i}"
    "\"[co_negociacao_acordo]\""

    menu (tipo="negociacao"):
        "O texto diz o que os dois combinaram?"
        "Rever o acordo":
            jump .negociar
        "Confirmar com os dois":
            $ co_negociacao_completa = True
            show co_solicitante neutral at corp_pos(640, 0.57)
            $ corp_foco("co_solicitante", 1.12)
            co_solicitante "Fechado. Pela primeira vez alguém me explica o porquê em vez de só dizer não."
            show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
            $ corp_foco("co_dev", 1.12)
            co_dev "Vou colar esse texto na página do Compasso no wiki. A [NOME_CO_QUALIDADE] vai gostar: está registrado."
            $ co_conceder("co_conq_acordo")
            $ cam25_sai(0)

    $ advance_minutes(90)
    scene bg compasso_escritorio_telas_poente
    with corte_de_plano

    $ corp_foco(0.40, 1.12, t=6.0, y=0.4, desfoque=0)
    "{i}Perto das 17h, você abre o notebook e resume o dia: o Compasso cresce ao lado do SGC, atrás de um tradutor, e assume uma função por vez.{/i}"
    "{i}A trilha é uma tabela só de inclusão. E pedido novo no meio do caminho se trata assim: mostrar o impacto, combinar a prioridade e registrar o acordo.{/i}"
    $ cam25_sai()
    $ co_registrar("co_reg_transicao")
    call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))
    $ co_conceder("co_conq_transicao")
    call joice_cel_co_s4 from _jc_gancho_co_s4
    $ set_time(17, 0)

    return
