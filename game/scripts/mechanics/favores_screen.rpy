# O aviso ocupa o terço superior e não bloqueia a fala nem avança a cena.
transform favor_aviso_entrada:
    on show:
        alpha 0.0 yoffset -20
        ease 0.22 alpha 1.0 yoffset 0
    on hide:
        ease 0.18 alpha 0.0 yoffset -12

screen favor_aceito_aviso(favor_id):
    zorder 160
    if favor_id in favores_aceitos and favor_id in FAVORES:
        $ favor = FAVORES[favor_id]
        frame:
            style "nb_documento"
            xalign 0.5
            ypos 130
            xsize 1120
            padding (28, 22)
            if persistent.vida_movimento and _preferences.transitions != 0:
                at favor_aviso_entrada
            hbox:
                spacing 24
                add favor["icone"]:
                    xysize (88, 88)
                    yalign 0.5
                    alt _(favor["alt"])
                vbox:
                    spacing 6
                    xsize 952
                    text _("Favor aceito") style "nb_documento_meta" size 24
                    text _(favor["titulo"]):
                        style "nb_documento_titulo"
                        size (38 if texto_maior_ativo() else 34)
        timer 4.0 action Hide("favor_aceito_aviso")

screen favor_concluido_aviso(favor_id):
    zorder 160
    if favor_id in favores_aceitos and favor_id in FAVORES:
        $ favor = FAVORES[favor_id]
        frame:
            style "nb_documento"
            xalign 0.5
            ypos 130
            xsize 1120
            padding (28, 22)
            if persistent.vida_movimento and _preferences.transitions != 0:
                at favor_aviso_entrada
            hbox:
                spacing 24
                add favor["icone"]:
                    xysize (88, 88)
                    yalign 0.5
                    alt _(favor["alt"])
                vbox:
                    spacing 6
                    xsize 952
                    text _("Favor concluído") style "nb_documento_meta" size 24
                    text _(favor["titulo"]):
                        style "nb_documento_titulo"
                        size (38 if texto_maior_ativo() else 34)
        timer 4.0 action Hide("favor_concluido_aviso")

screen favores_lista():
    $ cartoes = favores_painel_dados()
    $ jardim = favor_jardim_dados()
    $ tamanho = 34 if texto_maior_ativo() else 28
    $ pequeno = 28 if texto_maior_ativo() else 23
    if encontro_situacao() in ("fechado", "pode") and get_friendship_point("joice") >= 4:
        use encontro_cartao(tamanho, pequeno)
    if not cartoes and not jardim:
        text _("Você ainda não combinou nenhum favor.") style "nb_texto" size tamanho
        text _("Quando aceitar ajudar alguém, o combinado fica guardado aqui.") style "nb_dica"
    for favor in cartoes:
        frame:
            style "nb_documento"
            hbox:
                spacing 24
                add favor["icone"]:
                    xysize (88, 88)
                    alt _(favor["alt"])
                vbox:
                    spacing 10
                    xsize 1140
                    text _(favor["titulo"]) style "nb_documento_titulo"
                    text (_("Aceito · semana {semana}").format(semana=favor["semana"]) + (_(" · concluído") if favor["concluido"] else _(" · em andamento"))) style "nb_documento_meta"
                    text _(favor["resumo"]) style "nb_documento_texto" size tamanho
                    for titulo, situacao in favor["etapas"]:
                        text (titulo + " · " + situacao) style "nb_documento_meta" size pequeno substitute False
                    for nome, situacao in favor["objetos"]:
                        text (nome + " · " + situacao) style "nb_documento_meta" size pequeno substitute False
    if jardim:
        frame:
            style "nb_documento"
            vbox:
                spacing 10
                text _("Jardim do prédio de Joice") style "nb_documento_titulo"
                text _("Uma visita ao gato do jardim, independente de qualquer favor aceito.") style "nb_documento_texto" size tamanho
                if jardim["nome"]:
                    text _("Apelido combinado entre vocês: {nome}").format(nome=jardim["nome"]) style "nb_documento_meta" size pequeno substitute False
                if jardim["tigela"]:
                    text _("A tigela foi entregue à pessoa responsável.") style "nb_documento_meta" size pequeno
