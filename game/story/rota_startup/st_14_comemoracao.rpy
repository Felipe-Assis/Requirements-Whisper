# st_14_comemoracao.rpy
# Rota Startup, semana 4, sexta. Festa dos mil estudantes no terraço e
# volta para casa. Fonte: docs/rotas/startup.md, seção st_14_comemoracao.

label st_14_comemoracao:
    $ set_available("st_estudante")
    $ time_at_least(19, 10)

    play music music_coffee_break_energized fadein 1.0
    $ cidade_mostrar("fachada", "casarao")
    with cidade_corte()
    "{i}Da calçada já dá para ouvir a música lá em cima. Quem passa olha para o terraço e sorri.{/i}"
    call ligacao_lorena_s4 from _st14_ligacao_lorena
    scene bg startup_terraco_noite
    with fade

    if (game_hour, game_minute) == (19, 10):
        "{i}Pouco depois das sete, você sobe a escada do casarão até o terraço.{/i}"
    else:
        "{i}Você sobe a escada do casarão até o terraço, onde a equipe já se juntou.{/i}"
    "{i}Sexta-feira, começo da noite. A notícia correu pelo grupo da equipe às três da tarde: o beta passou de mil estudantes cadastrados.{/i}"
    "{i}Ninguém comprou anúncio. Foi boca a boca, de república em república. Vinícius encomendou pizza e chamou todo mundo para o terraço do casarão.{/i}"
    $ objeto_foco("lampadas", 0.70, 0.30, 1.10, t=6.0, desfoque=0.6)
    "{i}Lá em cima, um varal de lâmpadas amarelas cruza o deck de madeira. Ao fundo, o Pão de Açúcar aparece escuro contra o céu de Botafogo.{/i}"

    $ renpy.hide("objeto_perto", layer="frente")
    if ligacoes.get("lorena_s4"):
        show st_qualidade neutral at st_lugar("perto")
        with dissolve
        if ligacoes["lorena_s4"] == "perdida":
            $ ligacao_explicar("lorena_s4")
            st_qualidade "Oxe, liguei e ninguém atendeu. Agora é guaraná quente pra todo mundo."
        else:
            st_qualidade "Primeiro, obrigada. Segundo, você ouviu ou adivinhou?"
        hide st_qualidade
        with dissolve
    show st_ceo neutral at st_lugar("perto")
    with dissolve
    $ cam25_foco(0.33, 0.36, 1.10, t=1.6)
    st_ceo "Mil! Mil estudantes, gente! Três meses atrás eram oitenta, e metade era primo de alguém aqui!"
    $ cam25_sai(2.0)
    st_ceo "A pizza chega em vinte minutos. Até lá, todo mundo ajuda a deixar isso aqui com cara de festa!"

    show st_mentora neutral at st_lugar("meio") behind st_ceo
    show st_mobile neutral at st_lugar("caixa")
    with dissolve
    st_mobile "Eu cuido do som! Alguém me salva dessa playlist de pitch do Vinícius?"
    st_mentora "E alguém pode pegar os copos pra mim? Tem gente chegando e nenhum copo na mesa!" id st_14_comemoracao_f35d6a3b

    menu (tipo="conversa"):
        "Como você ajuda na festa?"

        "Monto a playlist com o Davi.":
            $ add_friendship_point("st_mobile", 1)
            st_mobile "Bora! A regra é uma só: nada de música de elevador. Ah, e tem que ter uma do jogo de sábado, pra dar sorte."
            "{i}Vocês discutem cada faixa como se fosse code review. A playlist final tem forró, rock nacional e uma trilha de videogame que só Davi reconhece.{/i}"

        "Escrevo no quadro os nomes dos beta testers que mais mandaram feedback, com a Bia no topo.":
            $ add_friendship_point("st_qualidade", 1)
            hide st_mobile
            show st_qualidade neutral at st_lugar("caixa")
            with dissolve
            "{i}Você pega o quadro branco portátil e escreve, com letra grande: “Valeu, beta testers!”. Embaixo, os nomes de quem mais mandou feedback. A Bia em primeiro.{/i}"
            st_qualidade "Oxe... Você leu as avaliações pra montar isso?"
            "{i}Lorena tira os óculos e passa a mão nos olhos.{/i}"
            st_qualidade "Ai, desculpa, isso me pegou. Esse pessoal escreve pra gente às onze da noite, com raiva, e ainda assim explica direitinho o que aconteceu. E quase ninguém agradece."

        "Preparo o guaraná com gelo e os copos para todo mundo.":
            $ add_friendship_point("st_mentora", 1)
            st_mentora "Salvou a festa! Sabe que no banco a gente comemorava meta com bolo seco, lá na copa? Isso aqui é outro nível."
            if ligacoes.get("lorena_s4") == "perdida":
                "{i}Você desce correndo, pega as duas fôrmas e volta a tempo de salvar o guaraná.{/i}"
            elif ligacoes.get("lorena_s4"):
                "{i}Você puxa o balde de gelo que trouxe da cozinha.{/i}"
            "{i}Vocês enchem os copos lado a lado. Tainá conta, rindo, que a primeira reunião da GranaGo foi numa mesa de bar, com o app desenhado num guardanapo.{/i}"

    hide st_ceo
    hide st_mobile
    hide st_mentora
    hide st_qualidade
    with dissolve

    call st_14_lampada from _jl_st_14_lampada
    $ advance_minutes(40)
    "{i}A pizza chega. Alguém derruba guaraná no deck, alguém ri alto demais, e por alguns minutos ninguém fala de prazo.{/i}"

    # A conversa baixa na mureta; a festa segue lá atrás.
    scene bg startup_terraco_mureta
    show st_mobile neutral at st_lugar("fundo")
    show st_ceo neutral at st_lugar("longe")
    show st_techlead mureta at st_lugar("mureta")
    show st_qualidade thinking at st_lugar("lado")
    with corte_de_plano
    "{i}Perto do guarda-corpo, Lorena olha o celular, depois a festa, e fala baixinho para você e Otávio:{/i}"
    $ rw_gesto("festa_baixa")
    st_qualidade "Tô feliz, juro. Mas ter mil cadastros não quer dizer que tem mil pessoas usando. Cadê a evidência de que elas voltam?"
    st_qualidade "A retenção ainda tá em 22%%. Hoje a gente comemora, lógico, só não dá pra confundir uma coisa com a outra."
    $ rw_gesto("festa_volta")
    st_techlead "Concordo. Segunda a gente põe isso na pauta. Hoje é dia de pizza."

    hide st_qualidade
    hide st_techlead
    hide st_ceo
    hide st_mobile
    with dissolve

    $ advance_minutes(30)
    $ cam25_corta()
    scene bg startup_terraco_noite
    with corte_de_plano
    show st_ceo neutral at st_lugar("perto")
    with dissolve
    st_ceo "Atenção, time! Brinde! E quem faz é a pessoa mais nova da casa. A palavra é sua!"
    $ cam25_foco(0.50, 0.34, 1.08, t=2.6)
    "{i}Seis copos de guaraná se erguem na sua direção. Você respira fundo.{/i}"

    $ cam25_sai(1.0)
    menu (tipo="conversa"):
        "O que você diz no brinde?"

        "“Aos mil, e aos que vão continuar usando.”":
            $ st_brinde = "mil"
            $ add_friendship_point("st_techlead", 1)
            show st_techlead neutral at st_lugar("caixa")
            with dissolve
            st_techlead "É isso aí. Quantos desses mil vão continuar usando? É esse número que eu quero ver."
            "{i}Otávio ergue a caneca esmaltada, cheia de guaraná, e Lorena faz um sinal de positivo do outro lado do terraço.{/i}"

        "“Ao time que me recebeu tão bem.”":
            $ st_brinde = "time"
            $ add_friendship_point("st_mentora", 1)
            show st_mentora neutral at st_lugar("caixa")
            with dissolve
            st_mentora "Ah, assim não vale! Agora vai ficar todo mundo com cara de choro."
            "{i}Tainá bate o copo no seu com força demais. Um pouco de guaraná cai no seu tênis, e ninguém se importa.{/i}"

        "“Ao próximo bug que a gente vai achar antes do usuário.”":
            $ add_friendship_point("st_qualidade", 1)
            $ st_brinde = "bug"
            show st_qualidade neutral at st_lugar("caixa")
            with dissolve
            st_qualidade "Esse brinde é meu! Vou imprimir e colar no monitor."
            "{i}Davi solta um “uhuuul” de quem não tem certeza se o bug é dele.{/i}"

    st_ceo "Aos mil! E aos próximos!"

    hide st_ceo
    hide st_techlead
    hide st_mentora
    hide st_qualidade
    with dissolve

    call evolucao_vinicius_lata from _st14_vinicius_lata

    $ set_time(20, 40)
    $ rw_audio_direct("conversa")
    scene bg startup_terraco_mureta
    with corte_de_plano
    "{i}Mais tarde, a música baixa e a equipe se espalha pelos puffs. Você vai até o guarda-corpo pegar um pouco de vento. Otávio já está lá.{/i}"

    show st_techlead mureta at st_lugar("mureta")
    with dissolve
    $ cam25_foco(0.44, 0.34, 1.12, t=2.8)
    st_techlead "Startup cansa, viu. Dá uma vontade de provar alguma coisa virando a noite..."
    st_techlead "Veja bem, ninguém aqui precisa disso. Código escrito às quatro da manhã eu revejo às dez, e sempre acho alguma coisa."
    st_techlead "Vai pra casa cedo hoje. Segunda a gente precisa de você com a cabeça descansada."
    if energia_cansaco():
        st_techlead "E pelo seu jeito, você sabe do que eu tô falando. Pega um pedaço de pizza pra viagem e vai."
    $ cam25_sai()
    "{i}Ele bate de leve no guarda-corpo, como quem encerra o assunto, e volta para a mesa da pizza.{/i}"

    hide st_techlead
    with dissolve

    # Volta para casa.
    $ set_available("all")
    $ set_time(21, 30)
    play music music_home_dreamy fadein 1.5
    scene bg quarto_noite
    with fade

    if jl_feitos.get("lampada"):
        "{i}Você põe a lâmpada queimada na mesa, ao lado do notebook. Era a número [jl_feitos['lampada']['numero']] de dezesseis.{/i}"
    "{i}Em casa, você tira o tênis e se joga na cama. O celular vibra.{/i}"
    call mensagem_recebida_entrada("st_estudante") from _feedback_st_14_comemoracao_135
    show st_estudante portrait at retrato_remoto
    st_estudante "(mensagem) égua, mil! Metade da minha república tá lá agora. Não me façam passar vergonha, hein? 😂"
    $ papo_guardar("st_estudante", "chega:st_s4_mil")
    hide st_estudante
    $ conversa_entregar("grupo_startup", "st_s4_foto", "st_mobile", __("Tirei quarenta fotos da festa! Só essa prestou, porque ninguém piscou."), foto="images/bg/startup_terraco_noite.png", audio="audio/voz/st_mobile/papo_st_s4_foto.ogg")
    $ conversa_entregar("grupo_startup", "st_s4_foto:2", "st_mentora", __("Ninguém piscou porque não tem ninguém da gente na foto, Davi!"))

    $ recados_entregar()

    "{i}Você ri. Mais de mil cadastros. Quantos vão voltar? A pergunta da Lorena ficou com você.{/i}"
    "{i}Talvez valha mandar uma mensagem para alguém da equipe antes de dormir.{/i}"

    call screen contacts_screen

    # A última imagem da semana: mil cadastros e, ao lado, quantos voltam.
    scene black
    show ultima_imagem st_4
    with fade
    window hide
    pause 1.1
    window show

    "{i}Fim da Semana 4{/i}"
    scene black
    with dissolve

    return

