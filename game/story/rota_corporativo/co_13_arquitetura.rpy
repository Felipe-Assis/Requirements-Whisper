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
    co_dev "Bora! Fiz uma proposta no fim de semana: um microsserviço pra cada parte. Chamados, perfis, histórico, notificações, tudo separado."
    co_dev "A gente reescreve o SGC inteiro, liga tudo num sábado e aposenta o Java 6 de vez! Com código limpo e teste desde o primeiro dia."

    $ cam25_corta()
    scene bg torre_reuniao_ilha
    show co_dev neutral at corp_ponta(730)
    show co_qualidade ilha_neutral at corp_tela
    show co_legado ilha_thinking at corp_tela
    $ cam25_foco(0.70, y=0.42, z=1.14, t=0)
    with corp_corte
    co_legado "Isso aí tem história, [NOME_CO_DEV]. Deixa eu contar o que está pendurado no SGC hoje."
    $ corp_foco("co_legado", 1.22, t=3.0, desfoque=4.0)
    co_legado "São 14 relatórios, e um deles vai para a diretoria todo dia primeiro. Tem a rotina das 72 h, que fecha uns 300 chamados de senha por semana."
    co_legado "E tem a integração com o RH, que bloqueia o acesso de quem sai da empresa. Dessa ninguém lembra, até o dia em que ela para."
    $ advance_minutes(20)

    show co_mentora neutral at corp_ponta(1030)
    with dissolve
    $ corp_foco("co_mentora", 1.12)
    co_mentora "Vamos por partes. Que o SGC precisa mudar, todo mundo aqui concorda. O que a gente tem que resolver é como mudar sem parar a central."
    co_mentora "Você ouviu os dois. Que estratégia você usaria no Compasso?"
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_ok_arquitetura"):
        "Qual estratégia para o Compasso?"
        "Construir o Compasso dentro do SGC, acrescentando telas no JSF antigo.":
            $ co_erro("co_ok_arquitetura")
            show co_qualidade ilha_serious at corp_tela
            co_qualidade "O SGC não tem teste automatizado. Cada tela nova ia mexer em código que ninguém entende inteiro."
            co_qualidade "E cada ajuste ia virar uma RFC no coração do sistema. A gente ia passar as oito semanas na fila do CAB."
            show co_qualidade ilha_neutral at corp_tela
        "Construir ao lado do SGC, com uma camada que traduz, uma função por vez." (ajuda=True, orientacao=_("A camada de tradução separa o módulo novo das particularidades do SGC. Migrar uma função por vez permite comparar os resultados e reduz o alcance de uma falha no legado.")):
            $ co_acerto("co_ok_arquitetura")
            show co_legado ilha_neutral at corp_tela
            co_legado "É a figueira mata-pau. Agora ela tem nome técnico: estrangulamento."
            co_mentora "O sistema novo cresce em volta do velho e assume uma função de cada vez. Se uma parte der errado, o resto continua de pé."
        "Reescrever tudo em microsserviços e desligar o SGC num grande dia de virada.":
            $ co_erro("co_ok_arquitetura")
            show co_legado ilha_serious at corp_tela
            co_legado "São 16 anos de regra, 14 relatórios e a rotina das 72 h. Se tudo vira num dia só e a gente esquece uma coisa, a central inteira fica parada."
            co_legado "E em oito semanas não dá nem para listar tudo. A reescrita de 2016 morreu assim, depois de 14 meses."

    if not co_ok_arquitetura:
        co_mentora "Vamos olhar por outro lado. A central atende 1.300 chamados por dia e não pode parar nem um sábado inteiro. Como é que a gente troca uma parte sem parar o resto?"
        menu (tipo="trabalho", questao="co_ok_arquitetura"):
            "Como você reformula?"
            "Uma parte por vez, ao lado do sistema velho, com um tradutor no meio." (ajuda=True, orientacao=_("A camada de tradução separa o módulo novo das particularidades do SGC. Migrar uma função por vez permite comparar os resultados e reduz o alcance de uma falha no legado.")):
                show co_legado ilha_neutral at corp_tela
                co_legado "Isso. Lembra da figueira mata-pau? Agora tem nome técnico: estrangulamento."
                co_mentora "O Compasso cresce ao lado do SGC e assume uma função por vez. Se alguma coisa falhar, a central continua no sistema de sempre."

    show co_dev thinking at corp_ponta(730)
    $ corp_foco("co_dev", 1.12)
    co_dev "Tá, e esse tradutor no meio?"
    $ corp_foco("co_mentora", 1.14)
    co_mentora "É a camada anticorrupção. Ela conversa com o SGC na língua dele e entrega os dados já arrumados para o Compasso."
    $ corp_foco("co_dev", 1.14)
    co_dev "Parece nome de série policial! Mas entendi: o Compasso nem precisa saber que o SGC chama \"Em atendimento\" de código 3."
    $ advance_minutes(25)
    $ corp_foco("co_mentora", 1.14)
    co_mentora "E se o [NOME_CO_SOLICITANTE] voltar com o assunto do WhatsApp, quem conduz é você. Mostra o impacto, combina a prioridade e registra o acordo."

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
    co_qualidade "Depois vêm as tabelas de solicitante, atendente, perfil e usuario_perfil, que liga cada pessoa aos perfis dela. E a tabela nova, a de histórico."
    co_qualidade "A [NOME_CO_SUPERVISORA] quer saber quem mudou o quê em cada chamado, e a auditoria interna também. Como a gente guarda isso?"
    $ cam25_sai()

    show co_qualidade thinking at corp_pos(1560, 0.62)
    show screen leitura_papel(_("O pedido da auditoria"), _("De cada mudança no chamado: quem fez, com qual perfil, quando, e o que estava antes."), largura=CO_PAPEL)
    with corp_corte
    menu (tipo="trabalho", questao="co_ok_auditoria", coluna=CO_OPCOES):
        "Como guardar quem mudou o quê no chamado?"
        "Uma linha por chamado, com a última mudança.":
            $ co_erro("co_ok_auditoria")
            co_qualidade "Assim guarda só a última. Se o chamado mudou cinco vezes, a gente perdeu quatro."
        "Uma linha por mudança, do jeito que entrou." (ajuda=True, orientacao=_("Um histórico só de inclusão conserva quem alterou, quando e quais valores mudaram. Permitir editar ou apagar a trilha destruiria a evidência necessária para auditar o chamado.")):
            $ co_acerto("co_ok_auditoria")
            co_qualidade "Isso, cada mudança vira uma linha nova. Se alguém errar, corrige com outra linha, e as duas ficam lá."
            co_qualidade "Registro que dá para apagar não serve para auditoria."
        "Uma linha por mudança, editável pelo admin.":
            $ co_erro("co_ok_auditoria")
            hide co_qualidade
            show co_legado serious at corp_pos(1560, 0.62)
            with dissolve
            co_legado "Aí o administrador conta a história do jeito que quiser. E se a pergunta da auditoria for sobre ele?"

    if not co_ok_auditoria:
        call co_caso_auditoria from _co_caso_auditoria
    hide screen leitura_papel
    show co_qualidade thinking at corp_pos(800, 0.62)
    with corp_corte

    $ cam25_foco(0.42, y=0.30, z=1.12)
    co_qualidade "A rotina das 72 h também grava ali, com o usuário \"sistema\", do jeito que a [NOME_CO_SUPERVISORA] decidiu na inspeção."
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
    co_dev "Passei o domingo desenhando aquilo. Eu entendi o motivo, de verdade, mas pô, dá uma pena."

    $ cam25_sai()
    menu (tipo="conversa"):
        "O que você diz?"
        "\"E se a gente chegar aos poucos nesses serviços que você desenhou, usando o estrangulamento?\"":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at corp_pos(820, 0.64)
            co_dev "Pô, é mesmo. Então vou guardar o desenho. Daqui a uns anos pode ser que eu use!"
            co_dev "E faço a primeira parte direito, pro resto ter onde se apoiar."
        "\"[NOME_CO_LEGADO], valeu por mostrar as dependências antes de a gente começar.\"":
            $ add_friendship_point("co_legado", 1)
            $ corp_foco("co_legado", 1.18)
            co_legado "Alguém tinha que estragar a festa. Melhor hoje do que num sábado às 3h da manhã."
            $ corp_foco("co_legado", 1.14)
            co_legado "E o seu desenho não foi à toa, [NOME_CO_DEV]. Metade daquelas caixas vai existir um dia."
        "Deixar o assunto morrer e voltar para a mesa.":
            co_dev "Tá bom. Bora almoçar? Já deu de falar de microsserviço por hoje e eu tô com fome."

    hide co_dev
    hide co_legado
    with dissolve
    $ cam25_sai()

    # Tarde: Edson e Kauã com o jogador; o resto da equipe fora.
    $ set_available("co_mentora", "co_legado", "co_qualidade", "co_supervisora")
    $ set_time(14, 30)
    $ telas_etapa = "arquitetura"
    scene bg compasso_escritorio_tarde_ocupado
    with fade
    scene bg compasso_escritorio_telas_tarde
    show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
    with corte_de_plano

    "{i}À tarde, você ajuda [NOME_CO_DEV] a passar o diagrama a limpo quando um colete refletivo aparece no corredor.{/i}"
    show co_solicitante neutral at corp_chega(640, 0.57)
    with dissolve
    $ corp_foco("co_solicitante", 1.12)
    co_solicitante "Fala! Vim entregar um relatório na diretoria e aproveitei pra passar aqui."
    co_solicitante "Vou direto. Dá pra botar o aviso por WhatsApp já na primeira entrega? Meu técnico tá na rua com o celular na mão. Ele não vai abrir a intranet."

    show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)
    $ corp_foco("co_dev", 1.12)
    co_dev "Dá pra fazer, [NOME_CO_SOLICITANTE], só que é bem mais que um botão."
    co_dev "Tem que ter contrato com um provedor oficial da API e teste de segurança. E o jurídico precisa dar um parecer, porque é telefone pessoal do funcionário, e isso é dado pessoal na LGPD."
    co_dev "Se isso entrar agora, atrasa a consulta e o bloqueio da descrição vazia. Tudo em oito semanas não cabe."
    show co_solicitante thinking at corp_pos(640, 0.57)
    $ cam25_foco(0.36, y=0.32, z=1.14)
    co_solicitante "Tá, entendi o tamanho. Mas o meu problema continua lá na Baixada, né?"
    $ cam25_sai()
    "{i}Os dois olham para você. De manhã, [NOME_CO_MENTORA] pediu que você conduzisse essa conversa se ela aparecesse: mostrar o impacto, combinar a prioridade e registrar o acordo.{/i}"
    $ co_negociacao_sem_atalho = True

