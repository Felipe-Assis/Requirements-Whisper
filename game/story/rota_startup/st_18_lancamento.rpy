# st_18_lancamento.rpy
# Rota Startup, ato 5, semana 8. Fonte: docs/rotas/startup.md, st_18 e seção 6.
# Lojas e rollout (segunda), pico do semestre (quarta), demo day e final (quinta).

label st_18_lancamento:
    # Segunda: equipe completa na sala; os stakeholders estão fora.
    $ set_available("st_ceo", "st_estudante")
    $ set_time(9, 0)

    play music music_office_motivated fadein 1.0
    $ localidades_conteudo_limpar()
    scene bg startup_coworking_manha
    with fade

    "{i}Semana 8, segunda-feira. A última.{/i}"
    "{i}Alguém pendurou uma folha no quadro Kanban, escrita à mão com caneta coral: \"1.0\". Embaixo, a palavra \"quarta\", sublinhada duas vezes.{/i}"

    # Fila da entrada até o sofá: Otávio ao fundo, Davi no meio e Tainá perto da gente.
    show st_techlead neutral at st_lugar("canto")
    show st_mobile neutral at st_lugar("passagem")
    show st_mentora neutral at st_lugar("frente")
    with dissolve

    $ cam25_foco(0.40, 0.36, 1.10, t=2.2)
    st_mentora "Bom dia, gente! Bora, que hoje a 1.0 sai de casa."
    if energia_cansaco():
        st_mentora "E você, [player_name], dormiu? Semana de lançamento não é semana de heroísmo. Hoje ninguém fica depois das sete."
    st_mentora "A versão foi para a revisão das lojas na semana passada, como a gente combinou nos riscos. Falta decidir como liberar."
    $ cam25_foco(0.54, 0.34, 1.10, t=2.0)
    st_mobile "Quarta o semestre começa. Os calouros chegam, baixam três apps de finanças e ficam com um. Tem que ser o nosso."
    $ cam25_foco(0.27, 0.34, 1.12, t=2.4)
    st_techlead "E na quinta tem demo day. Muita coisa numa semana só. Veja bem, [player_name]: como você soltaria essa versão?"
    $ cam25_sai(1.0)
    call pista_lembrar("st_p_loja") from _pl_st18_rollout

    menu (tipo="trabalho", questao="st_d18_rollout"):
        "Como liberar a 1.0?"

        "Enviar às lojas com antecedência, liberar aos poucos (10%%, depois 50%%, depois 100%%), deixar o que é novo atrás de feature flag e acompanhar falhas e o tempo de abertura da lista." (ajuda=True, orientacao=_("Liberar em etapas limita quantas pessoas recebem uma falha. Aprovação das lojas, controle da novidade e acompanhamento de falhas/desempenho permitem parar ou recuar antes de ampliar a liberação.")):
            $ st_decidir("st_d18_rollout", True)
            show st_techlead neutral at st_lugar("canto")
            st_techlead "Isso. Se der problema com 10%%, atinge poucos, a gente desliga a novidade e respira."
            st_mobile "E a flag deixa eu desligar a exclusão nova sem mandar outra versão pra loja. Fechou."

        "Liberar para 100%% hoje à noite, de uma vez, para os números subirem antes do demo day.":
            $ st_decidir("st_d18_rollout", False)
            show st_techlead serious at st_lugar("canto")
            st_techlead "Em 2009, publiquei tudo de uma vez numa sexta, às seis da tarde. Às sete, o sistema caiu."
            st_techlead "Se der problema de madrugada, quem vai atender? Hoje não tem plantão. E quem atualizar vai ficar com o bug até a loja aprovar a correção. As aulas começam na quarta."

        "Esperar o demo day passar para lançar com calma.":
            $ st_decidir("st_d18_rollout", False)
            show st_mentora serious at st_lugar("frente")
            st_mentora "O semestre começa na quarta. É quando o estudante decide como vai controlar o dinheiro."
            st_mentora "Se a gente lança depois, perde a janela. E o Vinícius sobe no palco sem nada novo nas mãos."

    if not st_d18_rollout:
        show st_mobile thinking at st_lugar("passagem")
        st_mobile "Pensa no celular de mil pessoas. Não dá pra dar F5. O que você quer é poder ver o problema cedo e desligar rápido."
        st_mentora "E sem perder a quarta-feira."

        menu (tipo="trabalho", questao="st_d18_rollout"):
            "O que você ajusta no lançamento?"

            "Libero em etapas, com a novidade desligável e o painel aberto." (ajuda=True, orientacao=_("Liberar em etapas limita quantas pessoas recebem uma falha. Aprovação das lojas, controle da novidade e acompanhamento de falhas/desempenho permitem parar ou recuar antes de ampliar a liberação.")):
                show st_mentora neutral at st_lugar("frente")
                st_mentora "Isso. Dez por cento hoje, metade amanhã, todo mundo na quarta cedo, se o painel deixar."

    show st_mobile neutral at st_lugar("passagem")
    st_mobile "Só um detalhe de loja: no Google eu escolho a porcentagem. Na Apple, a liberação em fases segue um calendário de sete dias."
    st_mobile "Então quem manda no ritmo é a flag. A exclusão nova liga para 10%%, depois 50%%, depois todo mundo, sem mandar versão nova."

    $ advance_minutes(120)
    "{i}Às 11h, chega o primeiro e-mail: a loja da Apple aprovou a 1.0.{/i}"
    $ advance_minutes(20)
    "{i}Às 11h20, o segundo. A loja do Google pede uma coisa antes de aprovar: o caminho para excluir a conta precisa estar dentro do app.{/i}"

    # As lojas respondem com a equipe na mesa.
    hide st_mentora
    hide st_mobile
    hide st_techlead
    with dissolve
    scene bg startup_coworking_chegada
    show st_techlead neutral at st_lugar("ponta")
    show st_qualidade sentada at st_lugar("sentada")
    show st_mobile sentado at st_lugar("lado")
    with corte_de_plano

    $ cam25_foco(0.52, 0.36, 1.10, t=2.4)
    if st_d17_exclusao:
        st_qualidade "Oxe, mas já está lá! Configurações, Minha conta, Excluir conta. A gente fez semana passada por causa da pergunta da Bia."
        st_techlead "Mando o passo a passo com as telas. Às vezes o revisor só não achou."
        $ show_clock = False
        "{i}Às 16h, a loja do Google aprova. Às 17h, a 1.0 chega a 10%% dos estudantes.{/i}"
    else:
        st_techlead "Está quase. A tela existe desde que a gente revisou o que acontece quando a Bia apaga a conta. Falta o atalho no menu e o texto com o prazo."
        st_mobile "Meio dia de ajuste. Dá tempo."
        $ show_clock = False
        "{i}Davi termina o ajuste no fim da tarde. A loja do Google aprova na terça cedo, e a 1.0 chega a 10%% dos estudantes logo depois.{/i}"

    $ cam25_sai(1.4)
    "{i}Na terça, o painel fica limpo: nenhuma falha nova, a lista abrindo em menos de 2 segundos. Metade dos estudantes recebe a 1.0 à tarde, e o restante na quarta às 8h.{/i}"

    hide st_mentora
    hide st_mobile
    hide st_techlead
    hide st_qualidade
    with dissolve

    play music music_office_concentrated_2 fadein 1.0
    $ localidades_conteudo_limpar()
    $ set_time(12, 0)
    $ show_clock = True
    scene bg startup_coworking_tarde
    with fade

    "{i}Quarta-feira, meio-dia. Primeiro dia do semestre.{/i}"

    show expression "images/artifacts/st_painel_metricas.png" as tela_painel at artefato_tela
    with dissolve
    "{i}No painel, a linha de cadastros faz uma curva para cima perto do almoço. Em uma hora, chegam oito vezes mais cadastros do que num dia comum.{/i}"
    hide tela_painel
    with dissolve
    scene bg startup_coworking_mesa_tarde
    $ localidades_conteudo_mostrar("coworking", "metricas")
    show st_qualidade sentada at st_lugar("sentada")
    show st_techlead thinking at st_lugar("ponta")
    with corte_de_plano

    $ cam25_foco(0.74, 0.34, 1.10, t=2.2)
    if st_d17_carga:
        st_techlead "Veja bem: igualzinho ao teste da semana passada. O banco está usando metade das conexões. O limite que a gente pôs segura o resto."
        st_qualidade "Lista abrindo em 1,4 segundo no celular de entrada. Nenhuma reclamação nova na loja."
        $ advance_minutes(40)
        "{i}Às 12h40 o pico passa, e ninguém precisou fazer nada. É a melhor coisa que pode acontecer num pico.{/i}"
    else:
        $ rw_audio_direct("problema")
        $ advance_minutes(15)
        "{i}Às 12h15, o tempo de abertura da lista sobe de 2 para 6 segundos.{/i}"
        show st_mobile sentado at st_lugar("lado")
        with dissolve
        st_mobile "Mano, tá lento. Tô vendo gente reclamando no grupo da república da Bia."
        st_techlead "O banco está no limite de conexões. O teste que a gente refez semana passada mostrou isso, mas o ajuste ficou na fila. Faltou aplicar antes do pico."
        "{i}Otávio aplica o limite de conexões nas funções. Vinte minutos depois, a lista volta a abrir em 1,6 segundo.{/i}"
        $ advance_minutes(20)
        $ rw_audio_direct("recuperacao")
        st_qualidade "Ninguém perdeu dado. Mas foram vinte minutos de gente esperando no bandejão."
        st_techlead "Anota para a retrospectiva: teste que acha problema só ajuda se a correção entrar antes do pico."
        $ energia_gastar(1, _("pico do semestre sem o ajuste"))
        hide st_mobile

    hide st_qualidade
    hide st_techlead
    with dissolve
    $ cam25_sai(1.0)

    # Tempo livre da semana 8, depois do pico (quarta, 13h30-17h).
    call im_intermissao(8) from _im_startup_s8

    # Quinta: todos estão juntos no demo day.
    $ set_available()
    $ localidades_conteudo_limpar()
    $ set_time(14, 20)
    scene bg transito_tarde
    with (fade if im_animacoes_ligadas() else None)

    "{i}Quinta-feira, 14h20. A equipe vai de ônibus até a Aceleradora Maré. Davi segura o celular da demo com as duas mãos, como quem carrega um bolo.{/i}"
    "{i}Na altura do túnel, todo mundo fica quieto. O sinal some e volta. Lorena lança um café de R$ 5 de propósito. Aparece uma vez só.{/i}"

    $ localidades_conteudo_limpar()
    $ set_time(15, 0)
    call cidade_passagem("fachada", "aceleradora") from _cv_st_aceleradora
    scene bg demo_day_auditorio
    $ demoday_telao("marca")
    with (fade if im_animacoes_ligadas() else None)

    "{i}O auditório é pequeno, e as cadeiras ainda vão sendo ocupadas. No telão, a logo da aceleradora. Perto do palco, gente de fundo de investimento com caderno no colo.{/i}"

    "{i}Bia aceitou contar a história dela no palco e encontra vocês na entrada do auditório.{/i}"
    show st_ceo neutral at st_lugar("fila")
    show st_estudante neutral at st_lugar("fila_direita")
    with dissolve

    st_ceo "Time! Faltam vinte minutos. Somos a quarta startup. Eu tô ótimo. Tô ótimo, né?"
    st_estudante "Eu é que vou subir num palco pela primeira vez, e você que tá nervoso?"

    hide st_ceo
    hide st_estudante
    with dissolve

    # Ao lado do palco, de onde a gente vai assistir.
    scene bg demo_day_coxia
    $ demoday_telao("marca")
    with corte_de_plano

    menu (tipo="conversa"):
        "Antes do pitch, quem você ajuda?"

        "Ensaio a fala da Bia com a Tainá.":
            $ add_friendship_point("st_mentora", 1)
            show st_mentora neutral at st_lugar("lado")
            show st_estudante neutral at st_lugar("perto")
            with dissolve
            st_mentora "Conta como contou pra gente na entrevista, Bia. Com o valor e com o ônibus. Não precisa enfeitar."
            st_estudante "R$ 20 do almoço. Isso eu não esqueço nunca."

        "Confiro o painel de métricas com o Otávio.":
            $ add_friendship_point("st_techlead", 1)
            show st_techlead neutral at st_lugar("perto")
            with dissolve
            st_techlead "Número no telão tem que bater com o número no banco. Investidor pergunta, e a gente responde com a mesma consulta."
            "{i}Vocês conferem os números um por um. Batem.{/i}"

        "Testo o celular da demo com o Davi.":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile neutral at st_lugar("lado")
            with dissolve
            st_mobile "Bateria cheia, modo não perturbe, Wi-Fi do auditório desligado. Se a rede cair, melhor: é a nossa demo."
            st_mobile "Trocadilho de palco: esse app não dá branco, dá saldo."

        "Reviso com a Lorena se os slides têm contraste e legenda.":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade thinking at st_lugar("perto")
            with dissolve
            st_qualidade "Primeiro, o gráfico verde em fundo verde: troca. Segundo, o vídeo da demo: legenda. Terceiro, tem gente no fundo da sala: fonte maior."
            st_qualidade "Pronto. Agora todo mundo consegue ler, não só quem sentou na frente."

        "Ensaio com o Vinícius e a Tainá a resposta sobre retenção, a única pergunta do ensaio na Maré" (tipo="pista") if pista_tem("st_p_retencao"):
            $ pista_usar("st_p_retencao")
            $ add_friendship_point("st_mentora", 1)
            $ add_friendship_point("st_ceo", 0.5)
            show st_mentora neutral at st_lugar("lado")
            show st_ceo thinking at st_lugar("perto")
            with dissolve
            st_mentora "Se a pergunta é sempre essa, a resposta tem que caber numa frase."
            st_ceo "Quantos voltam: 57%% na semana. E os calouros de ontem a gente mostra em trinta dias, por coorte. Uma frase. Consigo!"

    hide st_ceo
    hide st_mentora
    hide st_techlead
    hide st_mobile
    hide st_qualidade
    hide st_estudante
    with dissolve

    call evolucao_vinicius_caderno from _st18_vinicius_caderno
    $ advance_minutes(25)
    show bg demo_day_coxia at demoday_luz(0.62)
    with (Dissolve(0.6) if im_animacoes_ligadas() else None)
    $ rw_audio_direct("palco")
    "{i}As luzes baixam. Vinícius sobe ao palco.{/i}"

    # Da coxia: ele no palco, de frente para a plateia escura.
    show st_ceo neutral at st_anda("longe", "pulpito", 1.6)
    with dissolve
    $ cam25_foco(0.60, 0.40, 1.10, t=2.4)

    st_ceo "Boa tarde! Eu quase larguei a faculdade por falta de dinheiro. A GranaGo é o app que eu queria ter tido."
    call evolucao_vinicius_palco from _st18_vinicius_palco
    st_ceo "Poderia mostrar cadastros. Hoje são mais de três mil, depois de ontem. Mas número de cadastro sobe com festa e com anúncio."
    # Os números, vistos da plateia. O telão fica à direita: quem apresenta ocupa o lado do púlpito.
    hide st_ceo
    with dissolve
    $ cam25_corta()
    scene bg demo_day_auditorio
    $ st_demoday_luz(0.62)
    show screen informacoes_demoday
    $ demoday_slide_mostrar()
    show st_ceo neutral at demoday_palco
    with corte_de_plano
    st_ceo "O que importa é quem volta. Desde que a correção do lançamento duplicado chegou ao beta, a retenção semanal subiu de 41%% para 57%%. E 312 estudantes fecharam o último mês com o total conferido."
    $ st_metricas_apresentadas = True
    call screen av_documento_tela(notebook_documento("st_doc_coorte"))

    "{i}É a métrica que vocês combinaram na semana 5, no aquário. Na plateia, alguém anota.{/i}"

    if "st_p_retencao" in pistas_usadas:
        "{i}Na primeira fila, uma investidora levanta a mão: \"E os calouros que entraram ontem?\"{/i}"
        st_ceo "A coorte do semestre a gente mostra em trinta dias. Hoje, a do beta: 57%% voltam toda semana."
        "{i}A investidora fecha o caderno e sorri. Vinícius nem olha para o slide.{/i}"

    if st_acordo_opcao == "investigar_agora":
        st_ceo "Próximo passo: importação bancária via Open Finance. Passamos uma semana investigando a parceria. O parceiro autorizado existe. Ela entra depois do semestre, começando pelo consentimento."
    else:
        st_ceo "Próximo passo: importação bancária via Open Finance. Hoje mostro só o protótipo do consentimento, sem dados reais. Data? Quando estiver redondo."

    hide st_ceo
    with dissolve
    scene bg demo_day_coxia
    show bg demo_day_coxia at demoday_luz(0.62)
    $ demoday_telao("marca")
    show st_ceo neutral at st_lugar("pulpito")
    with corte_de_plano
    $ cam25_foco(0.62, 0.38, 1.10, t=2.0)
    st_ceo "Mas quem melhor explica a GranaGo não sou eu."

    # Bia entra pela coxia e ele abre espaço.
    show st_ceo neutral at st_anda("pulpito", "longe", 1.4)
    with None
    show st_estudante neutral at st_anda("perto", "lado", 1.4)
    with dissolve
    $ cam25_foco(0.52, 0.34, 1.12, t=2.6, desfoque=3.0)
    st_estudante "Oi. Eu sou a Bia, faço Engenharia Ambiental e sou bolsista."
    hide st_ceo
    hide st_estudante
    with dissolve
    $ cam25_corta()

    $ cg_mostrar("u5")
    st_estudante "Uns dois meses atrás, lancei o almoço de R$ 20 no ônibus. A internet caiu, toquei de novo, e o almoço apareceu duas vezes. Achei que tinha perdido dinheiro. Desinstalei por três dias."
    st_estudante "Semana passada lancei o bandejão, R$ 4,50, dentro do túnel. Apareceu uma vez só. E quando lancei errado, consegui apagar."
    st_estudante "Tipo assim: eu só quero saber quanto sobra até a bolsa cair. Agora eu sei."
    show st_ceo neutral at st_lugar("longe")
    show st_estudante neutral at st_lugar("lado")
    $ cg_retirar()
    window hide
    call screen projeto_painel("startup", em_cena=True, publicar=True)
    window auto
    $ _st_entrega = projeto_entrega("startup")
    $ _st_primeiro_modulo = ST_INTERFACE_MODULOS[_st_entrega["configuracao"]["ordem"][0]] if _st_entrega else _("nenhum módulo demonstrado")
    st_estudante "A tela começa por [_st_primeiro_modulo]. Vou procurar o almoço e conferir o total. Quero ver como ficou."
    window hide
    call screen st_produto_previa
    window auto
    if _st_entrega:
        if projeto_avaliar("startup")["status"] == "consistente":
            st_estudante "Na amostra, vocês mostraram uma coisa que eu queria ver: cancelar deixa tudo no lugar. Até o transporte de vinte reais continua lá."
        else:
            st_estudante "A Lorena disse que a bancada de vocês ainda tem uma conferência pendente. Obrigada por separar isso do que a gente já usa no app."
    if mentoria_conq_startup:
        st_estudante "E agora eu, a Joana e a Rayane testamos cada versão antes de chegar em vocês. A gente até tem nome: Clube das Testers."

    hide st_ceo
    hide st_estudante
    with dissolve
    scene bg demo_day_auditorio
    $ st_demoday_luz(0.62)
    $ demoday_telao("marca")
    show st_estudante neutral at demoday_palco
    with corte_de_plano
    "{i}O auditório aplaude. Davi bate palma mais alto que todo mundo.{/i}"

    hide st_estudante
    with dissolve

    $ st_checar_conquistas(final=True)

    $ advance_minutes(60)
    # A despedida fica no auditório: o projetor apaga e o painel sai junto com ele.
    hide screen informacoes_demoday
    $ st_demoday_luz(1.0)
    $ demoday_telao("apagado")
    with (Dissolve(0.6) if im_animacoes_ligadas() else None)
    "{i}Depois das apresentações, o projetor se apaga e as luzes voltam. A equipe se junta perto do palco, entre copos de café e crachás pendurados.{/i}"

    scene bg demo_day_coxia
    $ demoday_telao("apagado")
    show st_mentora neutral at st_lugar("lado")
    with corte_de_plano
    $ rw_audio_direct("resultado")
    $ _st_status = projeto_avaliar("startup")["status"]
    if _st_status == "consistente":
        st_mentora "Na versão que a gente mostrou, testamos cancelar, confirmar e desfazer. Os três passaram. É isso que dá pra afirmar com essa amostra."
    elif _st_status == "revisao":
        st_mentora "A demonstração tem uma falha crítica. Primeiro corrigimos a operação que perde ou altera um lançamento; depois repetimos os casos."
    elif _st_status == "pendente":
        st_mentora "A demonstração ficou com pendências. O próximo ciclo começa pelos casos sem comprovação, sem prometer que já passaram."
    else:
        st_mentora "A oficina ficou fora da demonstração. A gente anotou isso no painel. O que a Bia contou foi a experiência dela com o app."
    # Retomada do caso da reserva (semana 6) e do que veio da aula: estudo, ensaio e lançamento são coisas diferentes.
    $ _st_reserva = st_reserva_resumo()
    if _st_reserva["estado"] == "concluido":
        if _st_reserva["defeito_visto"]:
            st_mentora "A Lorena me contou da agenda da sala. Com a reserva das 18h30, a versão da equipe perdia o horário; sem reserva, passava. Você viu a diferença antes de alguém precisar contar."
        else:
            st_mentora "A Lorena me contou da agenda da sala. A versão corrigida manteve as 18h30 e, sem reserva, continuou sem. O defeito antigo você não chegou a ver acontecer."
    elif _st_reserva["estado"] == "pendente":
        st_mentora "A agenda da sala ficou pendente: o ensaio rodou, mas a versão corrigida ainda não passou nas duas situações. Não conto como testada."
    if _st_reserva["estado"] != "nao_feito" or universidade_estado_tema("criterio", "startup") != "nova":
        st_mentora "Três coisas diferentes: o que você estudou na aula, o que você provou nos ensaios e o que foi para o ar. O relatório se apoia só no que foi ensaiado."
    $ _st_despedida = projeto_epilogo_texto("startup")
    "[_st_despedida]"
    hide st_mentora
    with dissolve

    if get_friendship_point("st_mentora") >= 6:
        show st_mentora neutral at st_lugar("lado")
        with dissolve
        $ cam25_foco(0.50, 0.34, 1.14, t=3.4, desfoque=3.0)
        st_mentora "Lembra das avaliações que a [NOME_ST_QUALIDADE] mostrou no seu primeiro dia? Olha quanta coisa a gente resolveu desde então." id st_18_lancamento_651f40a1
        hide st_mentora
        with dissolve

    if get_friendship_point("st_techlead") >= 6:
        show st_techlead neutral at st_lugar("perto")
        with dissolve
        $ cam25_foco(0.76, 0.34, 1.08, t=5.0)
        st_techlead "Faz tempo que eu não ensinava alguém que pergunta \"e se o 4G cair?\" antes de mim. Obrigado por isso."
        hide st_techlead
        with dissolve

    if get_friendship_point("st_mobile") >= 6:
        show st_mobile neutral at st_lugar("lado")
        with dissolve
        $ cam25_sai(1.0)
        st_mobile "Melhor dupla de pair programming que eu tive. E você riu dos meus trocadilhos. Quase todos."
        hide st_mobile
        with dissolve

    if get_friendship_point("st_qualidade") >= 6:
        show st_qualidade neutral at st_lugar("perto")
        with dissolve
        $ cam25_foco(0.76, 0.34, 1.12, t=2.2)
        st_qualidade "Gostei de trabalhar com você. Quando voltar, aparece para um suco e me conta como estão as coisas."
        hide st_qualidade
        with dissolve

    call evolucao_vinicius_despedida from _st18_vinicius_despedida

    if st_conq_equipe:
        show st_mentora neutral at st_lugar("perto")
        show st_mobile neutral at st_lugar("lado")
        show st_techlead neutral at st_lugar("longe")
        with dissolve
        $ cam25_foco(0.74, 0.36, 1.08, t=2.2)
        st_mentora "A gente conversou e decidiu uma coisa. Nas férias, tem vaga aqui. Se você quiser voltar."
        $ cam25_foco(0.46, 0.36, 1.08, t=1.8)
        st_mobile "E se quiser jogar no sábado, tem vaga no time. Com ou sem férias." id st_18_lancamento_190ff1c3
        st_techlead "Só não publique nada na sexta."
        hide st_mentora
        hide st_mobile
        hide st_techlead
        with dissolve

    call st_18_foto from _jc_st_18_foto
    stop music fadeout 1.0
    play music music_home_reflecting fadein 1.5
    $ set_time(22, 0)
    $ localidades_conteudo_limpar()
    $ cam25_corta()
    scene bg quarto_noite
    with fade
    $ set_available("all")

    "{i}Em casa, você abre o app e olha a lista do mês. Cada gasto aparece uma vez.{/i}"
    $ cam25_foco(0.60, 0.46, 1.10, t=6.0)
    "{i}Sete semanas atrás, um lanche de R$ 7 apareceu duas vezes num túnel. Hoje, a estudante que mais sofreu com isso subiu num palco para contar que agora confia no total.{/i}"
    "{i}Você pensa no caminho: a queixa virou requisito, o requisito virou teste, o teste virou uma versão nas lojas. Ninguém pulou etapa. Só fez cada uma menor.{/i}"
    $ cam25_sai(1.4)
    "{i}O celular não para de vibrar no grupo da equipe. Talvez valha responder alguém.{/i}"

    call screen contacts_screen

    $ rw_player_pause(end_day=True)
    stop music fadeout 1.5
    $ localidades_conteudo_limpar()
    scene black
    with fade

    "{i}Fim da Semana 8.{/i}"

    window hide
    pause 1.0

    $ localidades_conteudo_limpar()
    hide screen informacoes_demoday
    return

