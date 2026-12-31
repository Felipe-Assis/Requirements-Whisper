# co_10_almoco.rpy
# Semana 3, terça, 12h30 às 13h30. Almoço no refeitório: escolha de mesa
# (co_almoco_mesa) e falas que mudam com a amizade. Só menus sociais.
# Fonte: docs/rotas/corporativo.md, co_10.

label co_10_almoco:
    $ set_available("co_supervisora", "co_solicitante")
    $ set_time(12, 30)

    play music music_coffee_break_friendly fadein 1.0
    $ cidade_mostrar("interno", "torre_vertice")
    with cidade_corte()
    "{i}Na hora do almoço, o elevador para em todos os andares. Alguém segura a porta para quem vem correndo pelo corredor.{/i}"
    scene bg refeitorio_torre_tarde_ocupado
    $ cenario_servico_mostrar()
    with fade

    $ corp_foco(0.30, 1.12, t=5.0, y=0.4, desfoque=0)
    "{i}Terça-feira, meio-dia e meia. O refeitório do Grupo Vértice ocupa um andar inteiro: filas de bandejas, cheiro de feijão e centenas de conversas ao mesmo tempo.{/i}"
    show co_legado neutral at corp_pos(1330, 0.33)
    show co_qualidade neutral at corp_pos(1215, 0.36)
    show co_mentora neutral at corp_pos(560, 0.52)
    show co_dev neutral at corp_pos(790, 0.47)
    with dissolve
    $ cam25_sai()
    "{i}Na saída do bufê, a equipe se divide sem combinar. [NOME_CO_LEGADO] e [NOME_CO_QUALIDADE] pegam uma mesa perto da janela. [NOME_CO_MENTORA] e [NOME_CO_DEV] ficam numa mesa do meio, olhando alguma coisa no celular dele.{/i}"
    "{i}Você para um segundo com a bandeja na mão.{/i}"

    menu (tipo="conversa"):
        "Onde você senta?"
        "Com [NOME_CO_LEGADO] e [NOME_CO_QUALIDADE], perto da janela.":
            $ add_friendship_point("co_legado", 1)
            $ add_friendship_point("co_qualidade", 1)
            $ co_almoco_mesa = "jorge_ingrid"
        "Com [NOME_CO_MENTORA] e [NOME_CO_DEV], na mesa do meio.":
            $ add_friendship_point("co_mentora", 1)
            $ add_friendship_point("co_dev", 1)
            $ co_almoco_mesa = "valeria_kaua"

    if co_almoco_mesa == "jorge_ingrid":
        $ cam25_corta()
        scene bg refeitorio_torre_mesa
        show co_legado mesa_neutral at corp_mesa(1390, 185, 0.36)
        show co_qualidade mesa_neutral at corp_mesa(700, 215, 0.36)
        $ corp_foco(0.42, 1.14, t=0)
        with corp_corte
        $ corp_foco("co_legado", 1.12, t=2.4)
        co_legado "Senta aí! Esta é a mesa dos veteranos e dos desconfiados."
        $ corp_foco("co_qualidade", 1.14)
        co_qualidade "Eu sou a desconfiada, ele é o veterano. Divisão justa."
        $ corp_foco("co_legado", 1.12)
        co_legado "Este estrogonofe não falha desde 2008. É o único sistema da empresa sem incidente registrado."
        co_qualidade "Porque ninguém abriu chamado. Não quer dizer que não houve incidente."

        $ cam25_sai()
        menu (tipo="conversa"):
            "Que assunto você puxa?"
            "[NOME_CO_QUALIDADE], qual foi o pior incidente que você já viu?":
                $ add_friendship_point("co_qualidade", 1)
                show co_qualidade mesa_serious at corp_mesa(700, 215, 0.36)
                co_qualidade "O de 2019. Era sexta, cinco da tarde, e subiu uma mudança pequena no fechamento, sem plano de volta."
                co_qualidade "Quebrou o relatório mensal da diretoria, e a central ficou duas horas sem conseguir fechar chamado."
                co_qualidade "No post-mortem, ninguém foi atrás de quem errou. A gente perguntou o que tinha deixado o erro passar. Foi dali que veio a regra de nada subir sem RFC."
            "[NOME_CO_LEGADO], você vai sentir falta daqui?":
                $ add_friendship_point("co_legado", 1)
                show co_legado mesa_thinking at corp_mesa(1390, 185, 0.36)
                co_legado "Falta? Eu nem saí ainda."
                "{i}Ele olha pela janela por um tempo um pouco longo demais. [NOME_CO_QUALIDADE] para o garfo no meio do caminho.{/i}"
                $ corp_foco("co_legado", 1.20, t=2.6, desfoque=4.0)
                co_legado "A gente passa tanto tempo num lugar que ele vira casa, e nem percebe. Que pergunta difícil para uma terça... Come, que esfria."
                $ cam25_sai()
            "O que é um post-mortem sem culpados?":
                co_qualidade "É a reunião que a gente faz depois de um incidente. Conta o que aconteceu, hora a hora, e procura o que falhou no processo, em vez de procurar um culpado."
                co_qualidade "Se a pessoa tem medo de ser punida, ela esconde o erro, e a gente nunca fica sabendo o que consertar."

    else:
        $ cam25_corta()
        scene bg refeitorio_torre_mesa_meio
        show co_mentora mesa_neutral at corp_mesa(560, 195, 0.34)
        show co_dev mesa_neutral at corp_mesa(1180, 200, 0.37)
        with corp_corte
        co_mentora "Chega mais! O [NOME_CO_DEV] está me mostrando o pico das nove como se fosse novidade."
        $ corp_foco("co_dev", 1.16)
        co_dev "É novidade em gráfico! Olha essa curva, segunda depois de feriado parece uma montanha."

        $ cam25_sai()
        menu (tipo="conversa"):
            "Que assunto você puxa?"
            "[NOME_CO_MENTORA], como você saiu da central para a TI?":
                $ add_friendship_point("co_mentora", 1)
                co_mentora "Em 2004 eu atendia telefone ao lado da [NOME_CO_SUPERVISORA]. A gente dividia baia, fone e reclamação."
                $ corp_foco("co_mentora", 1.16, t=2.2)
                co_mentora "Eu anotava num caderno tudo que o sistema da época fazia de errado. Quando o SGC chegou, a TI precisou de alguém que conhecesse as filas."
                co_mentora "Eu era a chata que sempre perguntava \"e o atendente, como faz?\". Em 2009 isso virou profissão."
                $ cam25_sai()
            "[NOME_CO_DEV], o que você estuda fora do trabalho?":
                $ add_friendship_point("co_dev", 1)
                show co_dev mesa_thinking at corp_mesa(1180, 200, 0.37)
                $ corp_foco("co_dev", 1.14)
                co_dev "IA pra prever pico de chamado. Se eu souber antes que na segunda depois do feriado vem muito mais pedido de senha, a central escala mais gente."
                $ corp_foco("co_mentora", 1.14)
                co_mentora "E a primeira coisa que a [NOME_CO_SUPERVISORA] vai perguntar é de onde saiu o número."
                co_dev "É por isso que eu já tô montando a planilha! Aprendi com ela que número sem fonte nem entra na reunião."
                $ cam25_sai()
            "Como vocês decidem o que entra numa versão?":
                co_mentora "A gente começa vendo quais pedidos vão ajudar mesmo quem está tendo o problema. Aí a equipe olha quanto tempo tem e o que consegue entregar."
                co_mentora "Daqui a duas semanas a gente senta para decidir isso junto. Você vai ver que sempre sobra pedido e falta gente."

    $ advance_minutes(50)
    hide co_legado
    hide co_qualidade
    hide co_mentora
    hide co_dev
    with dissolve

    $ cam25_corta()
    scene bg compasso_escritorio_tarde_ocupado
    with fade
    "{i}Na volta, a equipe se reencontra no andar, cada um com um café de copinho na mão.{/i}"

    show co_legado neutral at corp_chega(820, 0.58)
    with dissolve
    if get_friendship_point("co_legado") >= 4:
        co_legado "Quer ver o PL/SQL da rotina das 72 h? Isso aí tem história. Metade está no código, a outra metade eu conto."
        "{i}Vocês combinam meia hora na sexta, com a tela dele e a caneca de 2008 entre os dois.{/i}"
    else:
        co_legado "Foi um bom almoço. Agora é digestão e PL/SQL, nessa ordem."

    show co_qualidade neutral at corp_pos(1120, 0.44)
    with dissolve
    $ corp_foco("co_qualidade", 1.18, t=1.6)
    if get_friendship_point("co_qualidade") >= 4:
        co_qualidade "Quinta de manhã tem CAB. Se você quiser assistir, eu ponho o seu nome na lista de ouvintes. Leva caneta, porque sempre aparece pergunta difícil."
    else:
        co_qualidade "Vou voltar para o plano de testes, que ele não vai se revisar sozinho."

    $ set_time(13, 30)
    hide co_legado
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    "{i}Cada um volta para a própria mesa, e a tarde segue sem reunião.{/i}"

    return
