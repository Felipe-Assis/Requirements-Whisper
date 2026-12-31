# desfecho.rpy
# -------------------------------
# O dia seguinte: a conversa sobre o futuro no trabalho e o fim de tarde
# -------------------------------
# Compõe um final de carreira e um de vida (logic/finais.rpy) e abre a retrospectiva.
# As respostas do jogador só mudam a conversa: o final já está decidido pelo que a partida guardou.
# Sem a ilustração do final, a cena segue com o cenário e quem está nele.

label finais_desfecho:
    call encontro_antes_do_fim from _finais_encontro
    $ renpy.dynamic("fd_rota", "fd_carreira", "fd_vida", "fd_a", "fd_b", "fd_frases", "fd_frase", "fd_relogio", "fd_cg")
    $ fd_rota = current_route()
    $ fd_carreira, fd_vida = finais_carreira(), finais_vida()
    $ fd_a, fd_b = [finais_txt(f) for f in FINAIS_FALAS[fd_carreira][fd_rota]]
    $ fd_frases = finais_citacoes()
    $ fd_relogio = show_clock
    $ show_clock = False
    $ cam25_corta()
    if fd_rota == "saude":
        scene bg escritorio_interior_tarde_ocupado
        show developer_requirements neutral at sa_lugar(right_zoom)
    elif fd_rota == "startup":
        scene bg startup_coworking_tarde
        show st_mentora neutral at st_lugar("perto")
    else:
        scene bg compasso_escritorio_tarde_ocupado
        show co_mentora neutral at corp_pos(1180, 0.62)
    with fade
    "{i}Você volta à empresa só para devolver o crachá.{/i}"
    call finais_fala(fd_rota, fd_a) from _finais_fala_a
    if fd_carreira in ("convite", "renovado"):
        call finais_pose_feliz(fd_rota) from _finais_pose_a
    $ cam25_foco(0.62, 0.32, z=1.10, t=2.4)
    call finais_fala(fd_rota, fd_b) from _finais_fala_b
    if fd_carreira == "correcao":
        menu (tipo="conversa"):
            "Agradecer e guardar o plano":
                $ fd_a = finais_txt(FINAIS_RESPOSTAS["guardar"][fd_rota])
            "Perguntar por onde começar":
                $ fd_a = finais_txt(FINAIS_RESPOSTAS["comecar"][fd_rota])
    else:
        menu (tipo="conversa"):
            "Aceitar na hora":
                $ fd_a = finais_txt(FINAIS_RESPOSTAS["sim"][fd_rota])
            "Pedir uns dias para pensar":
                $ fd_a = finais_txt(FINAIS_RESPOSTAS["pensar"][fd_rota])
    call finais_fala(fd_rota, fd_a) from _finais_fala_c
    call folha_da_candidatura(fd_rota) from _folha_da_candidatura

    # A pessoa sai antes da ilustração: a CG já traz o retrato dela.
    $ fd_cg = finais_cg("carreira")
    if fd_cg:
        hide developer_requirements
        hide st_mentora
        hide co_mentora
        with dissolve
        $ cam25_sai(0)
        $ cg_mostrar(fd_cg)
    else:
        $ cam25_sai(0.8)
    if FINAIS_CARREIRA[fd_carreira]["cg"] == "equipe":
        if fd_rota == "startup":
            "{i}A equipe tinha escondido uma pizza na copa. Alguém fez um discurso de uma frase, e ele bastou.{/i}"
        else:
            "{i}A equipe tinha guardado um bolo na copa. Alguém fez um discurso de uma frase, e ele bastou.{/i}"
    else:
        "{i}Não tem bolo nem discurso. Tem um café passado na hora, o seu caderno em cima da mesa e tempo para conversar.{/i}"
    while fd_frases:
        $ fd_frase, fd_frases = fd_frases[0], fd_frases[1:]
        "{i}[fd_frase]{/i}"
    $ cg_retirar()
    # O álbum só recebe cada final depois da cena dele; a letra, ao aparecer na retrospectiva.
    $ finais_registrar("carreira", fd_carreira)

    call finais_fim_de_tarde(fd_vida) from _finais_fim_de_tarde
    $ finais_registrar("vida", fd_vida)
    window hide
    $ retro_tocar("semanas")
    call screen resumo_rota
    window auto
    $ show_clock = fd_relogio
    return

