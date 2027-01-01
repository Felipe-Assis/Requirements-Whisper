# s03.rpy
# -------------------------------
# TEMPO LIVRE DA ROTA SAÚDE · SEMANA 3 (sexta, 15h às 18h30)
# -------------------------------
# docs/design/intermissoes-saude.md §2 (S3). Conversas: fios em comum.rpy.
# Mentoria: mentoria.rpy. Descansar: comum.rpy.
# A pista saude_p_autosave (observar), a amizade e o registro extra são dados
# pelo motor depois de cada label.

label im_saude_abertura_3:
    "{i}Sexta. A especificação foi revisada ontem à noite, e a tarde de hoje está mais leve.{/i}"
    if energia_cansaco():
        "{i}Ontem você saiu tarde e ainda está com sono.{/i}"
    return


label im_saude_s3_ajudar_developer_management:
    # Do caso de uso ao cartão (sem pista)
    show developer_management serious at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_MANAGEMENT] projeta o quadro do Trello na parede. A coluna 'A fazer' tem um cartão só, enorme: 'Fazer o cadastro'.{/i}"
    developer_management "A especificação ficou boa. Agora preciso transformar isso em trabalho que caiba numa semana. Me ajuda?"
    developer_management "Vamos começar pelo UC1, que é o cadastro de paciente, e pelo UC5, a escala HAD."
    show developer_management thinking
    developer_management "Pega esse cartão aqui, 'Fazer o cadastro'. Quanto tempo você acha que leva?"
    menu:
        "Arriscar: uma semana":
            developer_management "Pode ser. Ou três. Ninguém sabe, porque ninguém sabe o que tem dentro dele."
        "Dizer que não dá para saber do jeito que está":
            developer_management "Exato. Quando ninguém consegue estimar, é porque o cartão tá grande demais."
    developer_management "E como é que você dividiria?"
    "{i}Você abre o caso de uso ao lado e percebe que ele já vem dividido. Só falta passar para o quadro.{/i}"
    if "saude_p_cpf" in pistas_usadas:
        "{i}Você propõe um cartão por fluxo: o principal, do paciente com documento; o alternativo, do paciente que chega sem CPF; e a exceção, quando a conexão cai no meio do preenchimento.{/i}"
    else:
        "{i}Você propõe um cartão por fluxo: o principal, do paciente novo; o alternativo, do paciente que já veio antes e tem os dados reaproveitados; e a exceção, quando a conexão cai no meio do preenchimento.{/i}"
    show developer_management serious
    developer_management "Gostei! Cada cartão tem começo e fim, e dá pra testar cada um separado."
    if "saude_p_cpf" in pistas_usadas and sa_balcao_saida:
        developer_management "E esse do paciente sem CPF veio do dia em que você ficou no balcão, não foi? Dá pra ver, tá escrito do jeito que acontece."
    elif "saude_p_cpf" in pistas_usadas:
        developer_management "E esse do paciente sem CPF veio daquela tarde na recepção, não foi? Dá pra ver, tá escrito do jeito que acontece."
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_management "E o UC5?"
    "{i}Você separa a HAD em três cartões: aplicar as perguntas, calcular os escores de ansiedade e de depressão, e salvar uma escala incompleta para terminar depois.{/i}"
    developer_management "O cálculo separado da tela... O [NOME_DEVELOPER_PROJECT] vai gostar disso."
    "{i}Em cada cartão, você cola o critério de aceitação que já está na especificação. [NOME_DEVELOPER_MANAGEMENT] lê um por um, em voz baixa.{/i}"
    show developer_management thinking
    developer_management "Viu a diferença? Antes eu só sabia que tinha um cadastro enorme pra fazer. Com esses cartões já dá pra trabalhar."
    developer_management "Se ninguém consegue terminar um cartão numa semana, ele ainda tá grande demais. Aí eu só anotei uma preocupação e dei um nome bonito pra ela."
    $ cam25_sai()
    developer_management "Semana que vem a gente estima esses cartões com a equipe toda. Você vai ver, cada um vem com um número diferente!"
    hide developer_management
    return


