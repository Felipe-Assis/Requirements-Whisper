label scene_3_reuniao_inicial:
    # A equipe toda está na sala de reuniões.
    $ set_available()
    scene bg sala_reunioes_tarde
    show polo_pauta
    with dissolve

    play music music_office_concentrated_1 fadein 2.0

    $ advance_minutes(15)
    "{i}Mais tarde, a equipe se reúne em volta de uma mesa para a reunião inicial do projeto.{/i}" id scene_3_reuniao_inicial_32918e0b
    # A equipe em volta da mesa e, em seguida, o lugar do jogador: Emily conduz de pé,
    # ao fundo, e os colegas sentam em duas distâncias.
    scene bg sala_reunioes_tarde_equipe
    with corte_de_plano
    "{i}O clima é leve, todos estão curiosos sobre como será trabalhar juntos.{/i}" id scene_3_reuniao_inicial_66d4badd
    $ advance_minutes(5)

    # 1º bloco: developer_requirements + developer_ai
    scene bg sala_reunioes_mesa_tarde
    show developer_requirements enthusiastic at reuniao_de_pe
    show developer_ai mesa positive at reuniao_perto
    with corte_com_gente
    developer_requirements "Agora que estamos completos, gostaria de explicar o ciclo de desenvolvimento que vamos seguir neste projeto."
    developer_requirements "Já ouviram falar do ciclo de vida do desenvolvimento de software? É fundamental para mantermos tudo organizado e eficiente."
    developer_ai "Eu sempre digo: entender o ciclo faz toda diferença para inovar sem perder o controle!"
    $ advance_minutes(4)

    hide developer_ai
    show developer_quality mesa positive at reuniao_perto
    with dissolve
    $ cam25_foco(0.33, 0.32, 1.16)
    developer_requirements "Quer ver como a gente organiza o trabalho aqui?"
    developer_requirements "{b}1. Elicitação de requisitos{/b}: a gente ouve os usuários e os outros stakeholders. Do que eles precisam?" id scene_3_reuniao_inicial_9e625177
    developer_requirements "{b}2. Especificação e documentação{/b}: a gente põe isso no papel de um jeito que todos entendam." id scene_3_reuniao_inicial_f15a2d92
    developer_requirements "{b}3. Design e arquitetura{/b}: aqui a gente decide como vai construir o sistema." id scene_3_reuniao_inicial_ef183a0f
    developer_requirements "{b}4. Codificação{/b}: aí a equipe escreve o código que faz isso funcionar." id scene_3_reuniao_inicial_272648d5
    $ cam25_foco(0.78, 0.32, 1.16, t=2.5)
    developer_requirements "{b}5. Testes e validação{/b}: a gente confere se tudo funciona e se é seguro." id scene_3_reuniao_inicial_4282e55c
    developer_requirements "{b}6. Implantação{/b}: a gente põe o sistema no ar e acompanha o uso." id scene_3_reuniao_inicial_cba6863a
    $ registrar("saude_reg_ciclo")
    $ cam25_sai()
    $ advance_minutes(6)
    developer_quality "E pra testar, eu preciso saber o que esperar. Se o requisito ou a especificação ficar vago, como é que eu confiro?" id scene_3_reuniao_inicial_e70031a8
    $ advance_minutes(2)

    # --- Pergunta interativa do jogador ---
    hide developer_quality
    show developer_management mesa thinking at reuniao_perto
    with dissolve
    menu (tipo="conversa"):
        "Você deseja perguntar algo?"
        "Qual a importância de cada fase para o sucesso do projeto?":
            $ add_friendship_point("developer_requirements", 1)
            developer_requirements "Ótima pergunta! Cada fase tem seu papel para evitar erros e retrabalhos. Quanto mais clareza no início, menos dor de cabeça depois."
            show developer_quality mesa positive at reuniao_meio
            with dissolve
            developer_quality "Isso. A equipe participa de todas as etapas. Na elicitação, por exemplo, a gente confere o roteiro de entrevistas e o formulário dos stakeholders pra ver se faltou alguma coisa." id scene_3_reuniao_inicial_43090c33
            hide developer_quality
        "E se uma etapa não for bem feita, o que pode acontecer?":
            $ add_friendship_point("developer_quality", 1)
            show developer_quality mesa serious at reuniao_meio
            with dissolve
            developer_quality "Já vi projetos em que ignoraram testes ou documentação... Foi só problema! O segredo é não pular etapas, como ficou claro no nosso {i}plano de testes{/i} e nas reuniões de sprint."
            developer_requirements "Perfeito, [NOME_DEVELOPER_QUALITY]! Tudo no ciclo tem um motivo."
            hide developer_quality
        "Vocês usam métodos ágeis ou tradicionais?":
            $ add_friendship_point("developer_management", 1)
            developer_management "Costumamos adaptar. Seguimos princípios ágeis, mas documentamos bem para facilitar revisões e auditorias. Nosso {i}plano de gestão{/i} prevê sprints quinzenais e muita transparência com os stakeholders."
            developer_requirements "Exatamente. A ideia é ser flexível, mas organizado."
    $ advance_minutes(5)

    # --- Troca para developer_project ---
    hide developer_management
    show developer_project mesa thinking at reuniao_meio
    with dissolve
    developer_project "Posso dar um toque? Banco de dados bem planejado faz diferença desde o começo. Design ruim agora gera retrabalho depois. Aliás, a gente vai modelar o banco no {i}DBDiagram{/i} antes de codificar."
    developer_requirements "Boa, [NOME_DEVELOPER_PROJECT]! Todo mundo vai poder contribuir nas decisões técnicas."
    hide developer_project
    $ advance_minutes(2)

    # --- Coloca developer_test + developer_coding na tela ---
    show developer_test mesa enthusiastic at reuniao_meio
    show developer_coding mesa serious at reuniao_perto
    with dissolve
    developer_test "E não se esqueçam dos testes automatizados! Quanto antes a gente rodar testes, melhor. Vamos usar {i}Cypress{/i} e {i}Jest{/i} como no nosso {i}plano de testes{/i}."
    developer_coding "Quero só reforçar: código limpo e padronizado facilita tudo, inclusive para quem for revisar ou manter depois. O repositório do projeto no GitLab já está organizado pra isso."
    hide developer_test
    hide developer_coding
    $ advance_minutes(3)

    # --- developer_quality + developer_security na tela ---
    show developer_quality mesa thinking at reuniao_perto
    show developer_security mesa serious at reuniao_meio
    with dissolve
    developer_quality "Às vezes, a maior dificuldade nem é técnica... É alinhar o entendimento entre todo mundo! Nossos documentos de requisitos ajudam muito nisso."
    developer_security "E lembrar que segurança não é só um detalhe no final, tem que ser pensada desde o início — já está na {i}especificação técnica{/i}."
    hide developer_quality
    hide developer_security
    $ advance_minutes(2)

    # --- developer_ai + developer_coding para conversa cruzada ---
    hide developer_requirements
    show developer_ai mesa concentrated at reuniao_longe
    show developer_coding mesa thinking at reuniao_perto
    with dissolve
    developer_ai "Falando nisso, alguém já trabalhou com deploy automatizado? Queria testar umas integrações CI/CD tipo no Jenkins ou GitLab CI, igual vimos no plano do projeto."
    developer_coding "Se for seguro e bem testado, estou dentro! Mas quero revisar cada linha do pipeline, hein."
    hide developer_ai
    hide developer_coding
    $ advance_minutes(3)

    # Pergunta sobre como o jogador prefere aprender
    show developer_requirements enthusiastic at reuniao_de_pe
    with dissolve
    $ cam25_foco(0.34, 0.32, 1.22)
    developer_requirements "E você, [player_name], como prefere aprender? Mais mão na massa ou acompanhando os colegas nas reuniões?"
    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você responde?"
        "Prefiro aprender fazendo, mas gosto de pedir dicas.":
            $ add_friendship_point("developer_coding", 1)
            show developer_coding mesa serious at reuniao_perto
            with dissolve
            developer_coding "Ótimo, sempre que quiser, pode me chamar para revisar o código juntos."
            hide developer_coding
        "Gosto de observar e anotar tudo antes de tentar.":
            $ add_friendship_point("developer_requirements", 1)
            developer_requirements "Adoro pessoas organizadas! No início, anotar tudo faz diferença." id scene_3_reuniao_inicial_94edb7e6
        "Posso ajudar no que for preciso!":
            $ add_friendship_point("developer_test", 1)
            show developer_test mesa confident at reuniao_meio
            with dissolve
            developer_test "Gostei da atitude! Aqui a gente aprende junto, errando e acertando."
            hide developer_test
    $ advance_minutes(3)

    # Mini-evento social: developer_quality sugere um café rápido para relaxar
    show developer_quality mesa positive at reuniao_perto
    with dissolve
    developer_quality "Antes de continuarmos, que tal um café? Troca de ideia descontraída faz bem para o time."
    "{i}O grupo ri e concorda, criando clima acolhedor. Você se sente cada vez mais parte da equipe.{/i}"
    "{i}Alguém traz a garrafa térmica, e as xícaras circulam pela mesa. A reunião continua com o café servido.{/i}"
    hide developer_quality
    $ advance_minutes(4)

    # developer_security faz pergunta sobre segurança
    show developer_security mesa serious at reuniao_meio
    with dissolve
    $ cam25_foco(0.52, 0.32, 1.18)
    developer_security "Alguém lembra o motivo de envolver segurança desde o início do ciclo?"
    menu (tipo="conversa"):
        "Como você responde?"
        "Para evitar vulnerabilidades desde o começo.":
            $ add_friendship_point("developer_security", 1)
            developer_security "Perfeito. Prevenção é sempre melhor que remediar depois. É como dizemos no projeto: 'Corrigir bug de segurança no início custa centavos, no fim custa caro!'"
        "Porque consertar bug de segurança no fim sai caro.":
            $ add_friendship_point("developer_security", 1)
            developer_security "Exatamente, [player_name]! Custa tempo, dinheiro e reputação. Por isso no ByeByeFumo já planejamos criptografia e controle de acesso desde a arquitetura."
        "Nunca pensei nisso, mas quero aprender.":
            developer_security "Ótimo! Já começamos bem, então. Vamos falar bastante sobre segurança durante o projeto, inclusive revisando logs e acessos, como pede a LGPD."
    $ cam25_sai(0)
    hide developer_security
    $ advance_minutes(2)

    scene bg sala_reunioes_tarde
    show polo_pauta
    with corte_de_plano

    stop music fadeout 2.0

    "{i}Com isso, a reunião inicial chega ao fim. Você já começa a se sentir parte do time e percebe o quanto pode aprender neste ambiente colaborativo.{/i}" id scene_3_reuniao_inicial_9898ed3b

    hide polo_pauta
    return
