# co_07_cafe.rpy
# Semana 2, sexta, 15h30 às 16h15. Café com Jorge e Kauã: reescrever ou conviver?
# Planta a ideia de estrangulamento (figueira mata-pau) sem o nome técnico.
# Só menus sociais. Fonte: docs/rotas/corporativo.md, co_07.

label co_07_cafe:
    $ set_available("co_mentora", "co_qualidade", "co_supervisora", "co_solicitante")
    $ set_time(15, 30)

    play music music_coffee_break_energized fadein 1.0
    scene bg copa_torre_tarde
    with fade

    $ corp_foco(0.58, 1.12, t=4.0, y=0.42, desfoque=0)
    "{i}Sexta-feira, 15h30. O café do andar tem cheiro de pão de queijo e uma máquina de expresso que só funciona com tapa.{/i}"

    show co_dev neutral at corp_pos(600, 0.50)
    show co_legado neutral at corp_pos(1090, 0.62)
    with dissolve
    $ cam25_sai()

    co_dev "Olha isso aqui que eu achei hoje, lendo o código do fechamento!"
    $ cam25_corta()
    scene bg copa_torre_maquina
    show co_legado neutral at corp_pos(1160, 0.60)
    show co_dev celular at corp_pos(560, 0.76)
    with corp_corte
    $ corp_foco("co_dev", 1.20, t=1.0)
    "{i}[NOME_CO_DEV] vira o celular. Na tela, um trecho de código antigo com um comentário em letras maiúsculas: \"NAO MEXER - JT 2010\".{/i}"
    co_dev "JT, de [NOME_CO_LEGADO] Takeda! Tô certo ou tô certo?"
    show co_legado thinking at corp_pos(1160, 0.60)
    $ corp_foco("co_legado", 1.14)
    co_legado "Culpado. Foi numa sexta à noite, em 2010. O cálculo do prazo do SLA pula feriado, e os feriados estão escritos à mão no código."
    co_legado "Toda virada de ano alguém vai lá e acrescenta uma linha. Trocar por uma tabela, ninguém nunca teve coragem."
    $ corp_foco("co_dev", 1.12)
    co_dev "Catorze anos de feriado, linha por linha! Isso já é sítio arqueológico."

    $ cam25_sai()
    menu (tipo="conversa"):
        "Sobre o que você puxa assunto?"

        "[NOME_CO_LEGADO], como era programar em 2008?":
            $ add_friendship_point("co_legado", 1)
            show co_legado neutral at corp_pos(1160, 0.60)
            $ corp_foco("co_legado", 1.12)
            co_legado "Era Java 6, servidor no subsolo e deploy de madrugada, copiando arquivo na mão."
            co_legado "E teste era ligar para a central e perguntar se a tela tinha aberto. Se a Neusa dissesse que sim, estava aprovado."
            $ cam25_sai()

        "[NOME_CO_DEV], por que você escolheu trabalhar com legado?":
            $ add_friendship_point("co_dev", 1)
            show co_dev thinking at corp_pos(560, 0.76)
            $ corp_foco("co_dev", 1.18, t=2.0, desfoque=4.0)
            co_dev "Sinceridade? Eu precisava do emprego."
            show co_dev neutral at corp_pos(560, 0.76)
            co_dev "Depois eu fui ficando, porque descobri que gosto de mistério. Cada rotina estranha daqui parece episódio de série policial."
            $ cam25_sai()

        "Qual o código mais estranho que vocês já viram aqui?":
            $ add_friendship_point("co_legado", 1)
            show co_legado thinking at corp_pos(1160, 0.60)
            $ corp_foco("co_legado", 1.12)
            co_legado "Olha, eu costumo exigir um crachá definitivo para contar essa. Mas você pediu código estranho e eu não tenho outro melhor."
            co_legado "É o da Tia Neide. Puxa uma cadeira. Em 2009, o servidor do SGC caía todo santo dia, às três da tarde em ponto."
            co_legado "Alguém escreveu um código que salvava tudo às 14h55, por precaução. Funcionou, mas ninguém sabia por que o servidor caía."
            co_legado "A gente levou três semanas para descobrir. A dona Neide, da limpeza, desligava o ar-condicionado da sala às três, para economizar luz."
            co_legado "Aí o servidor esquentava e desmaiava. A gente fez um cartaz, ela virou a nossa maior aliada, e o servidor ganhou o nome dela."
            $ cam25_sai()
            co_dev "E o código das 14h55?"
            co_legado "Ainda está lá. Isso aí tem história."

    $ advance_minutes(15)
    show co_dev neutral at corp_pos(560, 0.76)
    $ corp_foco("co_dev", 1.12)
    co_dev "Mas falando sério, um dia o SGC vai ter que morrer. Não dá pra depender de comentário \"não mexer\" a vida inteira!"
    show co_legado neutral at corp_pos(1160, 0.60)
    $ corp_foco("co_legado", 1.10)
    co_legado "Sistema grande não morre de uma vez, [NOME_CO_DEV]. Vai sendo substituído aos pedaços."
    $ corp_foco("co_legado", 1.20, t=3.0, desfoque=4.0)
    co_legado "Já viu uma figueira mata-pau? Ela nasce em cima de uma árvore velha e vai descendo raiz em volta dela."
    co_legado "Passam os anos, a árvore velha some lá dentro e a figueira fica de pé sozinha. E ninguém precisou derrubar nada num dia só."
    $ corp_foco("co_dev", 1.12)
    show co_dev thinking at corp_pos(560, 0.76)
    co_dev "Tipo pôr só a consulta no Compasso primeiro, e a central continua no SGC enquanto isso?"
    co_legado "Isso. E a central atendendo o tempo todo, que essa ninguém aqui pode parar."
    $ cam25_sai()

    menu (tipo="conversa"):
        "Na discussão sobre reescrever, você..."

        "[NOME_CO_DEV], o que você trocaria primeiro, se pudesse?":
            $ add_friendship_point("co_dev", 1)
            show co_dev neutral at corp_pos(560, 0.76)
            co_dev "A consulta do chamado, fácil. Olha quanta gente precisa consultar e não consegue descobrir quase nada pelo SGC."
            co_dev "Se ela funcionar fora do SGC, despenca aquele monte de \"e meu chamado?\" que a [NOME_CO_SUPERVISORA] recebe. Bora!"

        "[NOME_CO_LEGADO], o que você nunca deixaria mudar sem teste?":
            $ add_friendship_point("co_legado", 1)
            show co_legado serious at corp_pos(1160, 0.60)
            co_legado "O fechamento de chamado e a rotina das 72 h. Os dois mexem em número que vai para a diretoria."
            co_legado "Se alguém mexe sem teste, o relatório do mês seguinte sai errado, e ninguém percebe até ser tarde."

        "Prefiro ouvir mais antes de opinar.":
            show co_legado neutral at corp_pos(1160, 0.60)
            co_legado "Muito prudente."
            co_dev "Prudente até demais! Mas tudo bem, até o fim do estágio a gente te convence."

    call co_07_tapa from _jc_co_07_tapa
    $ set_time(16, 15)
    $ cam25_corta()
    scene bg copa_torre_tarde
    show co_legado neutral at corp_pos(1000, 0.58)
    show co_dev neutral at corp_pos(620, 0.42)
    $ corp_foco(0.42, 1.14, t=0)
    with corp_corte
    $ cam25_sai(3.0)
    if jc_feitos.get("tapa"):
        "{i}O expresso sai de primeira, seguindo o bilhete. Os três voltam para as mesas.{/i}"
    else:
        "{i}O expresso finalmente sai, depois do terceiro tapa. Os três voltam para as mesas.{/i}"
    co_dev "Vou pedir pra tombarem aquele comentário. Patrimônio histórico do Grupo Vértice!"
    co_legado "Se tombarem, eu exijo placa."

    hide co_dev
    hide co_legado
    with dissolve

    return

