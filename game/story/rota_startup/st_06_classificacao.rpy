# st_06_classificacao.rpy
# Rota Startup, semana 2, terça, 10h00 a 16h00. Bíblia: docs/rotas/startup.md (st_06).

label st_06_classificacao:
    $ rw_audio_direct("social")
    $ set_available("st_techlead", "st_mobile", "st_ceo", "st_estudante")
    $ set_time(10, 0)

    play music music_office_focused fadein 1.0
    scene bg startup_coworking_manha
    with fade

    "{i}Terça de manhã. As anotações da entrevista viraram uma pilha de post-its amarelos, cada um com uma frase curta. Na parede de vidro ainda sobram post-its da rodada passada.{/i}"

    # De perto: as quatro colunas ficam no tamanho de quem está em pé ao lado delas.
    scene bg startup_coworking_parede
    show st_mentora thinking at st_lugar("vidro")
    with corte_de_plano
    st_mentora "Bora organizar isso. Quatro colunas."
    "{i}[NOME_ST_MENTORA] recolhe os post-its antigos e escreve com caneta para vidro, em letra grande:{/i}"
    $ quadro_cena_mostrar("st06", 0)
    with dissolve
    $ cam25_foco(0.25, 0.45, 1.12, t=2.2)
    "Funcional · Não funcional · Restrição (lei, lojas, parceiros) · Ideia a validar"
    st_mentora "Funcional é o que o app faz. Não funcional é como ele faz: rapidez, segurança, acessibilidade. Restrição é regra que vem de fora e a gente não escolhe. E ideia a validar é aposta, ainda sem evidência."

    show st_qualidade neutral at st_lugar("perto")
    with dissolve
    $ cam25_foco(0.74, 0.34, 1.10, t=2.0)
    st_qualidade "E tem um motivo prático para separar, [player_name]. Cada tipo vira um teste diferente."
    st_qualidade "Primeiro: funcional se testa executando. Segundo: não funcional se mede. Terceiro: restrição se confere com a regra externa. Quarto: ideia se valida com usuários."
    st_qualidade "Se o post-it vai para a coluna errada, a gente testa do jeito errado. E passa achando que está tudo certo."

    $ advance_minutes(20)
    $ rw_audio_direct("foco")
    $ cam25_sai(1.0)
    "{i}[NOME_ST_MENTORA] te entrega o primeiro post-it.{/i}"
    "\"Excluir um gasto lançado por engano, com confirmação, e ver o total atualizado.\""

    menu (tipo="trabalho", questao="st_d06_funcional"):
        "Em qual coluna vai este post-it?"

        "Funcional: é um comportamento que o app executa." (ajuda=True, orientacao=_("Excluir com confirmação e atualizar o total são ações executadas pelo aplicativo. É funcional: o teste precisa confirmar a exclusão e observar a lista e o novo total.")):
            $ st_decidir("st_d06_funcional", True)
            show st_qualidade neutral at st_lugar("perto")
            st_qualidade "Isso. Eu testo tocando em Excluir, confirmando e olhando a lista e o total."

        "Não funcional, porque é sobre a qualidade do total.":
            $ st_decidir("st_d06_funcional", False)
            show st_qualidade serious at st_lugar("perto")
            st_qualidade "Quando você exclui, o gasto some e o total muda. Eu testo fazendo isso. Se fosse não funcional, eu ia medir tempo, ou quanta gente o app aguenta."
            menu (tipo="trabalho", questao="st_d06_funcional"):
                "O que você faz com o post-it?"
                "Coloco o post-it na coluna que permite testar do jeito certo." (ajuda=True, orientacao=_("Excluir com confirmação e atualizar o total são ações executadas pelo aplicativo. É funcional: o teste precisa confirmar a exclusão e observar a lista e o novo total.")):
                    st_qualidade "Funcional, então. Aí o teste é executar: excluir, confirmar e conferir se o gasto saiu e o total mudou."

        "Ideia a validar.":
            $ st_decidir("st_d06_funcional", False)
            show st_mentora serious at st_lugar("vidro")
            st_mentora "Já temos um episódio e nove avaliações. Isso é necessidade confirmada."
            menu (tipo="trabalho", questao="st_d06_funcional"):
                "O que você faz com o post-it?"
                "Coloco o post-it na coluna que permite testar do jeito certo." (ajuda=True, orientacao=_("Excluir com confirmação e atualizar o total são ações executadas pelo aplicativo. É funcional: o teste precisa confirmar a exclusão e observar a lista e o novo total.")):
                    show st_qualidade neutral at st_lugar("perto")
                    st_qualidade "Funcional. A [NOME_ST_ESTUDANTE] contou o que aconteceu, com valor e tudo. Ideia a validar é pro que ninguém contou ainda."

    $ quadro_cena_mostrar("st06", 1)
    $ advance_minutes(25)
    "{i}Segundo post-it, com a letra apressada de quem anotou durante a entrevista:{/i}"
    "\"A lista de gastos deve abrir rápido no 4G.\""

    menu (tipo="trabalho", questao="st_d06_nao_funcional"):
        "Como você classifica?"

        "Não funcional, e precisa de número: abrir em até 2 segundos em 95%% das vezes, num celular de entrada com 4G." (ajuda=True, orientacao=_("A rapidez descreve uma qualidade da lista, não uma ação nova. O tempo, a frequência de atendimento e o aparelho/rede definidos tornam essa qualidade mensurável em condições reproduzíveis.")):
            $ st_decidir("st_d06_nao_funcional", True)
            show st_qualidade neutral at st_lugar("perto")
            st_qualidade "Oxe, já veio com a medida! Com isso eu monto o teste amanhã."

        "Funcional, porque fala da lista.":
            $ st_decidir("st_d06_nao_funcional", False)
            show st_qualidade serious at st_lugar("perto")
            st_qualidade "A lista existir é funcional. A velocidade é uma qualidade, e qualidade se mede."
            menu (tipo="trabalho", questao="st_d06_nao_funcional"):
                "O que você faz com o post-it?"
                "Coloco o post-it na coluna que permite testar do jeito certo." (ajuda=True, orientacao=_("A rapidez descreve uma qualidade da lista, não uma ação nova. O tempo, a frequência de atendimento e o aparelho/rede definidos tornam essa qualidade mensurável em condições reproduzíveis.")):
                    st_qualidade "Não funcional. E escreve o número junto: até 2 segundos em 95%% das vezes, num celular de entrada com 4G. Sem número, não tem como medir."

        "Não funcional, e \"rápido\" já é suficiente.":
            $ st_decidir("st_d06_nao_funcional", False)
            show st_qualidade serious at st_lugar("perto")
            st_qualidade "[NOME_ST_MOBILE] vai achar rápido no celular dele, de topo de linha. A [NOME_ST_ESTUDANTE], com o celular de 2019, não."
            menu (tipo="trabalho", questao="st_d06_nao_funcional"):
                "O que você faz com o post-it?"
                "Coloco o post-it na coluna que permite testar do jeito certo." (ajuda=True, orientacao=_("A rapidez descreve uma qualidade da lista, não uma ação nova. O tempo, a frequência de atendimento e o aparelho/rede definidos tornam essa qualidade mensurável em condições reproduzíveis.")):
                    st_qualidade "A coluna estava certa; faltava a medida. Até 2 segundos em 95%% das vezes, num celular de entrada com 4G. Agora dá para medir."

    $ quadro_cena_mostrar("st06", 2)
    $ advance_minutes(25)
    $ cam25_foco(0.22, 0.45, 1.12, t=2.6)
    "{i}O terceiro post-it é o mais disputado da entrevista.{/i}"
    "\"Importar gastos do banco automaticamente.\""

    $ cam25_sai(1.0)
    menu (tipo="trabalho", questao="st_d06_ideia"):
        "Onde ele entra?"

        "Ideia a validar, que depende de restrições: consentimento do Open Finance, parceiro autorizado e LGPD." (ajuda=True, orientacao=_("A importação automática ainda é uma hipótese, sem episódio confirmado como o da exclusão. Consentimento, parceiro autorizado e proteção dos dados são restrições que precisam ser investigadas antes de assumi-la.")):
            $ st_decidir("st_d06_ideia", True)
            show st_mentora neutral at st_lugar("vidro")
            st_mentora "Exato. E a gente cola três post-its de restrição do lado, ligados por uma seta. Assim ninguém esquece do que essa ideia depende."

        "Funcional obrigatório da 1.0, porque o CEO pediu.":
            $ st_decidir("st_d06_ideia", False)
            show st_mentora serious at st_lugar("vidro")
            st_mentora "Ninguém contou um episódio sobre isso ainda, e depende de um parceiro autorizado. Se virar obrigatório agora, ocupa o espaço da exclusão segura."
            menu (tipo="trabalho", questao="st_d06_ideia"):
                "O que você faz com o post-it?"
                "Coloco o post-it na coluna que permite testar do jeito certo." (ajuda=True, orientacao=_("A importação automática ainda é uma hipótese, sem episódio confirmado como o da exclusão. Consentimento, parceiro autorizado e proteção dos dados são restrições que precisam ser investigadas antes de assumi-la.")):
                    show st_qualidade neutral at st_lugar("perto")
                    st_qualidade "Ideia a validar, com as restrições do lado: consentimento do Open Finance, parceiro autorizado e LGPD. Ideia se testa conversando com estudante, não com código."

        "Descartar, porque a [NOME_ST_ESTUDANTE] não quer.":
            $ st_decidir("st_d06_ideia", False)
            show st_mentora serious at st_lugar("vidro")
            st_mentora "A [NOME_ST_ESTUDANTE] não quer agora, com o total errado. A vontade de digitar menos aparece em seis avaliações. Fica como hipótese."
            menu (tipo="trabalho", questao="st_d06_ideia"):
                "O que você faz com o post-it?"
                "Coloco o post-it na coluna que permite testar do jeito certo." (ajuda=True, orientacao=_("A importação automática ainda é uma hipótese, sem episódio confirmado como o da exclusão. Consentimento, parceiro autorizado e proteção dos dados são restrições que precisam ser investigadas antes de assumi-la.")):
                    show st_qualidade neutral at st_lugar("perto")
                    st_qualidade "Ideia a validar, com as restrições do lado: consentimento do Open Finance, parceiro autorizado e LGPD. Fica na parede até a gente ter evidência para um lado ou para o outro."

    $ quadro_cena_mostrar("st06", 3)
    $ st_classif_acertos = st_contar("st_d06_funcional", "st_d06_nao_funcional", "st_d06_ideia")

    $ quadro_cena_mostrar("st06", 4)
    "{i}Os outros post-its vão mais rápido. O modo escuro vai para ideia a validar. \"Apagar a conta e os dados\" vai para funcional, com um post-it de restrição ao lado: LGPD e regras das lojas.{/i}"
    $ rw_audio_direct("social")
    hide st_mentora
    hide st_qualidade
    with dissolve

    $ advance_minutes(150)
    play music music_office_focused fadein 1.0
    # Lorena puxa a cadeira: o mesmo dia, agora à mesa e de tarde.
    scene bg startup_coworking_mesa_tarde
    with fade

    "{i}Depois do almoço, a luz laranja entra pelas janelas em arco e deixa os post-its mais vivos. [NOME_ST_QUALIDADE] puxa uma cadeira ao seu lado com o tablet.{/i}"

    show st_qualidade sentada at st_lugar("sentada")
    with dissolve
    $ cam25_foco(0.52, 0.35, 1.08, t=2.4)
    st_qualidade "Estou lendo suas anotações da entrevista. Estão boas. Só uma coisa aqui me pegou."
    st_qualidade "\"[NOME_ST_ESTUDANTE] achou confuso.\""
    show st_qualidade sentada at st_lugar("sentada")
    st_qualidade "Confuso onde? Em qual passo? \"Confuso\" não é defeito, é uma sensação. Eu não consigo testar uma sensação."

    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você reage ao comentário?"

        "Me mostra como você anotaria?":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade sentada at st_lugar("sentada")
            st_qualidade "Claro. Eu volto ao que ela contou e escrevo só o que dá para ver acontecendo."
            "{i}[NOME_ST_QUALIDADE] apaga a frase e escreve outra:{/i}"
            "\"[NOME_ST_ESTUDANTE] procurou o botão de apagar na lista e não achou.\""
            st_qualidade "Viu? Agora tem um lugar, uma ação e o que deu errado."

        "Posso mandar mensagem para a [NOME_ST_ESTUDANTE] confirmar onde foi?":
            $ add_friendship_point("st_mentora", 1)
            show st_mentora neutral at st_lugar("longe")
            with dissolve
            st_mentora "(da mesa ao lado) Pode e deve. Voltar ao stakeholder é parte do trabalho."
            "{i}A resposta chega em poucos minutos.{/i}"
            call mensagem_recebida_entrada("st_estudante") from _feedback_st_06_classificacao_162
            show st_estudante portrait at retrato_remoto
            with dissolve
            st_estudante "(mensagem) Foi na lista. Eu arrastei o gasto pro lado, segurei o dedo em cima, e nada. Não achei onde apagar."
            hide st_estudante
            with dissolve
            "{i}Você reescreve a anotação:{/i}"
            "\"[NOME_ST_ESTUDANTE] procurou o botão de apagar na lista e não achou.\""
            hide st_mentora
            with dissolve

        "É só uma anotação, depois eu lembro.":
            show st_qualidade sentada at st_lugar("sentada")
            st_qualidade "Daqui a três semanas ninguém lembra. Anotação é memória da equipe."
            show st_qualidade sentada at st_lugar("sentada")
            st_qualidade "Pelo que você contou da entrevista, dá para escrever assim:"
            "\"[NOME_ST_ESTUDANTE] procurou o botão de apagar na lista e não achou.\""

    hide st_qualidade
    with dissolve
    $ advance_minutes(115)
    scene bg startup_coworking_parede_tarde
    $ quadro_cena_mostrar("st06", 4)
    show st_mentora neutral at st_lugar("meio")
    show st_qualidade positive at st_lugar("perto")
    with corte_de_plano
    "{i}No fim da tarde, vocês três param na frente da parede.{/i}"
    st_mentora "Olha que bonito. De um lado, o que é necessidade confirmada. Do outro, o que ainda é aposta."
    $ cam25_foco(0.74, 0.36, 1.08, t=2.2)
    st_qualidade "E cada coluna já diz como a gente vai testar. É isso que eu queria ver."
    $ cam25_sai(1.2)
    st_mentora "Amanhã o [NOME_ST_TECHLEAD] passa aqui para olhar as restrições. LGPD é com ele."

    $ advance_minutes(25)
    hide st_mentora
    hide st_qualidade
    with dissolve
    $ quadro_cena_mostrar("st06", QUADRO_ST06_FOTO)
    $ cam25_foco(0.20, 0.45, 1.14, t=3.0)
    "{i}Você tira uma foto da parede para o notebook. Os post-its de exclusão e de total confiável estão na coluna mais cheia.{/i}"
    $ cam25_sai()
    $ registrar("st_reg_tipos")

    return
