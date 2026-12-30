# st_09_historias.rpy
# Rota Startup, semana 3, segunda, 9h00 a 12h00. Fonte: docs/rotas/startup.md (st_09).
# História de usuário, critério Dado/Quando/Então, caso limite e Definition of Ready.

label st_09_historias:
    $ set_available("st_techlead", "st_qualidade", "st_ceo", "st_estudante")
    $ set_time(9, 0)

    play music music_office_concentrated_1 fadein 1.0
    scene bg startup_coworking_manha
    with fade

    "{i}Segunda-feira da semana 3. O coworking ainda está meio vazio, e o cheiro de café passado vem da copa.{/i}"
    scene bg startup_coworking_parede
    $ st_vidro_triagem()
    $ cam25_foco(0.22, 0.45, 1.12, t=0)
    with corte_de_plano
    "{i}Na parede de vidro, os post-its da semana passada continuam no lugar. No topo da coluna \"funcional\", um papel coral: excluir um gasto lançado por engano.{/i}"

    show st_mentora neutral at st_lugar("perto")
    with dissolve
    $ cam25_sai(2.0)
    st_mentora "Bom dia! Bora transformar aquele post-it em trabalho de verdade?"
    st_mentora "Aqui cada cartão do Kanban é uma história de usuário. É uma frase curta que diz quem precisa, o que quer fazer e pra quê."
    st_mentora "Embaixo vão os critérios de aceitação. É com eles que a Lorena vai dizer se o cartão ficou pronto."

    show st_mobile neutral at st_lugar("vidro")
    with dissolve
    st_mobile "E é com eles que eu não invento moda. Bom dia, gente!"
    st_mentora "Quando o fluxo tem muito caminho, a gente escreve o caso de uso completo, com os desvios. Pra excluir um gasto, a história e os critérios já dão conta."
    $ advance_minutes(20)

    # Caça à ambiguidade (docs/design/intermissoes-startup.md, seção 7).
    show st_mentora thinking at st_lugar("perto")
    st_mentora "Mas antes, um aquecimento. Na sexta o Vinícius colou isso aqui no quadro de ideias."
    "\"O app deve mostrar o total do mês atualizado rapidamente e deixar a pessoa excluir gastos facilmente, sem perder dados.\""
    $ cam25_foco(0.36, 0.36, 1.10, t=1.6)
    st_mobile "Pô, parece ótimo."
    $ cam25_foco(0.76, 0.36, 1.12, t=1.8)
    st_mentora "Parece, né? Agora tenta escrever o teste disso. Marca as palavras que cada um aqui ia entender de um jeito."
    $ cam25_sai(0.8)
    call amb_atividade("st_amb_total") from _amb_st09
    show st_mentora neutral at st_lugar("perto")
    st_mentora "Agora sim! O Vinícius ainda reconhece o pedido dele, e a Lorena consegue testar cada pedaço."
    st_mobile "\"Rapidamente\" era minha palavra favorita. Era."
    $ advance_minutes(15)

    show st_mentora thinking at st_lugar("perto")
    st_mentora "Eu rabisquei três versões do cartão no fim de semana. Me diz qual delas vai pro quadro."

    menu (tipo="trabalho", questao="st_d09_historia"):
        "Qual história vai para o cartão?"
        "\"Como estudante que lançou um gasto por engano, quero excluí-lo com uma confirmação, para que o total do mês volte a ser confiável.\"" (ajuda=True, orientacao=_("Pessoa, ação e benefício ligam a exclusão ao problema do gasto lançado por engano. O benefício é recuperar a confiança no total, e não apenas adicionar um botão à interface.")):
            $ st_decidir("st_d09_historia", True)
            show st_mentora neutral at st_lugar("perto")
            st_mentora "Essa mesma. Tem a pessoa, a ação e o motivo. Se amanhã aparecer outro cartão disputando a vaga, a gente compara pelo \"para quê\"."
        "\"Como sistema, quero um botão Excluir na lista de gastos.\"":
            $ st_decidir("st_d09_historia", False)
            show st_mentora serious at st_lugar("perto")
            st_mentora "Essa só descreve uma tela. Cadê a pessoa? E sem o \"para quê\", ninguém sabe dizer se ela vale mais que outro cartão."
            menu (tipo="trabalho", questao="st_d09_historia"):
                "Reescrevo dizendo quem é a pessoa, a ação e o benefício." (ajuda=True, orientacao=_("Pessoa, ação e benefício ligam a exclusão ao problema do gasto lançado por engano. O benefício é recuperar a confiança no total, e não apenas adicionar um botão à interface.")):
                    pass
            show st_mentora neutral at st_lugar("perto")
            st_mentora "Isso. \"Como estudante que lançou um gasto por engano, quero excluí-lo com uma confirmação, para que o total do mês volte a ser confiável.\" Agora dá pra priorizar."
        "\"Como usuário, quero um app fácil de usar.\"":
            $ st_decidir("st_d09_historia", False)
            show st_mentora serious at st_lugar("perto")
            st_mentora "Isso é um épico do tamanho do app inteiro! Não cabe numa semana e nem tem como testar. Lembra do \"fácil\", na conversa com a Bia?"
            menu (tipo="trabalho", questao="st_d09_historia"):
                "Reescrevo dizendo quem é a pessoa, a ação e o benefício." (ajuda=True, orientacao=_("Pessoa, ação e benefício ligam a exclusão ao problema do gasto lançado por engano. O benefício é recuperar a confiança no total, e não apenas adicionar um botão à interface.")):
                    pass
            show st_mentora neutral at st_lugar("perto")
            st_mentora "Isso. \"Como estudante que lançou um gasto por engano, quero excluí-lo com uma confirmação, para que o total do mês volte a ser confiável.\" Cabe numa semana e dá pra conferir."

    $ advance_minutes(25)
    "{i}Tainá escreve a história num cartão novo. Embaixo, deixa um espaço em branco com o título \"Critérios\".{/i}"

    show st_mobile thinking at st_lugar("vidro")
    st_mobile "Agora vem a parte que me interessa: como é que eu sei que terminei?"

    menu (tipo="trabalho", questao="st_d09_criterio"):
        "Qual critério verifica a regra combinada com a Bia?"
        "\"Dado um total mensal de R$ 100 com um gasto de R$ 20, quando a estudante confirmar a exclusão, o gasto sai da lista e o total passa a R$ 80.\"" (ajuda=True, orientacao=_("Situação inicial e valores permitem calcular o resultado esperado: excluir 20 de um total de 100 deve deixar 80. Confirmar também a ausência do gasto evita conferir só um número isolado.")):
            $ st_decidir("st_d09_criterio", True)
            show st_mobile neutral at st_lugar("vidro")
            st_mobile "Pô, esse eu transformo em teste quase do jeito que tá. Tinha cem, exclui vinte, sobra oitenta."
            st_mentora "Dado, quando, então. Tem a situação inicial com número, a ação e um resultado que qualquer pessoa consegue conferir."
        "\"O app deve ter um painel moderno de educação financeira.\"":
            $ st_decidir("st_d09_criterio", False)
            show st_mobile serious at st_lugar("vidro")
            st_mobile "Mano, com esse critério eu entrego um painel lindo, o total continua errado e o teste passa!"
            menu (tipo="trabalho", questao="st_d09_criterio"):
                "Escrevo situação inicial, ação e resultado com valores." (ajuda=True, orientacao=_("Situação inicial e valores permitem calcular o resultado esperado: excluir 20 de um total de 100 deve deixar 80. Confirmar também a ausência do gasto evita conferir só um número isolado.")):
                    pass
            show st_mobile neutral at st_lugar("vidro")
            st_mentora "Então fica: \"Dado um total de R$ 100 com um gasto de R$ 20, quando a estudante confirmar a exclusão, o gasto sai da lista e o total passa a R$ 80.\""
            st_mobile "Agora sim! Isso vira teste."
        "\"O botão Excluir deve ficar visível na lista.\"":
            $ st_decidir("st_d09_criterio", False)
            show st_mobile serious at st_lugar("vidro")
            st_mobile "Esse só confere se o botão existe. O que acontece com o gasto e com o total depois do toque, ele não diz."
            menu (tipo="trabalho", questao="st_d09_criterio"):
                "Escrevo situação inicial, ação e resultado com valores." (ajuda=True, orientacao=_("Situação inicial e valores permitem calcular o resultado esperado: excluir 20 de um total de 100 deve deixar 80. Confirmar também a ausência do gasto evita conferir só um número isolado.")):
                    pass
            show st_mobile neutral at st_lugar("vidro")
            st_mentora "Então fica: \"Dado um total de R$ 100 com um gasto de R$ 20, quando a estudante confirmar a exclusão, o gasto sai da lista e o total passa a R$ 80.\""
            st_mobile "Agora sim! Isso vira teste."

    $ advance_minutes(30)
    # O protótipo está na bancada do Davi, junto da janela.
    hide st_mentora
    hide st_mobile
    with dissolve
    scene bg startup_coworking_janela
    show st_mentora neutral at st_lugar("atras")
    show st_mobile sentado at st_lugar("digitando")
    with corte_de_plano
    $ cam25_foco(0.35, 0.40, 1.08, t=2.0)
    st_mobile "Aproveitei o domingo e fiz um protótipo rapidinho da confirmação. Olha só."

    $ cam25_corta()
    hide st_mentora
    hide st_mobile
    show expression "images/artifacts/st_app_gastos.png" as st_prototipo at corp_artefato zorder 45
    with dissolve
    "{i}Na tela da esquerda, a lista de janeiro: total de R$ 100, dois almoços de R$ 20, livros e transporte. Cada linha tem uma lixeira.{/i}"
    "{i}Na da direita, a mesma lista escurecida e uma caixa no meio: \"Excluir Almoço, R$ 20,00?\". Dois botões: Cancelar e Excluir.{/i}"
    hide st_prototipo
    show st_mentora neutral at st_lugar("atras")
    show st_mobile sentado at st_lugar("digitando")
    with dissolve

    st_mentora "Ficou ótimo, Davi! Vou mandar um print pra Bia junto com o critério, que quem tem que confirmar é ela."
    $ advance_minutes(25)

    call mensagem_recebida_entrada("st_estudante") from _feedback_st_09_historias_117
    show st_estudante portrait at retrato_remoto
    with dissolve
    st_estudante "(mensagem) Égua, ficou bonito! Mas e se eu tocar em Excluir e depois cancelar? Às vezes eu toco errado no ônibus."
    hide st_estudante
    with dissolve

    show st_mentora thinking at st_lugar("atras")
    st_mentora "Ela achou o caso limite antes da gente! E agora, o que a gente responde e escreve no cartão?"
    call pista_lembrar("st_p_cancelar") from _pl_st09_limite

    menu (tipo="trabalho", questao="st_d09_limite"):
        "Bia pergunta: e se eu tocar em Excluir e depois cancelar?"
        "O gasto permanece e o total continua R$ 100. Confirmo isso com a Bia." (ajuda=True, orientacao=_("Cancelar é diferente de confirmar a exclusão: o lançamento e o total devem permanecer iguais. Registrar esse caso e confirmá-lo com a estudante evita apagar dados quando ela desistir.")):
            $ st_decidir("st_d09_limite", True)
            show st_mentora neutral at st_lugar("atras")
            st_mentora "Perfeito! Se ela cancelou, é porque desistiu, então nada muda. Esse vira o segundo critério, junto do primeiro."
        "O gasto some, mas o total só atualiza quando ela reabrir a tela.":
            $ st_decidir("st_d09_limite", False)
            show st_mentora serious at st_lugar("atras")
            st_mentora "Mas se ela cancelou, é porque desistiu. Se o gasto some mesmo assim, a confirmação vira enfeite! E total errado é a reclamação que mais aparece nas avaliações."
            menu (tipo="trabalho", questao="st_d09_limite"):
                "Registro o caso do cancelamento e o resultado esperado, e confirmo com a Bia." (ajuda=True, orientacao=_("Cancelar é diferente de confirmar a exclusão: o lançamento e o total devem permanecer iguais. Registrar esse caso e confirmá-lo com a estudante evita apagar dados quando ela desistir.")):
                    pass
            show st_mentora neutral at st_lugar("atras")
            st_mentora "Isso. Se ela cancelar, o gasto continua na lista e o total fica em R$ 100. Esse vira o segundo critério."
        "A janela fecha. Não precisa conferir lista nem total.":
            $ st_decidir("st_d09_limite", False)
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "A janela fechar não prova nada. Já vi app que apagava por trás e só mostrava depois. O teste tem que olhar a lista e o total."
            menu (tipo="trabalho", questao="st_d09_limite"):
                "Registro o caso do cancelamento e o resultado esperado, e confirmo com a Bia." (ajuda=True, orientacao=_("Cancelar é diferente de confirmar a exclusão: o lançamento e o total devem permanecer iguais. Registrar esse caso e confirmá-lo com a estudante evita apagar dados quando ela desistir.")):
                    pass
            show st_mentora neutral at st_lugar("atras")
            st_mentora "Isso. Se ela cancelar, o gasto continua na lista e o total fica em R$ 100. Esse vira o segundo critério."

    "{i}No cartão, embaixo do primeiro critério, entra o segundo: \"Dado um total de R$ 100 com um gasto de R$ 20, quando a estudante cancelar a exclusão, o gasto continua na lista e o total continua R$ 100.\"{/i}"
    $ registrar("st_reg_criterio")

    st_mobile "Dá pra deixar o total em cima ou já mostrar os lançamentos de cara. Quer organizar os três módulos antes de mandar pra Bia?"
    menu (tipo="trabalho"):
        "Organizar a ordem do total, dos lançamentos e das ações.":
            call st_oficina_interface from _st09_oficina_interface
        "Manter a disposição atual.":
            pass
    $ _st_primeiro_modulo = ST_INTERFACE_MODULOS[st_interface_ordem[0]]
    st_mentora "A gente pede pra Bia achar o almoço e conferir o total. A tela abre em [_st_primeiro_modulo], vamos ver se isso ajuda."

    show st_mobile sentado at st_lugar("digitando")
    st_mobile "Pergunta chata, mas alguém tem que fazer: e se ela excluir sem internet? No ônibus, no túnel?"
    show st_mentora thinking at st_lugar("atras")
    st_mentora "Boa. Agora eu não sei responder, e não quero chutar."
    st_mentora "Vou deixar anotado como pergunta aberta pra arquitetura. O Otávio vai querer olhar isso junto com o gasto duplicado."
    $ advance_minutes(30)

    hide st_mentora
    hide st_mobile
    with dissolve
    scene bg startup_coworking_parede
    $ st_vidro_triagem()
    show st_mentora serious at st_lugar("vidro")
    show st_mobile neutral at st_lugar("perto")
    with corte_de_plano
    st_mentora "Agora a regra da casa: cartão só vai pra \"Pronto para desenvolver\" quando tem história, critério com valores e a confirmação de quem pediu."
    st_mentora "Sem isso, o Davi ia codar em cima de suposição."
    "{i}Tainá manda os dois critérios para a Bia. A resposta chega em poucos minutos.{/i}"

    call mensagem_recebida_entrada("st_estudante") from _feedback_st_09_historias_176
    show st_estudante portrait at retrato_remoto
    with dissolve
    st_estudante "(mensagem) É isso! Cem, tira vinte, fica oitenta. E se eu desistir, fica tudo como tava. Pode fazer!"
    hide st_estudante
    with dissolve

    $ cam25_foco(0.22, 0.44, 1.14, t=2.4)
    "{i}Tainá arrasta o cartão para a coluna \"Pronto para desenvolver\". Davi faz um barulho de vitória baixinho.{/i}"
    $ advance_minutes(10)

    $ cam25_sai(1.4)
    show st_mobile neutral at st_lugar("perto")
    st_mobile "E aí, bora parear no protótipo hoje à tarde? Quero ligar a confirmação na lista de verdade."

    menu (tipo="conversa"):
        "O que você responde ao Davi?"
        "Bora!":
            $ add_friendship_point("st_mobile", 1)
            $ st_pareou_confirmacao = True
            st_mobile "Fechou! Às duas, então. Eu levo o café e você leva os critérios."
        "Hoje prefiro revisar os critérios por conta própria, mas amanhã topo.":
            st_mobile "Beleza, fica pra amanhã. Mas revisa mesmo, que eu vou cobrar."

    show st_mentora neutral at st_lugar("vidro")
    st_mentora "Mandou bem! Numa manhã só, a gente foi do post-it ao cartão pronto."

    $ st_checar_conquistas()
    $ set_time(12, 0)

    hide st_mentora
    hide st_mobile
    with dissolve
    $ cam25_foco(0.24, 0.45, 1.12, t=3.0)
    "{i}Meio-dia. O cartão coral está sozinho na coluna nova, com dois critérios e uma pergunta aberta embaixo.{/i}"
    $ cam25_sai()
    call joice_cel_st_s3 from _jc_gancho_st_s3
    if st_pareou_confirmacao:
        "{i}À tarde, você e Davi ligam a confirmação à lista de verdade. Ela aparece na terceira tentativa.{/i}"

    return
