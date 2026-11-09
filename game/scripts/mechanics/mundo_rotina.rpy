label campus_aula:
    call universidade_aula_aberta from _campus_universidade_aula
    return

label campus_grupo:
    $ renpy.dynamic("campus_nome", "campus_quem", "campus_cid", "campus_attr", "campus_final")
    $ campus_cid = campus_colega()
    $ campus_nome = im_nome(campus_colega())
    $ campus_quem = getattr(store, campus_colega())
    "{i}[campus_nome] passa pelo campus para um encontro com estudantes. Vocês abrem o caderno na mesa e combinam quarenta e cinco minutos de conversa.{/i}"
    $ campus_attr = "retorno_thinking" if im_semana_atual >= 3 else "thinking"
    $ config.show(campus_cid + " " + campus_attr, at_list=[right_zoom], tag=campus_cid)
    $ renpy.say(campus_quem, _("O estágio traz exemplos bons, mas também precisamos dar espaço às aulas e ao descanso. O que você conseguiu aprender esta semana?"))
    call interior_retomo_campus from _campus_retomo_anotacao
    "{i}Você conta um problema sem expor ninguém. Quer entender como a teoria ajuda a explicar o que viu.{/i}"
    $ campus_final = "retorno_positive" if im_semana_atual >= 3 else "positive"
    if renpy.has_image(campus_cid + " " + campus_final, exact=True):
        $ config.show(campus_cid + " " + campus_final, tag=campus_cid)
    $ renpy.say(campus_quem, _("Fechado. Quando nosso tempo acabar, a gente continua outro dia."))
    "{i}O grupo compara exemplos e encerra no horário combinado. Você volta à rotina com uma conversa a mais, sem empilhar outro compromisso.{/i}"
    $ renpy.hide(campus_cid)
    return

screen im_agenda_rotina(semana):
    vbox:
        spacing 6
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
    key "game_menu" action Return("mapa")
    key "K_BACKSPACE" action Return("mapa")
    key "alt_K_DOWN" action Function(im_rolar_salas, rolagem_salas, 170)
    key "alt_K_UP" action Function(im_rolar_salas, rolagem_salas, -170)
    add im_bg_disp(im_poi_bg(im_local, semana))
    add Solid("#07131b38")

    frame:
        background Solid("#101820eb")
        xpos 180 ypos 24 xsize 1390
        padding (24, 16)
        vbox:
            spacing 6
            text sala_atual["nome"] style "nb_titulo" size 38
            text (lugar["nome"] + " · " + sala_atual["sub"] + _(" · Sobram {n} min").format(n=im_minutos)) style "nb_dica" size 23

    frame:
        style "nb_painel"
        xpos 1260 ypos 190 xsize 620 ysize 710
        padding (24, 22)
        viewport:
            id "im_interior_acoes"
            ysize 666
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
                    use im_agenda_rotina(semana)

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
    $ n_reg, total_reg = mundo_progresso()
    $ novas = sum(m["id"] not in notebook_mensagens_lidas for m in notebook_mensagens())
    frame:
        background Solid("#101820e8")
        xpos 180 ypos 24 xsize 480
        padding (18, 12)
        vbox:
            spacing 6
            text _("Projeto · {n}/{t} registros").format(n=n_reg, t=total_reg) size 22 color "#ffffff"
            bar value n_reg range max(1, total_reg) xsize 440 ysize 9 left_bar Solid("#8dd6c1") right_bar Solid("#44505c")
            textbutton (_("Notebook · {n} mensagens novas").format(n=novas) if novas else _("Notebook · abrir registros")):
                style "nb_botao"
                text_size 21
                id "mundo_notebook"
                action Show("notebook_registros")

screen mundo_hud():
    zorder 70
    if inventory_enabled and item_notebook and not main_menu and not _menu and renpy.get_screen("say") and not renpy.get_screen("im_mapa") and not renpy.get_screen("im_interior") and not renpy.get_screen("im_transicao"):
        use mundo_notebook_status

init python:
    config.overlay_screens.append("mundo_hud")
