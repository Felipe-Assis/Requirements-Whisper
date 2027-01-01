label scene_7_avaliacao_requisitos:
    $ rw_audio_direct("social")
#     $ disponivel_developer_ai = True
#     $ disponivel_developer_coding = True
#     $ disponivel_developer_management = True
    $ disponivel_developer_requirements = False
#     $ disponivel_developer_project = True
    $ disponivel_developer_quality = False
#     $ disponivel_developer_security = True
#     $ disponivel_developer_test = True
    play music music_office_focused fadein 1.0
    scene bg escritorio_interior_tarde_ocupado
    with fade

    $ advance_minutes(15)
    "{i}De volta ao escritório, você encontra [NOME_DEVELOPER_REQUIREMENTS] revisando anotações na tela do computador.{/i}"

    # Por cima da bancada: Emily sentada no computador, Daiana de pé do outro lado.
    scene bg escritorio_tarde_bancada
    show developer_requirements mesa thinking at sa_lugar(left_zoom)
    show developer_quality positive at sa_lugar(right_zoom)
    with corte_de_plano

    developer_requirements "Oi, chegou! Senta aqui, vamos ver com calma o que saiu da entrevista."
    developer_quality "Trouxe café pra todo mundo? (sorri) Porque revisar isso tudo vai dar trabalho!" id scene_7_avaliacao_requisitos_8238bb80
    $ advance_minutes(2)

    "{i}Você abre seu notebook e compartilha o resumo dos requisitos coletados.{/i}" id scene_7_avaliacao_requisitos_7812fad8
    show developer_requirements mesa neutral
    # A avaliação lê as duas decisões da scene_6 (primeira tentativa).
    if decisao_adequada("saude_d6_abertura") and decisao_adequada("saude_d6_ambiguidade"):
        developer_requirements "Você começou pedindo um caso concreto, e quando ela falou \"prático\" você quis saber o que era isso. Foi daí que veio o melhor da entrevista."
    elif decisao_adequada("saude_d6_abertura"):
        developer_requirements "Foi ótimo você ter pedido um exemplo logo de cara. Quando ela falou em cadastro \"prático\", precisei te dar uma dica, mas olha quanta coisa já dá pra conferir."
    elif decisao_adequada("saude_d6_ambiguidade"):
        developer_requirements "O \"prático\" você destrinchou muito bem. Pra abrir a conversa, precisou de uma ajuda, mas o caso do plantão acabou aparecendo e rendeu muito."
    elif "saude_d6_abertura" in aprendizagem:
        developer_requirements "Nas duas perguntas principais você precisou de ajuda, e tudo bem, as respostas vieram. Na próxima entrevista, tenta já começar pedindo um caso que aconteceu."
    else:
        developer_requirements "Olha, gostei do seu jeito de perguntar! Você foi fundo no que atrapalha as duas e anotou muito detalhe importante."
    $ advance_minutes(3)

    developer_quality "E ainda anotou as sugestões delas, que ótimo! Mas posso sugerir uma coisa?"

    menu (tipo="conversa"):
        "Como você reage à sugestão de feedback?"
        "Claro, quero sempre melhorar!":
            $ add_friendship_point("developer_quality", 1)
            developer_quality "Se alguém disser que a tela tem que ser \"rápida\" ou \"fácil\", pergunta o que a pessoa precisa fazer nela. Dá pra começar por aí."
        "Acho que fiz o possível, mas aceito críticas.":
            developer_requirements "Ninguém levanta tudo de primeira, pode ficar em paz. Na próxima conversa a gente confirma o que faltou."
        "Só se for algo rápido, o dia foi longo...":
            developer_quality "Uma só, então. Quando alguém disser que o sistema tem que ser rápido, pergunta quanto tempo dá pra esperar."
    $ advance_minutes(2)

    # O treino é em pé, junto do quadro.
    scene bg escritorio_tarde_quadro
    show developer_requirements enthusiastic at sa_lugar(left_zoom)
    show developer_quality positive at sa_lugar(right_zoom)
    with corte_com_gente
    $ cam25_foco(0.26, 0.34, 1.14)
    developer_requirements "Antes de documentar, a gente tem que separar o que é requisito funcional, o que é não funcional e o que é só opinião ou desejo."
    developer_requirements "Separei três itens. Dois saíram da entrevista. O do tempo é meta nossa, e eu ainda vou conferir com as doutoras. Você me diz o que é cada um."
    $ cam25_foco(0.78, 0.34, 1.14)
    developer_quality "Funcional é o que o sistema faz. Não funcional é como ele se comporta: se é rápido, se é seguro, se é fácil de usar. E desejo é quando a pessoa prefere assim, mas não tem uma necessidade clara por trás."
    $ cam25_sai()
    $ advance_minutes(2)

    $ rw_audio_direct("foco")
    # ITEM 1: funcional
    "Item 1: \"Calcular a carga tabágica a partir dos cigarros por dia e dos anos de fumo.\""
    menu (tipo="trabalho", questao="saude_d7_carga_tabagica"):
        "1 de 3 · Como você classifica esse item?"
        "Requisito não funcional.":
            $ decisao("saude_d7_carga_tabagica", False)
            show developer_requirements thinking at sa_lugar(left_zoom)
            developer_requirements "Não funcional fala de como o sistema se comporta, tipo rapidez ou segurança. Aqui é uma coisa que ele faz: entra o consumo, sai a carga tabágica."
        "Requisito funcional." (ajuda=True, orientacao=_("Calcular a carga tabágica descreve uma ação do sistema: receber os dados de consumo e produzir um resultado. Por isso é funcional e pode ser testado executando o cálculo.")):
            $ decisao("saude_d7_carga_tabagica", True)
            show developer_requirements positive at sa_lugar(left_zoom)
            developer_requirements "Isso! É uma coisa que o sistema faz: recebe os dados e devolve um resultado. Dá até pra escrever um teste com números."
        "Desejo da médica.":
            $ decisao("saude_d7_carga_tabagica", False)
            show developer_requirements thinking at sa_lugar(left_zoom)
            developer_requirements "A [NOME_DOUTORA_1] pediu isso por um motivo bem concreto: hoje essa conta é feita na mão. Se tem uma necessidade clara por trás, já é mais que desejo."

    if not decisao_adequada("saude_d7_carga_tabagica"):
        menu (tipo="trabalho", questao="saude_d7_carga_tabagica"):
            "Reveja a classificação:"
            "É funcional: descreve uma ação do sistema, com entrada e resultado." (ajuda=True, orientacao=_("Calcular a carga tabágica descreve uma ação do sistema: receber os dados de consumo e produzir um resultado. Por isso é funcional e pode ser testado executando o cálculo.")):
                developer_requirements "Isso mesmo. Próximo!"

    # O trecho do documento abre no centro: Emily dá um passo para junto do quadro.
    show developer_requirements neutral at sa_lugar(left_zoom, 420)
    call vn_reacao_saude from _vn_saude_classificacao

    # ITEM 2: não funcional. Só Daiana fica no quadro enquanto a folha está aberta.
    hide developer_requirements
    show screen leitura_papel(_("Item 2"), _("Abrir o prontuário em menos de 2 segundos, mesmo com 100 pessoas usando o sistema."))
    with dissolve
    "Item 2: \"Abrir o prontuário em menos de 2 segundos, mesmo com 100 pessoas usando o sistema.\""
    menu (tipo="trabalho", questao="saude_d7_desempenho", coluna=LEITURA_OPCOES):
        "2 de 3 · Como você classifica esse item?"
        "Não funcional: diz em quanto tempo abre." (ajuda=True, orientacao=_("O limite de tempo descreve a qualidade da execução, não uma função nova. É não funcional; para conferir, é preciso medir o tempo no cenário de uso especificado.")):
            $ decisao("saude_d7_desempenho", True)
            show developer_quality positive at sa_lugar(right_zoom)
            developer_quality "Certo! Dá pra medir o desempenho. A gente sabe quantas pessoas vão usar o sistema juntas e quanto tempo o prontuário pode levar pra abrir."
        "Funcional: o sistema abre o prontuário.":
            $ decisao("saude_d7_desempenho", False)
            show developer_quality thinking at sa_lugar(right_zoom)
            developer_quality "Abrir o prontuário é a função, sim. Agora olha o que a gente vai medir aqui. Quanto tempo ele leva pra abrir com toda essa gente usando de uma vez? Isso é desempenho."
        "Desejo: a equipe prefere que abra depressa.":
            $ decisao("saude_d7_desempenho", False)
            show developer_quality thinking at sa_lugar(right_zoom)
            developer_quality "Aqui não é questão de gosto. Se a ficha demora a abrir, quem espera é o paciente, e o item diz até quanto dá pra esperar."

    if not decisao_adequada("saude_d7_desempenho"):
        call sa_caso_espera from _sa_caso_espera
    hide screen leitura_papel
    show developer_requirements neutral at sa_lugar(left_zoom)
    with dissolve

    # ITEM 3: desejo
    "Item 3, o comentário da [NOME_DOUTORA_2] na saída: \"Deixar a tela inicial verdinha, porque combina com saúde.\""
    menu (tipo="trabalho", questao="saude_d7_tela_verde"):
        "3 de 3 · Como você classifica esse item?"
        "Requisito não funcional de aparência.":
            $ decisao("saude_d7_tela_verde", False)
            show developer_requirements thinking at sa_lugar(left_zoom)
            developer_requirements "Aparência até pode virar requisito, se tiver uma necessidade, como contraste pra quem lê no plantão. Aqui é gosto dela mesmo."
        "Requisito funcional.":
            $ decisao("saude_d7_tela_verde", False)
            show developer_requirements thinking at sa_lugar(left_zoom)
            developer_requirements "A cor não muda o que o sistema faz. Ela prefere assim, mas não tem um problema por trás."
        "Desejo, para confirmar depois." (ajuda=True, orientacao=_("A preferência pela cor ainda não foi confirmada pelas médicas como necessidade do atendimento. Registrá-la como desejo evita transformar uma opinião em obrigação sem validação.")):
            $ decisao("saude_d7_tela_verde", True)
            show developer_requirements positive at sa_lugar(left_zoom)
            developer_requirements "Isso! Ninguém precisa do verde, ela só gosta. A gente anota e confirma com as duas antes de decidir."

    if not decisao_adequada("saude_d7_tela_verde"):
        menu (tipo="trabalho", questao="saude_d7_tela_verde"):
            "Reveja a classificação:"
            "É desejo: anoto e confirmo com as médicas antes de virar requisito." (ajuda=True, orientacao=_("A preferência pela cor ainda não foi confirmada pelas médicas como necessidade do atendimento. Registrá-la como desejo evita transformar uma opinião em obrigação sem validação.")):
                developer_requirements "Combinado. A gente não joga o desejo fora, só não deixa ele passar na frente do que é necessário."

    $ advance_minutes(6)
    show developer_requirements enthusiastic at sa_lugar(left_zoom)
    developer_requirements "Separando assim, fica mais fácil decidir o que entra primeiro e como testar cada coisa."
    $ registrar("saude_reg_classificacao")
    $ rw_audio_direct("social")
    developer_quality "Ficou alguma dúvida? Pergunta de novo pros stakeholders, nem que seja por mensagem. E se mudou alguma coisa no projeto, atualiza o documento de requisitos também."
    $ advance_minutes(2)

    "{i}Vocês riem juntos ao perceber que a lista de requisitos só cresce, mas a equipe está animada com o progresso.{/i}"

    scene bg escritorio_tarde_bancada
    show developer_requirements mesa serious at sa_lugar(left_zoom)
    with corte_com_gente
    $ cam25_foco(0.35, 0.34, 1.12, t=5.0)
    developer_requirements "Quer ajuda pra montar o documento? A gente lê junto e vê onde quem vai programar ainda teria pergunta."

    show developer_quality thinking at sa_lugar(right_zoom)
    $ cam25_sai()
    developer_quality "Mais tarde a gente passa pela lista inteira. Quero ver o que já dá pra testar."
    $ advance_minutes(2)

    hide developer_quality
    show developer_requirements mesa enthusiastic
    developer_requirements "Bom trabalho! Agora vai tomar um café, que parte do pessoal tá lá na copa."

    hide developer_requirements
    with dissolve
    $ advance_minutes(5)
    "{i}Você salva o arquivo e se levanta para esticar as pernas. Ainda é meio da tarde, e o cheiro de café chega até a sua mesa.{/i}"
    call joice_cel_sa_s2 from _jc_gancho_sa_s2

    return

