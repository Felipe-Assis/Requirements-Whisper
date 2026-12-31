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
    st_mentora "Bom dia, gente! Bora, que hoje a 1.0 sai de casa!"
    if energia_cansaco():
        st_mentora "E você, dormiu? Semana de lançamento não é hora de bancar herói. Hoje ninguém fica depois das sete."
    st_mentora "A versão foi pra revisão das lojas na semana passada, como a gente combinou nos riscos. Falta decidir como liberar."
    $ cam25_foco(0.54, 0.34, 1.10, t=2.0)
    st_mobile "Quarta o semestre começa. Os calouros chegam, baixam três apps de finanças e ficam com um. Tem que ser o nosso!"
    $ cam25_foco(0.27, 0.34, 1.12, t=2.4)
    st_techlead "E na quinta tem demo day. É muita coisa numa semana só. Como é que você soltaria essa versão?"
    $ cam25_sai(1.0)
    call pista_lembrar("st_p_loja") from _pl_st18_rollout

    # De perto: quem pergunta é o Otávio, e ninguém fica atrás das opções.
    $ cam25_corta()
    hide st_mentora
    hide st_mobile
    show st_techlead neutral at st_de_perto
    show screen leitura_papel(_("GranaGo 1.0"), _("Enviada às lojas. Falta a resposta.\nA exclusão nova tem liga e desliga.\nQuarta: começa o semestre."))
    with corte_com_gente
    menu (tipo="trabalho", questao="st_d18_rollout", coluna=LEITURA_OPCOES):
        st_techlead "Quando a loja aprovar, a exclusão nova liga pra 10%% das pessoas. Que sinal você espera pra aumentar?"

        "Os cadastros do dia começarem a subir.":
            $ st_decidir("st_d18_rollout", False)
            show st_techlead serious at st_de_perto
            st_techlead "Com calouro chegando, cadastro sobe de qualquer jeito. E ele não mostra se a lista ficou lenta no almoço."

        "A terça inteira passar sem falhas.":
            $ st_decidir("st_d18_rollout", False)
            show st_techlead serious at st_de_perto
            st_techlead "Terça ainda não tem calouro. Em 2009 também tava tudo calmo quando eu publiquei, numa sexta, às seis da tarde. Às sete, o sistema caiu."

        "O almoço de quarta passar sem lentidão." (ajuda=True, orientacao=_("O almoço de quarta é o primeiro pico com os calouros. Aumentar só depois dele, olhando falhas e tempo da lista, deixa a equipe parar antes que mais gente receba o problema.")):
            $ st_decidir("st_d18_rollout", True)

    if not st_d18_rollout:
        call st_caso_rollout from _st_caso_rollout
        hide st_mobile
    show st_techlead neutral at st_de_perto
    st_techlead "Isso. Se der problema com 10%%, pega pouca gente. A gente desliga a novidade e respira."
    hide screen leitura_papel
    show st_techlead neutral at st_lugar("canto")
    show st_mobile neutral at st_lugar("passagem")
    show st_mentora neutral at st_lugar("frente")
    with corte_com_gente
    st_mobile "E com a flag eu desligo a exclusão nova sem mandar outra versão pra loja. Fechou."
    st_mobile "Só um detalhe de loja: no Google eu escolho a porcentagem, mas na Apple a liberação em fases segue um calendário de sete dias."
    st_mobile "Então quem manda no ritmo é a flag. A exclusão nova liga pra 10%% e fica assim até passar o almoço de quarta. Se tiver tudo certo, a gente aumenta, sem mandar versão nova."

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
    if st_brinde:
        show st_papel_brinde at st_papel_lugar zorder 41
    with corte_de_plano

    $ cam25_foco(0.52, 0.36, 1.10, t=2.4)
    if st_d17_exclusao:
        st_qualidade "Oxe, mas já tá lá! Configurações, Minha conta, Excluir conta. A gente fez semana passada, por causa da pergunta da Bia."
        st_techlead "Mando o passo a passo com as telas. Às vezes o revisor só não achou."
        $ show_clock = False
        "{i}Às 16h, a loja do Google aprova. Às 17h, a 1.0 começa a sair e a exclusão nova é ligada para 10%% de quem já atualizou.{/i}"
    else:
        st_techlead "Tá quase. A tela existe desde que a gente reviu o que acontece quando a Bia apaga a conta. Só falta o atalho no menu e o texto com o prazo."
        st_mobile "É meio dia de ajuste. Dá tempo."
        $ show_clock = False
        "{i}Davi termina o ajuste no fim da tarde. A loja do Google aprova na terça cedo. A 1.0 começa a sair logo depois, com a exclusão nova ligada para 10%% de quem atualiza.{/i}"
    $ st_liberar_granago()

    $ cam25_sai(1.4)
    $ cena_dia("terca")
    "{i}Na terça, você olha o painel: nenhuma falha nova, lista abrindo em menos de 2 segundos. A exclusão nova continua com uma pessoa em cada dez, e ninguém mexe nisso antes do almoço de quarta.{/i}"

    hide st_mentora
    hide st_mobile
    hide st_techlead
    hide st_qualidade
    with dissolve

    play music music_office_concentrated_2 fadein 1.0
    $ localidades_conteudo_limpar()
    $ cena_dia("quarta")
    $ set_time(12, 0)
    $ show_clock = True
    scene bg startup_coworking_manha
    with fade

    "{i}Quarta-feira, meio-dia. Primeiro dia do semestre.{/i}"

    show expression "images/artifacts/st_painel_metricas.png" as tela_painel at artefato_tela
    with dissolve
    $ telas_etapa = "lancamento"
    "{i}No painel, a linha de cadastros faz uma curva para cima perto do almoço. Em uma hora, chegam oito vezes mais cadastros do que num dia comum.{/i}"
    hide tela_painel
    with dissolve
    scene bg startup_coworking_chegada
    $ localidades_conteudo_mostrar("coworking", "metricas")
    show st_qualidade sentada at st_lugar("sentada")
    show st_techlead thinking at st_lugar("ponta")
    if st_brinde:
        show st_papel_brinde at st_papel_lugar zorder 41
    with corte_de_plano

    $ cam25_foco(0.74, 0.34, 1.10, t=2.2)
    if st_d17_carga:
        st_techlead "Veja bem, tá igualzinho ao teste da semana passada. O banco tá usando metade das conexões, e o limite que a gente pôs segura o resto."
        st_qualidade "A lista tá abrindo em 1,4 segundo no celular de entrada. E nenhuma reclamação nova na loja."
        $ advance_minutes(40)
        "{i}Às 12h40 o pico passa, e ninguém precisou fazer nada. É a melhor coisa que pode acontecer num pico.{/i}"
    else:
        $ rw_audio_direct("problema")
        $ advance_minutes(15)
        "{i}Às 12h15, o tempo de abertura da lista sobe de 2 para 6 segundos.{/i}"
        show st_mobile sentado at st_lugar("lado")
        with dissolve
        st_mobile "Mano, tá lento! Tô vendo gente reclamando no grupo da república da Bia."
        st_techlead "O banco tá no limite de conexões. O teste que a gente refez semana passada mostrou isso, mas o ajuste ficou na fila. Era pra ter aplicado antes do pico."
        "{i}Otávio aplica o limite de conexões nas funções. Vinte minutos depois, a lista volta a abrir em 1,6 segundo.{/i}"
        $ advance_minutes(20)
        $ rw_audio_direct("recuperacao")
        st_qualidade "Pelo menos ninguém perdeu dado. Mas foram vinte minutos de gente esperando no bandejão."
        st_techlead "Anota pra retrospectiva: o teste achou o problema, e a gente não corrigiu antes do pico."
        $ energia_gastar(1, _("pico do semestre sem o ajuste"))
        hide st_mobile

    hide st_qualidade
    hide st_techlead
    with dissolve
    $ cam25_sai(1.0)

    # O botão novo está com uma pessoa em cada dez, e uma delas é a Bia.
    call st_plantao_quarta from _st18_plantao_quarta

    # Tempo livre da semana 8, depois do pico (quarta, 13h30-17h).
    call im_intermissao(8) from _im_startup_s8

    $ localidades_conteudo_limpar()
    call st_letra_escreve from _st18_letra_escreve
    call st_plantao_noite from _st18_plantao_noite

    $ set_available("all")
    $ localidades_conteudo_limpar()
    $ time_at_least(21, 0)
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)
    "{i}Quarta à noite. Em casa, você deixa a roupa de amanhã em cima da cadeira.{/i}"
    call recado_chegando("st_s8_lorena") from _recado_st_s8
    call st_plantao_quinta from _st18_plantao_quinta

    # Quinta: todos estão juntos no demo day.
    $ set_available()
    $ localidades_conteudo_limpar()
    $ cena_dia("quinta")
    $ set_time(14, 20)
    call st_tunel_volta from _st18_tunel_volta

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

    st_ceo "Time! Faltam vinte minutos, e a gente é a quarta startup. Eu tô ótimo. Tô ótimo, né?"
    st_estudante "Ué, eu é que vou subir num palco pela primeira vez, e você que tá nervoso?"
    st_estudante "A Claire veio! Falei que hoje era o lançamento, e ela perguntou o que vocês iam jogar longe."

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
            st_mentora "Conta do jeito que você contou pra gente na entrevista, Bia, com o valor, com o ônibus. Não precisa enfeitar."
            st_estudante "R$ 20 do almoço. Isso eu não esqueço nunca!"

        "Confiro o painel de métricas com o Otávio.":
            $ add_friendship_point("st_techlead", 1)
            show st_techlead neutral at st_lugar("perto")
            with dissolve
            st_techlead "O número do telão tem que bater com o do banco. Se o investidor perguntar, a gente responde com a mesma consulta."
            "{i}Vocês conferem os números um por um. Batem.{/i}"

        "Testo o celular da demo com o Davi.":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile neutral at st_lugar("lado")
            with dissolve
            st_mobile "Bateria cheia, modo não perturbe, Wi-Fi do auditório desligado. E, se a rede cair, melhor ainda, que essa é a nossa demo."
            st_mobile "Trocadilho de palco: esse app não dá branco, dá saldo."

        "Reviso com a Lorena se os slides têm contraste e legenda.":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade thinking at st_lugar("perto")
            with dissolve
            st_qualidade "O gráfico verde em fundo verde tem que trocar. O vídeo da demo precisa de legenda. E aumenta a fonte, que tem gente no fundo da sala."
            st_qualidade "Pronto! Agora todo mundo consegue ler, até quem sentar lá atrás."

        "Ensaio com o Vinícius e a Tainá a resposta sobre retenção, a única pergunta do ensaio na Maré" (tipo="pista") if pista_tem("st_p_retencao"):
            $ pista_usar("st_p_retencao")
            $ add_friendship_point("st_mentora", 1)
            $ add_friendship_point("st_ceo", 0.5)
            show st_mentora neutral at st_lugar("lado")
            show st_ceo thinking at st_lugar("perto")
            with dissolve
            st_mentora "Se a pergunta é sempre a mesma, a resposta tem que caber numa frase."
            st_ceo "Quantos voltam? 57%% na semana, e os calouros de ontem a gente mostra em trinta dias, por coorte. Uma frase! Consigo!"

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

    st_ceo "Boa tarde! Eu quase larguei a faculdade por falta de dinheiro, e a GranaGo é o app que eu queria ter tido naquela época."
    call evolucao_vinicius_palco from _st18_vinicius_palco
    st_ceo "Eu podia mostrar cadastros. Depois de ontem, já são mais de três mil! Mas cadastro sobe com festa, sobe com anúncio."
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
    st_ceo "O que importa é quem volta. Desde que a correção do lançamento duplicado chegou no beta, a retenção semanal subiu de 41%% pra 57%%. E 312 estudantes fecharam o último mês com o total conferido!"
    $ st_metricas_apresentadas = True
    call screen av_documento_tela(notebook_documento("st_doc_coorte"))

    "{i}É a métrica que vocês combinaram na semana 5, no aquário. Na plateia, alguém anota.{/i}"

    if "st_p_retencao" in pistas_usadas:
        "{i}Na primeira fila, uma investidora levanta a mão: \"E os calouros que entraram ontem?\"{/i}"
        st_ceo "A coorte do semestre a gente mostra em trinta dias. Hoje eu tenho a do beta: 57%% voltam toda semana."
        "{i}A investidora fecha o caderno e sorri. Vinícius nem olha para o slide.{/i}"

    if st_acordo_opcao == "investigar_agora":
        st_ceo "O próximo passo é a importação bancária, pelo Open Finance. A gente passou uma semana investigando a parceria, e o parceiro autorizado existe. Ela entra depois do semestre, começando pelo consentimento."
    else:
        st_ceo "O próximo passo é a importação bancária, pelo Open Finance. Hoje eu mostro só o protótipo do consentimento, sem dados reais. E a data? Quando tiver redondo."

    hide st_ceo
    with dissolve
    scene bg demo_day_coxia
    show bg demo_day_coxia at demoday_luz(0.62)
    $ demoday_telao("marca")
    show st_ceo neutral at st_lugar("pulpito")
    with corte_de_plano
    $ cam25_foco(0.62, 0.38, 1.10, t=2.0)
    st_ceo "Mas tem alguém que explica a GranaGo bem melhor do que eu."

    # Bia entra pela coxia e ele abre espaço.
    show st_ceo neutral at st_anda("pulpito", "longe", 1.4)
    with None
    show st_estudante neutral at st_anda("perto", "lado", 1.4)
    with dissolve
    $ cam25_foco(0.52, 0.34, 1.12, t=2.6, desfoque=3.0)
    st_estudante "Oi! Eu sou a Bia, faço Engenharia Ambiental e sou bolsista."
    hide st_ceo
    hide st_estudante
    with dissolve
    $ cam25_corta()

    $ cg_mostrar("u5")
    st_estudante "Uns dois meses atrás, eu tava no ônibus e fui lançar o almoço, R$ 20. A internet caiu, eu toquei de novo, e o almoço apareceu duas vezes. Achei que tinha perdido dinheiro! Desinstalei e fiquei três dias sem usar."
    st_estudante "Semana passada eu lancei o bandejão, R$ 4,50, dentro do túnel, e apareceu uma vez só."
    if st_plantao and st_plantao["decisao"] == "desligar":
        st_estudante "Ontem eu fui apagar um gasto e levei um susto. Liguei pra eles, e tiraram o botão do ar no mesmo dia. Eu prefiro assim!"
    elif st_plantao and st_plantao["decisao"] == "esperar":
        st_estudante "O botão de apagar ainda não tá bom. Eu liguei ontem, e eles sabem. Por enquanto, eu anoto no papel."
    else:
        st_estudante "Ontem eu fui apagar um gasto e levei um susto. Liguei pra eles, e à noite já tava arrumado!"
    st_estudante "Eu só quero saber, tipo assim, quanto sobra até a bolsa cair. E agora eu sei."
    show st_ceo neutral at st_lugar("longe")
    show st_estudante neutral at st_lugar("lado")
    $ cg_retirar()
    window hide
    call screen projeto_painel("startup", em_cena=True, publicar=True)
    window auto
    $ _st_entrega = projeto_entrega("startup")
    $ _st_primeiro_modulo = ST_INTERFACE_MODULOS[_st_entrega["configuracao"]["ordem"][0]] if _st_entrega else _("nenhum módulo demonstrado")
    st_estudante "Vou abrir a prévia. Se der pra ver os gastos, eu procuro o almoço e confiro o total."
    window hide
    call screen st_produto_previa
    window auto
    if _st_entrega:
        if projeto_avaliar("startup")["status"] == "consistente":
            st_estudante "Na amostra, vocês mostraram uma coisa que eu queria ver: se eu cancelo, fica tudo no lugar. Até o transporte de vinte reais continua lá."
        else:
            st_estudante "A Lorena me contou que, lá na bancada de vocês, ainda falta conferir uma coisa. Obrigada por deixar claro que isso é separado do app que eu uso todo dia."
    if mentoria_conq_startup:
        st_estudante "E agora eu, a Joana e a Rayane testamos cada versão antes de chegar em vocês. A gente até tem nome: Clube das Testers!"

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
        st_mentora "A gente testou cancelar, confirmar e desfazer na versão que mostrou hoje. Passaram os três!"
    elif _st_status == "revisao":
        st_mentora "A gente achou uma falha crítica na demo. Tem uma hora em que o app perde um lançamento ou muda o que tava lá. Vamos corrigir isso primeiro e aí a gente testa tudo de novo."
    elif _st_status == "pendente":
        st_mentora "Ainda tem caso que a gente precisa conferir. A próxima rodada começa por aí."
    else:
        st_mentora "A oficina ficou fora da demo, e isso tá no painel. A Bia contou como foi usar o app."
    # Retomada do caso da reserva (semana 6) e do que veio da aula: estudo, ensaio e lançamento são coisas diferentes.
    $ _st_reserva = st_reserva_resumo()
    if _st_reserva["estado"] == "concluido":
        if _st_reserva["defeito_visto"]:
            st_mentora "A Lorena me contou da agenda da sala. Com a reserva das 18h30, a versão da equipe perdia o horário, e sem reserva passava. Você viu a diferença antes de alguém precisar contar."
        else:
            st_mentora "A Lorena me contou da agenda da sala. A versão corrigida manteve as 18h30 e, sem reserva, continuou sem. Só que o defeito antigo você não chegou a ver acontecer."
    elif _st_reserva["estado"] == "pendente":
        st_mentora "A agenda da sala ficou pendente. O ensaio rodou, mas a versão corrigida ainda não passou nas duas situações, então eu não conto como testada."
    if _st_reserva["estado"] != "nao_feito" or universidade_estado_tema("criterio", "startup") != "nova":
        st_mentora "No relatório eu vou pôr só o que a gente conseguiu mostrar nos ensaios, tá? Pode ter coisa que você estudou na aula ou que até já saiu no app e que a gente não chegou a testar aqui."
    $ _st_despedida = projeto_epilogo_texto("startup")
    "[_st_despedida]"
    hide st_mentora
    with dissolve

    if get_friendship_point("st_mentora") >= 6:
        show st_mentora neutral at st_lugar("lado")
        with dissolve
        $ cam25_foco(0.50, 0.34, 1.14, t=3.4, desfoque=3.0)
        st_mentora "Lembra das avaliações que a [NOME_ST_QUALIDADE] mostrou no seu primeiro dia? Olha quanta coisa a gente já resolveu." id st_18_lancamento_651f40a1
        hide st_mentora
        with dissolve

    if get_friendship_point("st_techlead") >= 6:
        show st_techlead neutral at st_lugar("perto")
        with dissolve
        $ cam25_foco(0.76, 0.34, 1.08, t=5.0)
        st_techlead "Fazia tempo que eu não ensinava alguém que pergunta \"e se o 4G cair?\" antes de mim. Obrigado por isso."
        hide st_techlead
        with dissolve

    if get_friendship_point("st_mobile") >= 6:
        show st_mobile neutral at st_lugar("lado")
        with dissolve
        $ cam25_sai(1.0)
        st_mobile "Você foi a melhor dupla de pair programming que eu já tive. E riu dos meus trocadilhos! Quase todos..."
        hide st_mobile
        with dissolve

    if get_friendship_point("st_qualidade") >= 6:
        show st_qualidade neutral at st_lugar("perto")
        with dissolve
        $ cam25_foco(0.76, 0.34, 1.12, t=2.2)
        st_qualidade "Gostei demais de trabalhar com você. Quando voltar, aparece pra um suco e me conta como tão as coisas."
        hide st_qualidade
        with dissolve

    call evolucao_vinicius_despedida from _st18_vinicius_despedida

    if st_conq_equipe:
        show st_mentora neutral at st_lugar("perto")
        show st_mobile neutral at st_lugar("lado")
        show st_techlead neutral at st_lugar("longe")
        with dissolve
        $ cam25_foco(0.74, 0.36, 1.08, t=2.2)
        st_mentora "Nas férias você vem almoçar com a gente, combinado? Ainda falta descobrir quem é que traz aquele bolo de cenoura."
        $ cam25_foco(0.46, 0.36, 1.08, t=1.8)
        st_mobile "E, se quiser jogar no sábado, tem vaga no time. Com ou sem férias!" id st_18_lancamento_190ff1c3
        st_techlead "Só não publica nada na sexta."
        hide st_mentora
        hide st_mobile
        hide st_techlead
        with dissolve

    call st_18_foto from _jc_st_18_foto
    call st_bastao_papel from _st18_bastao_papel
    stop music fadeout 1.0
    play music music_home_reflecting fadein 1.5
    $ set_time(22, 0)
    $ localidades_conteudo_limpar()
    $ cam25_corta()
    scene bg quarto_noite
    with fade
    $ set_available("all")

    "{i}Em casa, você abre o app e olha a lista do mês. Cada gasto aparece uma vez.{/i}"
    if st_plantao and st_plantao["decisao"] == "desligar":
        "{i}Você abre um dos gastos. Ainda não dá para apagar. No caderno, ao lado do nome da [NOME_ST_ESTUDANTE], você escreve “avisar quando voltar”.{/i}"
    elif st_plantao and st_plantao["decisao"] == "esperar":
        "{i}A exclusão continua com uma pessoa em cada dez. Você deixa uma pergunta no caderno para a equipe de suporte. Mais alguém teve o mesmo problema que a [NOME_ST_ESTUDANTE]?{/i}"
    elif st_granago_percentual == 100:
        "{i}A exclusão já chegou a todo mundo. Você se lembra dos dois celulares da [NOME_ST_QUALIDADE] de manhã e das três vezes que ela repetiu o mesmo teste em cada um.{/i}"
    if st_letra and st_letra["lida"] and st_letra_resultado()[2] and st_granago_percentual == 100:
        $ renpy.dynamic("_st_ajuda")
        $ _st_ajuda = st_letra_frase(st_letra["lida"])
        "{i}Você toca em Ajuda. A frase que a Bia leu no ponto de ônibus está lá, igual: “[_st_ajuda]”{/i}"
    $ cam25_foco(0.60, 0.46, 1.10, t=6.0)
    "{i}Sete semanas atrás, um lanche de R$ 7 apareceu duas vezes depois do túnel. Hoje você ouviu a Bia contar no palco que já consegue conferir o total.{/i}"
    "{i}Você abre as notas daquela noite e encontra a hora exata, 19h40, ao lado dos dois toques em Salvar. Foi com essa anotação que o [NOME_ST_TECHLEAD] achou os dois pedidos no servidor.{/i}"
    $ cam25_sai(1.4)
    call vo_recado_s8 from _st18_vo
    "{i}O celular vibra de novo. Dessa vez é o grupo da equipe. Você ainda tem tempo de responder antes de dormir.{/i}"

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
    show st_ceo base_positive at st_lugar("perto")
    with dissolve
    $ cam25_sai(1.0)
    st_ceo "Ninguém vai embora sem foto! Meu celular fica ali na cadeira, disparando sozinho."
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
            st_mentora "Vou escolher uma em que eu saí de olho aberto. É critério de aceitação."
    hide st_mentora
    hide st_ceo
    with dissolve
    return


