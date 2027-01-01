# s01.rpy
# -------------------------------
# TEMPO LIVRE DA ROTA SAÚDE · SEMANA 1 (primeiro dia, 16h às 18h, tutorial)
# -------------------------------
# docs/design/intermissoes-saude.md §2 (S1). Conversas: fios em comum.rpy.
# Descansar: comum.rpy. Sem ajudar, sem observar, sem pistas nesta semana.
# Recompensas (registro extra, energia, amizade) são aplicadas pelo motor.

label im_saude_abertura_1:
    show developer_requirements positive at sa_lugar(center_zoom)
    with dissolve
    developer_requirements "Hoje ninguém vai te passar tarefa até as seis. Primeiro dia é pra conhecer a casa."
    developer_requirements "Esse é o mapa da cidade. Por enquanto, o que interessa é o nosso canto do campus. Em cada lugar aparece quem tá lá e o que dá pra fazer."
    show developer_requirements thinking
    developer_requirements "Tudo gasta tempo: conversar leva meia hora, estudar leva uma hora, e andar até a praça também conta. Não vai caber tudo, e tudo bem, o resto fica pra outro dia."
    developer_requirements "No mapa, a energia aparece ao lado do relógio. Quando você ajuda alguém, gasta um pouco. Pra recuperar, é só descansar."
    show developer_requirements neutral
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_requirements "Às vezes você vai reparar num detalhe que vira pista e ajuda numa decisão lá na frente."
    show developer_requirements positive
    $ cam25_sai()
    developer_requirements "E o mais importante: nada aqui é obrigatório pra aprender. O que o projeto precisar, a gente faz junto no expediente. Esse tempo é seu."
    hide developer_requirements
    return


label im_saude_s1_estudar_sala_reunioes:
    # Glossário do projeto (saude_extra_glossario)
    show developer_management thinking at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    "{i}Na sala de reuniões, [NOME_DEVELOPER_MANAGEMENT] abre o wiki da equipe no projetor.{/i}"
    $ cam25_sai(3.5)
    developer_management "Quer saber por onde começar? Começa por aqui, pela página 'Glossário'."
    "{i}A página tem três termos: '{termo=sprint:developer_management}sprint{/termo}', 'deploy' e '{termo=homologacao:developer_management}homologação{/termo}'. A última edição foi há dois anos.{/i}"
    show developer_management serious
    developer_management "Pois é, ninguém mexe nela. E toda semana tem alguém usando a mesma palavra com outro sentido."
    "{i}Você abre o plano do projeto ao lado e marca as palavras que ainda não sabe explicar: {termo=carga_tabagica:developer_management}carga tabágica{/termo}, escala HAD, retorno, histórico de saúde.{/i}"
    developer_management "Carga tabágica é a conta que as médicas fazem: maços por dia vezes anos fumando. Vinte cigarros por dia, durante dez anos, dá dez maços-ano."
    developer_management "E 'retorno', pra elas, é a consulta de acompanhamento. Pro [NOME_DEVELOPER_CODING], já foi o valor que uma função devolve. Imagina a confusão numa reunião!"
    "{i}Você escreve cada termo com uma frase curta e um exemplo. Onde não tem certeza, deixa a pergunta anotada para a entrevista.{/i}"
    show developer_management thinking
    developer_management "Gostei que você deixou as perguntas em aberto. Assim a gente vê também o que ainda não sabe."
    developer_management "Se você mantiver isso em dia, vira a página mais lida do wiki."
    hide developer_management
    with dissolve
    "{i}Você copia o glossário para o seu notebook, para levar na semana que vem.{/i}"
    return