# Convite para a foto da equipe (scripts/mechanics/jogo_foto.rpy).
label st_18_foto:
    hide st_mentora
    hide st_ceo
    with dissolve
    show st_mentora neutral at st_lugar("lado")
    show st_ceo positive at st_lugar("perto")
    with dissolve
    $ cam25_sai(1.0)
    st_ceo "Ninguém vai embora sem foto. Meu celular fica ali na cadeira, disparando sozinho."
    $ cam25_foco(0.48, 0.36, 1.10, t=1.6)
    st_mentora "Sozinho, vinte e quatro vezes. Alguém vai ter que escolher uma."
    $ cam25_sai(1.0)
    menu (tipo="conversa"):
        "Escolher a foto da equipe":
            hide st_ceo
            hide st_mentora
            with dissolve
            show st_ceo corrida at foto_vem(1330, 1072, 0.62)
            "{i}[NOME_ST_CEO] apoia o celular na cadeira da primeira fila, aperta o botão e corre.{/i}"
            hide st_ceo
            with dissolve
            call jc_foto_jogo("startup") from _jc_st_18_foto_jogo
        "Deixar que [NOME_ST_MENTORA] escolha":
            "{i}O celular dispara vinte e quatro vezes. Em quase todas, alguém está rindo ou de olho fechado.{/i}"
            st_mentora "Vou escolher uma em que eu esteja de olho aberto. É critério de aceitação."
    hide st_mentora
    hide st_ceo
    with dissolve
    return
