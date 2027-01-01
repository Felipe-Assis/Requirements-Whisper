label scene_3_reuniao_inicial:
    # A equipe toda está na sala de reuniões.
    $ set_available()
    scene bg sala_reunioes_tarde
    show polo_pauta
    with fade


    $ advance_minutes(15)
    "{i}Mais tarde, a equipe se reúne em volta de uma mesa para a reunião inicial do projeto.{/i}" id scene_3_reuniao_inicial_32918e0b
    # A equipe em volta da mesa e, em seguida, o lugar do jogador: Emily conduz de pé,
    # ao fundo, e os colegas sentam em duas distâncias.
    scene bg sala_reunioes_tarde_equipe
    with corte_de_plano
    "{i}Ninguém sabe direito onde sentar. A cadeira mais perto da porta é a última a ser ocupada e sobra para você.{/i}" id scene_3_reuniao_inicial_66d4badd
    $ advance_minutes(5)

    # 1º bloco: developer_requirements + developer_ai
    scene bg sala_reunioes_mesa_tarde
    show developer_requirements enthusiastic at reuniao_de_pe
    show developer_ai mesa positive at reuniao_perto
    with corte_de_plano
    developer_requirements "Pronto, chegou todo mundo. Vamos ver como a gente vai tocar o projeto."
    developer_requirements "Você já ouviu falar do ciclo de vida do desenvolvimento de software?"
    developer_ai "Já! Eu fico de olho em que parte do projeto a gente tá, pra ver se dá tempo de testar uma ideia nova sem atrasar o resto." id scene_3_reuniao_inicial_b64e8aeb
    $ advance_minutes(4)

    hide developer_ai
    show developer_quality mesa positive at reuniao_perto
    with dissolve
    $ cam25_foco(0.33, 0.32, 1.16)
    developer_requirements "{b}1. Elicitação de requisitos{/b}: a gente ouve os usuários e os outros stakeholders, pra descobrir do que eles precisam." id scene_3_reuniao_inicial_9e625177
    developer_requirements "{b}2. Especificação e documentação{/b}: a gente põe isso no papel de um jeito que todo mundo entenda." id scene_3_reuniao_inicial_f15a2d92
    hide developer_quality
    show developer_project mesa thinking at reuniao_meio
    show developer_coding mesa serious at reuniao_perto
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.16)
    developer_project "{b}3. Design e arquitetura.{/b} A gente decide como montar o sistema. Onde fica o prontuário, por exemplo, e como a tela vai buscar os dados." id scene_3_reuniao_inicial_ef183a0f
    $ cam25_foco(0.78, 0.32, 1.16, t=2.5)
    developer_coding "{b}4. Codificação.{/b} Aí eu escrevo o código. Clicou em “Abrir”, buscou a ficha, mostrou na tela." id scene_3_reuniao_inicial_272648d5
    hide developer_project
    hide developer_coding
    show developer_test mesa confident at reuniao_perto
    show developer_ai mesa positive at reuniao_meio
    with dissolve
    developer_test "{b}5. Testes e validação.{/b} Abriu a ficha certa? E se eu entrar com uma conta sem permissão, abre também?" id scene_3_reuniao_inicial_4282e55c
    $ cam25_foco(0.5, 0.32, 1.16)
    developer_ai "{b}6. Implantação.{/b} Bora pôr no ar? Eu fico de olho pra ver se a ficha abre lá na clínica tão rápido quanto aqui." id scene_3_reuniao_inicial_cba6863a
    hide developer_test
    hide developer_ai
    show developer_quality mesa positive at reuniao_perto
    with dissolve
    $ cam25_sai()
    developer_requirements "É assim que a gente organiza o trabalho aqui. Daí a gente volta a ouvir quem usa."
    $ advance_minutes(6)
    developer_quality "E pra testar, eu preciso saber o que esperar. Se o requisito ou a especificação ficar vago, como é que eu confiro?" id scene_3_reuniao_inicial_e70031a8
    $ registrar("saude_reg_ciclo")
    $ advance_minutes(2)

    # A ligação da primeira tarde volta como exemplo. As três fases ajudam; nenhuma é a única certa.
    if saude_telefone_ponto:
        developer_requirements "Pega a ligação de hoje. A recepcionista perdeu o cadastro inteiro. Em que hora alguém podia ter evitado isso?"
        menu (tipo="conversa"):
            "Na conversa com quem usa, antes de fazer":
                developer_requirements "Também acho. Quem passa uma tarde do lado dela vê que ela levanta o tempo todo pra atender."
            "Na especificação, escrevendo o que acontece se a pessoa parar no meio":
                developer_quality "Se isso tá escrito, eu tenho o que conferir. Se não tá, eu testo o quê?"
            "Nos testes, largando uma ficha pela metade":
                developer_quality "Eu ia pegar, sim. Só que aí o sistema já tava pronto, e alguém ia ter que refazer."
        developer_quality "Dava pra pegar em mais de um momento. Quanto mais cedo, menos coisa pra refazer."
        $ advance_minutes(2)

    # --- Pergunta interativa do jogador ---
    hide developer_quality
    show developer_management mesa thinking at reuniao_perto
    with dissolve
    menu (tipo="conversa"):
        "Você deseja perguntar algo?"
        "Qual a importância de cada fase para o sucesso do projeto?":
            $ add_friendship_point("developer_requirements", 1)
            developer_requirements "Uma depende da outra. Se a gente entende errado no começo, o erro vai passando de fase em fase, e lá na frente dá muito mais trabalho consertar." id scene_3_reuniao_inicial_3e91d59b
            show developer_quality mesa positive at reuniao_meio
            with dissolve
            developer_quality "Isso, e a equipe tá em todas. Na elicitação, por exemplo, a gente confere o roteiro de entrevista e o formulário dos stakeholders, pra ver se faltou alguma coisa." id scene_3_reuniao_inicial_43090c33
            hide developer_quality
            with dissolve
        "E se uma etapa não for bem feita, o que pode acontecer?":
            $ add_friendship_point("developer_quality", 1)
            show developer_quality mesa serious at reuniao_meio
            with dissolve
            developer_quality "Já vi projeto que pulou teste, já vi projeto que pulou documentação, e foi só problema! Por isso a gente vai ter um {i}plano de testes{/i}, e nas reuniões de sprint eu vou ficar cobrando." id scene_3_reuniao_inicial_d2fc8840
            developer_requirements "A [NOME_DEVELOPER_QUALITY] cobra mesmo! Mas cada etapa dessas tá aí por um motivo." id scene_3_reuniao_inicial_7d844e92
            hide developer_quality
            with dissolve
        "Vocês usam métodos ágeis ou tradicionais?":
            $ add_friendship_point("developer_management", 1)
            developer_management "A gente adapta. O jeito é ágil, com sprint a cada quinze dias, tá lá no {i}plano de gestão{/i}. Mas a gente documenta bem, porque tem revisão e auditoria, e os stakeholders acompanham tudo." id scene_3_reuniao_inicial_1e23a1ad
            developer_requirements "É. Mudar no meio do caminho pode, só não pode virar bagunça." id scene_3_reuniao_inicial_4bca6749
    $ advance_minutes(5)

    # --- Troca para developer_project ---
    hide developer_management
    show developer_project mesa thinking at reuniao_meio
    with dissolve
    developer_project "Posso dar um toque? Se a gente descobrir depois que desenhou o banco errado, vai ter que mexer no código também. Vamos modelar tudo no {i}DBDiagram{/i} antes de programar." id scene_3_reuniao_inicial_34dc602d
    developer_requirements "Boa, [NOME_DEVELOPER_PROJECT]! E nessas decisões técnicas todo mundo vai poder dar palpite." id scene_3_reuniao_inicial_2626452e
    hide developer_project
    $ advance_minutes(2)

    # --- Coloca developer_test + developer_coding na tela ---
    show developer_test mesa enthusiastic at reuniao_meio
    show developer_coding mesa serious at reuniao_perto
    with dissolve
    developer_test "Gente, e os testes automatizados? Quanto antes começar a rodar, melhor! Vai ser {i}Cypress{/i} e {i}Jest{/i}, e isso vai entrar no nosso {i}plano de testes{/i}." id scene_3_reuniao_inicial_f6e991d8
    developer_coding "Só um pedido: código limpo e no padrão. Alguém vai ter que revisar e mexer nele depois. O repositório no GitLab já tá organizado pra isso." id scene_3_reuniao_inicial_15297f1a
    hide developer_test
    hide developer_coding
    $ advance_minutes(3)

    # --- developer_quality + developer_security na tela ---
    show developer_quality mesa thinking at reuniao_perto
    show developer_security mesa serious at reuniao_meio
    with dissolve
    developer_quality "Às vezes a parte técnica nem é a mais difícil. Difícil é todo mundo entender a mesma coisa, né? Nisso os documentos de requisitos ajudam muito." id scene_3_reuniao_inicial_d6df8bcf
    developer_security "Segurança também não dá pra deixar pro fim. Tem que pensar nela desde o começo, e ela vai entrar na {i}especificação técnica{/i}."
    hide developer_quality
    hide developer_security
    $ advance_minutes(2)

    # --- developer_ai + developer_coding para conversa cruzada ---
    hide developer_requirements
    show developer_ai mesa concentrated at reuniao_longe
    show developer_coding mesa thinking at reuniao_perto
    with dissolve
    developer_ai "Falando nisso, alguém aqui já mexeu com {termo=deploy}deploy{/termo} automatizado? Eu queria testar umas integrações de {termo=ci}CI/CD{/termo}, tipo Jenkins ou GitLab CI, igual tá no plano do projeto." id scene_3_reuniao_inicial_d9ba0992
    developer_coding "Se for seguro e bem testado, tô dentro. Mas eu vou querer revisar cada linha desse pipeline." id scene_3_reuniao_inicial_1385015b
    hide developer_ai
    hide developer_coding
    $ advance_minutes(3)

    # Pergunta sobre como o jogador prefere aprender
    show developer_requirements enthusiastic at reuniao_de_pe
    with dissolve
    $ cam25_foco(0.34, 0.32, 1.22)
    developer_requirements "E você, como prefere aprender? Pondo a mão na massa ou acompanhando os colegas nas reuniões?" id scene_3_reuniao_inicial_f0167a70
    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você responde?"
        "Prefiro aprender fazendo, mas gosto de pedir dicas.":
            $ add_friendship_point("developer_coding", 1)
            show developer_coding mesa serious at reuniao_perto
            with dissolve
            developer_coding "Faz bem. Se travar em alguma coisa, me chama e a gente olha o código junto." id scene_3_reuniao_inicial_a3b9d649
            hide developer_coding
            with dissolve
        "Gosto de observar e anotar tudo antes de tentar.":
            $ add_friendship_point("developer_requirements", 1)
            developer_requirements "Adoro gente organizada! Nesse começo, anotar tudo ajuda muito." id scene_3_reuniao_inicial_94edb7e6
        "Posso ajudar no que for preciso!":
            $ add_friendship_point("developer_test", 1)
            show developer_test mesa confident at reuniao_meio
            with dissolve
            developer_test "Opa, vou cobrar, hein? Quando tiver teste pra rodar, eu te chamo." id scene_3_reuniao_inicial_ea30fffe
            hide developer_test
    $ advance_minutes(3)

    # Mini-evento social: developer_quality sugere um café rápido para relaxar
    show developer_quality mesa positive at reuniao_perto
    with dissolve
    developer_quality "Antes de continuar, alguém quer café?"
    "{i}Todo mundo levanta a mão antes de ela terminar a pergunta. Você levanta a sua também, por reflexo.{/i}"
    "{i}Alguém traz a garrafa térmica, e as xícaras circulam pela mesa. A reunião continua com o café servido.{/i}"
    hide developer_quality
    $ advance_minutes(4)

    # developer_security faz pergunta sobre segurança
    show developer_security mesa serious at reuniao_meio
    with dissolve
    $ cam25_foco(0.52, 0.32, 1.18)
    developer_security "Deixa eu perguntar uma coisa. Por que a gente traz a segurança já pro começo do ciclo?" id scene_3_reuniao_inicial_5b5f92eb
    menu (tipo="conversa"):
        "Como você responde?"
        "Para evitar vulnerabilidades desde o começo.":
            $ add_friendship_point("developer_security", 1)
            developer_security "Isso. Melhor acertar a regra de acesso agora do que chegar nos testes e ver um perfil abrindo o que não devia."
        "Porque consertar bug de segurança no fim sai caro.":
            $ add_friendship_point("developer_security", 1)
            developer_security "E sai mesmo. A gente gasta tempo e dinheiro pra corrigir e ainda pode perder a confiança das pessoas. Por isso, no ByeByeFumo, a criptografia e o controle de acesso já entram na arquitetura." id scene_3_reuniao_inicial_8d20ff1d
        "Nunca pensei nisso, mas quero aprender.":
            developer_security "Então já começou bem. A gente vai falar bastante disso no projeto, até revisando log e acesso, como pede a LGPD." id scene_3_reuniao_inicial_59ea5532
    $ cam25_sai(0)
    hide developer_security
    $ advance_minutes(2)

    scene bg sala_reunioes_tarde
    show polo_pauta
    with corte_de_plano

    stop music fadeout 2.0

    "{i}A reunião termina. Sobram xícaras na mesa e várias siglas para você procurar depois.{/i}" id scene_3_reuniao_inicial_9898ed3b

    hide polo_pauta
    return
