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
    co_qualidade "Bom dia. Este é o plano de testes, versão final, com seis blocos."
    co_qualidade "O primeiro é unidade, o segundo é a integração com o SGC em homologação, o terceiro são os perfis e o quarto é a trilha de auditoria."
    show quadro_corp testes_1 at corp_tela
    with dissolve
    $ corp_foco(0.30, 1.18, t=2.0, y=0.42, desfoque=0)
    co_qualidade "O quinto é a carga do pico das nove, com 1.500 usuários, e o sexto é a regressão."
    co_qualidade "Cada bloco tem responsável, data e evidência. Sem o registro, como eu vou conferir?"
    $ cam25_sai()
    show co_qualidade neutral at corp_pos(1010, 0.64)
    $ corp_foco("co_dev", 1.14)
    co_dev "Unidade e integração é comigo. A carga eu rodo de noite, pra não assustar a central."
    if gente_foi_ao_jogo("co_dev"):
        co_dev "E se eu confundir os lados que nem no Aterro, me avisa logo, tá? Dessa vez eu não quero descobrir no meio da corrida."
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "E você fica comigo em perfis e regressão. Começa pelos perfis."
    if _fetapa("robo", "preparar"):
        "{i}Você conta à [NOME_CO_QUALIDADE] que, no jogo do robô, a ordem era só VIRA. Para a [NOME_YASMIN], era óbvio que tinha que virar para o lado do varal.{/i}"
        co_qualidade "Pois aqui está escrito ‘consultar a trilha’. De qual setor? Me empresta a caneta, vou pôr isso no roteiro."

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
    co_qualidade "São quatro perfis. Como você prova que essa matriz vale de verdade?"

    # Pista de ajudar a Ingrid (semanas 5 e 6) e lembrete do quadro da co_16.
    # Os dois ficam fora da contagem e não mudam o menu.
    $ cam25_sai()
    call pista_lembrar("co_p_botao") from _pl_co17_rbac
    call rast_lembrar("co_rast_farol") from _rl_co17_rbac

    hide co_dev
    show co_qualidade thinking at corp_pos(1560, 0.64)
    show screen leitura_papel(_("Matriz de perfis"), _("Trilha: supervisor do setor e admin.\nChamado: atendente do setor.\nTentativa negada: vai para a trilha."), largura=CO_PAPEL)
    with corp_corte
    menu (tipo="trabalho", questao="co_ok_rbac", coluna=CO_OPCOES):
        "Que teste mostra se o atendente é barrado na trilha?"
        "Entrar como admin e abrir a trilha.":
            $ co_erro("co_ok_rbac")
            show co_qualidade serious at corp_pos(1560, 0.64)
            co_qualidade "Isso mostra que o admin entra. E o atendente? Desse jeito você nunca ia descobrir."
        "Entrar como atendente e procurar o botão.":
            $ co_erro("co_ok_rbac")
            show co_qualidade serious at corp_pos(1560, 0.64)
            co_qualidade "O botão não aparece, tudo bem. E se ele souber o endereço da API e chamar direto?"
            hide co_qualidade
            show co_dev neutral at corp_pos(1560, 0.58)
            with dissolve
            co_dev "É o meu erro da semana passada, só que com permissão no lugar de descrição."
        "Entrar como atendente e chamar o endereço." (ajuda=True, orientacao=_("Testes negativos conferem o que cada perfil não pode fazer. Recusar a consulta indevida e registrar a tentativa demonstra controle de acesso, além de testar apenas os caminhos permitidos.")):
            $ co_acerto("co_ok_rbac")
            show co_qualidade neutral at corp_pos(1560, 0.64)
            co_qualidade "Isso. Em perfil, a gente testa pelo lado do não: primeiro, o que a pessoa não pode fazer."
            co_qualidade "E a tentativa negada também vai para a trilha: quem tentou, com qual perfil e quando."

    if not co_ok_rbac:
        call co_caso_perfis from _co_caso_perfis
    hide screen leitura_papel
    show co_qualidade neutral at corp_pos(1010, 0.64)
    show co_dev neutral at corp_pos(1480, 0.50)
    with corp_corte

    $ advance_minutes(80)
    "{i}Você escreve doze casos negativos. O solicitante tenta abrir um chamado de outra pessoa: acesso negado. O atendente tenta abrir a trilha: acesso negado.{/i}"
    "{i}Um caso falha: o perfil supervisor consegue editar perfis, função que é só do admin. [NOME_CO_DEV] corrige antes do almoço, e o caso entra na suíte.{/i}"
    $ corp_foco("co_dev", 1.16)
    co_dev "Esse aí ia virar manchete na auditoria. Boa!"

    $ cam25_sai()
    call co_oficina_perfis from _co17_oficina_perfis

    # Consequência do quadro de rastreabilidade da co_16. Só narrativa: os dois
    # caminhos chegam ao mesmo ponto e nada muda em decisões ou conquistas.
    if rast_lacuna_achada("co_rast_farol"):
        "{i}O teste que nasceu do quadro já está na suíte. Na segunda rodada, com a correção no servidor, ele passa: pela URL, o atendente recebe acesso negado, e a tentativa aparece na trilha.{/i}"
        co_qualidade "Lembra que faltava um teste no quadro? Agora dá para seguir do requisito até o critério e dali até o teste. Ainda bem que vocês viram isso uma semana atrás!"
    else:
        "{i}Antes do almoço, [NOME_CO_QUALIDADE] tenta por conta própria os endereços diretos das ações. Com o perfil atendente, ela cola a URL da reabertura de um chamado de outro setor. A reabertura acontece.{/i}"
        co_qualidade "Abre o quadro de rastreabilidade da semana passada."
        "{i}A linha está lá: o critério do atendente que abre a reabertura pela URL. Na coluna do teste, nada que prove o acesso negado por esse caminho.{/i}"
        co_qualidade "O critério estava aqui, mas faltou testar se o servidor recusava a tentativa. Por isso ninguém percebeu o erro."
        co_dev "Vou corrigir no servidor e escrever o teste que faltou. Ainda bem que apareceu aqui, e não depois da janela."

    call co_anexo_montar from _co17_anexo_montar

    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Agora a regressão. A RFC pede a lista do que roda antes da janela. O que entra?"

    $ cam25_sai()
    hide co_dev
    show co_qualidade thinking at corp_pos(1560, 0.64)
    show screen leitura_papel(_("O que a mudança toca"), _("O Compasso lê os chamados. O relatório mensal lê a descrição, que a rotina das 72\u00a0h grava. Até quinta só cabe parte dos testes."), largura=CO_PAPEL)
    with corp_corte
    menu (tipo="trabalho", questao="co_ok_regressao", coluna=CO_OPCOES):
        "Além dos testes novos, o que roda antes da janela?"
        "A consulta e o bloqueio do Compasso novo.":
            $ co_erro("co_ok_regressao")
            hide co_qualidade
            show co_dev serious at corp_pos(1560, 0.58)
            with dissolve
            co_dev "Só que o Compasso grava histórico e lê as mesmas tabelas, e a rotina das 72 h agora grava descrição. Se o relatório mensal quebrar, foi a gente."
        "Os chamados, a rotina e o relatório mensal." (ajuda=True, orientacao=_("O módulo compartilha dados e rotinas com o SGC. Reexecutar abertura, resolução, rotina das 72 horas e relatório permite detectar efeitos sobre fluxos antigos, além de validar as funções novas.")):
            $ co_acerto("co_ok_regressao")
            show co_qualidade neutral at corp_pos(1560, 0.64)
            co_qualidade "Isso. A regressão confere o que já funcionava, inclusive o que o Compasso só toca de leve."
            co_qualidade "E os testes de caracterização da semana passada entram direto, que já estão prontos."
        "Todas as telas e relatórios do SGC inteiro.":
            $ co_erro("co_ok_regressao")
            hide co_qualidade
            show co_dev neutral at corp_pos(1560, 0.58)
            with corp_corte
            co_dev "Por mim rodava tudo! Só que até quinta não dá. Começa pelo que usa as mesmas tabelas."

    if not co_ok_regressao:
        call co_caso_regressao from _co_caso_regressao
    hide screen leitura_papel
    show co_qualidade neutral at corp_pos(1010, 0.64)
    show co_dev neutral at corp_pos(1480, 0.50)
    with corp_corte

    $ advance_minutes(45)
    $ cam25_corta()
    scene bg compasso_escritorio_telas_manha
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    show co_qualidade neutral at corp_pos(620, 0.58)
    $ cam25_foco(0.53, y=0.36, z=1.12, t=0)
    with corp_corte
    if pista_tem("co_p_senha"):
        co_dev "Tá na hora daquele registro de sexta. [NOME_CO_QUALIDADE], senta aqui com a gente."
        $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
        "{i}Com ela ao lado, [NOME_CO_DEV] abre o arquivo. Na linha marcada como \"provisório\" está a senha do usuário de integração do SGC.{/i}"
    else:
        co_dev "Gente, olha isso aqui."
        $ corp_foco("co_dev", 1.20, t=2.4, desfoque=4.0)
        "{i}Procurando a configuração da integração, [NOME_CO_DEV] abre um arquivo antigo do repositório. Numa linha marcada como \"provisório\" está a senha do usuário de integração do SGC.{/i}"
    "{i}O histórico do arquivo mostra a data: 2012.{/i}"
    co_dev "Provisório desde 2012! Isso é mais velho que o meu primeiro celular."
    $ cam25_sai()
    show co_qualidade serious at corp_pos(620, 0.58)
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Respira. Ninguém copia e ninguém posta print. Primeiro a gente decide como relatar."

    $ cam25_sai()
    menu (tipo="trabalho"):
        "Como você relata a senha no repositório?"

        "Registro como vulnerabilidade e levo para [NOME_CO_QUALIDADE] e [NOME_CO_LEGADO], sem procurar culpados.":
            $ co_senha_relato = "registro"
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at corp_pos(620, 0.58)
            co_qualidade "Era o que eu ia pedir. Primeiro o registro, depois a conversa."

        "Pergunto ao [NOME_CO_LEGADO] como a senha foi parar ali antes de registrar.":
            $ papo_responder("co_legado", "co_s7_senha:eu", _("Jorge, como essa senha foi parar no repositório?"))
            $ co_senha_relato = "historia"
            $ add_friendship_point("co_legado", 1)
            call mensagem_recebida_entrada("co_legado") from _feedback_co_17_testes_seguranca_161
            show co_legado portrait at retrato_remoto
            with dissolve
            co_legado "(mensagem) Essa é minha. 2012, integração com o RH para entregar numa sexta. Pus a senha ali \"só até segunda\"."
            $ papo_guardar("co_legado", "co_s7_senha")
            co_legado "(mensagem) Ninguém voltou para corrigir. Nem eu. Me põe no registro como quem ajuda a resolver."
            $ papo_guardar("co_legado", "co_s7_senha:2")
            hide co_legado
            with dissolve

        "Posto no grupo geral da TI para todo mundo ver.":
            $ co_senha_relato = "grupo"
            co_qualidade "Espera! Se você mostra um segredo para 300 pessoas, o problema só aumenta. Vamos trocar essa senha agora."

        # Pista de ajudar o Kauã (semana 6), formato 2. "registro" é o mesmo
        # valor da primeira opção; nenhuma conquista lê co_senha_relato.
        "Mostrar o registro de sexta: o script de build também lê esse arquivo" (tipo="pista") if pista_tem("co_p_senha"):
            $ pista_usar("co_p_senha")
            $ co_senha_relato = "registro"
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at corp_pos(620, 0.58)
            co_qualidade "Então são dois lugares. Sem isso, a gente trocava a senha e o build da madrugada ia quebrar no sábado."
            co_dev "E o registro tá feito desde sexta. Só faltava abrir o arquivo com testemunha."

    $ corp_foco("co_qualidade", 1.12, t=2.0)
    co_qualidade "Vamos pela ordem. Primeiro, a senha vai para o cofre de segredos, e a integração passa a ler de lá."
    co_qualidade "Só apagar a linha do arquivo não adianta, porque a senha antiga continua no histórico do repositório, para quem quiser procurar."
    co_qualidade "Por isso, em segundo lugar, a gente troca a senha do usuário de integração. É mudança padrão, pré-aprovada, não precisa esperar o CAB."
    if "co_p_senha" in pistas_usadas:
        co_qualidade "E o script de build passa a ler do cofre também, na mesma mudança padrão."
    co_qualidade "E por último a gente registra o caso: o que aconteceu, desde quando e o que a gente fez. Sem nome de culpado."
    $ corp_foco("co_dev", 1.12)
    co_dev "Ainda bem que ninguém vai ficar procurando culpado."
    $ corp_foco("co_qualidade", 1.18, t=2.0, desfoque=4.0)
    co_qualidade "Se eu começar a apontar o dedo, da próxima vez que alguém achar uma senha dessas vai ficar com medo de me contar."

    $ co_registrar("co_reg_verificacao")

    hide co_qualidade
    hide co_dev
    with dissolve
    $ cam25_sai()

    call co_17b_arquivo from _co17b_arquivo

    # Quarta à tarde, na central: Rosângela presente; Kauã ficou no andar.
    $ set_available("co_mentora", "co_legado", "co_dev", "co_solicitante")
    $ cena_dia("quarta")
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
    co_supervisora "Eu tenho quarenta minutos, depois minha equipe volta pra fila. Vamos ver esse Compasso."
    $ corp_foco("co_qualidade", 1.18)
    co_qualidade "São três roteiros: o bloqueio da descrição vazia, os modelos de descrição e a trilha."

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
    co_supervisora "Vinte segundos! Isso cabe no meu TMA. Paulo, tenta de novo, agora com o modelo de VPN."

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
    co_supervisora "Era disso que eu precisava! Lembra da semana que eu passei montando planilha, na auditoria de 2021, pra explicar quem fechou o quê?"
    co_supervisora "Se eu tivesse essa tela, tinha economizado a semana inteira!"
    show co_supervisora neutral at corp_pos(960, 0.60)
    co_supervisora "A central aprova. Mas a minha equipe treina antes da janela, não depois."
    $ corp_foco("co_qualidade", 1.18, t=1.6)
    co_qualidade "Registrado. O treinamento é na sexta, quinze minutos por turno."

    hide co_supervisora
    hide co_qualidade
    hide co_neusa
    with dissolve
    $ cam25_sai()

    $ set_available("co_mentora", "co_legado", "co_supervisora", "co_solicitante")
    $ cena_dia("quinta")
    $ set_time(11, 40)
    $ telas_etapa = "teste"
    scene bg compasso_escritorio_manha_ocupado
    with fade

    "{i}Quinta-feira, fim da manhã. [NOME_CO_QUALIDADE] volta da reunião do CAB com o tablet debaixo do braço.{/i}"

    show co_qualidade neutral at corp_chega(700, 0.66)
    show co_dev neutral at corp_pos(1190, 0.52)
    with dissolve

    if co_ok_cab:
        co_qualidade "Aprovada! A janela é no sábado, da meia-noite às quatro."
        co_qualidade "E a RFC passou sem nenhuma pergunta. Isso quase nunca acontece, eu até tirei print."
    else:
        co_qualidade "Aprovada! A janela é no sábado, da meia-noite às quatro."
        co_qualidade "Fizeram duas perguntas sobre o plano de volta. Eu respondi com o roteiro que a gente revisou, e passou."

    $ corp_foco("co_dev", 1.16)
    co_dev "Bora! Agora é a semana 8."
    $ corp_foco("co_qualidade", 1.10)
    co_qualidade "Agora é descansar antes da sexta que vem. Eu não quero ninguém com sono numa janela de madrugada."
    if energia_cansaco():
        co_qualidade "E isso vale em dobro para você. Hoje, nada de ficar até tarde."

    $ co_conceder("co_conq_rede")
    $ co_conceder("co_conq_trilha")

    hide co_qualidade
    hide co_dev
    with dissolve
    $ cam25_sai()

    call ligacao_edson_s7 from _co17_ligacao_edson
    # Tempo livre da semana 7 (gancho B): quinta à tarde, antes do cartão.
    $ recados_entregar()
    call im_intermissao(7) from _im_corporativo_s7
    call encontro_kaua from _co17_encontro_kaua

    scene black
    show ultima_imagem co_7
    with fade
    window hide
    pause 1.0
    window show

    "Fim da Semana 7\n\nO seu nome já está na lista do vigia: sexta que vem, às onze e meia da noite."
    hide ultima_imagem
    with dissolve

    return