# Quem pergunta, em primeiro plano, à direita do papel e das opções.
define st_de_perto = planos_pessoa(1440, 1501, 0.90)

label st_caso_rollout:
    $ leitura_enganos = []
    hide st_techlead
    show st_mobile thinking at st_de_perto
    with dissolve

label st_caso_rollout.pergunta:
    menu (tipo="trabalho", questao="st_d18_rollout", coluna=LEITURA_OPCOES):
        st_mobile "Faz de conta que já é quarta, meio-dia. Tá ligada pra 10%%, e a lista dessa gente ficou lenta. O que você faz primeiro?"
        "Desligo a exclusão nova até achar a causa." (ajuda=True, orientacao=_("Desligar a novidade é o que dá para fazer na hora, sem esperar a loja. Com a lista de volta, a equipe procura a causa.")):
            $ leitura_certo()
        "Mantenho os 10%% até a próxima medição.":
            if leitura_errar("esperar"):
                jump st_caso_rollout.outra_vez
            st_mobile "Até lá é gente parada na fila, com a bandeja na mão, esperando a lista abrir."
            jump st_caso_rollout.pergunta
        "Mando uma correção e espero a loja aprovar.":
            if leitura_errar("loja"):
                jump st_caso_rollout.outra_vez
            st_mobile "A loja pode levar dias, mano. E não dá pra dar F5 no celular de ninguém."
            jump st_caso_rollout.pergunta
    return

label st_caso_rollout.outra_vez:
    if leitura_dica():
        st_mobile "Olha o papel. Tem uma coisa que a gente consegue fazer sem depender da loja."
    else:
        call leitura_lembrar from _st_lembrar_rollout
    jump st_caso_rollout.pergunta