label .negociar:
    menu (tipo="negociacao", questao="co_13_arquitetura_negociacao"):
        "Como você conduz o pedido do WhatsApp?"
        "Incluir o WhatsApp e manter o prazo sem falar de capacidade.":
            $ co_negociacao_sem_atalho = False
            co_dev "Pra isso eu ia ter que cortar o bloqueio da descrição vazia. Não sobra semana pros dois."
            $ corp_foco("co_solicitante", 1.14)
            co_solicitante "Aí eu recebo um aviso de que o chamado tá \"Resolvido\" e não diz mais nada? Isso eu já tenho hoje!"
            "{i}Se você prometer tudo no mesmo prazo, alguma coisa vai acabar ficando de fora sem ninguém avisar. Vale tentar outro caminho.{/i}"
            $ cam25_sai()
            jump .negociar
        "Entregar consulta e bloqueio primeiro. Investigar o WhatsApp na próxima rodada, sem data." (ajuda=True, orientacao=_("Entregar consulta e bloqueio primeiro protege a base já combinada. O aviso por WhatsApp fica para investigação posterior; o custo desta opção é adiar essa melhoria sem inventar uma data.")):
            $ co_negociacao_opcao = "base_primeiro"
            $ co_negociacao_acordo = __("Entregar primeiro a consulta e o bloqueio sem descrição para todos. {solicitante} e {dev} investigam o aviso por WhatsApp na próxima rodada, antes de estimar uma data.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)
            co_solicitante "Então primeiro eu consigo ver o que fizeram no chamado, e o aviso vem depois, quando vocês souberem o tamanho."
            co_dev "E sem inventar data. A gente investiga junto e só depois estima."
        "Recusar porque o escopo já foi escrito.":
            $ co_negociacao_sem_atalho = False
            co_solicitante "E o meu técnico? Continua sem abrir a intranet."
            co_dev "Dá pra mudar o que a gente escreveu, sim. Só que cada escolha dessas mexe em alguma coisa, e a gente tem que mostrar no quê."
            "{i}Ainda dá para rever o que estava no escopo. Antes de recusar, tente explicar o que mudaria na entrega se o aviso entrasse agora.{/i}"
            jump .negociar
        "Investigar o WhatsApp agora e renegociar a data de liberação." (ajuda=True, orientacao=_("Investigar o aviso agora atende mais cedo à necessidade de uso fora da intranet. O custo é renegociar a liberação para todos, mantendo consulta e bloqueio e começando com um piloto explícito.")):
            $ co_negociacao_opcao = "investigar_agora"
            $ co_negociacao_acordo = __("{dev} investiga agora o aviso por WhatsApp. Na janela da semana 8, o Compasso entra para a central e para o piloto da equipe de {solicitante}; a liberação para todos fica para a janela seguinte, preservando a consulta e o bloqueio.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)
            co_solicitante "Piloto com a minha equipe? Melhor ainda! A gente testa na rua, com o pessoal trabalhando."
            co_dev "E a consulta e o bloqueio continuam no plano. Só a liberação pra todo mundo é que espera uma janela."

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
            co_solicitante "Fechado! Normalmente eu só escuto um não. Hoje pelo menos me explicaram o porquê."
            show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
            $ corp_foco("co_dev", 1.12)
            co_dev "Vou colar esse texto na página do Compasso no wiki. A [NOME_CO_QUALIDADE] vai adorar, tá registrado."
            $ co_conceder("co_conq_acordo")
            $ cam25_sai(0)

    $ set_time(17, 35)
    scene bg compasso_escritorio_telas_poente
    with corte_de_plano

    $ corp_foco(0.40, 1.12, t=6.0, y=0.4, desfoque=0)
    "{i}Perto das seis, você abre o notebook e resume o dia: o Compasso cresce ao lado do SGC, atrás de um tradutor, e assume uma função por vez.{/i}"
    "{i}A trilha é uma tabela só de inclusão. Sobre o pedido do WhatsApp, você anota os três passos da conversa: mostrar o impacto, combinar a prioridade e registrar o acordo.{/i}"
    $ cam25_sai()
    $ co_registrar("co_reg_transicao")
    call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))
    $ co_conceder("co_conq_transicao")
    call joice_cel_co_s4 from _jc_gancho_co_s4
    $ set_time(17, 45)

    return


