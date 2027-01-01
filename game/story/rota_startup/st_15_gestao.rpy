# st_15_gestao.rpy
# Rota Startup, semana 5, segunda. Planejamento com capacidade (2 de 4),
# riscos, métrica do demo day e definição de pronto.
# Fonte: docs/rotas/startup.md, seção st_15_gestao.

label st_15_gestao:
    $ set_available("st_estudante")
    $ set_time(9, 30)

    play music music_office_focused fadein 1.0
    $ localidades_conteudo_limpar()
    scene bg casarao_reuniao_quadro
    show cenario_meio st_reuniao zorder 40
    with fade

    "{i}Segunda-feira, semana 5. O aquário do coworking cheira a café recém-passado. É o planejamento do último ciclo antes do lançamento: faltam três semanas.{/i}"

    show st_mentora neutral at st_lugar("quadro")
    show st_mobile neutral at st_lugar("mesa")
    show st_techlead sentado at st_lugar("sentado")
    with dissolve

    st_mentora "Bom dia, gente! Bora começar pela parte que dói: quanto cabe nessas três semanas."

    hide st_mentora
    hide st_techlead
    hide st_mobile
    with dissolve

    # Pré-quadro nativo: cada fala acende a parte de que a Tainá está falando.
    show screen st_kanban_previa("fazendo")
    with dissolve

    st_mentora "Esse é o quadro de hoje. O duplicado já tá em Fazendo, com o id único que o Davi montou na fila."
    show screen st_kanban_previa("investigacao")
    if st_acordo_opcao == "investigar_agora":
        st_mentora "E, pelo que a gente combinou semana passada, o Otávio passa uma semana inteira investigando a parceria do Open Finance."
    else:
        st_mentora "A importação ficou como investigação, então não ocupa vaga. O protótipo do consentimento a gente faz numa tarde."
    show screen st_kanban_previa("vagas")
    st_mentora "O Davi tá sozinho no app, e o Otávio se divide com os investidores. Sendo honesta, cabem dois. E tem quatro pedidos na mesa."
    hide screen st_kanban_previa
    show st_mentora thinking at st_lugar("quadro")
    show st_qualidade neutral at st_lugar("mesa")
    with dissolve
    $ cam25_foco(0.50, 0.53, 1.05, t=2.0)  # borda da mesa, como na st_02
    st_qualidade "São esses quatro aqui. Mas repara de onde veio cada um: tem coisa que veio da Bia e das avaliações, e tem coisa que veio de reunião."
    hide st_mentora
    hide st_qualidade
    show screen st_kanban_previa("origem")
    with dissolve
    $ cam25_sai(0.8)
    st_mentora "Monta o plano, são duas vagas. Depois a gente confere junto."

    hide screen st_kanban_previa
    with dissolve

    call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2) from _st_15_plano_primeiro
    # A atividade tem revisão interna; a conquista olha a primeira conferência,
    # guardada em planejamentos["st_plano"]["primeira_cobertura"].
    $ st_registrar_plano(planejamentos["st_plano"]["primeira_cobertura"])
    $ st_registrar_plano(_return)

