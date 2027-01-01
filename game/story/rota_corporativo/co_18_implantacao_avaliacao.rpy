# co_18_implantacao_avaliacao.rpy
# Semana 8 da rota Corporativo: janela de sábado, problema na carga do
# histórico, rollback parcial e avaliação com os stakeholders.
# Bíblia: docs/rotas/corporativo.md, co_18. Decisão 21 (co_ok_janela);
# conquista co_conq_janela; final por co_calcular_final().
# A janela vai da 0h às 4h de sábado: o Compasso é ligado antes das 4h e às 4h15
# a equipe fecha o registro da mudança.

label co_18_implantacao_avaliacao:
    $ set_available("all")
    $ time_at_least(21, 30)
    scene bg quarto_noite
    with fade
    "{i}Sexta à noite. Antes de sair para a torre, você separa o crachá e um casaco: a sala de servidores é gelada.{/i}"
    call recado_chegando("co_s8_edson") from _recado_co_s8

    $ set_available()
    $ set_time(23, 30)

    $ cidade_mostrar("fachada", "torre_vertice")
    with fade
    "{i}Por fora, a torre parece dormir. O vigia acha seu nome na lista da janela de mudança e libera a entrada.{/i}"
    $ telas_etapa = "janela_inicio"
    scene bg compasso_escritorio_noite_ocupado
    with fade
    $ cg_mostrar("c3")

    "{i}Semana 8. Sexta-feira, 23h30. O prédio está quase vazio. A janela de mudança começa à meia-noite e fecha às quatro da manhã de sábado.{/i}"
    "{i}A sala do andar virou sala de guerra: pizza fria, dois monitores grandes e o roteiro aprovado pelo CAB impresso sobre a mesa.{/i}"

    show co_mentora neutral at corp_pos(640, 0.70)
    show co_qualidade neutral at corp_pos(1160, 0.56)
    with dissolve

    if co_ensaio_reversao == "pausa":
        co_mentora "Boa noite, gente. Vamos por partes: são sete passos, um de cada vez, e ninguém pula nenhum."
    else:
        co_mentora "Boa noite, gente. Vamos por partes: são seis passos, um de cada vez, e ninguém pula nenhum."
    $ cg_retirar(animar=False)
    with corte_de_plano
    call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_implantacao
    $ corp_foco("co_qualidade", 1.12)
    if ligacoes.get("ingrid_s8") == "perdida":
        $ ligacao_explicar("ingrid_s8")
        co_qualidade "Liguei para você ontem e ninguém atendeu. Ótimo."
    elif ligacoes.get("ingrid_s8"):
        co_qualidade "Você atendeu ontem. O [NOME_CO_DEV] atendeu no primeiro toque, então você não ficou em último."
    co_qualidade "Vou ler o roteiro. Um, backup verificado. Dois, publicar o Compasso desligado. Três, ativar a camada e a regra."
    co_qualidade "Quatro, carga do histórico. Cinco, testes de fumaça. Seis, ligar o Compasso para os usuários."
    if co_ensaio_reversao == "pausa":
        co_qualidade "E o sete, que entrou depois do ensaio: religar a rotina das 72 h antes das quatro."
    co_qualidade "E o critério de parada da carga é zero registro corrompido. Está na RFC, assinado."
    $ corp_foco("co_mentora", 1.12)
    co_mentora "A [NOME_CO_SUPERVISORA] está de plantão no telefone, e disse que vai dormir de headset."
    if energia_cansaco():
        co_qualidade "Hoje você lê o roteiro em voz alta e confere cada passo. Vou deixar o terminal com quem conseguiu dormir. Você não fez nada de errado, só quero evitar um erro por cansaço."

    $ cam25_sai()
    $ cena_dia("sabado")
    $ set_time(0, 5)
    scene bg sala_servidores_neide
    with fade

    $ corp_foco(0.30, 1.12, t=0, y=0.4, desfoque=0)
    "{i}Meia-noite e cinco. Na sala de servidores, você confere o backup com [NOME_CO_LEGADO]. No canto, o rack bege da Tia Neide pisca.{/i}"
    show co_legado thinking at corp_chega(985, 0.62)
    with dissolve
    $ corp_foco("co_legado", 1.10, t=2.4)
    $ rw_gesto("bateu")
    co_legado "Backup que ninguém testou não serve de nada. Ontem à tarde eu restaurei uma cópia e conferi. Bateu tudo."
    show co_legado apoiado at corp_pos(985, 0.62)
    $ corp_foco("co_legado", 1.18, desfoque=4.0)
    co_legado "Passo um, feito. A Tia Neide aprova. Ela não fala, mas eu sei."

    $ cam25_sai()
    $ set_time(0, 50)
    $ telas_etapa = "janela_copia"
    scene bg compasso_escritorio_noite_ocupado
    with fade

    $ corp_foco(0.66, 1.12, t=7.0, y=0.4, desfoque=0)
    "{i}Passo dois: o Compasso sobe desligado. Passo três: a camada e a regra entram. [NOME_CO_DEV] roda as verificações de leitura em produção: consulta pelo número e conexão com o SGC. Tudo verde.{/i}"

    $ set_time(1, 20)
    $ telas_etapa = "janela_carga"
    "{i}Passo quatro: começa a carga das 200 mil descrições históricas. A barra de progresso anda devagar.{/i}"

    $ cam25_sai(0)
    $ set_time(2, 10)
    scene bg compasso_escritorio_telas_noite
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    with passa_o_tempo
    $ rw_audio_direct("problema")
    $ corp_foco("co_dev", 1.18, t=1.0)
    co_dev "Opa, a validação acusou registro com caractere quebrado."

    if co_ok_risco:
        co_dev "É 0,4\% dos registros, tudo de uma filial que usava outro padrão de acento em 2009. O ensaio não tinha esse caso."
        show co_legado thinking at corp_pos(500, 0.62)
        with dissolve
        $ corp_foco("co_legado", 1.14)
        if "carga" in co_ensaio_dados_vistos:
            co_legado "É Belém, o que você viu no registro do ensaio. Em 2009 eles tinham um servidor só deles, e a cópia veio sem ele."
        else:
            co_legado "É a filial de Belém, aposto. Em 2009 eles tinham um servidor só deles. Isso aí tem história."
    else:
        co_dev "São 3,1\% dos registros! Tem acento quebrado, aspas coladas do Word, texto cortado no meio..."
        show co_legado serious at corp_pos(500, 0.62)
        with dissolve
        $ corp_foco("co_legado", 1.14)
        co_legado "O ensaio foi feito tarde e pegou menos casos do que devia. Esses escaparam."

    show co_qualidade serious at corp_pos(1290, 0.54)
    with dissolve
    $ corp_foco("co_qualidade", 1.20, t=1.6, desfoque=4.0)
    co_qualidade "O critério de parada é zero registro corrompido. Não deu zero."
    if co_ensaio_reversao:
        co_qualidade "Lembra do ensaio? A cópia só tinha algumas filiais, e esse caso ficou de fora."
    co_qualidade "E faltam menos de duas horas de janela. O que você faria?"

    # Pista de ajudar a Ingrid no ensaio (semana 7). Fora da contagem.
    $ cam25_sai()
    call pista_lembrar("co_p_parada") from _pl_co18_janela

    hide co_dev
    hide co_legado
    show co_qualidade serious at corp_pos(1560, 0.58)
    show screen leitura_papel(_("Plano aprovado no CAB"), _("Passo quatro, carga: com qualquer registro corrompido, ela volta, sem mexer no resto.\nPasso cinco: testes de fumaça."), (_("0,4% dos registros com acento quebrado.") if co_ok_risco else _("3,1% dos registros com acento quebrado.")), rotulo=_("Agora, 2h10"), largura=CO_PAPEL)
    with corte_de_plano
    menu (tipo="trabalho", questao="co_ok_janela", coluna=CO_OPCOES):
        "Faltam menos de duas horas de janela. O que fazer?"
        "Desfazer a carga e ir para o passo cinco." (ajuda=True, orientacao=_("O plano identifica a carga de histórico como etapa reversível separada. Ao atingir o critério de parada, revertê-la preserva as demais etapas testadas e registra o que precisa ser reagendado.")):
            $ co_acerto("co_ok_janela")
            hide co_qualidade
            show co_mentora neutral at corp_pos(1560, 0.58)
            with dissolve
            $ corp_foco(0.52, 1.16)
            co_mentora "Ainda bem que a gente combinou o critério de parada antes. Imagina ter que decidir isso agora, às 2h da manhã!"
            $ cam25_sai(0)
        "Desfazer tudo e marcar uma outra janela.":
            $ co_erro("co_ok_janela")
            hide co_qualidade
            show co_legado thinking at corp_pos(1560, 0.62)
            with dissolve
            co_legado "O backup eu conferi. O [NOME_CO_DEV] testou a leitura. Pelo plano, só a carga volta."
        "Corrigir a carga e ir para o passo cinco.":
            $ co_erro("co_ok_janela")
            co_qualidade "Isso é mudança não autorizada, sem teste e sem trilha. Se um UPDATE errar, a gente não tem como explicar o que mudou."
            hide co_qualidade
            show co_dev serious at corp_pos(1560, 0.58)
            with dissolve
            co_dev "E às duas da manhã, com esse sono, quem vai errar o UPDATE sou eu."

    if not co_ok_janela:
        call co_caso_janela from _co_caso_janela
    hide screen leitura_papel
    show co_mentora neutral at corp_pos(745, 0.50)
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    show co_legado thinking at corp_pos(500, 0.62)
    show co_qualidade serious at corp_pos(1290, 0.54)
    with corte_de_plano

    $ co_conceder("co_conq_janela")

    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Estou registrando. Incidente não é, porque nada parou e ninguém ficou sem serviço. Entra como problema, com uma causa para investigar com calma."
    $ corp_foco("co_legado", 1.14)
    co_legado "Vou desfazer a carga do passo quatro. Confere o roteiro da RFC comigo?"
    # Leitura do registro do ensaio, sem escolha: o que cada reversão mostrou na quarta.
    $ cam25_sai()
    call co_janela_registro_monitor from _co18_janela_registro_monitor
    # O texto depende da reversão escolhida no ensaio da semana 5 (co_ensaio.rpy).
    call co_janela_reversao from _co18_janela_reversao

    $ rw_audio_direct("recuperacao")
    $ set_time(2, 30)
    hide co_legado
    hide co_qualidade
    hide co_mentora
    $ cam25_corta()
    $ telas_etapa = "janela_volta"
    scene bg compasso_escritorio_noite_ocupado
    show co_dev serious at corp_pos(1130, 0.56)
    $ corp_foco("co_dev", 1.12, t=0)
    with corte_de_plano
    $ corp_foco("co_dev", 1.18, t=3.0, desfoque=4.0)
    co_dev "Desculpa, gente. Fui eu que escrevi o script da carga, eu devia ter pegado isso."
    show co_dev serious at corp_vai(760, 0.64)
    $ corp_foco(0.40, 1.14, t=1.6, desfoque=4.0)
    "{i}[NOME_CO_DEV] anda de um lado para o outro, com o fone no pescoço e um copo de café vazio na mão.{/i}"

    $ cam25_sai()
    menu (tipo="conversa"):
        "[NOME_CO_DEV] está nervoso. O que você faz?"

        "\"Seguimos o roteiro. Foi para isso que ensaiamos.\"":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at corp_pos(760, 0.64)
            $ corp_foco("co_dev", 1.16)
            co_dev "É, o roteiro funcionou. Eu é que ainda não tava acreditando nele."
            co_dev "Bora pro passo cinco."
            $ cam25_sai()

        "Ajudar a [NOME_CO_MENTORA] a escrever as atualizações para [NOME_CO_SUPERVISORA] e [NOME_CO_SOLICITANTE].":
            $ add_friendship_point("co_mentora", 1)
            show co_mentora neutral at corp_pos(1120, 0.54)
            with dissolve
            $ corp_foco("co_mentora", 1.14)
            co_mentora "Vamos de texto curto e sem sigla: o que entrou, o que ficou para depois e quando."
            $ cam25_sai()
            "{i}Vocês escrevem: \"Consulta e bloqueio entram nesta madrugada. A carga das descrições antigas foi desfeita e fica para outra janela. Estamos conferindo o registro.\"{/i}"
            "{i}Enquanto isso, [NOME_CO_DEV] respira fundo e volta para o terminal.{/i}"
            hide co_mentora
            with dissolve

        "\"Vou dar uma volta para esfriar a cabeça.\"":
            "{i}Você vai até a copa, toma um copo d'água e volta. [NOME_CO_LEGADO] está do lado de [NOME_CO_DEV], contando a história da Tia Neide pela terceira vez. Parece funcionar.{/i}"

    call co_18_regra_sabado from _co18_regra_sabado
    $ set_time(3, 40)
    hide co_dev
    with dissolve
    call co_anexo_sabado from _co18_anexo_sabado

    "{i}Passo cinco: testes de fumaça. Consulta pelo número, bloqueio sem descrição, acesso negado por perfil, linha \"sistema\" na trilha. Tudo passa.{/i}"

    if co_negociacao_opcao == "investigar_agora":
        "{i}Passo seis: às 3h52, o Compasso é ligado para a central e para o piloto da equipe do [NOME_CO_SOLICITANTE]. A liberação para todos fica para a janela seguinte, como combinado.{/i}"
    else:
        "{i}Passo seis: às 3h52, o Compasso é ligado para todos os funcionários do Grupo Vértice.{/i}"
    $ rw_app_apresentar("implantacao_compasso", "corporativo", 8)

    $ telas_etapa = "janela_ligado"
    $ set_time(4, 15)
    show co_qualidade neutral at corp_pos(640, 0.68)
    show co_legado neutral at corp_pos(1080, 0.56)
    with dissolve
    if co_ensaio_reversao == "pausa":
        co_legado "Passo sete, feito. Religuei a rotina das 72 h antes das quatro. Agora a gente confere o que ficou na fila durante a pausa."
    $ corp_foco("co_qualidade", 1.10)
    co_qualidade "A mudança coube na janela, e o registro fechou às 4h15. Se não está registrado, não aconteceu. Está registrado."
    call jogos_fim_tia_neide from _co18_tia_neide
    $ corp_foco("co_legado", 1.12)
    co_legado "Vão para casa, que eu e a Tia Neide cuidamos do resto. Brincadeira, eu também vou."
    $ energia_gastar(3, _("janela de madrugada"))

    $ cam25_sai()
    # Já é a semana seguinte, e a conta do celular para na 8: "segunda, semana 8" voltaria do sábado.
    $ cena_dia(None)
    $ set_time(15, 0)
    $ telas_etapa = "reaberto"
    scene bg central_atendimento_tarde
    $ cenario_servico_mostrar()
    "{i}Segunda-feira, três da tarde.{fast} Na central, o painel de filas parece mais calmo do que na semana passada.{/i}" id co_18_implantacao_avaliacao_52255fb9 with fade

    show co_supervisora neutral at corp_pos(640, 0.70)
    show co_mentora neutral at corp_pos(930, 0.56)
    show co_solicitante neutral at corp_pos(1240, 0.70)
    with dissolve

    $ corp_foco("co_mentora", 1.16)
    co_mentora "[NOME_CO_SUPERVISORA], [NOME_CO_SOLICITANTE], obrigada por virem. Hoje eu só assisto, quem conduz a conversa está aqui do meu lado."
    if energia_cansaco():
        "{i}[NOME_CO_MENTORA] chega perto e fala baixo: \"Dormiu pouco, eu sei. Começa pelo número da [NOME_CO_SUPERVISORA] e vai devagar.\"{/i}"
    $ cam25_sai()
    "{i}[NOME_CO_MENTORA] se senta e deixa a ponta da mesa para você. Você abre o relatório e começa pelo que aconteceu, não pelo que foi feito.{/i}"
    $ corp_foco("co_supervisora", 1.12, t=2.0)
    if co_negociacao_opcao == "investigar_agora":
        co_supervisora "Número é comigo. Antes, 18\% das ligações pra central eram de gente querendo saber como andava o chamado. No piloto, foram 11\%. Só falta ver quanto dava antes nesse mesmo grupo."
    else:
        co_supervisora "Número é comigo. Antes, 18\% das ligações pra central eram de gente querendo saber como andava o chamado. Em dois dias de Compasso, caiu pra 11\%."
    co_supervisora "Em dois dias! Minha equipe percebeu antes do relatório."
    co_supervisora "Já a noite ficou sem treino. São doze pessoas, e a VPN caiu bem na hora. Quero quinze minutos com eles, no horário deles."
    $ corp_foco("co_solicitante", 1.14)
    co_solicitante "Agora é a minha vez. É o 48213 de novo! No sábado à tarde o notebook do Wellington perdeu a VPN."
    co_solicitante "Dessa vez a solução tava escrita, só que não resolveu. Aí eu reabri pelo celular, na porta da subestação, e escrevi o motivo."

    # Cartão nativo: o PNG antigo mostrava o 48213 Resolvido e com outra solicitante.
    $ cam25_corta()
    scene bg central_atendimento_baia
    with corte_de_plano
    show screen co_consulta_solicitante
    with dissolve
    "{i}Na tela, o chamado do Wellington aparece de volta Em atendimento. A solução anterior continua guardada no histórico.{/i}"
    hide screen co_consulta_solicitante
    scene bg central_atendimento_tarde
    $ cenario_servico_mostrar()
    show co_supervisora neutral at corp_pos(640, 0.70)
    show co_mentora neutral at corp_pos(930, 0.56)
    show co_solicitante neutral at corp_pos(1240, 0.70)
    with corte_de_plano
    $ corp_foco("co_solicitante", 1.18, t=2.0, desfoque=4.0)
    co_solicitante "E ninguém precisou ligar pra ninguém! Pela primeira vez."

    $ corp_foco("co_supervisora", 1.12)
    co_supervisora "E pra quem tá na fila da central, como é que isso chega? Mostra os dois lados."
    $ cam25_sai()
    call teste_animado("co_reabrir") from _co18_teste_reabrir
    call co_oficina_reabertura from _co18_oficina_reabertura
    call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)

    window hide
    $ projeto_registrar_resultado_historico("corporativo")
    call screen projeto_painel("corporativo", em_cena=True, publicar=True)
    window auto
    $ co_calcular_final()

    $ _co_status = projeto_avaliar("corporativo")["status"]
    if _co_status == "consistente":
        co_supervisora "Os sete casos que vocês mostraram na cópia passaram. Resolver um chamado não mexeu nos outros, e as três tentativas de acesso foram negadas."
        co_mentora "A carga do histórico continua em outro registro. E isso aqui foi uma amostra, a gente não está aprovando a produção inteira com ela."
    elif _co_status == "revisao":
        co_supervisora "Apareceu uma falha crítica. Antes de aprovar, eu quero rever os acessos, ver qual chamado mudou e se o histórico ficou no lugar."
    elif _co_status == "pendente":
        co_supervisora "Ainda tem caso que a gente não conseguiu comprovar aqui. Anotem o que falta e quem vai conferir."
    else:
        co_supervisora "Ninguém trouxe a revisão da bancada pra demonstração, e o relato da janela não cobre isso."
    $ _co_despedida = projeto_epilogo_texto("corporativo")
    "[_co_despedida]"

    hide co_mentora
    hide co_qualidade
    show co_dev neutral at corp_chega(930, 0.55) behind co_supervisora, co_solicitante
    with dissolve
    if co_negociacao_opcao == "investigar_agora":
        $ corp_foco("co_dev", 1.14)
        co_dev "E o WhatsApp: o parecer do jurídico chega essa semana. Se vier sem ressalva, a liberação pra todo mundo e o aviso entram juntos na próxima janela."
        $ corp_foco("co_solicitante", 1.12)
        co_solicitante "Pode mandar! O pessoal do piloto já tá mostrando pros outros."
    else:
        $ corp_foco("co_dev", 1.14)
        co_dev "E o WhatsApp a gente começa a investigar na próxima rodada, como a gente combinou. [NOME_CO_SOLICITANTE], a sua equipe ajuda a testar antes de a gente estimar data."
        $ corp_foco("co_solicitante", 1.12)
        co_solicitante "Fechado. Quando tiver uma data certa mesmo, me avisa, que aí eu passo pro pessoal."
    $ corp_foco("co_dev", 1.12)
    co_dev "E a carga do histórico já tá com outra janela marcada, com o script corrigido e mais um ensaio."

    $ cam25_sai()
    if co_ensaio_reversao:
        "{i}[NOME_CO_QUALIDADE] e [NOME_CO_LEGADO] chegam com a lista do que ficou em aberto.{/i}"
        show co_qualidade neutral at corp_chega(290, 0.70)
        show co_legado neutral at corp_chega(1610, 0.70)
        with dissolve
    call co_acompanhamento_cena from _co18_acompanhamento
    hide co_qualidade
    hide co_legado
    with dissolve
    call co_retrospectiva_fila from _co18_retrospectiva_fila

    hide co_supervisora
    hide co_solicitante
    hide co_dev
    with dissolve
    call co_18_sua_mesa from _co18_sua_mesa

    $ set_time(19, 10)
    scene
    $ renpy.show("bg torre_vertice_exterior_noite", what=bg_cobrir(cenario_fachada("torre_vertice"), foco_y=1.0))
    show co_mentora neutral at planos_pessoa(560, 1025, 0.40)
    show co_dev neutral at planos_pessoa(960, 1025, 0.40)
    show co_qualidade neutral at planos_pessoa(1330, 1025, 0.40)
    with fade

    "{i}Já passa das sete. A equipe sai junta pela porta giratória da torre de vidro. O Rio começa a acender as luzes.{/i}"

    scene
    $ renpy.show("bg torre_vertice_exterior_noite", what=Transform(cenario_fachada("torre_vertice"), crop=(272, 306, 992, 558), xysize=(1920, 1080), blur=3.0))
    if co_conq_memoria:
        show co_legado neutral at planos_pessoa(920, 1620, 1.02)
        with dissolve
        co_legado "Já gravei três Causos do SGC no wiki. O da Tia Neide tem doze visualizações, e dez são minhas."
        co_legado "Toma, a caneca de 2008. Guarda até março, e depois você decide se fica com ela ou passa para quem chegar."
        "{i}A caneca branca de faixa azul, lascada na borda, pesa mais do que parece.{/i}"
        if mentoria_conq_corporativo:
            co_legado "E o mapa dos causos está na primeira página do wiki, e cada causo tem uma segunda pessoa."
        hide co_legado
        with dissolve

    # Arco de mentoria concluído sem a homenagem do wiki: fala própria do Jorge.
    if mentoria_conq_corporativo and not co_conq_memoria:
        show co_legado neutral at planos_pessoa(920, 1620, 1.02)
        with dissolve
        co_legado "O mapa dos causos está na primeira página do wiki, e cada causo tem uma segunda pessoa. Março ficou menos assustador."
        hide co_legado
        with dissolve

    call evolucao_kaua_saida from _co18_kaua_saida

    if co_amizade_total >= 28:
        show co_mentora neutral at planos_pessoa(350, 1620, 1.02)
        show co_dev neutral at planos_pessoa(960, 1620, 1.02)
        show co_qualidade neutral at planos_pessoa(1570, 1620, 1.02)
        with dissolve
        co_mentora "A gente combinou uma coisa. No próximo café da equipe, você vem também. O [NOME_CO_DEV] vai avisar o dia."
        co_dev "Bora!"
        co_qualidade "Vou registrar o convite. Senão ele toma o café e esquece de avisar."
        hide co_mentora
        hide co_dev
        hide co_qualidade
        with dissolve

    call co_18_foto from _jc_co_18_foto
    "{i}No caminho para o ônibus, você pensa no chamado 48213. Oito semanas atrás, era só uma linha com a solução vazia.{/i}"
    "{i}Agora ele tem história, trilha e alguém do outro lado que sabe o que foi feito.{/i}"
    call vo_recado_s8 from _co18_vo

    call fecha_semana() from _fecha_co_18_implantacao_avaliacao
    "{i}Fim da Semana 8\n\nO Compasso está no ar. A carga das descrições antigas ficou para outra janela.{/i}"

    return