label co_caso_auditoria:
    $ leitura_enganos = []
    show screen leitura_papel(_("O pedido da auditoria"), _("De cada mudança no chamado: quem fez, com qual perfil, quando, e o que estava antes."), _("10h02: de Em atendimento para Resolvido.\n10h05: o atendente viu o engano."), rotulo=_("Histórico do 48213"), largura=CO_PAPEL)
    hide co_qualidade
    show co_legado thinking at corp_pos(1560, 0.62)
    with corp_corte

label co_caso_auditoria.pergunta:
    menu (tipo="trabalho", questao="co_ok_auditoria", coluna=CO_OPCOES):
        co_legado "Acontece mais do que parece: o atendente clicou no chamado errado e quer consertar. O que a gente faz com a linha das 10h02?"
        "Sai do histórico, e entra outra às 10h05.":
            if leitura_errar("apaga"):
                jump co_caso_auditoria.outra_vez
            co_legado "Aí some o engano, e junto some quem se enganou. Um dia a auditoria pergunta, e quem vai ter que explicar é a [NOME_CO_SUPERVISORA]."
            jump co_caso_auditoria.pergunta
        "Troca para Em atendimento, com a hora nova.":
            if leitura_errar("troca"):
                jump co_caso_auditoria.outra_vez
            co_legado "E quem abriu o chamado às 10h03 e leu Resolvido? Se a linha muda, essa pessoa passa por mentirosa na auditoria."
            jump co_caso_auditoria.pergunta
        "Continua igual, e entra outra às 10h05." (ajuda=True, orientacao=_("O engano aconteceu às 10h02 e a correção às 10h05. Guardar as duas linhas permite explicar o que cada pessoa viu em cada hora.")):
            $ leitura_certo()
    co_legado "Isso. Daqui a dez anos alguém abre esse chamado e ainda entende o que aconteceu."
    hide co_legado
    show co_qualidade neutral at corp_pos(1560, 0.62)
    with dissolve
    co_qualidade "As duas ficam. A correção é mais uma linha. É isso que quer dizer histórico só de inclusão."
    return

label co_caso_auditoria.outra_vez:
    if leitura_dica():
        co_legado "Faz de conta que eu abri esse chamado às 10h03. O que a tela me mostrou?"
    else:
        call leitura_lembrar from _co_caso_auditoria_lembrar
    jump co_caso_auditoria.pergunta