label .feedback_plano:
    $ st_plano_selecionados = list(planejamentos["st_plano"]["selecionados"])

    if st_plano_cobertura == len(ST_PLANO_NECESSARIOS):
        show st_mentora neutral at st_lugar("quadro")
        st_mentora "Se a Bia quiser excluir, o app pede confirmação. Se ela cancelar, o gasto fica. E, depois de excluir ou de sincronizar, o total recalcula."
        st_mentora "Vou mandar o plano pra ela."
        $ advance_minutes(10)
        call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_gestao_67
        show st_estudante portrait at retrato_remoto
        st_estudante "(mensagem) Isso! Se eu desistir, o gasto fica. Se eu excluir, o total muda na hora. É só isso que eu quero."
        hide st_estudante
        st_mentora "Medalha e compartilhar nas redes podem até ter valor um dia. Hoje não resolvem o problema de ninguém."
    else:
        st_mentora "Antes de fechar, deixa eu mostrar pra quem vai usar."
        $ advance_minutes(10)
        call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_gestao_75
        # A pessoa repete o gesto da Bia no app que este plano entregaria.
        call st_kanban_ensaio_bia(st_plano_selecionados) from _st_15_ensaio_bia
        show st_estudante portrait at retrato_remoto
        if st_plano_cobertura == 0:
            st_estudante "(mensagem) Medalha e post nas redes? Égua. Medalha não paga almoço."
        elif 0 not in st_plano_selecionados:
            st_estudante "(mensagem) E se eu tocar em Excluir sem querer? Aí eu volto pro caderno."
        else:
            st_estudante "(mensagem) Consigo apagar, mas o total não muda? Aí não adianta nada."
        hide st_estudante
        show st_mentora serious at st_lugar("quadro")
        st_mentora "Viu? Cada extra que entrou tirou o lugar de uma coisa que a Bia confirmou que precisa. Pode até ser bom, só não é pra agora."
        menu (tipo="trabalho", questao="st_d15_plano"):
            "Refaço o plano com os dois itens que a Bia confirmou como necessidade." (ajuda=True, orientacao=_("Confirmação/cancelamento e lista/total atendem ao problema confirmado da estudante. Priorizar esses dois itens usa as vagas para restaurar a confiança nos gastos; medalhas e compartilhamento ficam para outra rodada.")):
                pass
        call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2, retomar=True) from _st_15_plano_revisao
        $ st_registrar_plano(_return)
        jump .feedback_plano

    hide st_estudante
    hide st_mentora
    with dissolve
    call st_bia_volta from _st_15_bia_volta
    hide st_mentora
    with dissolve
    $ advance_minutes(25)

    show st_mentora neutral at st_lugar("quadro")
    with None
    show st_mobile thinking at st_lugar("mesa")
    with dissolve
    $ cam25_foco(0.30, 0.53, 1.05, t=3.0)
    st_mentora "Plano fechado! Agora a parte que ninguém gosta: o que pode dar errado nessas três semanas."
    st_mobile "Pô, dá pra fazer uma lista de cem coisas!"
    st_mentora "Por isso mesmo. Como é que a gente trata esses riscos?"

    $ cam25_sai(1.0)
    menu (tipo="trabalho", questao="st_d15_riscos"):
        "Como tratar os riscos destas três semanas?"

        "Anotar quem cuida de cada risco, qual é o sinal de alerta e o que fazer nessa hora." (ajuda=True, orientacao=_("Dono, gatilho e plano tornam cada risco acionável: alguém acompanha um sinal e sabe o que fazer. Só listar pico de uso, lojas e privacidade não organiza a resposta da equipe.")):
            $ st_decidir("st_d15_riscos", True)
            st_mentora "Isso. Poucos riscos, e cada um com alguém cuidando."

        "Deixar os dois últimos dias livres para resolver o que a loja apontar.":
            $ st_decidir("st_d15_riscos", False)
            show st_mobile serious at st_lugar("mesa")
            st_mobile "Dois dias pode ser pouco pra loja revisar. Se rejeitarem na véspera, a gente só lança depois que os calouros já escolheram outro app."
            st_mobile "E não adianta a gente ser rápido, isso depende dos outros."
            menu (tipo="trabalho", questao="st_d15_riscos"):
                "Escolho os riscos que podem atrasar o lançamento e dou um dono e um gatilho para cada um." (ajuda=True, orientacao=_("Dono, gatilho e plano tornam cada risco acionável: alguém acompanha um sinal e sabe o que fazer. Só listar pico de uso, lojas e privacidade não organiza a resposta da equipe.")):
                    st_mentora "Isso. Poucos riscos, e cada um com alguém cuidando."

        "Listar na planilha tudo que pode dar errado, sem dizer quem cuida de cada risco.":
            $ st_decidir("st_d15_riscos", False)
            show st_qualidade serious at st_lugar("meio") behind st_mobile
            with dissolve
            st_qualidade "Oxe, quem é que vai abrir uma planilha de sessenta linhas? Se a gente nem combinar quem vai cuidar de cada risco, vai ficar por isso mesmo."
            hide st_qualidade
            with dissolve
            menu (tipo="trabalho", questao="st_d15_riscos"):
                "Escolho os riscos que podem atrasar o lançamento e dou um dono e um gatilho para cada um." (ajuda=True, orientacao=_("Dono, gatilho e plano tornam cada risco acionável: alguém acompanha um sinal e sabe o que fazer. Só listar pico de uso, lojas e privacidade não organiza a resposta da equipe.")):
                    st_mentora "Isso. Poucos riscos, e cada um com alguém cuidando."

    show st_mobile neutral at st_lugar("mesa")
    "{i}Tainá escreve três linhas no quadro:{/i}"
    $ anotacoes_disponiveis.add("st_doc_riscos")
    window hide
    call screen av_documento_tela(anotacoes_documento("st_doc_riscos"))
    window show
    st_mobile "Três linhas? Essas eu leio."

    hide st_mentora
    hide st_mobile
    with dissolve

    $ set_time(11, 20)
    scene bg casarao_reuniao_dia
    with corte_de_plano
    "{i}A porta de vidro se abre. Vinícius entra com o notebook debaixo do braço.{/i}"

    show st_ceo neutral at st_anda("porta", "perto", 1.4)
    with dissolve
    st_ceo "Bom dia! Preciso fechar o slide principal do demo day. Que número eu mostro?"

    hide st_ceo
    with dissolve
    show expression "images/artifacts/st_painel_metricas.png" as st_painel at artefato_tela
    with dissolve
    "{i}O painel aparece no telão: cadastros subindo depois da festa dos mil. Ao lado, a retenção de 30 dias, parada em 22%%.{/i}"
    hide st_painel
    with dissolve

    # Ele se apoia na mesa; Lorena continua sentada.
    scene bg casarao_reuniao_mesa
    show st_qualidade sentada at st_lugar("frente")
    show st_ceo mesa at st_lugar("apoio")
    with corte_de_plano
    $ cam25_foco(0.74, 0.36, 1.12, t=2.4)
    st_ceo "O gráfico de cadastros é lindo, né? Mas a Lorena me lembrou da retenção na sexta. E agora, qual número a gente leva?"
    $ cam25_sai(1.0)
    call pista_lembrar("st_p_bolsa") from _pl_st15_metrica

    menu (tipo="trabalho", questao="st_d15_metrica"):
        "Que métrica Vinícius deve mostrar no demo day?"

        "Quantos downloads o app já teve desde que chegou às lojas.":
            $ st_decidir("st_d15_metrica", False)
            show st_qualidade sentada at st_lugar("frente")
            st_qualidade "Download sobe com anúncio, sobe com festa de mil cadastros... Isso não mostra se o app ajudou alguém."
            st_qualidade "Cadê a evidência de que a pessoa voltou?"
            menu (tipo="trabalho", questao="st_d15_metrica"):
                "Escolho um número que mostre se o estudante voltou e confiou no total." (ajuda=True, orientacao=_("Retorno ao aplicativo e confiança no total observam se a necessidade da estudante foi atendida. Downloads ou quantidade de funções podem crescer sem que ela consiga conferir seus gastos.")):
                    show st_ceo mesa at st_lugar("apoio")
                    st_ceo "Olha aí, é isso que todo fundo me pergunta! Se o pessoal confia na conta e volta a usar o app."

        "A retenção semanal e quantos estudantes fecharam o mês com o total conferido." (ajuda=True, orientacao=_("Retorno ao aplicativo e confiança no total observam se a necessidade da estudante foi atendida. Downloads ou quantidade de funções podem crescer sem que ela consiga conferir seus gastos.")):
            $ st_decidir("st_d15_metrica", True)
            show st_ceo mesa at st_lugar("apoio")
            st_ceo "É isso que todo fundo me pergunta: as pessoas voltam?"

        "Quantas funcionalidades a equipe conseguiu entregar no aplicativo.":
            $ st_decidir("st_d15_metrica", False)
            hide st_ceo
            show st_techlead serious at st_lugar("janela") behind st_qualidade
            with dissolve
            st_techlead "Isso só mede o nosso esforço. A gente pode entregar vinte coisas e a Bia continuar lá no caderno."
            hide st_techlead
            show st_ceo mesa at st_lugar("apoio")
            with dissolve
            menu (tipo="trabalho", questao="st_d15_metrica"):
                "Escolho um número que mostre se o estudante voltou e confiou no total." (ajuda=True, orientacao=_("Retorno ao aplicativo e confiança no total observam se a necessidade da estudante foi atendida. Downloads ou quantidade de funções podem crescer sem que ela consiga conferir seus gastos.")):
                    show st_ceo mesa at st_lugar("apoio")
                    st_ceo "Olha aí, é isso que todo fundo me pergunta! Se o pessoal confia na conta e volta a usar o app."

    show st_qualidade sentada at st_lugar("frente")
    st_qualidade "Pra medir o total conferido, o app pergunta no fim do mês: “Seu total bate com o que você gastou?”. É um toque, sim ou não, e dá pra contar."
    st_ceo "Downloads eu mostro num slide pequeno, e o grande fica pra retenção. Fechado!"

    hide st_ceo
    with dissolve

    show st_mentora neutral at st_lugar("janela") behind st_qualidade
    with dissolve
    st_qualidade "Mais uma coisa, antes de todo mundo levantar. Eu quero mudar a nossa definição de pronto."
    $ cam25_foco(0.52, 0.34, 1.12, t=2.4)
    st_qualidade "Primeiro: um cartão só tá pronto se o teste do caso limite passou. Ou seja, a pessoa cancela a exclusão e o total continua em R$ 100."
    st_qualidade "Segundo: o botão Excluir tem que ter um nome que o leitor de tela fale. Hoje ele é só um ícone de lixeira."
    if mentoria_passos.get("startup", 0) >= 3:
        st_qualidade "Quem me mostrou isso foi a Joana, lá no clube."
    $ cam25_foco(0.78, 0.32, 1.10, t=1.6)
    st_mentora "Aprovado. Escreve no quadro, Lorena."

    $ registrar("st_reg_metricas")
    $ cam25_sai(0.8)
    call screen av_documento_tela(av_documentos_didaticos("startup")[0])
    st_qualidade "Essa é a medida que a gente acabou de combinar, mesmo que a primeira ideia tenha sido outra. E a retenção de trinta dias continua separada da semanal, tá?"

    call st_15_audio_claire from _st_15_audio_claire

    hide st_mentora
    hide st_qualidade
    with dissolve

    # Tarde: quadro atualizado e conversa com a Tainá.
    $ set_time(15, 40)
    $ localidades_conteudo_limpar()
    scene bg startup_coworking_manha
    with fade

    "{i}À tarde, o quadro está diferente. Os dois cartões escolhidos estão em “Pronto para desenvolver”. Medalhas e redes sociais foram para uma coluna nova, “Depois da 1.0”.{/i}"
    call joice_cel_st_s5 from _jc_gancho_st_s5
    call screen artefatos_vivos_tela(rota="startup", em_cena=True)
    scene bg startup_coworking_chegada
    $ localidades_conteudo_mostrar("coworking", "kanban")
    if st_brinde:
        show st_papel_brinde at st_papel_lugar zorder 41
    with corte_de_plano
    "{i}Você confere a lista de riscos colada ao lado. Davi já marcou na agenda a data de envio às lojas, com uma semana de folga.{/i}"
    if st_brinde:
        $ renpy.dynamic("_st_brinde")
        $ _st_brinde = __(ST_BRINDES[st_brinde])
        "{i}No notebook da mesa tem um papel preso com fita. É o seu brinde do terraço: “[_st_brinde]”{/i}"

    show st_mentora sentada at st_lugar("lado")
    with dissolve
    $ st_av_itens = "; ".join(artefato_vivo("startup")["no_ciclo"])
    st_mentora "Olha o que entrou no ciclo: [st_av_itens]. A definição de pronto vale pra esses cartões, e os adiados continuam fora dessa entrega."
    $ cam25_foco(0.30, 0.36, 1.14, t=3.4)
    st_mentora "Ei, antes de você ir: como você tá com essa pressão toda? Três semanas, lojas, demo day..."

    $ cam25_sai(1.4)
    menu (tipo="conversa"):
        "Como você responde à Tainá?"

        "“Para falar a verdade, dá um frio na barriga. Mas o plano ajudou.”":
            $ add_friendship_point("st_mentora", 1)
            show st_mentora sentada at st_lugar("lado")
            st_mentora "Obrigada por falar. Agora a gente pode ver o que dá pra mudar."
            st_mentora "E, se apertar, me chama. Eu prefiro tirar um item do plano do que perder alguém do time."

        "“Tudo tranquilo!”":
            show st_mentora sentada at st_lugar("lado")
            st_mentora "Que bom! Se mudar, me fala."

    $ st_checar_conquistas()
    $ set_time(16, 0)

    hide st_mentora
    with dissolve

    # Tempo livre da semana 5, no mesmo dia (segunda, 16h-19h30).
    call im_intermissao(5) from _im_startup_s5

    # Volta para casa.
    $ set_available("all")
    $ time_at_least(19, 30)
    play music music_home_reflecting fadein 1.5
    $ localidades_conteudo_limpar()
    scene bg quarto_noite
    with fade

    "{i}Em casa, você abre o notebook e relê o plano do dia. Dois itens. Parecia pouco de manhã; agora parece a escolha certa.{/i}"
    scene bg quarto_noite_mesa
    with corte_de_plano
    $ cam25_foco(0.35, 0.5, 1.16, t=7.0)
    "{i}Na disciplina, você estudou gerência de projeto montando cronogramas. Hoje foi preciso dizer não para as medalhas, explicar o motivo e escolher um número que mostre se a vida da Bia melhorou.{/i}"
    $ cam25_sai()
    call recado_chegando from _recado_st_s5
    "{i}Antes de dormir, você pega o celular. Na lista de contatos, você para no nome do [NOME_ST_MOBILE]. Ele ficou com os dois cartões e a data de envio às lojas.{/i}"

    call screen contacts_screen

    play music music_home_dreamy fadein 1.0
    $ localidades_conteudo_limpar()
    scene black
    with fade
    window hide
    pause 1.1
    window show

    "{i}O resto da semana segue o plano combinado na segunda.{/i}"
    "{i}Fim da Semana 5\n\nOs downloads foram para o slide pequeno. O grande ficou para a retenção.{/i}"

    $ localidades_conteudo_limpar()
    return


