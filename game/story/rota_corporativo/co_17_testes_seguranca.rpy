# co_17_testes_seguranca.rpy
# Semana 7 da rota Corporativo: perfis, regressão, senha no repositório,
# aceitação na central e CAB. Bíblia: docs/rotas/corporativo.md, co_17.
# Decisões 19 (co_ok_rbac) e 20 (co_ok_regressao); registro co_reg_verificacao;
# conquistas co_conq_rede e co_conq_trilha.

label co_17_testes_seguranca:
    $ set_available("co_mentora", "co_legado", "co_supervisora", "co_solicitante")
    $ set_time(9, 15)

    play music music_office_focused_2 fadein 1.0
    scene bg compasso_escritorio_quadro_manha
    show quadro_corp testes_0 at corp_tela
    with fade

    "{i}Semana 7, segunda-feira. Na quinta, a RFC do Compasso vai ao CAB. Até lá, tudo precisa estar testado e registrado.{/i}"

    show co_qualidade quadro at corp_pos(1010, 0.64)
    show co_dev neutral at corp_pos(1480, 0.50)
    with dissolve

    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Bom dia. Plano de testes, versão final. Seis blocos."
    co_qualidade "Um: unidade. Dois: integração com o SGC em homologação. Três: perfis. Quatro: trilha de auditoria."
    show quadro_corp testes_1 at corp_tela
    with dissolve
    $ corp_foco(0.30, 1.18, t=2.0, y=0.42, desfoque=0)
    co_qualidade "Cinco: carga do pico das nove, com 1.500 usuários. Seis: regressão."
    co_qualidade "Cada bloco tem responsável, data e evidência. Sem o registro, como eu vou conferir?"
    $ cam25_sai()
    show co_qualidade neutral at corp_pos(1010, 0.64)
    $ corp_foco("co_dev", 1.14)
    co_dev "Unidade e integração são comigo. A carga eu rodo à noite, para não assustar a central."
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "[player_name], perfis e regressão ficam com você e comigo. Começa pelos perfis."

    $ cam25_corta()
    scene bg compasso_escritorio_telas_manha
    with corte_de_plano
    show screen co_cartao_auditoria
    with dissolve
    "{i}[NOME_CO_QUALIDADE] abre a tela da trilha de auditoria. Ao lado do registro, a matriz indica quais perfis podem consultar a trilha e de quais setores.{/i}" id co_17_testes_seguranca_9242c867
    hide screen co_cartao_auditoria
    $ renpy.hide("tela_auditoria")  # A imagem ainda pode estar visível em saves anteriores ao cartão.
    scene bg compasso_escritorio_quadro_manha
    show quadro_corp testes_1 at corp_tela
    show co_qualidade thinking at corp_pos(1010, 0.64)
    show co_dev neutral at corp_pos(1480, 0.50)
    with corte_de_plano
    $ corp_foco("co_qualidade", 1.18, t=2.0, desfoque=4.0)
    co_qualidade "Quatro perfis. Como você prova que essa matriz vale de verdade?"

    # Pista de ajudar a Ingrid (semanas 5 e 6) e lembrete do quadro da co_16.
    # Os dois ficam fora da contagem e não mudam o menu.
    $ cam25_sai()
    call pista_lembrar("co_p_botao") from _pl_co17_rbac
    call rast_lembrar("co_rast_farol") from _rl_co17_rbac

    menu (tipo="trabalho", questao="co_ok_rbac"):
        "Como verificar os perfis?"

        "Testes negativos por perfil: o atendente tenta abrir a trilha, o solicitante tenta ver chamado de outra pessoa; os dois recebem acesso negado e a tentativa fica registrada." (ajuda=True, orientacao=_("Testes negativos conferem o que cada perfil não pode fazer. Recusar a consulta indevida e registrar a tentativa demonstra controle de acesso, além de testar apenas os caminhos permitidos.")):
            $ co_acerto("co_ok_rbac")
            show co_qualidade neutral at corp_pos(1010, 0.64)
            co_qualidade "Isso. Perfil se testa pelo lado do não."
            co_qualidade "E a tentativa negada também vai para a trilha: quem tentou, com qual perfil, quando."

        "Testar com o usuário administrador, que acessa tudo.":
            $ co_erro("co_ok_rbac")
            show co_qualidade serious at corp_pos(1010, 0.64)
            co_qualidade "Prova que funciona para quem pode tudo. Não prova que alguém é impedido."
            co_qualidade "E se um atendente conseguir abrir a trilha? Com o administrador você nunca ia descobrir."

        "Esconder os botões de quem não tem permissão.":
            $ co_erro("co_ok_rbac")
            show co_qualidade serious at corp_pos(1010, 0.64)
            co_qualidade "Botão escondido não é controle de acesso. Quem souber o endereço da API chama direto."
            co_dev "É o meu erro da semana passada, só que com permissão no lugar de descrição."

    if not co_ok_rbac:
        show co_qualidade thinking at corp_pos(1010, 0.64)
        co_qualidade "Vamos pelo outro lado. Como provar que alguém não consegue fazer uma coisa?"
        menu (tipo="trabalho", questao="co_ok_rbac"):
            "Como você reformula?"

            "Entrar com cada perfil e tentar o que ele não pode. O esperado é acesso negado, registrado na trilha." (ajuda=True, orientacao=_("Testes negativos conferem o que cada perfil não pode fazer. Recusar a consulta indevida e registrar a tentativa demonstra controle de acesso, além de testar apenas os caminhos permitidos.")):
                show co_qualidade neutral at corp_pos(1010, 0.64)
                co_qualidade "Isso. Teste de permissão pergunta: e se tentar? Anotado no plano."

    $ advance_minutes(80)
    "{i}Você escreve doze casos negativos. O solicitante tenta abrir um chamado de outra pessoa: acesso negado. O atendente tenta abrir a trilha: acesso negado.{/i}"
    "{i}Um caso falha: o perfil supervisor consegue editar perfis, função que é só do admin. [NOME_CO_DEV] corrige antes do almoço, e o caso entra na suíte.{/i}"
    $ corp_foco("co_dev", 1.16)
    co_dev "Esse teria virado manchete na auditoria. Bem achado."

    $ cam25_sai()
    call co_oficina_perfis from _co17_oficina_perfis

    # Consequência do quadro de rastreabilidade da co_16. Só narrativa: os dois
    # caminhos chegam ao mesmo ponto e nada muda em decisões ou conquistas.
    if rast_lacuna_achada("co_rast_farol"):
        "{i}O teste que nasceu do quadro já está na suíte. Na segunda rodada, com a correção no servidor, ele passa: pela URL, o atendente recebe acesso negado, e a tentativa aparece na trilha.{/i}"
        co_qualidade "Lembra do buraco no quadro? Agora tá fechado: requisito, critério e teste. É assim que eu gosto de achar bug, uma semana antes."
    else:
        "{i}Antes do almoço, [NOME_CO_QUALIDADE] tenta por conta própria os endereços diretos das ações. Com o perfil atendente, ela cola a URL da reabertura de um chamado de outro setor. A reabertura acontece.{/i}"
        co_qualidade "Abre o quadro de rastreabilidade da semana passada."
        "{i}A linha está lá: o critério do atendente que abre a reabertura pela URL. Na coluna do teste, nada que prove o acesso negado por esse caminho.{/i}"
        co_qualidade "O critério existia. O teste que provava o 'não' não existia. O elo que faltou virou bug."
        co_dev "Corrijo no servidor e escrevo o teste que faltou. Ainda bem que foi aqui, e não depois da janela."

    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Agora a regressão. A RFC pede a lista do que roda antes da janela. O que entra?"

    $ cam25_sai()
    menu (tipo="trabalho", questao="co_ok_regressao"):
        "O que entra na suíte de regressão antes do CAB?"

        "Só os testes do Compasso; o SGC não foi alterado.":
            $ co_erro("co_ok_regressao")
            show co_dev serious at corp_pos(1480, 0.50)
            co_dev "O Compasso grava histórico e lê as mesmas tabelas, e a rotina das 72 h agora grava descrição. Se o relatório mensal quebrar, foi a gente."

        "Os fluxos do SGC que o Compasso toca: abrir, resolver, a rotina das 72 h e o relatório mensal da diretoria, além dos testes novos." (ajuda=True, orientacao=_("O módulo compartilha dados e rotinas com o SGC. Reexecutar abertura, resolução, rotina das 72 horas e relatório permite detectar efeitos sobre fluxos antigos, além de validar as funções novas.")):
            $ co_acerto("co_ok_regressao")
            show co_qualidade neutral at corp_pos(1010, 0.64)
            co_qualidade "Isso. Regressão olha para o que já funcionava, inclusive o que o Compasso só toca de leve."
            co_qualidade "E os testes de caracterização da semana passada entram direto. Já estão prontos."

        "Testar manualmente em produção depois da janela.":
            $ co_erro("co_ok_regressao")
            show co_qualidade serious at corp_pos(1010, 0.64)
            co_qualidade "Depois da janela, defeito vira incidente com a central aberta. Regressão serve para descobrir antes."

    if not co_ok_regressao:
        show co_qualidade thinking at corp_pos(1010, 0.64)
        co_qualidade "Pensa no que já funcionava e pode ser afetado."
        menu (tipo="trabalho", questao="co_ok_regressao"):
            "Como você reformula?"

            "Tudo que usa as mesmas tabelas ou a rotina das 72 h: abrir, resolver, a rotina e o relatório mensal, mais os testes novos." (ajuda=True, orientacao=_("O módulo compartilha dados e rotinas com o SGC. Reexecutar abertura, resolução, rotina das 72 horas e relatório permite detectar efeitos sobre fluxos antigos, além de validar as funções novas.")):
                show co_qualidade neutral at corp_pos(1010, 0.64)
                co_qualidade "Fechado. Lista registrada na RFC."

    $ advance_minutes(45)
    $ cam25_corta()
    scene bg compasso_escritorio_telas_manha
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    show co_qualidade neutral at corp_pos(620, 0.58)
    $ cam25_foco(0.53, y=0.36, z=1.12, t=0)
    with corp_corte
    if pista_tem("co_p_senha"):
        co_dev "Está na hora daquele registro de sexta. [NOME_CO_QUALIDADE], senta aqui com a gente."
        $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
        "{i}Com ela ao lado, [NOME_CO_DEV] abre o arquivo. Na linha marcada como \"provisório\" está a senha do usuário de integração do SGC.{/i}"
    else:
        co_dev "Gente. Olha isso aqui."
        $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
        "{i}Procurando a configuração da integração, [NOME_CO_DEV] abre um arquivo antigo do repositório. Numa linha marcada como \"provisório\" está a senha do usuário de integração do SGC.{/i}"
    "{i}O histórico do arquivo mostra a data: 2012.{/i}"
    co_dev "Provisório desde 2012. É mais velho que meu primeiro celular."
    $ cam25_sai()
    show co_qualidade serious at corp_pos(620, 0.58)
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Respira. Ninguém copia, ninguém posta print. A gente decide como relatar."

    $ cam25_sai()
    menu (tipo="trabalho"):
        "Como você relata a senha no repositório?"

        "Registro como vulnerabilidade e levo para [NOME_CO_QUALIDADE] e [NOME_CO_LEGADO], sem procurar culpados.":
            $ co_senha_relato = "registro"
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at corp_pos(620, 0.58)
            co_qualidade "Era exatamente o que eu ia pedir. Registro primeiro, conversa depois."

        "Pergunto ao [NOME_CO_LEGADO] como a senha foi parar ali antes de registrar.":
            $ co_senha_relato = "historia"
            $ add_friendship_point("co_legado", 1)
            call mensagem_recebida_entrada("co_legado") from _feedback_co_17_testes_seguranca_161
            show co_legado portrait at retrato_remoto
            with dissolve
            co_legado "(mensagem) Essa é minha. 2012, integração com o RH para entregar numa sexta. Pus a senha ali \"só até segunda\"."
            co_legado "(mensagem) Ninguém voltou para corrigir. Nem eu. Me põe no registro como quem ajuda a resolver."
            hide co_legado
            with dissolve

        "Posto no grupo geral da TI para todo mundo ver.":
            $ co_senha_relato = "grupo"
            co_qualidade "Espera. Expor um segredo para 300 pessoas aumenta o problema. Vamos trocar a senha agora."

        # Pista de ajudar o Kauã (semana 6), formato 2. "registro" é o mesmo
        # valor da primeira opção; nenhuma conquista lê co_senha_relato.
        "Mostrar o registro de sexta: o script de build também lê esse arquivo" (tipo="pista") if pista_tem("co_p_senha"):
            $ pista_usar("co_p_senha")
            $ co_senha_relato = "registro"
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at corp_pos(620, 0.58)
            co_qualidade "Dois lugares, não um. Sem isso, a gente trocava a senha e o build da madrugada quebrava no sábado."
            co_dev "E o registro já existia desde sexta. Só faltava abrir o arquivo com testemunha."

    $ corp_foco("co_qualidade", 1.12, t=2.0)
    co_qualidade "Passo a passo. Um: a senha vai para o cofre de segredos, e a integração passa a ler de lá."
    co_qualidade "Apagar a linha do arquivo não basta. A senha antiga continua no histórico do repositório, para quem quiser procurar."
    co_qualidade "Dois: por isso trocamos a senha do usuário de integração. É mudança padrão, pré-aprovada. Não espera o CAB."
    if "co_p_senha" in pistas_usadas:
        co_qualidade "E o script de build passa a ler do cofre também. Entra na mesma mudança padrão."
    co_qualidade "Três: registramos o caso. O que aconteceu, desde quando, o que fizemos. Sem nome de culpado."
    $ corp_foco("co_dev", 1.12)
    co_dev "Sem caça às bruxas. Gostei."
    $ corp_foco("co_qualidade", 1.18, t=2.0, desfoque=4.0)
    co_qualidade "Caça às bruxas só ensina as pessoas a esconder. Eu quero que me contem."

    $ co_registrar("co_reg_verificacao")

    hide co_qualidade
    hide co_dev
    with dissolve
    $ cam25_sai()

    # Quarta à tarde, na central: Rosângela presente; Kauã ficou no andar.
    $ set_available("co_mentora", "co_legado", "co_dev", "co_solicitante")
    $ set_time(14, 30)
    $ cam25_corta()
    scene bg central_atendimento_tarde
    $ cenario_servico_mostrar()
    with fade

    $ corp_foco(0.40, 1.10, t=5.0, y=0.4, desfoque=0)
    "{i}Quarta-feira à tarde, na central. Luz laranja nas persianas e menos fila do que de manhã.{/i}"
    "{i}[NOME_CO_SUPERVISORA] separou dois atendentes para o teste de aceitação: Neusa e Paulo.{/i}"

    show co_supervisora neutral at corp_pos(870, 0.58)
    show co_qualidade neutral at corp_pos(1090, 0.50)
    with dissolve

    $ corp_foco("co_supervisora", 1.14)
    co_supervisora "Tenho quarenta minutos. Depois disso, minha equipe volta para a fila. Vamos ver esse Compasso."
    $ corp_foco("co_qualidade", 1.18)
    co_qualidade "Três roteiros: bloqueio da descrição vazia, modelos de descrição e trilha."

    $ cam25_corta()
    scene bg central_atendimento_baia
    show co_supervisora neutral at corp_pos(960, 0.60)
    show co_qualidade neutral at corp_pos(1190, 0.52)
    show co_paulo baia at corp_tela zorder 41
    $ corp_foco(0.62, 1.12, t=0)
    with corp_corte
    $ corp_foco("co_paulo", 1.12, t=3.0, y=0.4)
    "{i}Paulo tenta resolver um chamado de VPN sem escrever nada. O Compasso mantém Em atendimento e mostra: \"Descreva o que foi feito. Se quiser, use um modelo.\"{/i}"
    hide co_paulo
    with dissolve
    show co_neusa baia at corp_tela zorder 41
    with dissolve
    $ corp_foco("co_neusa", 1.12, t=2.4, y=0.4)
    "{i}Neusa escolhe o modelo de Reset de senha, ajusta duas palavras e resolve em menos de vinte segundos.{/i}"

    $ corp_foco("co_supervisora", 1.16, y=0.3)
    show co_supervisora thinking at corp_pos(960, 0.60)
    co_supervisora "Vinte segundos. Isso cabe no meu TMA. Paulo, de novo, agora com o modelo de VPN."

    hide co_supervisora
    hide co_qualidade
    hide co_neusa
    show screen co_cartao_auditoria
    with dissolve
    $ cam25_sai()
    "{i}Na trilha, uma linha chama a atenção. Quem resolveu o chamado 48215 foi o usuário \"sistema\". A solução registra as 72 horas sem resposta do solicitante.{/i}" id co_17_testes_seguranca_942a983b
    hide screen co_cartao_auditoria
    $ renpy.hide("tela_auditoria")  # A imagem ainda pode estar visível em saves anteriores ao cartão.
    show co_qualidade neutral at corp_pos(1190, 0.52)
    show co_supervisora thinking at corp_pos(960, 0.60)
    show co_neusa baia at corp_tela zorder 41
    with dissolve

    $ corp_foco("co_supervisora", 1.18, t=2.6, desfoque=4.0)
    co_supervisora "Isso aqui. Na auditoria interna de 2021, passei uma semana montando planilha para explicar quem fechou o quê."
    co_supervisora "Com essa tela, eu teria economizado a semana inteira."
    show co_supervisora neutral at corp_pos(960, 0.60)
    co_supervisora "Aprovado pela central. Mas o treinamento da minha equipe é antes da janela, não depois."
    $ corp_foco("co_qualidade", 1.18, t=1.6)
    co_qualidade "Registrado. Treinamento na sexta, quinze minutos por turno."

    hide co_supervisora
    hide co_qualidade
    hide co_neusa
    with dissolve
    $ cam25_sai()

    $ set_available("co_mentora", "co_legado", "co_supervisora", "co_solicitante")
    $ set_time(11, 40)
    scene bg compasso_escritorio_manha_ocupado
    with fade

    "{i}Quinta-feira, fim da manhã. [NOME_CO_QUALIDADE] volta da reunião do CAB com o tablet debaixo do braço.{/i}"

    show co_qualidade neutral at corp_chega(700, 0.66)
    show co_dev neutral at corp_pos(1190, 0.52)
    with dissolve

    if co_ok_cab:
        co_qualidade "Aprovada. Janela de sábado, da meia-noite às quatro."
        co_qualidade "E a RFC passou sem nenhuma pergunta. Isso quase nunca acontece. Tirei print."
    else:
        co_qualidade "Aprovada. Janela de sábado, da meia-noite às quatro."
        co_qualidade "Teve duas perguntas sobre o plano de volta. Respondi com o roteiro que a gente revisou. Passou."

    $ corp_foco("co_dev", 1.16)
    co_dev "Bora! Agora é a semana 8."
    $ corp_foco("co_qualidade", 1.10)
    co_qualidade "Agora é descansar antes de sexta à noite. Janela de madrugada com sono é incidente esperando acontecer."
    if energia_cansaco():
        co_qualidade "[player_name], isso vale em dobro para você. Hoje, nada de ficar até tarde."

    $ co_conceder("co_conq_rede")
    $ co_conceder("co_conq_trilha")

    hide co_qualidade
    hide co_dev
    with dissolve
    $ cam25_sai()

    # Tempo livre da semana 7 (gancho B): quinta à tarde, antes do cartão.
    call im_intermissao(7) from _im_corporativo_s7
    call encontro_kaua from _co17_encontro_kaua

    scene black
    with fade
    window hide
    pause 1.0
    window show

    "Fim da Semana 7\n\nAprendizado: teste de permissão se faz pelo lado do não."

    return
