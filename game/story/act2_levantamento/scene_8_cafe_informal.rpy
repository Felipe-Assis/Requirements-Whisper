label scene_8_cafe_informal:
    # No café estão Joseph, César e Lucas; o resto da equipe segue no chat.
    $ set_available("developer_management", "developer_project", "developer_quality", "developer_requirements", "developer_security")
    play music music_coffee_break_energized fadein 1.0
    scene bg empresa_cafe_tarde
    with fade

    $ advance_minutes(12)
    $ time_at_least(14, 30)
    "{i}No meio da tarde, depois da revisão dos requisitos, você percebe que parte da equipe está reunida na cafeteria do escritório.{/i}"
    with dissolve
    "{i}O aroma do café recém-passado se espalha pelo ambiente.{/i}"

    show developer_coding neutral at left_zoom
    show developer_test enthusiastic at right_zoom

    developer_coding "Ei, vem sentar com a gente! A cabeça já não tá rendendo, é hora de parar um pouco." id scene_8_cafe_informal_229ea684
    developer_test "E aproveitar pra falar de bug e de meme, né?" id scene_8_cafe_informal_83f759d2

    # Aceitou o convite: o plano fecha no balcão.
    hide developer_coding
    hide developer_test
    with dissolve
    scene bg empresa_cafe_tarde_balcao
    show developer_coding cafe neutral at cafe_lugar
    show developer_test cafe enthusiastic at cafe_lugar
    with dissolve
    $ cam25_foco(0.4, y=0.5, z=1.06, prof=500.0)
    "{i}Você se senta ao lado deles, pegando uma caneca de café. O papo começa leve e descontraído.{/i}"

    menu (tipo="conversa", coluna=(1052, 760)):
        "Sobre o que você quer conversar?"
        "Pergunto sobre experiências em projetos anteriores.":
            $ add_friendship_point("developer_coding", 1)
            show developer_coding cafe serious at cafe_lugar
            developer_coding "Já trabalhei em projeto grande, e cada time é de um jeito. O que dá pra fazer é aprender com o erro dos outros. E com os nossos, claro." id scene_8_cafe_informal_449cebc9
            show developer_test cafe enthusiastic at cafe_lugar
            developer_test "Eu entrei nessa porque desde pequeno eu adorava resolver problema. Até hoje, bug pra mim é diversão!" id scene_8_cafe_informal_a980f3c7
        "Falo sobre tecnologia nova ou tendências.":
            $ add_friendship_point("developer_test", 1)
            show developer_test cafe confident at cafe_lugar
            developer_test "Já viu aquele framework novo de teste automatizado? Viciei! O deploy fica muito mais seguro." id scene_8_cafe_informal_f566d03e
            show developer_coding cafe thinking at cafe_lugar
            developer_coding "Eu desconfio um pouco de novidade... Mas admito: quando a escolha é boa, lá na frente faz diferença." id scene_8_cafe_informal_b07a9850
        "Prefiro perguntar sobre hobbies e vida fora do trabalho.":
            $ add_friendship_point("developer_test", 1)
            $ add_friendship_point("developer_coding", 1)
            show developer_coding cafe neutral at cafe_lugar
            developer_coding "Eu gosto de cozinhar, acredita? Depois de um dia de deploy tenso, não tem nada melhor que um risoto." id scene_8_cafe_informal_42b8c4eb
            show developer_test cafe confident at cafe_lugar
            developer_test "Eu corro todo dia. Às vezes eu travo num problema, saio pra correr e volto com a resposta!" id scene_8_cafe_informal_e6711942
        "Peço dicas de como não se perder com tantas tarefas.":
            $ add_friendship_point("developer_coding", 1)
            show developer_coding cafe thinking at cafe_lugar
            developer_coding "Checklist. Eu tenho checklist até pra lembrar de tomar café. E tento fechar o que comecei antes de abrir coisa nova." id scene_8_cafe_informal_807143c1
            show developer_test cafe enthusiastic at cafe_lugar
            developer_test "Eu ponho umas metas pequenas no dia, tipo: hoje eu resolvo pelo menos um bug cabeludo!" id scene_8_cafe_informal_eecaa9f7
        "Conto da escala de louça que virou suporte de lista de compras.":
            $ add_friendship_point("developer_test", 1)
            "{i}Você conta da escala que fez para a república. Em casa, ninguém usa. A lista de compras está por cima dela na geladeira. Os dois riem.{/i}"
            show developer_test cafe enthusiastic at cafe_lugar
            developer_test "Eu já rodei a limpeza na base errada! Passei o resto da tarde restaurando o backup."
            show developer_coding cafe neutral at cafe_lugar
            developer_coding "Depois a gente ri. Mas deploy na sexta à noite, nunca. Nunca!" id scene_8_cafe_informal_2a78faad

    $ advance_minutes(10)
    with dissolve
    "{i}Um caso puxa outro. Entre uma risada e outra, vocês vão contando como descobriram os bugs e o que fizeram para corrigir cada um.{/i}" id scene_8_cafe_informal_b9f6cd68

    # Segunda rodada de diálogo - o grupo propõe perguntas ao jogador
    show developer_test cafe thinking at cafe_lugar
    developer_test "Aliás, você prefere revisar seu código por conta própria ou já passa pra outra pessoa dar uma olhada?" id scene_8_cafe_informal_5b3bcb7f

    menu (tipo="conversa", coluna=(1052, 760)):
        "Como você responde?"
        "Gosto de revisar o código dos outros e receber revisão também.":
            $ add_friendship_point("developer_coding", 1)
            show developer_coding cafe neutral at cafe_lugar
            developer_coding "Boa. Quem pega o código pela primeira vez às vezes acha o erro que eu já nem vejo."
        "Prefiro revisar meu próprio código, me faz aprender com os próprios erros.":
            $ add_friendship_point("developer_test", 1)
            show developer_test cafe confident at cafe_lugar
            developer_test "Ajuda, sim. Aí passa pra alguém: a pessoa vai olhar num lugar que você nem pensou."
        "O ideal é combinar os dois, né?":
            $ add_friendship_point("developer_test", 1)
            $ add_friendship_point("developer_coding", 1)
            show developer_coding cafe neutral at cafe_lugar
            developer_coding "É. Eu dou uma olhada primeiro, depois peço pra alguém pegar do zero." id scene_8_cafe_informal_f73959c0

    $ advance_minutes(6)
    with dissolve

    # Intervenção surpresa
    "{i}[NOME_DEVELOPER_AI] entra na copa para encher a garrafa e pega o fim da conversa.{/i}"
    show developer_ai cafe positive at cafe_lugar behind developer_coding
    with dissolve
    developer_ai "E aí, alguém topa um hackathon no fim de semana? Só não vale perder pro time de QA de novo, hein!"
    "{i}[NOME_DEVELOPER_CODING] promete pensar. [NOME_DEVELOPER_AI] ri e volta para a sala.{/i}"
    hide developer_ai with dissolve

    "{i}Na hora de voltar para a sala, [NOME_DEVELOPER_CODING] já está na porta. [NOME_DEVELOPER_TEST] ainda tenta tirar da garrafa café suficiente para encher o fundo da xícara.{/i}" id scene_8_cafe_informal_eccab58c

    hide developer_test
    hide developer_coding

    $ cam25_sai(0)
    play music music_office_relaxed fadein 1.5
    scene bg escritorio_interior_tarde_ocupado
    with dissolve
    $ advance_minutes(7)
    "{i}O café ajudou a acordar. Você volta à mesa com algumas ideias para testar e já sabe a quem pedir uma segunda opinião se alguma delas der errado.{/i}"

    return
