# co_01_chegada.rpy
# Rota Corporativo, semana 1, segunda, 8h50 às 11h30.
# Fonte: docs/rotas/corporativo.md, cena co_01. Sem variáveis novas.

label co_01_chegada:
    $ set_available()
    call im_viagem_inicial("torre_vertice", 8, 50) from _im_viagem_inicial_corporativo

    play music music_office_motivated fadein 1.5
    call cenario_chegada("torre_vertice", forcar=True) from _cn_co_chegada

    "{i}Segunda-feira. A torre de vidro do Grupo Vértice reflete o céu do Rio, e as catracas do saguão não param de apitar.{/i}"
    "{i}Dezoito mil funcionários em vinte e dois estados. A partir de hoje, um a mais na lista.{/i}"

    $ advance_minutes(10)
    scene bg cafe_torre_terreo_dia
    with (fade if im_animacoes_ligadas() else None)
    "{i}Na recepção do térreo, tiram sua foto, imprimem um crachá provisório e entregam um termo de confidencialidade.{/i}"
    "{i}O termo cita a LGPD, a Lei Geral de Proteção de Dados: nada de levar para fora informação de funcionários ou de chamados. Você lê até o fim e assina.{/i}"

    $ advance_minutes(5)
    scene expression cenario_cobrir(cenario_transicao("elevador", 530, 540))
    with (fade if im_animacoes_ligadas() else None)
    show co_mentora neutral at compasso_posicao(center_zoom)
    with dissolve
    co_mentora "[player_name]? Eu sou a [NOME_CO_MENTORA] Nogueira, analista de sistemas. Vou acompanhar seu estágio. Boas-vindas!"
    co_mentora "A gente fica no décimo segundo andar, na Coordenação de Sistemas Corporativos. É a parte da Diretoria de TI que cuida dos sistemas internos da empresa."
    co_mentora "Vamos por partes: primeiro a equipe, depois o sistema."
    $ add_contact("co_mentora")
    $ add_friendship_point("co_mentora", 1)
    hide co_mentora
    with dissolve

    $ advance_minutes(10)
    # Plano aberto nas apresentações: a equipe circula pelo andar.
    scene bg compasso_escritorio_aberto
    $ cena_olhar_adereco_mostrar("corporativo_andar")
    $ cam25_foco(0.30, 0.55, 1.12, t=0, desfoque=0.0)
    with fade

    # A câmera percorre o andar enquanto ele é descrito.
    $ cam25_foco(0.70, 0.55, 1.12, t=7.0, desfoque=0.0)
    "{i}O andar é amplo, com baias cinzentas, ar-condicionado forte e um quadro cheio de post-its perto da janela.{/i}"
    $ cam25_sai()

    window hide
    pause 1.0
    show co_mentora chegada at planos_posicao(left_zoom)
    show co_legado chegada at planos_posicao(right_zoom)
    with dissolve
    pause 1.2
    window auto
    co_mentora "Este é o [NOME_CO_LEGADO] Takeda. Ele está no SGC, o Sistema de Gestão de Chamados, desde o começo."
    $ cam25_foco(0.52)
    co_legado "Desde 2008, [player_name]. Eu e esta caneca. Ela já sobreviveu a três reestruturações. Eu, a duas e meia."
    $ add_contact("co_legado")
    $ add_friendship_point("co_legado", 1)

    hide co_legado
    show co_dev neutral at planos_posicao(right_zoom)
    with dissolve
    $ cam25_sai()
    co_dev "E aí! Eu sou o [NOME_CO_DEV]. Cuido do módulo novo, o Compasso. Bora, que tem muita coisa pra te mostrar."
    $ add_contact("co_dev")
    $ add_friendship_point("co_dev", 1)

    hide co_dev
    show co_qualidade neutral at planos_posicao(right_zoom)
    with dissolve
    co_qualidade "[NOME_CO_QUALIDADE]. Qualidade, testes e gestão de mudanças. Por aqui eu sou \"a pessoa do CAB\"."
    co_mentora "CAB é o comitê que aprova mudanças em produção. Você vai ouvir muito essa sigla."
    co_qualidade "E vai me ouvir muito também. Se não está registrado, não aconteceu."
    $ add_contact("co_qualidade")
    $ add_friendship_point("co_qualidade", 1)

    # A conversa vai para a mesa dela: plano próximo, também quando a CG sai.
    $ advance_minutes(20)
    $ cam25_corta()
    scene bg compasso_escritorio_chegada
    $ cena_olhar_adereco_mostrar("corporativo_andar")
    $ cam25_foco(0.60, 0.60, 1.08, t=0)
    with corte_de_plano
    $ cam25_sai(2.5)
    "{i}[NOME_CO_MENTORA] puxa uma cadeira para você ao lado da mesa dela e abre o SGC no monitor.{/i}"
    # Com a CG, o artefato original do SGC é desenhado dentro do monitor dela.
    if not cg_mostrar("c1"):
        show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela
        with dissolve
    "{i}A tela é cinza, com abas em degradê azul e botões em relevo. A tabela de chamados tem uma letra tão pequena que você chega mais perto.{/i}"
    co_mentora "Olha o chamado 48213. O que você vê aí?"
    "{i}Estado: Resolvido. Campo Solução: vazio. Alguém fechou o chamado e não escreveu o que fez.{/i}"
    co_mentora "Isso. Agora pensa em quem abriu. A pessoa vê \"Resolvido\" e mais nada. Se o problema continua, o que ela faz?"
    $ cg_retirar()
    "{i}Liga para a central. Provavelmente mais de uma vez.{/i}"
    co_mentora "Exato. A central trata uns 1.300 chamados por dia, com 140 atendentes. E boa parte das ligações é gente perguntando \"e o meu chamado?\"."
    hide tela_sgc
    with dissolve

    $ advance_minutes(15)
    show co_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    co_mentora "É para isso que existe o Projeto Compasso. Um módulo novo, construído ao lado do SGC."
    co_mentora "Quem abre chamado vai consultar pelo número e ver o estado, quem está atendendo e o que foi feito. Sem precisar ligar."
    co_mentora "A gente tem oito semanas. A implantação vai ser numa janela de sábado, de madrugada, com a central mais vazia."

    show co_legado thinking at planos_posicao(center_zoom)
    with dissolve
    co_legado "Detalhe importante: o SGC tem dezesseis anos e nenhum teste automatizado. Cada mudança é um passeio no escuro. Com lanterna, se der sorte."

    show co_dev serious at planos_posicao(right_zoom)
    with dissolve
    co_dev "Um dia isso vai ter que ser reescrito. Não dá pra viver de remendo pra sempre."
    co_legado "Já ouvi essa frase antes, [NOME_CO_DEV]. Outro dia eu conto como terminou."

    hide co_dev
    show co_qualidade thinking at planos_posicao(right_zoom)
    with dissolve
    "{i}[NOME_CO_QUALIDADE] não diz nada. Só aponta com a caneta para um calendário grande na parede, cheio de sábados marcados em vermelho e siglas escritas à mão.{/i}"
    hide co_legado
    hide co_qualidade
    with dissolve

    co_mentora "Enquanto eu peço suas senhas, fica à vontade. A mesa da janela é sua, e o manual do SGC está na bandeja, caso bata a coragem."
    hide co_mentora
    with dissolve

    # Olhar é opcional e não muda progresso; só a plaquinha endireitada muda a mesa.
    call cena_olhar("corporativo_andar") from _cena_olhar_corporativo_andar
    if cena_olhar_feito("corporativo_andar", "endireitar"):
        show co_mentora neutral at planos_posicao(left_zoom)
        with dissolve
        co_mentora "Plaquinha de pé. Agora a mesa é oficialmente sua, pelo menos até o crachá definitivo sair."
        hide co_mentora
        with dissolve
    if cena_olhar_visto("corporativo_andar", "manual"):
        show co_legado thinking at planos_posicao(right_zoom)
        with dissolve
        co_legado "Achou o capítulo quatro? “Recomendado.” Eu escrevi essa palavra em 2011. Não me orgulho dela."
        hide co_legado
        with dissolve

    # A manhã passa e o andar volta a circular: plano aberto até o almoço.
    $ advance_minutes(95)
    $ cam25_corta()
    scene bg compasso_escritorio_aberto
    $ cena_olhar_adereco_mostrar("corporativo_andar")
    with corte_de_plano
    "{i}O resto da manhã passa entre senhas de acesso, e-mails de boas-vindas e um manual de 2011 que ninguém parece abrir.{/i}"
    "{i}Perto das onze e meia, o andar começa a falar de almoço. Você ainda tem alguns minutos.{/i}"

    menu (tipo="conversa"):
        "Antes do almoço, com quem você puxa conversa?"

        "\"[NOME_CO_LEGADO], como era o SGC quando nasceu?\"":
            $ add_friendship_point("co_legado", 1)
            show co_legado thinking at planos_posicao(center_zoom)
            with dissolve
            co_legado "Isso aí tem história. Em 2008 o SGC rodava num servidor bege que depois a gente apelidou de Tia Neide. Fazia barulho de liquidificador."
            co_legado "No dia do lançamento, às dez da manhã, a central já tinha aberto quinhentos chamados. A Tia Neide esquentou tanto que eu levei um ventilador de casa."
            co_legado "Por que Tia Neide? Não pergunte. Essa história fica para quando você tiver crachá definitivo."
            hide co_legado
            with dissolve

        "\"[NOME_CO_DEV], o que já existe do Compasso?\"":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at planos_posicao(center_zoom)
            with dissolve
            co_dev "Por enquanto, um protótipo da tela de consulta. Fiz em duas noites, tipo speedrun."
            co_dev "E uma vontade enorme de reescrever o resto. O SGC é aquele save de 2008 que ninguém tem coragem de apagar."
            co_dev "Mas aí o [NOME_CO_LEGADO] me olha daquele jeito e eu volto a ler PL/SQL. Bora almoçar?"
            hide co_dev
            with dissolve

        "\"[NOME_CO_QUALIDADE], o que é esse calendário na parede?\"":
            $ add_friendship_point("co_qualidade", 1)
            show co_qualidade neutral at planos_posicao(center_zoom)
            with dissolve
            co_qualidade "As janelas de mudança. Cada sábado em vermelho é uma madrugada em que alguma coisa sobe para produção."
            co_qualidade "Nada sobe sem passar por aqui. Pedido registrado, comitê de acordo, plano de volta e gente de plantão."
            co_qualidade "O cinza com um X é mudança que precisou voltar. Também está registrada, claro."
            hide co_qualidade
            with dissolve

    $ set_time(11, 30)
    "{i}Você sai para o almoço com o crachá provisório no pescoço e o número 48213 na cabeça.{/i}"

    return