# Os casos de quem errou a primeira. Quem erra o caso ouve o porquê e responde de novo.
label sa_caso_espera:
    $ leitura_enganos = []
    show screen leitura_papel(_("Item de outra lista"), _("Mostrar quantas pessoas esperam há mais de 30 minutos."))
    with dissolve

label sa_caso_espera.pergunta:
    menu (tipo="trabalho", questao="saude_d7_desempenho", coluna=LEITURA_OPCOES):
        developer_quality "Esse também tem número e tempo. É do mesmo tipo que o outro?"
        "Outro. Ele serve pra contar quem espera." (ajuda=True, orientacao=_("Os trinta minutos são de quem espera. O item descreve o que o sistema mostra, e não em quanto tempo ele responde. Por isso é funcional.")):
            $ leitura_certo()
        "O mesmo. Trinta minutos é o limite dele.":
            if leitura_errar("limite"):
                jump sa_caso_espera.outra_vez
            developer_quality "Limite de quê? Se a conta demorar um segundo ou dez, os trinta minutos continuam lá."
            jump sa_caso_espera.pergunta
        "Outro. Saber da fila é gosto da recepção.":
            if leitura_errar("gosto"):
                jump sa_caso_espera.outra_vez
            developer_quality "Gosto nada! Sem isso, alguém fica esquecido na sala de espera."
            jump sa_caso_espera.pergunta
    developer_quality "O sistema conta quantas pessoas estão esperando e mostra o total. Isso é uma função, mesmo com os trinta minutos ali no pedido."
    return

label sa_caso_espera.outra_vez:
    if leitura_dica():
        developer_quality "Esses trinta minutos são de quem? Do sistema ou de quem tá esperando?"
    else:
        call leitura_lembrar from _sa_caso_espera_lembrar
    jump sa_caso_espera.pergunta