# O áudio da Claire: uma palavra da equipe vista por quem chegou agora. Conversa,
# sem contar como decisão de aprendizagem. O botão continua "Lançar gasto".
label st_15_audio_claire:
    $ advance_minutes(5)
    call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_claire
    show st_estudante portrait at retrato_remoto
    st_estudante "(mensagem) Gente, escutem isso! É a Claire, de Toronto. Ela faz intercâmbio aqui na UG e mora com a gente na república."
    hide st_estudante
    show st_mentora neutral at st_lugar("janela") behind st_qualidade
    show st_mobile neutral at st_lugar("lado")
    with dissolve
    "{i}Tainá põe no viva-voz e deixa o celular no meio da mesa. Davi, que já estava na porta, volta para ouvir.{/i}"
    st_claire "(mensagem de voz) Oi, Bia! Aqui é a Claire, do quarto de cima. Eu baixei o aplicativo dos gastos, aquele que você me mostrou."
    st_claire "(mensagem de voz) Mas tem um botão que eu não entendi. Ele fala: lançar gasto. Eu procurei no dicionário. Lançar é jogar longe!"
    st_claire "(mensagem de voz) Eu não quero jogar o meu dinheiro longe, Bia. Eu quero guardar!"
    show st_mobile thinking at st_lugar("lado")
    st_mobile "Mano... Esse botão fui eu que escrevi. E ela tá certa, né? Eu nunca tinha parado pra pensar nisso."
    menu (tipo="conversa"):
        st_qualidade "Oxe, nem eu! E você, quando chegou aqui, entendeu esse “lançar” de primeira?"
        "Estranhei, mas não falei nada.":
            st_mentora "Ai, e eu te pedindo pra lançar tudo o que você gastasse, logo na primeira semana! Da próxima vez me para na hora, tá?"
        "Entendi, mas também nunca parei para pensar.":
            st_mobile "É que aqui todo mundo fala assim o dia inteiro. Aí parece que lá fora todo mundo fala também."
        "Eu perguntaria que palavra ela usaria.":
            st_qualidade "Isso! E sem dar sugestão, viu? Se eu chego com três nomes prontos, ela escolhe um só pra me agradar."
    show st_mobile neutral at st_lugar("lado")
    if mentoria_passos.get("startup", 0) >= 1:
        st_qualidade "Só que por enquanto foi uma pessoa. Vou anotar e levar essa dúvida pro clube, pra ver se mais alguém estranhou, antes de a gente sair mexendo em botão."
    else:
        st_qualidade "Só que por enquanto foi uma pessoa. Vou anotar e perguntar pra mais gente, pra ver se mais alguém estranhou, antes de a gente sair mexendo em botão."
    "{i}Tainá vai guardar o celular, e chega mais um áudio.{/i}"
    st_claire "(mensagem de voz) Ah! Hoje tem bolo aqui em casa. Traz café?"
    st_mentora "Esse eu acho que não era pra gente. Alguém avisa a Bia, senão ela esquece o café!"
    hide st_mobile
    return