# Convite para o jogo "O tapa certo" (scripts/mechanics/jogo_tapa.rpy).
label co_07_tapa:
    hide co_legado
    hide co_dev
    with dissolve
    show co_legado thinking at corp_pos(1160, 0.60)
    show co_dev anota at corp_pos(560, 0.76)
    with dissolve
    $ cam25_sai()
    "{i}[NOME_CO_DEV] aperta o botão do expresso. A máquina não dá nem boa tarde.{/i}"
    $ corp_foco("co_legado", 1.12)
    co_legado "Ela só acorda no tapa. Mas tem que ser o tapa certo, na hora certa. Está tudo aqui, na minha mão."
    $ corp_foco("co_dev", 1.16)
    co_dev "E quando você tá de férias, a gente fica sem café! Bora escrever isso?"
    $ cam25_sai()
    menu (tipo="conversa"):
        "Descobrir os tapas da máquina e deixar um bilhete":
            hide co_dev
            hide co_legado
            with dissolve
            call jc_tapa_jogo from _jc_co_07_tapa_jogo
            scene bg copa_torre_maquina
            show co_legado neutral at corp_pos(1160, 0.60)
            show co_dev anota at corp_pos(560, 0.76)
            with dissolve
            $ corp_foco("co_dev", 1.14)
            co_dev "Pronto, colado! Agora ela tem documentação, coisa que muita rotina do SGC não tem."
            $ corp_foco("co_legado", 1.14)
            co_legado "Catorze anos, e cabia num papelzinho."
            $ cam25_sai()
        "Deixar os tapas com [NOME_CO_LEGADO]":
            co_legado "Deixa que eu converso com ela."
            "{i}[NOME_CO_LEGADO] dá dois tapas na lateral da máquina. Falta um.{/i}"
    return