# Sábado, 4h15: o recorde da TIA NEIDE (23h10) e o registro do backup (23h12) são da mesma noite.
# Só aqui o Jorge descobre de quem é o apelido. Quem já sabia por conversa ganha uma resposta a mais.
label jogos_fim_tia_neide:
    show co_legado thinking at corp_pos(1080, 0.56)
    with dissolve
    $ cam25_sai()
    "{i}[NOME_CO_LEGADO] relê o registro dos backups e para numa noite de semanas atrás.{/i}"
    co_legado "Ué. Você estava aqui às onze e doze da noite?"
    co_qualidade "Estava. Fui conferir a cópia. Por quê?"
    "{i}Ele não responde. Tira o celular do bolso e vira a tela para você.{/i}"
    "{i}É um jogo de espantar pombo. Na tabela aparece TIA NEIDE, o apelido do servidor velho.{/i}"
    "{i}O recorde dela é daquela mesma noite, às 23h10.{/i}"
    menu (tipo="conversa"):
        co_legado "Olha a hora aqui!"
        "São dois minutos de diferença.":
            co_legado "Pois é. [NOME_CO_QUALIDADE]?"
        "Pode ser coincidência.":
            co_qualidade "Pode."
            co_legado "[NOME_CO_QUALIDADE]..."
        "Eu não vi nada." if "ingrid" in jogos_conversas:
            co_legado "Ah, você já sabia!"
        "Nessa hora você já estava dormindo." if "jorge" in jogos_conversas:
            co_legado "Estava! E ainda vieram me dar parabéns."
    show co_legado neutral at corp_pos(1080, 0.56)
    with None
    show co_qualidade thinking at corp_pos(640, 0.68)
    with dissolve
    co_qualidade "Tá. Sou eu. Eu jogo lá embaixo enquanto espero a cópia."
    co_legado "Você bate o recorde e vai registrar o backup?!"
    co_qualidade "A cópia tinha terminado. Eu ia deixar sem registro? Mas eu troco esse nome hoje."
    co_legado "Não troca, não. Deixa a Tia Neide aí."
    if mentoria_passos.get("corporativo", 0) >= 1:
        co_legado "A dona Neide ia pedir uma foto disso."
    co_legado "Depois de março eu quero abrir o jogo e ver esse nome lá em cima. E me ensina, vai! Eu nunca cheguei a seiscentos."
    show co_qualidade neutral at corp_pos(640, 0.68)
    co_qualidade "Agora? São quatro da manhã!"
    $ jogos_segredo = True
    return

