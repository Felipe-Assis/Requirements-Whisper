label campus_aula:
    call momento_mural_copa from _campus_aula_mural_copa
    if im_semana_atual in (3, 4) and time_period() == "noite":
        menu:
            "Ficar na mesa da sala de estudo":
                pass
            "Ir à bancada do laboratório · dentro dos mesmos 60 min" if not laboratorio_defeito_visto:
                $ cenario_exibir("laboratorio")
                call cenario_laboratorio_amostra from _cenario_lab_aula_primeira
                $ im_mostrar_local({"poi": "campus_sala"})
            "Voltar à bancada do lembrete que sumiu · dentro dos mesmos 60 min" if laboratorio_defeito_visto:
                $ cenario_exibir("laboratorio")
                call cenario_laboratorio_amostra from _cenario_lab_aula
                $ im_mostrar_local({"poi": "campus_sala"})
    call universidade_aula_aberta from _campus_universidade_aula
    return

label campus_grupo:
    call momento_mural_copa from _campus_grupo_mural_copa
    menu:
        "Estudar na sala de sempre · 45 min":
            pass
        "Usar a biblioteca · os mesmos 45 min" if im_semana_atual >= 2:
            $ cenario_exibir("biblioteca")
    $ renpy.dynamic("campus_nome", "campus_quem", "campus_cid", "campus_attr", "campus_final", "campus_retorno", "campus_assunto")
    $ campus_cid = campus_colega()
    $ campus_nome = im_nome(campus_colega())
    $ campus_quem = getattr(store, campus_colega())
    $ campus_retorno = campus_ultima_visita("grupo")
    $ campus_assunto = campus_novidade()
    if not campus_retorno:
        "{i}[campus_nome] passa pelo campus para um encontro com estudantes. Vocês abrem o caderno na mesa e combinam quarenta e cinco minutos de conversa.{/i}"
    else:
        "{i}[campus_nome] passa pela mesa do grupo, larga a mochila na cadeira ao lado e senta com você.{/i}"
    $ campus_attr = "retorno_thinking" if im_semana_atual >= 3 else "thinking"
    $ config.show(campus_cid + " " + campus_attr, at_list=[campus_sentado if campus_na_mesa() else campus_pessoa], tag=campus_cid)
    $ renpy.dynamic("campus_falta")
    $ campus_falta = campus_falta_grupo() if campus_retorno else 0
    if campus_falta:
        $ renpy.say(campus_quem, _("Senti sua falta na terça. Que bom que hoje deu."))
        $ campus_registrar_assunto(("falta", campus_falta))
    if campus_assunto:
        if campus_assunto[0][0] in ("folha", "bancada"):
            "{i}Você abre o caderno na sua anotação e o passa para [campus_nome].{/i}"
        $ renpy.say(campus_quem, campus_assunto[1])
        $ campus_registrar_assunto(campus_assunto[0])
        if campus_assunto[0][0] == "folha":
            $ renpy.dynamic("campus_observacao")
            $ campus_observacao = universidade_caderno[current_route()][campus_assunto[0][1]]["aplicacao"]["detalhe"].get("observacao")
            if campus_observacao:
                "{i}Vocês leem o que ficou na folha: [campus_observacao!q]{/i}"
            else:
                "{i}Vocês conferem na folha a primeira aplicação registrada.{/i}"
    elif not campus_retorno:
        $ renpy.say(campus_quem, _("No estágio aparece cada exemplo bom, né? E tá dando tempo de ir à aula e descansar também? Me conta uma coisa que você aprendeu essa semana."))
        "{i}Você conta um problema sem expor ninguém. Quer entender como a teoria ajuda a explicar o que viu.{/i}"
    elif not interior_retornos_disponiveis(campus_cid, campus=True):
        # Só companhia: o mapa já avisou. As duas opções cabem nos 45 min pagos
        # e não rendem mais que o encontro.
        $ renpy.say(campus_quem, _("Hoje não tenho nada para te mostrar, só trouxe meu texto. Quer ler aqui comigo ou prefere conversar um pouco?"))
        menu:
            "Ler na mesma mesa · nos mesmos 45 min":
                "{i}Vocês passam o encontro lendo. De vez em quando, um aponta uma passagem para o outro.{/i}"
                $ renpy.say(campus_quem, _("Essa frase aqui eu vou roubar para a minha apresentação. Com crédito, prometo."))
            "Pôr a conversa em dia · nos mesmos 45 min":
                "{i}Os cadernos ficam de lado. Vocês comparam a semana de cada um e descobrem que os dois almoçaram em pé pelo menos uma vez.{/i}"
                $ renpy.say(campus_quem, _("Eu não sabia que ia ter que correr tanto pra dar conta das aulas e do trabalho. Até pra almoçar a gente fica de pé."))
    call interior_retomo_campus from _campus_retomo_anotacao
    $ campus_final = "retorno_positive" if im_semana_atual >= 3 else "positive"
    if renpy.has_image(campus_cid + " " + campus_final, exact=True):
        $ config.show(campus_cid + " " + campus_final, tag=campus_cid)
    $ renpy.say(campus_quem, _("Chegou minha hora. Até a próxima!"))
    $ renpy.hide(campus_cid)
    $ im_mostrar_local({"poi": "campus_sala"})
    if campus_pode_convidar():
        $ renpy.dynamic("campus_convite_rotulo")
        $ campus_convite_rotulo = __("Combinar leitura silenciosa na biblioteca na próxima semana · {n} min do tempo livre, sem gastar energia").format(n=IM_ACOES["biblioteca_companhia"]["min"])
        menu:
            "[campus_convite_rotulo]":
                $ biblioteca_convite = (current_route(), im_semana_atual + 1, "principal")
                "{i}Vocês combinam se encontrar na biblioteca no bloco de tempo livre da próxima semana. A visita continua opcional e aparece no mapa com o tempo que vai usar.{/i}"
            "Encerrar por hoje, sem marcar outro encontro":
                pass
    return