label co_caso_perfis:
    $ leitura_enganos = []
    hide co_qualidade
    show co_dev thinking at corp_pos(1560, 0.58)
    show screen leitura_papel(_("Matriz de perfis"), _("Trilha: supervisor do setor e admin.\nChamado: atendente do setor.\nTentativa negada: vai para a trilha."), _("Tela: acesso negado. Trilha: nada novo."), rotulo=_("Atendente da TI, chamado do Financeiro"), largura=CO_PAPEL)
    with corp_corte

label co_caso_perfis.pergunta:
    menu (tipo="trabalho", questao="co_ok_rbac", coluna=CO_OPCOES):
        co_dev "Esse caso eu inventei agora: o atendente chama direto o endereço, sem passar pela tela. O teste passou?"
        "Falhou: a trilha perdeu a tentativa." (ajuda=True, orientacao=_("A recusa está certa, porque o chamado é de outro setor. A matriz também pede que a tentativa negada vire uma linha na trilha, e essa linha não apareceu.")):
            $ leitura_certo()
        "Passou: a tela negou o acesso.":
            if leitura_errar("tela"):
                jump co_caso_perfis.outra_vez
            co_dev "Negar, negou. E amanhã, quando a [NOME_CO_QUALIDADE] me perguntar quem tentou, eu respondo o quê?"
            jump co_caso_perfis.pergunta
        "Falhou: o atendente devia entrar.":
            if leitura_errar("entra"):
                jump co_caso_perfis.outra_vez
            co_dev "Num chamado de outro setor? Se ele entra, o bug é meu. Lê a matriz de novo."
            jump co_caso_perfis.pergunta
    co_dev "Olha, na correria eu ia marcar que passou."
    hide co_dev
    show co_qualidade neutral at corp_pos(1560, 0.64)
    with dissolve
    co_qualidade "Falhou porque a tentativa não apareceu na trilha. No teste negativo eu confiro se o acesso foi negado e se ficou registrado."
    return

