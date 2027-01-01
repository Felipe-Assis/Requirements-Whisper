label scene_11_almoco_equipe:
    $ set_available()

    $ set_time(13, 12)

    scene bg refeitorio_tarde_ocupado
    $ cenario_servico_mostrar()
    $ cena_olhar_adereco_mostrar("saude_refeitorio")
    with fade

    $ advance_minutes(12)
    "{i}O relógio marca o início da tarde. A equipe se reúne no refeitório para o almoço. As mesas estão cheias de bandejas, risadas e conversas paralelas.{/i}"
    "{i}Você percebe [NOME_DEVELOPER_TEST] e [NOME_DEVELOPER_AI] discutindo animados sobre scripts; [NOME_DEVELOPER_CODING] trocando ideias com [NOME_DEVELOPER_PROJECT]; [NOME_DEVELOPER_QUALITY] ouvindo uma história engraçada de [NOME_DEVELOPER_SECURITY]; enquanto [NOME_DEVELOPER_REQUIREMENTS] revisa algo no notebook, de olho nas conversas.{/i}"
    "{i}Você pega sua comida e pode escolher onde sentar.{/i}"

    show developer_quality positive at right_zoom
    with dissolve
    developer_quality "Sem pressa! Ainda dá tempo, se aquele relógio da cozinha estiver certo. E vê se a placa fala de pudim!"
    hide developer_quality
    with dissolve

    # Olhar é opcional e não muda progresso; só conferir a hora gera a reação de Robert.
    call cena_olhar("saude_refeitorio") from _cena_olhar_saude_refeitorio
    if cena_olhar_feito("saude_refeitorio", "conferir"):
        show developer_management thinking at left_zoom
        with dissolve
        developer_management "Tá atrasado de novo, esse relógio? Ele já me fez perder o começo de uma reunião. Valeu por conferir no celular."
        hide developer_management
        with dissolve

    menu (tipo="conversa"):
        "Você pode escolher com quem iniciar a conversa:"
        "Sentar com [NOME_DEVELOPER_CODING] e [NOME_DEVELOPER_PROJECT].":
            hide developer_test
            hide developer_ai
            hide developer_quality
            hide developer_security
            hide developer_requirements

            scene bg refeitorio_tarde_perto
            $ cenario_servico_mostrar()
            show developer_coding serious at refeitorio_perto
            show developer_project thinking at refeitorio_meio
            with corte_de_plano
            $ cam25_foco(0.4, y=0.45, z=1.08)

            $ add_friendship_point("developer_coding", 1)
            $ add_friendship_point("developer_project", 1)

            # Extra: reação especial para alta amizade com coding
            if get_friendship_point("developer_coding") >= 4:
                developer_coding "Sabia que você ia sentar aqui! Me diz uma coisa: tem algum padrão de arquitetura que você curte mais?" id scene_11_almoco_equipe_bbde140d
            else:
                developer_coding "E aí, gostando do projeto? A gente tava aqui discutindo padrão de arquitetura. Você tem algum preferido?" id scene_11_almoco_equipe_85a72038

            menu (tipo="conversa"):
                "Como você responde?"
                "Gosto de padrões clássicos, como MVC.":
                    $ add_friendship_point("developer_coding", 1)
                    show developer_coding thinking at refeitorio_perto
                    developer_coding "Boa escolha. É simples, e eu já sei o que esperar dele." id scene_11_almoco_equipe_4ba203d9
                    # Extra: developer_project reage se amizade alta
                    if get_friendship_point("developer_project") >= 4:
                        show developer_project positive at refeitorio_meio
                        developer_project "O MVC resolve muita coisa. Só compara com as outras opções antes de decidir." id scene_11_almoco_equipe_39b2a22b
                    else:
                        show developer_project serious at refeitorio_meio
                        developer_project "Com MVC dá pra separar a tela das regras. E se o cadastro crescer, como é que você dividiria o resto?" id scene_11_almoco_equipe_edbf58a1
                    # Interrupção de developer_quality
                    show developer_quality positive at refeitorio_fundo behind developer_coding, developer_project
                    with dissolve
                    developer_quality "Desculpa me meter, gente! Se precisarem de checklist pra revisar arquitetura, eu tenho!" id scene_11_almoco_equipe_e9f46732
                    hide developer_quality
                "Tenho curiosidade sobre microsserviços e coisas novas.":
                    $ add_friendship_point("developer_project", 1)
                    if get_friendship_point("developer_project") >= 4:
                        show developer_project positive at refeitorio_meio
                        developer_project "Bom que você quer ir além do que já conhece. Depois eu te passo uns artigos." id scene_11_almoco_equipe_cce7ba35
                    else:
                        show developer_project positive at refeitorio_meio
                        developer_project "Gosto dessa curiosidade. A gente pode estudar junto o que disso serve pro nosso caso." id scene_11_almoco_equipe_3fa88bd3
                    show developer_ai positive at refeitorio_fundo behind developer_coding, developer_project
                    with dissolve
                    developer_ai "Se quiser simular uns fluxos com IA, eu topo ajudar! Vai que sai uma ideia boa." id scene_11_almoco_equipe_84bfdcde
                    hide developer_ai
                "Na verdade, ainda estou aprendendo sobre o assunto.":
                    if get_friendship_point("developer_coding") >= 4:
                        show developer_coding neutral at refeitorio_perto
                        developer_coding "Relaxa, você aprende rápido. Eu te passo uns materiais que usei no começo da carreira." id scene_11_almoco_equipe_91e45d9d
                    else:
                        show developer_coding neutral at refeitorio_perto
                        developer_coding "Sem pressa. Esse projeto é bom pra ir testando e pegando o jeito." id scene_11_almoco_equipe_ee008f95
                    show developer_requirements positive at refeitorio_fundo behind developer_coding, developer_project
                    with dissolve
                    developer_requirements "Se quiser um material bem básico, eu te passo depois!" id scene_11_almoco_equipe_1c6b5d27
                    hide developer_requirements
            hide developer_coding
            hide developer_project
            with dissolve

        "Sentar com [NOME_DEVELOPER_TEST] e [NOME_DEVELOPER_AI].":
            hide developer_coding
            hide developer_project
            hide developer_quality
            hide developer_security
            hide developer_requirements

            scene bg refeitorio_tarde_perto
            $ cenario_servico_mostrar()
            show developer_test enthusiastic at refeitorio_perto
            show developer_ai positive at refeitorio_meio
            with corte_de_plano
            $ cam25_foco(0.4, y=0.45, z=1.08)

            $ add_friendship_point("developer_test", 1)
            $ add_friendship_point("developer_ai", 1)

            if get_friendship_point("developer_test") >= 4:
                developer_test "Ei! Tava te esperando pra animar isso aqui!" id scene_11_almoco_equipe_5483fbad
            else:
                developer_test "Senta aí! Sabia que eu já automatizei o teste de uma cafeteria inteira? Imagina o que dá pra fazer aqui no sistema..." id scene_11_almoco_equipe_a8efac71

            developer_ai "Eu tava falando de usar IA pra prever demanda e deixar os fluxos do Instituto mais rápidos. Já pensou?" id scene_11_almoco_equipe_1c84959a
            menu (tipo="conversa"):
                "Sobre o que quer conversar?"
                "Quero aprender mais sobre testes automatizados.":
                    $ add_friendship_point("developer_test", 1)
                    if get_friendship_point("developer_test") >= 5:
                        show developer_test confident at refeitorio_perto
                        developer_test "Ah, eu tava torcendo pra você perguntar! Já deixei uns exemplos prontos, te mostro depois do almoço." id scene_11_almoco_equipe_4b6ec2d7
                    else:
                        show developer_test confident at refeitorio_perto
                        developer_test "Depois do almoço, se quiser, eu abro uns scripts e umas ferramentas pra você ver!" id scene_11_almoco_equipe_66c100f9
                    # Interrupção de developer_coding
                    show developer_coding neutral at refeitorio_fundo behind developer_test, developer_ai
                    with dissolve
                    developer_coding "Código de teste também segue o padrão, hein. Qualquer dúvida, me chama." id scene_11_almoco_equipe_2c509335
                    hide developer_coding
                "Tenho curiosidade sobre IA aplicada à saúde.":
                    $ add_friendship_point("developer_ai", 1)
                    if get_friendship_point("developer_ai") >= 4:
                        show developer_ai positive at refeitorio_meio
                        developer_ai "Pô, que legal você curtir isso! Tenho um artigo salvo só pra você, depois te mando no chat."
                    else:
                        show developer_ai positive at refeitorio_meio
                        developer_ai "Tá surgindo muita coisa nova! Se quiser ler, eu separo uns artigos legais." id scene_11_almoco_equipe_6acf7ffd
                    # Interrupção de developer_project
                    show developer_project serious at refeitorio_fundo behind developer_test, developer_ai
                    with dissolve
                    developer_project "Só valida os dados antes. Se entrar coisa errada, como é que você vai confiar na previsão da IA?" id scene_11_almoco_equipe_0ec69cc2
                    hide developer_project
                "Prefiro só ouvir e aproveitar o clima descontraído.":
                    show developer_ai thinking at refeitorio_meio
                    developer_ai "Justo! Come em paz, então." id scene_11_almoco_equipe_ffe6f0ac
                    show developer_test positive at refeitorio_perto
                    developer_test "Um almoço inteiro sem falar de bug? Será que eu consigo?" id scene_11_almoco_equipe_dc26948f
            hide developer_test
            hide developer_ai
            with dissolve

        "Sentar com [NOME_DEVELOPER_QUALITY] e [NOME_DEVELOPER_SECURITY].":
            hide developer_coding
            hide developer_project
            hide developer_test
            hide developer_ai
            hide developer_requirements

            scene bg refeitorio_tarde_perto
            $ cenario_servico_mostrar()
            show developer_quality positive at refeitorio_perto
            show developer_security serious at refeitorio_meio
            with corte_de_plano
            $ cam25_foco(0.4, y=0.45, z=1.08)

            $ add_friendship_point("developer_quality", 1)
            $ add_friendship_point("developer_security", 1)

            if get_friendship_point("developer_quality") >= 4:
                developer_quality "Senta aqui! A gente tá contando os bugs mais estranhos que já pegou." id scene_11_almoco_equipe_4cdf45c9
            else:
                developer_quality "A gente tava falando dos piores bugs que já pegou em produção... e olha, tem cada caso cabeludo!" id scene_11_almoco_equipe_7553a6af
            show developer_security thinking at refeitorio_meio
            developer_security "E a maioria era bobagem: permissão errada, senha fraca." id scene_11_almoco_equipe_0e10cce9
            menu (tipo="conversa"):
                "O que você comenta?"
                "Pergunto como evitar esses bugs no futuro.":
                    $ add_friendship_point("developer_quality", 1)
                    if get_friendship_point("developer_quality") >= 5:
                        show developer_quality enthusiastic at refeitorio_perto
                        developer_quality "Você não deixa escapar nada, né? Depois eu te passo o meu checklist, e esse eu não mostro pra qualquer um!"
                    else:
                        show developer_quality enthusiastic at refeitorio_perto
                        developer_quality "Revisão, teste e um checklist bem feito. Depois eu te mostro como é a nossa rotina." id scene_11_almoco_equipe_a6a564e3
                    # Interrupção de developer_test
                    show developer_test enthusiastic at refeitorio_fundo behind developer_quality, developer_security
                    with dissolve
                    developer_test "É verdade! E anota todo caso de erro, que depois fica muito mais fácil de corrigir." id scene_11_almoco_equipe_9b8961bc
                    hide developer_test
                "Quero saber sobre ataques de segurança mais comuns.":
                    $ add_friendship_point("developer_security", 1)
                    if get_friendship_point("developer_security") >= 4:
                        show developer_security serious at refeitorio_meio
                        developer_security "Os principais eu te ensino. Dá até pra simular um ataque, só de treino. Mas depois do almoço." id scene_11_almoco_equipe_49a2f695
                    else:
                        show developer_security serious at refeitorio_meio
                        developer_security "Phishing, senha fraca, SQL injection... Eu posso te mostrar uns exemplos, e como se proteger de cada um." id scene_11_almoco_equipe_4ac06749
                    # Interrupção de developer_ai
                    show developer_ai positive at refeitorio_fundo behind developer_quality, developer_security
                    with dissolve
                    developer_ai "Eu adoro isso! Um dia desses eu tentei hackear meu próprio sistema, só pra treinar." id scene_11_almoco_equipe_9d4794ba
                    hide developer_ai
                "Conto o que deu errado na minha escala de louça.":
                    if get_friendship_point("developer_quality") >= 4:
                        show developer_quality positive at refeitorio_perto
                        developer_quality "Ah, mas esse você tem que contar! É bem diferente ouvir de quem tava lá. Você topa contar pro resto do time depois?" id scene_11_almoco_equipe_5d1cb5d4
                    else:
                        show developer_quality thinking at refeitorio_perto
                        developer_quality "Quem aqui nunca passou um perrengue desses? Eu mesma aprendi muito assim." id scene_11_almoco_equipe_7d198a04
                    # Interrupção de developer_requirements
                    show developer_requirements positive at refeitorio_fundo behind developer_quality, developer_security
                    with dissolve
                    developer_requirements "Conta isso no grupo depois! Tem gente ali que vai se reconhecer." id scene_11_almoco_equipe_7836dc50
                    hide developer_requirements
            hide developer_quality
            hide developer_security

    $ advance_minutes(10)
    with dissolve

    # Após a conversa principal, todos fazem pequenas interações cruzadas para dar mais vida ao almoço:
    show developer_requirements positive at refeitorio_perto
    with dissolve
    if get_friendship_point("developer_requirements") >= 4:
        developer_requirements "Passem lá na sala depois! Se alguém quiser testar uma ideia, a porta tá aberta."
    else:
        developer_requirements "Gente, depois do almoço a gente fecha a especificação. Se surgiu ideia aqui, eu quero ouvir." id scene_11_almoco_equipe_71c0e36c
    show developer_ai thinking at refeitorio_meio
    with dissolve
    developer_ai "Pode apostar, as melhores ideias pra resolver bug aparecem no almoço!" id scene_11_almoco_equipe_8fe16e5d
    hide developer_requirements
    hide developer_ai
    with dissolve

    show developer_security serious at refeitorio_perto
    with dissolve
    if get_friendship_point("developer_security") >= 4:
        developer_security "Me chama depois. Eu te mostro o que a gente vai conferir antes de publicar."
    else:
        developer_security "E se quiser conversar sobre proteção de dados, é só me procurar." id scene_11_almoco_equipe_23655282
    hide developer_security with dissolve

    show developer_quality bandeja positive at refeitorio_bandeja
    with dissolve
    if get_friendship_point("developer_quality") >= 4:
        developer_quality "Pudim só pra quem contar bug engraçado, hein! Quem tem o melhor de hoje?" id scene_11_almoco_equipe_8e2d5d65
    else:
        developer_quality "E eu tô de olho na sobremesa. Alguém racha um pudim comigo?" id scene_11_almoco_equipe_a1c8f068
    hide developer_quality with dissolve

    $ advance_minutes(6)
    with dissolve

    "{i}O almoço termina com a [NOME_DEVELOPER_QUALITY] raspando o fundo do potinho de pudim. Do outro lado da mesa, alguém ainda tenta negociar uma colherada.{/i}" id scene_11_almoco_equipe_85fdb29d

    $ cam25_sai(0)
    scene bg escritorio_interior_tarde_ocupado
    with fade
    $ advance_minutes(12)
    "{i}Na sua mesa, você abre o rascunho da manhã e manda os casos de uso para a [NOME_DEVELOPER_QUALITY], como ela pediu antes do almoço.{/i}" id scene_11_almoco_equipe_cff86b0c

    return