label finais_fala(rota, texto):
    if rota == "saude":
        developer_requirements "[texto]"
    elif rota == "startup":
        st_mentora "[texto]"
    else:
        co_mentora "[texto]"
    return

label finais_pose_feliz(rota):
    if rota == "saude":
        show developer_requirements positive
    elif rota == "startup":
        show st_mentora positive
    else:
        show co_mentora positive
    return

label finais_fim_de_tarde(vida):
    $ renpy.dynamic("ft_cg")
    $ ft_cg = finais_cg("vida")
    if vida == "trabalho":
        scene bg onibus_tarde
        with fade
        "{i}Você pega o ônibus de sempre, no horário de sempre. Hoje dá para ir à janela.{/i}"
        "{i}Foram oito semanas de cabeça no projeto. Amanhã não tem reunião, e o dia inteiro é seu.{/i}"
        return
    if vida == "turma":
        scene bg favor_republica_cozinha_noite
        with fade
        "{i}[NOME_NPC_ROOMMATE] prometeu um jantar simples. Quando você abre a porta, falta cadeira.{/i}"
        if ft_cg:
            $ cg_mostrar(ft_cg)
        else:
            show npc_roommate base_positive at center_zoom
            with dissolve
        npc_roommate "Eu chamei três pessoas. Aí elas também chamaram três pessoas. É matemática!"
        "{i}Tem gente dos favores, gente da rua e gente que só passou para devolver um pote. Alguém pergunta como foi o estágio, e a mesa toda espera a sua resposta.{/i}"
        menu (tipo="conversa"):
            "Contar a melhor história das oito semanas":
                npc_roommate "Essa eu só ouvi pela metade. Conta de novo, que agora tem público."
            "Perguntar da semana de cada um":
                npc_roommate "Foi por isso que todo mundo veio. E é por isso que vai faltar arroz!"
        $ cg_retirar()
        hide npc_roommate
        return
    scene bg favor_praca_tarde
    with fade
    if vida == "joice_namoro":
        "{i}[NOME_JOICE] espera você no banco da praça, com o caderno no colo e um lugar guardado do lado.{/i}"
        if ft_cg:
            $ cg_mostrar(ft_cg)
        else:
            show joice passeio_positive at g1_pe(980, 0.62)
            with dissolve
        joice "Guardei o lado que tem sombra. Senta aqui e me conta tudo, sem resumir."
        menu (tipo="conversa"):
            "Contar tudo, sem resumir":
                joice "Eu fui desenhando enquanto você falava. Olha só a sua cara aqui... Parece até que você descansou! Fazia oito semanas que eu não te via assim."
            "Dizer que antes você quer só ficar ali":
                joice "Pode, claro. A gente fica uns cinco minutos sem falar nada, eu aguento! Depois você me conta, se quiser."
        joice "A folha do lado tá vazia. Escolhe o que vai nela, que eu desenho."
    else:
        "{i}[NOME_JOICE] já está no banco da praça. Trouxe o caderno, um lápis e dois cafés.{/i}"
        if ft_cg:
            $ cg_mostrar(ft_cg)
        else:
            show joice passeio_positive at g1_pe(980, 0.62)
            with dissolve
        joice "Hoje o assunto é seu. Escolhe uma coisa, e eu desenho sem ter preparado nada."
    # Desenhar é dela; escolher o assunto, de quem joga.
    menu (tipo="conversa"):
        "Pedir o crachá que você devolveu":
            joice "Ih, saiu um pão de forma com foto! Adorei. Vou assinar embaixo."
        "Pedir o banco da praça":
            joice "Esqueci uma perna! Não, deixa. Agora ele tem personalidade."
        "Pedir companhia para o rosto de três olhos" if ft_cg:
            joice "Já era hora, esse rosto vivia sozinho. O novo vai ter um olho só, aí a média fica certa."
    if vida == "joice_namoro":
        joice "Semana que vem eu apresento um desenho, e já tô com medo. Depois a gente troca? Eu te conto o que me deu mais medo, e você me conta o seu."
    else:
        joice "Não é fácil achar alguém que fique aqui comigo enquanto eu desenho. Não some só porque o estágio acabou, hein?"
    $ cg_retirar()
    hide joice
    return