label im_saude_s3_estudar_sala_reunioes:
    # Coesão e acoplamento (saude_extra_acoplamento)
    show developer_requirements thinking at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    "{i}[NOME_DEVELOPER_REQUIREMENTS] pede para ver a mensagem que [NOME_DEVELOPER_PROJECT] te mandou no dia dos casos de uso. Você mostra no celular.{/i}"
    developer_requirements "'Melhor separar a persistência de dados da lógica de negócios.' Eu concordo. Mas, sinceramente? Só sei explicar o porquê pela metade."
    $ cam25_sai()
    developer_requirements "Você estuda e depois me explica? É uma hora, e eu pago o café!"
    hide developer_requirements
    with dissolve
    "{i}Você lê sobre coesão e acoplamento. Um módulo coeso faz uma coisa só. Acoplamento baixo quer dizer que mudar um módulo não obriga a mexer nos outros.{/i}"
    "{i}Você procura um exemplo no projeto e acha: as escalas.{/i}"
    show developer_requirements neutral at sa_lugar(center_zoom)
    with dissolve
    "{i}Você explica: o cálculo da HAD soma pontos e devolve dois escores. Ele não precisa saber em que tabela a resposta está guardada.{/i}"
    "{i}Se um dia o banco mudar, o cálculo continua igual. E dá para testar o cálculo sem banco nenhum, só com as respostas.{/i}"
    show developer_requirements enthusiastic
    developer_requirements "Ah, tá! Então era isso a 'dependência circular'. Se o cálculo conhece a tabela e a tabela chama o cálculo, eu não mexo num sem quebrar o outro."
    developer_requirements "Escreve do jeito que você me explicou, com as escalas. Ficou melhor que o livro."
    hide developer_requirements
    with dissolve
    "{i}Você resume tudo no notebook, com o exemplo da HAD no meio.{/i}"
    return


label im_saude_s3_observar_ambulatorio:
    # O formulário que sumiu (pista saude_p_autosave, dada pelo motor)
    show doutora_2 neutral at clinica_enquadramento(center_zoom)
    with dissolve
    "{i}A [NOME_DOUTORA_2] te recebe na porta do consultório, na ala antiga do Instituto.{/i}"
    doutora_2 "O próximo paciente deixou você assistir, eu perguntei antes. Fica ali naquele canto e, por favor, não fala nada durante a consulta, tá?"
    hide doutora_2
    with dissolve
    "{i}Você se senta numa cadeira perto da estante. Dali dá para ver a tela de lado.{/i}"
    "{i}A consulta começa. A médica pergunta, ouve e digita rápido. Cigarros por dia, há quanto tempo, quantas tentativas de parar.{/i}"
    "{i}Ela preenche o formulário inteiro sem salvar. Você conta: quinze minutos, mais de vinte campos.{/i}"
    "{i}No teto do corredor, o roteador da ala antiga pisca. Pisca de novo. Apaga.{/i}"
    "{i}A tela recarrega sozinha. O formulário volta em branco.{/i}"
    show doutora_2 serious at clinica_enquadramento(center_zoom)
    with dissolve
    "{i}A [NOME_DOUTORA_2] fica parada por um segundo, com as mãos ainda sobre o teclado. Respira fundo.{/i}"
    doutora_2 "O senhor me desculpa, viu? O sistema perdeu tudo que a gente fez. Vou ter que perguntar de novo."
    "Paciente" "De novo, doutora? Desde o começo?"
    doutora_2 "Desde o começo... Mas agora eu vou mais rápido, prometo."
    "{i}Ela refaz as perguntas. O paciente responde mais curto, olhando o relógio. Algumas respostas mudam da primeira vez para a segunda.{/i}"
    menu (tipo="conversa"):
        "Anotar as respostas que mudaram":
            "{i}Você anota: na segunda vez, os cigarros por dia caíram de vinte para quinze. Pressa? Vergonha? O dado que fica no sistema é o da segunda vez.{/i}"
        "Anotar quanto tempo levou para refazer":
            "{i}Você cronometra: onze minutos para refazer o que tinha levado quinze. Com a sala de espera cheia.{/i}"
    "{i}Quando o paciente sai, ela fecha a porta e se encosta nela.{/i}"
    if sa_balcao_saida:
        doutora_2 "Viu? No balcão a ficha sumiu com você. Aqui some comigo, e o paciente tem que contar tudo de novo."
    else:
        doutora_2 "Viu? Era disso que eu tava falando!"
    doutora_2 "Internet cai em qualquer lugar, eu sei. Só que aqui, se cair antes de eu clicar em salvar, lá no fim, eu perco tudo!"
    "{i}No caderno, você escreve: 'Paciente A, consulta de retorno. A conexão caiu aos 15 minutos, o formulário se perdeu e foi refeito com o paciente esperando.'{/i}"
    $ cam25_foco(0.5, 0.32, 1.18)
    "{i}Ela se inclina para ler.{/i}"
    $ cam25_sai()
    doutora_2 "Isso, sem nome. Nome de paciente não sai daqui."
    hide doutora_2
    return