# Convite para a foto da equipe (scripts/mechanics/jogo_foto.rpy).
label co_18_foto:
    show co_mentora neutral at planos_pessoa(590, 1620, 1.02)
    show co_dev neutral at planos_pessoa(1330, 1620, 1.02)
    with dissolve
    co_dev "Antes de cada um pegar o seu ônibus, foto na calçada! Eu deixo o celular no canteiro, disparando sozinho."
    co_mentora "A [NOME_CO_SUPERVISORA] e o [NOME_CO_SOLICITANTE] já estão descendo, que o Compasso é deles também."

    scene
    $ renpy.show("bg torre_vertice_exterior_noite", what=bg_cobrir(cenario_fachada("torre_vertice"), foco_y=1.0))
    show co_mentora neutral at planos_pessoa(620, 1025, 0.40)
    show co_dev neutral at planos_pessoa(1250, 1025, 0.40)
    menu (tipo="conversa"):
        "Escolher a foto da equipe":
            hide co_mentora
            hide co_dev
            with dissolve
            show co_dev corrida at foto_vem(1330, 1025, 0.40)
            "{i}[NOME_CO_DEV] apoia o celular no canteiro, aciona o disparo e corre. O capuz chega um pouco depois dele.{/i}"
            hide co_dev
            with dissolve
            call jc_foto_jogo("corporativo") from _jc_co_18_foto_jogo
        "Deixar que [NOME_CO_MENTORA] escolha":
            "{i}O celular dispara vinte e quatro vezes. Em quase todas, alguém está rindo ou de olho fechado.{/i}"
            co_mentora "Deixa que eu escolho uma e mando no grupo. Sem ata."
    hide co_mentora
    hide co_dev
    with dissolve
    return

