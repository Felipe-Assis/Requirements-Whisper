# co_18_implantacao_avaliacao.rpy
# Semana 8 da rota Corporativo: janela de sábado, problema na carga do
# histórico, rollback parcial e avaliação com os stakeholders.
# Bíblia: docs/rotas/corporativo.md, co_18. Decisão 21 (co_ok_janela);
# conquista co_conq_janela; final por co_calcular_final().
# A janela vai da 0h às 4h de sábado: o Compasso é ligado antes das 4h e às 4h15
# a equipe fecha o registro da mudança.

label co_18_implantacao_avaliacao:
    $ set_available()
    $ set_time(23, 30)

    play music music_office_concentrated_2 fadein 1.0
    scene bg compasso_escritorio_noite_ocupado
    with fade
    $ cg_mostrar("c3")

    "{i}Semana 8. Sexta-feira, 23h30. O prédio está quase vazio. A janela de mudança começa à meia-noite e fecha às quatro da manhã de sábado.{/i}"
    "{i}A sala do andar virou sala de guerra: pizza fria, dois monitores grandes e o roteiro aprovado pelo CAB impresso sobre a mesa.{/i}"

    show co_mentora neutral at compasso_posicao(left_zoom)
    show co_qualidade neutral at compasso_posicao(right_zoom)

    co_mentora "Boa noite, gente. Vamos por partes: seis passos, um de cada vez, e ninguém pula nenhum."
    $ cg_retirar()
    call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_implantacao
    co_qualidade "Lendo. Um: backup verificado. Dois: publicar o Compasso desligado. Três: ativar a camada e a regra."
    co_qualidade "Quatro: carga do histórico. Cinco: testes de fumaça. Seis: ligar o Compasso para os usuários."
    co_qualidade "Critério de parada da carga: zero registro corrompido. Está na RFC, assinado."
    co_mentora "A [NOME_CO_SUPERVISORA] está de plantão no telefone. Ela disse que vai dormir de headset."
    if energia_cansaco():
        co_qualidade "[player_name], hoje você lê o roteiro em voz alta e confere cada passo. O terminal fica com quem dormiu. Não é castigo, é gestão de risco."

    $ set_time(0, 5)
    scene bg sala_servidores
    with fade

    "{i}Meia-noite e cinco. Na sala de servidores, você confere o backup com [NOME_CO_LEGADO]. No canto, o rack bege da Tia Neide pisca, como quem também está de plantão.{/i}"
    show co_legado thinking at compasso_posicao(center_zoom)
    with dissolve
    co_legado "Backup sem restauração testada é só esperança. Restaurei uma cópia ontem à tarde. Bateu."
    show co_legado neutral at compasso_posicao(center_zoom)
    with dissolve
    co_legado "Passo um, feito. A Tia Neide aprova. Ela não fala, mas eu sei."

    $ set_time(0, 50)
    scene bg compasso_escritorio_noite_ocupado
    with fade

    "{i}Passo dois: o Compasso sobe desligado. Passo três: a camada e a regra entram. [NOME_CO_DEV] roda as verificações de leitura em produção: consulta pelo número e conexão com o SGC. Tudo verde.{/i}"

    $ set_time(1, 20)
    "{i}Passo quatro: começa a carga das 200 mil descrições históricas. A barra de progresso anda devagar.{/i}"

    $ set_time(2, 10)
    show co_dev serious at compasso_posicao(right_zoom)
    with dissolve
    $ rw_audio_direct("problema")
    $ cam25_foco(0.52)
    co_dev "Opa. A validação acusou registro com caractere quebrado."
    $ cam25_sai()

    if co_ok_risco:
        co_dev "São 0,4\%. Tudo de uma filial que usava outro padrão de acento em 2009. O ensaio não tinha esse caso."
        show co_legado thinking at compasso_posicao(left_zoom)
        with dissolve
        co_legado "Filial de Belém, aposto. Em 2009 eles tinham um servidor só deles. Isso aí tem história."
    else:
        co_dev "São 3,1\% dos registros. Acento quebrado, aspas coladas do Word, texto cortado no meio."
        show co_legado serious at compasso_posicao(left_zoom)
        with dissolve
        co_legado "O ensaio foi feito tarde e pegou menos casos do que devia. Esses escaparam."

    show co_qualidade serious at compasso_posicao(center_zoom)
    with dissolve
    co_qualidade "Critério de parada: zero registro corrompido. Não deu zero."
    if co_ensaio_reversao:
        co_qualidade "O registro do ensaio dizia: filiais só por amostra, sem Belém. A janela achou o que a amostra não leu."
    co_qualidade "[player_name], faltam menos de duas horas de janela. Fala o que você faria."

    # Pista de ajudar a Ingrid no ensaio (semana 7). Fora da contagem.
    call pista_lembrar("co_p_parada") from _pl_co18_janela

    menu (tipo="trabalho", questao="co_ok_janela"):
        "Faltam menos de duas horas de janela. O que fazer?"

        "Corrigir os registros na mão direto no banco de produção.":
            $ co_erro("co_ok_janela")
            co_qualidade "Isso é mudança não autorizada, sem teste e sem trilha. Se um UPDATE errar, não temos como explicar o que mudou."
            co_qualidade "E às duas da manhã, com sono, o UPDATE erra."

        "Seguir o plano: reverter só a carga do histórico, que é um passo independente, ligar o Compasso com o que passou nos testes, registrar um problema e reagendar a carga." (ajuda=True, orientacao=_("O plano identifica a carga de histórico como etapa reversível separada. Ao atingir o critério de parada, revertê-la preserva as demais etapas testadas e registra o que precisa ser reagendado.")):
            $ co_acerto("co_ok_janela")
            hide co_dev
            show co_mentora neutral at compasso_posicao(right_zoom)
            with dissolve
            co_mentora "Para isso serve o critério de parada. Ninguém precisa ser herói às 2h da manhã."

        "Seguir assim; quase ninguém consulta chamado antigo.":
            $ co_erro("co_ok_janela")
            play sound "audio/effects/phone_rining.ogg"
            "{i}O telefone em viva-voz toca. É a [NOME_CO_SUPERVISORA], que ouviu tudo pela linha aberta.{/i}"
            co_supervisora "(telefone) A auditoria interna consulta. E o critério que aprovamos no CAB diz zero registro corrompido."

    if not co_ok_janela:
        hide co_dev
        show co_mentora thinking at compasso_posicao(right_zoom)
        with dissolve
        co_mentora "Calma. O que o plano aprovado diz para esse caso?"
        menu (tipo="trabalho", questao="co_ok_janela"):
            "Como você reformula?"

            "Passou do critério de parada: volta o passo 4, segue o resto e registra o problema." (ajuda=True, orientacao=_("O plano identifica a carga de histórico como etapa reversível separada. Ao atingir o critério de parada, revertê-la preserva as demais etapas testadas e registra o que precisa ser reagendado.")):
                show co_mentora neutral at compasso_posicao(right_zoom)
                with dissolve
                co_mentora "Isso. A carga é um passo independente. Ela volta sozinha, e o resto segue."
                co_mentora "Ninguém precisa ser herói às 2h da manhã. O plano já decidiu por nós quando estávamos descansados."

    $ co_conceder("co_conq_janela")

    co_qualidade "Registrando. Não é incidente: nada parou, ninguém ficou sem serviço. É problema: tem uma causa para investigar com calma."
    co_legado "Rodando o script de reversão do passo quatro. O mesmo que a gente testou no ensaio."
    # Leitura do registro do ensaio, sem escolha: o que cada reversão mostrou na quarta.
    call co_janela_registro_monitor from _co18_janela_registro_monitor
    # O texto depende da reversão escolhida no ensaio da semana 5 (co_ensaio.rpy).
    call co_janela_reversao from _co18_janela_reversao

    $ rw_audio_direct("recuperacao")
    $ set_time(2, 30)
    hide co_legado
    hide co_qualidade
    hide co_mentora
    show co_dev serious at compasso_posicao(center_zoom)
    with dissolve
    co_dev "Desculpa, gente. Fui eu que escrevi o script da carga. Eu devia ter pegado isso."
    "{i}[NOME_CO_DEV] anda de um lado para o outro, com o fone no pescoço e um copo de café vazio na mão.{/i}"

    menu (tipo="conversa"):
        "[NOME_CO_DEV] está nervoso. O que você faz?"

        "\"Seguimos o roteiro. Foi para isso que ensaiamos.\"":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at compasso_posicao(center_zoom)
            with dissolve
            co_dev "É. O roteiro funcionou. Eu é que ainda não tinha acreditado nele."
            co_dev "Bora para o passo cinco."

        "Ajudar a [NOME_CO_MENTORA] a escrever as atualizações para [NOME_CO_SUPERVISORA] e [NOME_CO_SOLICITANTE].":
            $ add_friendship_point("co_mentora", 1)
            show co_mentora neutral at compasso_posicao(left_zoom)
            with dissolve
            co_mentora "Texto curto e sem sigla: o que entrou, o que ficou para depois e quando."
            "{i}Vocês escrevem juntos: \"O Compasso entra hoje com consulta e bloqueio. As descrições antigas entram numa próxima janela. Nenhum dado foi perdido.\"{/i}"
            "{i}Enquanto isso, [NOME_CO_DEV] respira fundo e volta para o terminal.{/i}"
            hide co_mentora
            with dissolve

        "\"Vou dar uma volta para esfriar a cabeça.\"":
            "{i}Você vai até a copa, toma um copo d'água e volta. [NOME_CO_LEGADO] está do lado de [NOME_CO_DEV], contando a história da Tia Neide pela terceira vez. Parece funcionar.{/i}"

    $ set_time(3, 40)
    hide co_dev
    with dissolve

    "{i}Passo cinco: testes de fumaça. Consulta pelo número, bloqueio sem descrição, acesso negado por perfil, linha \"sistema\" na trilha. Tudo passa.{/i}"

    if co_negociacao_opcao == "investigar_agora":
        "{i}Passo seis: às 3h52, o Compasso é ligado para a central e para o piloto da equipe do [NOME_CO_SOLICITANTE]. A liberação para todos fica para a janela seguinte, como combinado.{/i}"
    else:
        "{i}Passo seis: às 3h52, o Compasso é ligado para todos os funcionários do Grupo Vértice.{/i}"

    $ set_time(4, 15)
    show co_qualidade neutral at compasso_posicao(left_zoom)
    show co_legado neutral at compasso_posicao(right_zoom)
    with dissolve
    if co_ensaio_reversao == "pausa":
        co_legado "Rotina das 72 h religada às 4h10. Já está fechando as senhas que venceram."
    co_qualidade "Mudança dentro da janela. Registro fechado às 4h15. Se não está registrado, não aconteceu. Está registrado."
    co_legado "Vão para casa. A Tia Neide e eu cuidamos do resto. Brincadeira, eu também vou."
    $ energia_gastar(3, _("janela de madrugada"))

    play music music_office_motivated fadein 1.5
    $ set_time(15, 0)
    scene bg central_atendimento_tarde
    $ cenario_servico_mostrar()
    "{i}Segunda-feira, três da tarde.{fast} Na central, o painel de filas parece mais calmo do que na semana passada.{/i}" id co_18_implantacao_avaliacao_52255fb9 with (fade if im_animacoes_ligadas() else None)

    show co_supervisora neutral at compasso_posicao(left_zoom)
    show co_mentora neutral at compasso_posicao(center_zoom)
    show co_solicitante neutral at compasso_posicao(right_zoom)
    with dissolve

    co_mentora "[NOME_CO_SUPERVISORA], [NOME_CO_SOLICITANTE], obrigada por virem. Hoje quem conduz a conversa é [player_name]."
    if energia_cansaco():
        "{i}[NOME_CO_MENTORA] chega perto e fala baixo: \"Dormiu pouco, eu sei. Começa pelo número da [NOME_CO_SUPERVISORA] e vai devagar.\"{/i}"
    "{i}[NOME_CO_MENTORA] se senta e deixa a ponta da mesa para você. Você abre o relatório e começa pelo que aconteceu, não pelo que foi feito.{/i}"
    co_supervisora "Número é comigo. Ligação de cobrança de andamento era 18\% da central. Em dois dias de Compasso, caiu para 11\%."
    co_supervisora "Em dois dias. Minha equipe percebeu antes do relatório."
    co_solicitante "Fala! Minha vez. Sábado à tarde, o notebook do Wellington voltou a perder a VPN."
    co_solicitante "O chamado dizia Resolvido, com a solução escrita. Só que não resolveu. Reabri pelo celular, na porta da subestação, com o motivo."

    # Cartão nativo: o PNG antigo mostrava o 48213 Resolvido e com outra solicitante.
    show screen co_consulta_solicitante
    with dissolve
    "{i}Na tela, o chamado do Wellington aparece de volta Em atendimento. A solução anterior continua guardada no histórico.{/i}"
    hide screen co_consulta_solicitante
    with dissolve
    co_solicitante "Ninguém ligou para ninguém. Pela primeira vez."

    call co_oficina_reabertura from _co18_oficina_reabertura
    call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)

    window hide
    $ projeto_registrar_resultado_historico("corporativo")
    call screen projeto_painel("corporativo", em_cena=True, publicar=True)
    window auto
    $ co_calcular_final()

    $ _co_status = projeto_avaliar("corporativo")["status"]
    if _co_status == "consistente":
        co_supervisora "Os sete casos da cópia demonstrada passaram. A resolução preservou os outros chamados, e as três tentativas de acesso foram negadas."
        co_mentora "A carga histórica da janela continua em outro registro. Não estamos aprovando toda a produção com essa amostra."
    elif _co_status == "revisao":
        co_supervisora "Há uma falha crítica observada na demonstração. Precisamos revisar o acesso, o chamado alterado ou a preservação do histórico antes de aprovar."
    elif _co_status == "pendente":
        co_supervisora "A demonstração ainda tem casos sem comprovação nesta revisão. Registrem o que falta, com quem vai conferir."
    else:
        co_supervisora "A bancada não tem revisão incorporada à demonstração. O relato da janela não substitui essa evidência."
    $ _co_despedida = projeto_epilogo_texto("corporativo")
    "[_co_despedida]"

    hide co_mentora
    hide co_qualidade
    show co_dev neutral at compasso_posicao(center_zoom)
    with dissolve
    if co_negociacao_opcao == "investigar_agora":
        co_dev "Sobre o WhatsApp: o parecer do jurídico chega esta semana. Se vier sem ressalva, a liberação para todos e o aviso entram juntos na próxima janela."
        co_solicitante "Minha equipe do piloto já está mostrando para os outros. Pode mandar."
    else:
        co_dev "Sobre o WhatsApp: como combinamos, a investigação começa na próxima rodada. [NOME_CO_SOLICITANTE], sua equipe ajuda a testar antes de a gente estimar data."
        co_solicitante "Fechado. Prefiro data certa a promessa bonita."
    co_dev "E a carga do histórico já tem nova janela marcada, com o script corrigido e outro ensaio."

    call co_acompanhamento_cena from _co18_acompanhamento
    call co_retrospectiva_fila from _co18_retrospectiva_fila

    hide co_supervisora
    hide co_solicitante
    hide co_dev
    with dissolve

    $ set_time(18, 0)
    scene
    $ renpy.show("bg torre_vertice_exterior_noite", what=cenario_cobrir(cenario_fachada("torre_vertice")))
    with fade

    "{i}Seis da tarde. A equipe sai junta pela porta giratória da torre de vidro. O Rio começa a acender as luzes.{/i}"

    if co_conq_memoria:
        show co_legado neutral at compasso_posicao(center_zoom)
        with dissolve
        co_legado "[player_name], já gravei três Causos do SGC no wiki. O da Tia Neide teve doze visualizações. Dez são minhas."
        co_legado "Toma. A caneca de 2008. Guarda até março. Depois você decide se fica com ela ou passa para quem chegar."
        "{i}A caneca branca de faixa azul, lascada na borda, pesa mais do que parece.{/i}"
        if mentoria_conq_corporativo:
            co_legado "E o mapa dos causos está na primeira página do wiki. Cada causo tem uma segunda pessoa."
        hide co_legado
        with dissolve

    # Arco de mentoria concluído sem a homenagem do wiki: fala própria do Jorge.
    if mentoria_conq_corporativo and not co_conq_memoria:
        show co_legado neutral at compasso_posicao(center_zoom)
        with dissolve
        co_legado "[player_name], o mapa dos causos está na primeira página do wiki. Cada causo tem uma segunda pessoa. Março ficou menos assustador."
        hide co_legado
        with dissolve

    if co_amizade_total >= 28:
        show co_mentora neutral at compasso_posicao(left_zoom)
        show co_dev neutral at compasso_posicao(center_zoom)
        show co_qualidade neutral at compasso_posicao(right_zoom)
        with dissolve
        co_mentora "A gente conversou entre nós. Vai ter uma próxima rodada do Compasso, e queremos você nela."
        co_dev "Bora!"
        co_qualidade "Convite registrado. Agora aconteceu."
        hide co_mentora
        hide co_dev
        hide co_qualidade
        with dissolve

    "{i}No caminho para o ônibus, você pensa no chamado 48213. Oito semanas atrás, era só uma linha com a solução vazia.{/i}"
    "{i}Agora ele tem história, trilha e alguém do outro lado que sabe o que foi feito. E o ciclo não termina aqui: ele volta a ouvir quem usa.{/i}"

    scene black
    with fade
    window hide
    pause 1.0
    window show

    "Fim da Semana 8\n\nAprendizado: num sistema legado, a implantação não encerra o ciclo. Ela abre a próxima conversa."

    return
