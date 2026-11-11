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

screen favores_lista():
    $ aceitos = favores_lista_dados()
    $ tamanho = 34 if texto_maior_ativo() else 28
    if not aceitos:
        text _("Você ainda não combinou nenhum favor.") style "nb_texto" size tamanho
        text _("Quando aceitar ajudar alguém, o combinado fica guardado aqui.") style "nb_dica"
    else:
        for favor in aceitos:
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
                        text _("Aceito · semana {semana}").format(semana=favor["semana"]) style "nb_documento_meta"
                        text _(favor["resumo"]) style "nb_documento_texto" size tamanho