label co_caso_perfis.outra_vez:
    if leitura_dica():
        co_dev "Tem duas coisas pra olhar aí, a tela e a trilha. O que a matriz pede de cada uma?"
    else:
        call leitura_lembrar from _co_caso_perfis_lembrar
    jump co_caso_perfis.pergunta


label co_caso_regressao:
    $ leitura_enganos = []
    show screen leitura_papel(_("O que a mudança toca"), _("O Compasso lê os chamados. O relatório mensal lê a descrição, que a rotina das 72\u00a0h grava. Até quinta só cabe parte dos testes."), _("Sem descrição no relatório: 300, depois 0."), rotulo=_("Mesmos chamados, Compasso desligado"), largura=CO_PAPEL)
    hide co_qualidade
    show co_dev thinking at corp_pos(1560, 0.58)
    with corp_corte

label co_caso_regressao.pergunta:
    menu (tipo="trabalho", questao="co_ok_regressao", coluna=CO_OPCOES):
        co_dev "Faz de conta que a regressão deu isto. Juro que eu não mexi no relatório. Quem mudou o número?"
        "A rotina do SGC, que agora escreve." (ajuda=True, orientacao=_("A rotina das 72 h passou a gravar uma descrição padrão. O relatório lê esse campo, então o total muda mesmo sem alteração no relatório e com o Compasso desligado.")):
            $ leitura_certo()
        "A tela nova, que bloqueia sem descrição.":
            if leitura_errar("tela"):
                jump co_caso_regressao.outra_vez
            co_dev "O Compasso tá desligado na cópia, lembra? A minha tela nem abriu."
            jump co_caso_regressao.pergunta
        "O próprio relatório, que já vinha errado.":
            if leitura_errar("relatorio"):
                jump co_caso_regressao.outra_vez
            co_dev "Também foi o meu primeiro chute. Só que o teste da semana passada guardou 300, e agora deu 0."
            jump co_caso_regressao.pergunta
    co_dev "Foi ela! Ninguém tocou no relatório, e ele mudou assim mesmo. Imagina a diretoria achando isso antes da gente."
    hide co_dev
    show co_qualidade neutral at corp_pos(1560, 0.64)
    with dissolve
    co_qualidade "Fechado. Vou registrar essa lista na RFC."
    return

label co_caso_regressao.outra_vez:
    if leitura_dica():
        co_dev "Pensa no campo da descrição: antes ele ficava vazio. Quem começou a escrever nele?"
    else:
        call leitura_lembrar from _co_caso_regressao_lembrar
    jump co_caso_regressao.pergunta