init 11 python:
    SOMBRA_PLANOS["torre_vertice_exterior_noite"] = SOMBRA_PLANOS["pontes_calcada_noite"]


label co_caso_janela:
    $ leitura_enganos = []
    hide co_qualidade
    hide co_legado
    hide co_dev
    show co_mentora thinking at corp_pos(1560, 0.58)
    with dissolve
    # A mira mais central mantém o balão de pensamento à direita do papel.
    $ corp_foco(0.52, 1.16, desfoque=4.0)
    co_mentora "Calma. O que é que o plano aprovado manda fazer nesse caso?"
    $ cam25_sai(0)
    with None
    show screen leitura_papel(_("Plano aprovado no CAB"), _("Passo quatro, carga: com qualquer registro corrompido, ela volta, sem mexer no resto.\nPasso cinco: testes de fumaça."), _("200 mil registros, 1 corrompido, de 2009."), rotulo=_("E se fosse um só?"), largura=CO_PAPEL)
    with dissolve

label co_caso_janela.pergunta:
    menu (tipo="trabalho", questao="co_ok_janela", coluna=CO_OPCOES):
        co_mentora "E se tivesse sido só isto? O que a gente faria?"
        "Seguir, e anotar o número dele na RFC.":
            if leitura_errar("anota"):
                jump co_caso_janela.outra_vez
            co_mentora "Um já é mais que zero. Se a gente muda a conta de madrugada, para que combinou antes?"
            jump co_caso_janela.pergunta
        "Voltar a carga, e anotar o número dele." (ajuda=True, orientacao=_("O plano para com qualquer registro corrompido. Um registro já passa do limite, e a carga volta sem desfazer os outros passos.")):
            $ leitura_certo()
        "Seguir, que chamado de 2009 ninguém abre.":
            if leitura_errar("antigo"):
                jump co_caso_janela.outra_vez
            play sound "audio/effects/phone_rining.ogg"
            "{i}O telefone no viva-voz dá sinal. É a [NOME_CO_SUPERVISORA], que ouviu tudo pela linha aberta.{/i}"
            co_supervisora "(telefone) A auditoria interna consulta, sim! E o critério que passou no CAB diz zero registro corrompido."
            jump co_caso_janela.pergunta
    show co_mentora neutral at corp_pos(1560, 0.58)
    co_mentora "Volta. O limite foi aprovado na quinta, com todo mundo descansado. Isso é um critério de parada."
    co_mentora "Imagina se a gente tivesse que decidir isso agora, às 2h da manhã!"
    return

label co_caso_janela.outra_vez:
    if leitura_dica():
        co_mentora "Que limite está escrito no plano? Compara com o que apareceu."
    else:
        call leitura_lembrar from _co_caso_janela_lembrar
    jump co_caso_janela.pergunta
