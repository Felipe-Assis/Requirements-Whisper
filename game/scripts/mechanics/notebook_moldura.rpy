# Moldura do notebook, comum a tudo que abre no aparelho. Par da celular_moldura.
# Área útil: 1620 x 966, com a origem em (150, 86) da tela.
#
# Num aplicativo: screen app_<id>(aparelho="celular"), modal, zorder 115:
#     if aparelho == "notebook":
#         use notebook_moldura(_("Contas"), "#2f7f76"):
#             ...
# Sem voltar_acao, o botão e o Esc fazem Return(). O título e o botão são brancos: escolha
# uma cor de barra escura.
screen notebook_moldura(titulo, cor="#1f4a52", sub="", fundo="#fbfaf6", voltar=None, voltar_acao=None, voltar_id="notebook_voltar", icone=None):
    $ tam_barra = 28 if texto_maior_ativo() else 22
    $ acao_voltar = voltar_acao or Return()
    key "game_menu" action acao_voltar

    add Solid("#080b12b8")
    add rw_placa("#0b1115") pos (134, 6) xysize (1652, 1062)
    fixed:
        pos (150, 22)
        xysize (1620, 1030)
        add Solid(cor) xysize (1620, 64)
        hbox:
            pos (18, 0)
            ysize 64
            spacing 16
            if icone:
                frame:
                    background rw_placa("#ffffff")
                    padding (4, 4)
                    yalign 0.5
                    add Transform(icone, xysize=(42, 42), fit="contain")
            text titulo font gui.interface_text_font size (tam_barra + 6) bold True color "#ffffff" yalign 0.5 id "notebook_barra" substitute False
            if sub:
                # Duas linhas no máximo: o nome de uma empresa pode não caber em uma.
                text sub font gui.interface_text_font size min(tam_barra, 24) line_leading 0 line_spacing 0 xmaximum 720 color "#ffffff" yalign 0.5 id "notebook_progresso" substitute False
        hbox:
            xalign 1.0
            xoffset -14
            ysize 64
            spacing 20
            text __("semana {n}, {hora}").format(n=agenda_semana_visivel(), hora="%02d:%02d" % (game_hour, game_minute)):
                font gui.interface_text_font
                size tam_barra
                color "#ffffff"
                yalign 0.5
                substitute False
                id "notebook_relogio"
            textbutton (voltar or _("Voltar")):
                style "empty"
                background Solid("#ffffff2e")
                hover_background Solid("#ffffff")
                padding (18, 8)
                text_font gui.interface_text_font
                text_size tam_barra
                text_color "#ffffff"
                text_hover_color "#10181c"
                yalign 0.5
                id voltar_id
                default_focus True
                action acao_voltar
        fixed:
            pos (0, 64)
            xysize (1620, 966)
            add fundo
            transclude
