label st_01_chegada:
    # Contatos da equipe ainda não existem: ninguém disponível no celular.
    $ set_available()
    call im_viagem_inicial("casarao", 9, 0) from _im_viagem_inicial_startup
    play music music_office_motivated fadein 1.5
    call cenario_chegada("casarao", forcar=True) from _cn_st_chegada
    "{i}Segunda-feira, nove da manhã. Você desce do ônibus perto da estação de metrô e encontra o casarão: fachada antiga, janelas em arco e uma plaquinha de coworking no portão.{/i}"
    $ localidades_conteudo_limpar()
    $ cenario_mostrar(cenario_transicao("escada", 540, 545), cenario_cobrir)
    play sound "audio/effects/steps.ogg"
    $ advance_minutes(5)

    $ localidades_conteudo_limpar()
    scene bg startup_coworking_aberto
    with fade
    $ cg_mostrar("u1")

    "{i}A escada de madeira range a cada degrau. No segundo andar, pé-direito alto, uma mesa comprida cheia de notebooks e uma parede de vidro coberta de post-its.{/i}"
    "{i}Na porta, uma mulher de cabelo cacheado preso no alto e caderno laranja na mão já sorri antes de você dizer o nome.{/i}"
    $ cg_retirar()

    # Plano aberto: a sala inteira, e a câmera desliza da parede de post-its para a mesa.
    window hide
    $ cam25_foco(0.30, 0.55, 1.12, t=0, desfoque=0.8)
    show st_mentora chegada at planos_posicao(center_zoom)
    with dissolve
    $ objeto_foco("luminaria", 0.70, 0.55, 1.12, t=7.0, desfoque=0.8)
    pause 1.5
    window auto
    st_mentora "Oi! [player_name], né? Eu sou a Tainá, head de produto aqui da GranaGo. Que bom que você chegou!"
    $ renpy.hide("objeto_perto", layer="frente")
    $ add_contact("st_mentora")
    $ add_friendship_point("st_mentora", 1)
    $ cam25_sai()
    menu (tipo="conversa"):
        st_mentora "Antes das apresentações, mexe nisto aqui. É um rascunho nosso, ninguém usa ainda."
        "Deixa eu ver. O que eu faço?":
            call st_chegada_rascunho from _st_chegada_rascunho
        "Prefiro conhecer as pessoas primeiro.":
            st_mentora "Justo! O rascunho não foge."
    st_mentora "A gente tá em sete, então todo mundo faz um pouco de tudo. Bora conhecer o pessoal? Vamos começar por quem tem menos tempo."
    $ time_at_least(9, 15)

    # Otávio, entre duas reuniões
    hide st_mentora with dissolve
    show st_mentora neutral at planos_posicao(left_zoom)
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}Perto da janela, um homem alto, de cardigã cinza e óculos redondos, segura uma caneca esmaltada.{/i}"
    st_mentora "Esse é o Otávio, nosso CTO e cofundador. Aproveita agora, que daqui a dez minutos ele some em outra reunião."
    st_techlead "Prazer. Eu cuido da API, da infraestrutura e de tudo que guarda dado de alguém."
    $ add_contact("st_techlead")
    $ add_friendship_point("st_techlead", 1)
    $ cam25_foco(0.52)
    st_techlead "Veja bem, aqui você vai ouvir muita ideia boa. Antes de construir qualquer uma, pergunta que caminho o dado faz, que isso já evita metade dos problemas."
    $ cam25_sai()
    st_techlead "Agora me dão licença, que eu tenho reunião com o investidor daqui a pouco e queria tomar esse café antes de esfriar."
    # Tainá sai junto e já aparece à mesa: no corte ela não fica duplicada.
    hide st_techlead
    hide st_mentora

    # Davi e os celulares de teste. A conversa se junta em volta da mesa: plano próximo.
    $ cam25_corta()
    scene bg startup_coworking_chegada
    show st_mentora neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.70, 0.60, 1.08, t=0)
    with corte_de_plano
    $ cam25_sai(2.5)
    "{i}Na ponta da mesa, três celulares de teste estão em pé num suporte, cada um de um tamanho. Atrás deles, um rapaz de moletom acena com um quarto celular na mão.{/i}"
    show st_mobile chegada at planos_posicao(right_zoom)
    with dissolve
    st_mentora "E esse é o Davi, que faz o app. É com ele que você mais vai parear."
    st_mobile "Fala! Chegou na hora certa, o build acabou de passar."
    $ add_contact("st_mobile")
    $ add_friendship_point("st_mobile", 1)
    if st_rascunho_notou == "saiu":
        st_mobile "Eu ouvi daqui: some antes de você responder, né? A Tainá desenhou, mas quem fez mexer fui eu."
    elif st_rascunho_notou == "igual":
        st_mobile "Eu ouvi daqui: dois almoços iguaizinhos, né? A Tainá desenhou, mas quem fez mexer fui eu."
    st_mobile "Esses três são de teste: um top de linha, um médio e um que trava se você olhar torto. Esse último é o que a maioria dos estudantes tem no bolso."
    hide st_mobile
    with dissolve

    # Lorena e as avaliações
    "{i}Do outro lado da mesa, uma mulher de óculos verde-água lê alguma coisa no tablet com a testa franzida.{/i}"
    show st_qualidade thinking at planos_posicao(right_zoom)
    with dissolve
    st_mentora "E a Lorena cuida da qualidade e da pesquisa com usuários. Ela lê todas as avaliações das lojas, todas mesmo!"
    st_qualidade "Oi, prazer! Desculpa a cara, é que eu tô lendo uma avaliação de uma estrela."
    $ add_contact("st_qualidade")
    $ add_friendship_point("st_qualidade", 1)
    st_qualidade "Eu leio todas, junto as que falam da mesma coisa e levo pra equipe. E já vou avisando que eu vivo perguntando “cadê a evidência?”"
    hide st_qualidade
    with dissolve
    $ advance_minutes(15)

    # O app no celular
    show st_mobile thinking at planos_posicao(right_zoom)
    with dissolve
    st_mentora "Davi, mostra o app que já tá nas lojas? Explica melhor que qualquer apresentação."
    st_mobile "Bora! É bem simples: você lança um gasto, ele entra na lista do mês e o total sobe."

    show expression "images/artifacts/st_app_gastos_beta.png" as st_tela_app at corp_artefato zorder 45
    with dissolve
    "{i}Na tela da esquerda, a lista de janeiro: almoço, bandejão, ônibus, café. Cada item com um ícone de categoria. No topo, o total do mês em destaque.{/i}"
    if st_rascunho_uso:
        st_mobile "Essa da direita é o rascunho da Tainá, o que você mexeu. No app ele ainda não existe: hoje, se você lança errado, não tem como apagar."
    else:
        st_mobile "Essa tela da direita é um rascunho da Tainá, ainda não existe no app. Hoje, se você lança errado, não tem como apagar."
    st_mentora "Ainda, hein? Guarda essa palavra."
    hide st_tela_app
    with dissolve
    $ advance_minutes(20)

    show st_mobile neutral at planos_posicao(right_zoom)
    with None
    show st_qualidade serious at planos_posicao(center_zoom)
    with dissolve
    $ cam25_foco(0.5, z=1.12, t=2.2)
    st_qualidade "Agora vem a parte menos bonita. Separei duas avaliações do beta, de ontem mesmo."
    st_qualidade "A primeira, de uma estrela: “Meu total está errado. Não sei mais quanto gastei.”"
    st_qualidade "E a segunda, de duas estrelas: “Lancei o almoço duas vezes e não consigo apagar.”"
    $ cam25_sai()
    st_qualidade "E não foi só ontem. Toda semana essas duas reclamações voltam, com outras palavras."
    hide st_qualidade
    hide st_mobile
    with dissolve
    $ advance_minutes(15)

    # O painel de métricas
    show st_mentora thinking at planos_posicao(left_zoom)
    st_mentora "Me diz, você confiaria num app que erra a sua conta? Pois é, e isso aparece nos números."
    show expression "images/artifacts/st_painel_metricas.png" as st_painel at corp_artefato zorder 45
    with dissolve
    st_mentora "Hoje são 800 estudantes no beta, e a nota nas lojas tá em 3,4."
    st_mentora "E esse aqui é o número que me tira o sono: retenção de 30 dias. De cada cem estudantes que começam, quantos ainda lançam gasto um mês depois?"
    st_mentora "Era 40%%. Agora tá em 22%%. Download a gente consegue com anúncio. Pra pessoa voltar a usar, o app tem que ajudar de verdade."
    hide st_painel
    $ localidades_conteudo_mostrar("coworking", "metricas")
    with dissolve
    $ advance_minutes(25)

    # O desafio das oito semanas
    show st_mentora serious at planos_posicao(left_zoom)
    st_mentora "E agora o desafio. Daqui a oito semanas começa o semestre, os calouros chegam procurando um jeito de controlar a bolsa, e quem estiver nas lojas ganha essa turma."
    st_mentora "A versão 1.0 tem que sair antes disso. E na mesma semana o Vinícius, que é o nosso CEO, apresenta a GranaGo pros investidores, no demo day da Aceleradora Maré."
    show st_mobile neutral at planos_posicao(right_zoom)
    with dissolve
    st_mobile "Oito semanas, sete pessoas e um celular que trava. Tranquilo."
    st_mobile "E o app ainda se chama GranaGo, hein! Só esse celular aqui que não vai pra frente." id st_01_chegada_d3305e62
    show st_mentora neutral at planos_posicao(left_zoom)
    st_mentora "Ignora o Davi. Ou não, às vezes ele acerta."
    $ advance_minutes(20)

    menu (tipo="conversa"):
        st_mentora "E você? O que mais te chamou a atenção até agora?"
        "As avaliações dos estudantes. Quero entender o que está dando errado.":
            $ add_friendship_point("st_mentora", 1)
            st_mentora "Boa, eu também começaria por aí."
            st_mentora "Cada avaliação dessas é de uma pessoa que tentou fazer alguma coisa e não conseguiu. A gente precisa descobrir o quê."
        "O app em si. Quero ver como ele é construído.":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile thinking at planos_posicao(right_zoom)
            st_mobile "Pô, falou minha língua!"
            "{i}Davi já puxa o notebook e abre o projeto: pastas de telas, uma de sincronização, outra de testes com bem menos arquivos do que deveria.{/i}"
            st_mobile "Essa pasta de testes aqui tá pedindo ajuda. Depois a gente olha junto."
        "Como vocês aguentam o ritmo com tão pouca gente?":
            $ add_friendship_point("st_techlead", 1)
            show st_techlead neutral at planos_posicao(center_zoom)
            with dissolve
            "{i}Otávio, que voltava para encher a caneca entre uma reunião e outra, responde antes da Tainá.{/i}"
            st_techlead "A gente faz menos coisa. O que dá pra fazer direito entra, e o resto fica pra depois."
            st_techlead "Em 2009 eu quis fazer tudo ao mesmo tempo e derrubei um banco de dados, numa sexta-feira. De lá pra cá, eu escolho."
            hide st_techlead
            with dissolve
    $ advance_minutes(15)

    # Repositório e beta no celular
    show st_mobile neutral at planos_posicao(right_zoom)
    st_mobile "Já te mandei o convite do repositório. E instala o beta no seu celular, que o melhor teste é usar no dia a dia."
    "{i}Você aceita o convite, baixa o beta e lança seu primeiro gasto no GranaGo: o café da padaria, R$ 5.{/i}"
    $ rw_app_apresentar("chegada_startup", "startup", 1)
    "{i}Aparece na lista. O total marca R$ 5,00. Por enquanto, tudo certo.{/i}"
    st_mentora "Lança tudo que você gastar essa semana. E se acontecer alguma coisa estranha, anota a hora, o lugar e o que você fez. Isso ajuda demais."
    st_mentora "Na quarta tem reunião com todo mundo. Até lá, mexe no app e lê as avaliações com a Lorena."
    $ advance_minutes(25)
    st_mentora "E dá uma volta antes de sentar. Aquela parede de vidro é o nosso mural de pedidos, e os celulares do Davi não mordem."

    # A volta pela sala é no plano aberto, e a cena termina nele.
    # Olhar é opcional e não muda progresso. O botão "Consultar" do painel volta depois.
    $ cam25_corta()
    scene bg startup_coworking_aberto
    $ localidades_conteudo_mostrar("coworking", "metricas")
    $ renpy.hide_screen("conteudos_localidades")
    with corte_de_plano
    call cena_olhar("startup_coworking") from _cena_olhar_startup_coworking
    $ localidades_conteudo_mostrar("coworking", "metricas")
    if cena_olhar_feito("startup_coworking", "tocar"):
        show st_mobile thinking at planos_posicao(right_zoom)
        with dissolve
        st_mobile "Sentiu como o mais velho demora? É por isso que eu sempre testo nele."
        hide st_mobile
        with dissolve
    if cena_olhar_visto("startup_coworking", "parede"):
        show st_mentora thinking at planos_posicao(left_zoom)
        with dissolve
        st_mentora "Viu a parede, né? Ninguém tem coragem de tirar um post-it dali. Logo, logo a gente vai ter que escolher."
        hide st_mentora
        with dissolve
    "{i}Onze e meia. A mesa comprida volta ao barulho de teclado e conversa baixa. Você ocupa um lugar perto da janela, com o beta aberto no celular e uma lista de perguntas crescendo no caderno.{/i}"

    $ localidades_conteudo_limpar()
    return