screen im_agenda_rotina(semana, largura=1000):
    $ novidades = mundo_novidades(semana, limite=3)
    vbox:
        spacing 6
        xmaximum largura
        if novidades:
            text _("O que tem de novo") style "nb_secao" size (30 if texto_maior_ativo() else 26)
            for novidade in novidades:
                vbox:
                    spacing 0
                    text novidade["texto"] style "nb_texto" size (30 if texto_maior_ativo() else 24)
                    text novidade["custo"] style "nb_dica" size (27 if texto_maior_ativo() else 22) color ("#a8e6a1" if novidade["gratis"] else "#ffcf8a")
        text _("Faculdade · escolhas opcionais") style "nb_secao" size 24
        for compromisso in campus_agenda(semana):
            text (compromisso["titulo"] + " · " + compromisso["janela"] + " · " + str(compromisso["minutos"]) + _(" min · −1 energia") + (_(" · concluída") if compromisso["feita"] else "")) style "nb_dica" size (26 if texto_maior_ativo() else 21)
        text _("Sala de estudo no Polo de Tecnologia. O trajeto também usa seu tempo livre.") style "nb_dica" size 20

screen im_interior(semana):
    modal True
    zorder 50
    default rolagem_acoes = ui.adjustment()
    default rolagem_salas = ui.adjustment()
    $ est = im_mapa_estado(semana)
    $ lugar = est["lugares"][est["voce"]]
    $ sala_atual = next(s for s in lugar["salas"] if s["id"] == im_local)
    $ painel = dict(lugar, salas=[sala_atual], pessoas=[])
    $ salas = im_salas_predio(semana)
    $ foyer_visita = im_local == "favor_cine_foyer"
    key "game_menu" action Return("mapa")
    key "K_BACKSPACE" action Return("mapa")
    key "alt_K_DOWN" action Function(im_rolar_salas, rolagem_salas, 170)
    key "alt_K_UP" action Function(im_rolar_salas, rolagem_salas, -170)
    $ fundo = im_poi_bg(im_local, semana)
    add (im_fundo_vivo(fundo) or im_bg_disp(fundo))
    use localidade_camadas_visita(im_local)
    add Solid("#07131b38")

    frame:
        background Solid("#101820eb")
        xpos 180 ypos 24 xsize 1390
        padding (24, 16)
        vbox:
            spacing 6
            text sala_atual["nome"] style "nb_titulo" size 38
            text (__(lugar["nome"]) + " · " + __(sala_atual["sub"]) + __(" · Sobram {n} min").format(n=im_minutos)) style "nb_dica" size 23

    frame:
        style "nb_painel"
        xpos 1260 ypos (570 if foyer_visita else 190) xsize 620 ysize (330 if foyer_visita else 710)
        padding (24, 22)
        viewport:
            id "im_interior_acoes"
            ysize (286 if foyer_visita else 666)
            yadjustment rolagem_acoes
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            style_prefix "nb"
            vbox:
                xsize 550
                spacing 18
                use im_painel_conteudo(painel, entrar=False)
                if im_local == "campus_sala":
                    use im_agenda_rotina(semana, largura=550)

    if len(salas) > 1:
        frame:
            background Solid("#101820eb")
            xpos 40 ypos 610 xsize 1160 ysize 290
            padding (24, 18)
            vbox:
                spacing 8
                text _("Outras salas · sem gastar minutos") style "nb_secao" size 26
                text _("Alt + ↑/↓: rolar salas") style "nb_dica" size 20
                viewport:
                    id "im_interior_salas"
                    ysize 170
                    yadjustment rolagem_salas
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    style_prefix "nb"
                    vbox:
                        xsize 1080
                        spacing 10
                        for sala in salas:
                            textbutton (sala["nome"] + (_(" · você está aqui") if sala["id"] == im_local else "")):
                                style "nb_botao"
                                text_size (30 if texto_maior_ativo() else 25)
                                id ("im_sala_" + sala["id"])
                                sensitive sala["id"] != im_local
                                action Return(("visitar", sala["id"]))

    text _("PgUp/PgDn: rolar ações") style "nb_dica" size 20 xpos 1260 ypos 910

    hbox:
        xpos 40 ypos 930
        spacing 24
        textbutton _("Mapa da cidade · Esc"):
            style "nb_botao"
            id "im_interior_mapa"
            action Return("mapa")
        textbutton _("Encerrar o tempo livre"):
            style "nb_botao"
            id "im_interior_encerrar"
            action Return("encerrar")
    use inventory_button
    use relogio_caixa
    use energia_caixa

screen mundo_notebook_status():
    # A faixa superior mostra só mensagens novas; registros n/t ficam no notebook.
    use hud_mensagens

screen mundo_hud():
    zorder 70
    if inventory_enabled and item_notebook and not main_menu and not _menu and renpy.get_screen("say") and not renpy.get_screen("im_mapa") and not renpy.get_screen("im_interior") and not renpy.get_screen("im_transicao"):
        use mundo_notebook_status

init python:
    config.overlay_screens.append("mundo_hud")