# Convite para o jogo "A lâmpada que apagou" (scripts/mechanics/jogo_lampada.rpy). Volta com o varal aceso.
label st_14_lampada:
    $ rw_audio_ui("epilogo_interruptor")
    scene bg startup_terraco_apagado
    with dissolve
    "{i}O varal pisca duas vezes e apaga inteiro. Sobram as luminárias da parede e a cidade lá embaixo.{/i}"
    show st_techlead neutral at st_lugar("meio")
    show st_mobile thinking at st_lugar("caixa")
    with dissolve
    $ cam25_foco(0.80, 0.34, 1.10, t=1.6)
    st_mobile "Não fui eu! Eu só encostei na tomada, com muito carinho."
    $ cam25_sai()
    st_techlead "Isso é cordão em série, queima uma e apagam todas. Tenho uma garra de teste na gaveta. Quer achar a queimada com a gente?"
    menu (tipo="conversa"):
        "Achar a lâmpada queimada com o time.":
            hide st_techlead
            hide st_mobile
            with dissolve
            call jl_lampada_jogo from _jl_st_14_lampada_jogo
            scene bg startup_terraco_noite
            show st_techlead neutral at st_lugar("meio")
            show st_ceo neutral at st_lugar("caixa")
            with dissolve
            $ cam25_foco(0.80, 0.34, 1.08, t=1.6)
            "{i}Davi vai guardar a escada, e Vinícius volta para perto da mesa.{/i}"
            st_ceo "Voltou! E a gente resolveu antes de a pizza chegar! Vou contar essa no próximo pitch."
            $ cam25_foco(0.50, 0.36, 1.10, t=1.6)
            st_techlead "Procurar defeito em programa é igual. Se a versão de segunda funciona e a de sexta não, você testa a de quarta."
            st_techlead "Leva a queimada, se quiser. Eu guardo a minha primeira até hoje."
            $ cam25_sai()
            hide st_ceo
        "Deixar com [NOME_ST_TECHLEAD].":
            st_techlead "Deixa comigo, são uns quatro testes."
            hide st_mobile
            hide st_techlead
            with dissolve
            $ rw_audio_sfx("cable_connect")
            scene bg startup_terraco_noite
            with dissolve
            "{i}Quatro testes depois, o varal acende de novo. [NOME_ST_TECHLEAD] guarda a garra no bolso e joga a lâmpada queimada no lixo.{/i}"
    hide st_techlead
    with dissolve
    return