# O rascunho na mão de quem chega. Nenhuma resposta é errada, e devolver sem mexer também vale.
label st_chegada_rascunho:
    $ renpy.dynamic("rw_audio_activity", "de_novo", "apagou", "toque")
    $ de_novo = False
    $ advance_minutes(2)
    show st_mentora neutral at planos_posicao(left_zoom)
    with None

label st_chegada_rascunho.mexer:
    $ st_rascunho_uso = None
    $ rw_audio_activity = True
    window hide
    call screen st_rascunho(de_novo)
    window auto
    $ rw_audio_activity = False
    $ apagou = (st_rascunho_uso or {}).get("apagou")
    $ toque = (st_rascunho_uso or {}).get("toque")
    if not de_novo:
        $ advance_minutes(2)
        if not toque:
            st_mentora "Tudo bem, depois você mexe com calma."
            return
        elif toque[0] == "item":
            st_mentora "Você tocou no gasto antes da lixeira. Eu também sempre tento ali primeiro."
        elif toque[1] in ("AL-17", "AL-18"):
            st_mentora "Foi direto na lixeira! Pelo menos o desenho dela a gente acertou."
        else:
            st_mentora "O almoço repetido ali, e você foi logo em outro gasto. Gostei, é assim que aparece coisa que a gente não previu."
    if not apagou:
        st_mentora "A lixeira fica pra outra hora, então."
        return
    show st_mentora thinking at planos_posicao(left_zoom)
    menu (tipo="conversa", coluna=(1240, 860)):
        st_mentora "Então, o que te incomodou?"
        "O gasto saiu antes de eu responder.":
            $ st_rascunho_notou = "saiu"
            show st_mentora neutral at planos_posicao(left_zoom)
            st_mentora "Isso! Ele nem esperou a sua resposta. Vou anotar com o seu nome do lado."
        "São dois almoços iguais. Qual eu apaguei?" if apagou in ("AL-17", "AL-18"):
            $ st_rascunho_notou = "igual"
            show st_mentora neutral at planos_posicao(left_zoom)
            st_mentora "Pois é, nem eu sei! Vou anotar com o seu nome do lado."
        "Não notei nada. Posso tentar de novo?":
            $ de_novo = True
            show st_mentora neutral at planos_posicao(left_zoom)
            jump st_chegada_rascunho.mexer
    return
