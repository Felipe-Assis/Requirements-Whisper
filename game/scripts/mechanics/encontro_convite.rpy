# encontro_convite.rpy
# -------------------------------
# O CONVITE NO CELULAR: quanto falta, onde, quando e o que levar
# -------------------------------

style encontro_botao is chat_assunto_button:
    background Solid("#a63a66")
    hover_background Solid("#f7b4cb")

style encontro_botao_text is chat_assunto_button_text:
    color "#ffffff"
    hover_color "#3b1022"
    bold True

style encontro_opcao is button:
    background Solid("#1f2730")
    hover_background Solid("#f7b4cb")
    selected_background Solid("#a63a66")
    selected_hover_background Solid("#c2527c")
    insensitive_background Solid("#171f27")
    padding (22, 14)

style encontro_opcao_text is nb_texto:
    color "#f4eee3"
    hover_color "#3b1022"
    selected_color "#ffffff"
    selected_hover_color "#ffffff"
    insensitive_color "#8f9aa2"

init python:
    def encontro_falta_texto():
        return __("Afinidade {a} de 10. Faltam {f} para poder marcar um encontro.").format(
            a=amizade_fmt(get_friendship_point("joice")), f=amizade_fmt(encontro_falta()))

    def encontro_mandar(programa, hora, objeto, chamada):
        # A conversa aberta só para leitura não envia. A oferta do fim de semana não passa por ela.
        if not chamada and not chat_roteiro_acessivel("joice"):
            return
        if not encontro_marcar(programa, hora, objeto):
            return
        rw_audio_ui("fb_confirmacao")
        if chamada:
            return True
        renpy.hide_screen("encontro_convite")
        renpy.restart_interaction()


# Linha fixa no topo da conversa com Joice.
screen encontro_faixa(disponivel=True):
    $ situacao = encontro_situacao()
    $ tam = 25 if texto_maior_ativo() else 20
    fixed:
        xysize (784, 64)
        if situacao == "pode" and disponivel:
            textbutton _("♥ Convidar para um encontro"):
                style "encontro_botao"
                text_size tam + 2
                align (0.5, 0.5)
                id "encontro_convidar"
                action Show("encontro_convite")
        else:
            hbox:
                yalign 0.5
                spacing 12
                if situacao == "namoro":
                    add "gui/finais/coracao.png" xysize (34, 34) yalign 0.5
                $ marcado = encontro_marcado
                text (namoro_desde_texto().capitalize() if situacao == "namoro"
                      else __("Encontro marcado: {p}, {h}.").format(p=__(ENCONTRO_PROGRAMAS[marcado["programa"]]["titulo"]).lower(), h=__(ENCONTRO_HORAS[marcado["hora"]][0]).lower()) if situacao == "marcado"
                      else encontro_falta_texto() if situacao == "fechado"
                      else __("O convite volta quando ela puder responder.") if situacao == "pode"
                      else __("Vocês combinaram: amizade, sem sumir.")):
                    style "nb_dica"
                    size tam
                    color "#f7b4cb"
                    xmaximum 730
                    yalign 0.5
                    id "encontro_estado"
                    substitute False


# No notebook, antes de o convite existir.
screen encontro_cartao(tamanho, pequeno):
    frame:
        style "nb_documento"
        hbox:
            spacing 24
            add FAVORES["convite_joice"]["icone"]:
                xysize (88, 88)
                alt __(FAVORES["convite_joice"]["alt"])
            vbox:
                spacing 10
                xsize 1140
                text _("Um convite") style "nb_documento_titulo"
                if encontro_falta():
                    text encontro_falta_texto() style "nb_documento_texto" size tamanho id "encontro_falta" substitute False
                    text _("Conversas pelo celular, encontros da semana, favores com ela e histórias do estágio que você conta aproximam vocês. É opcional e não muda o projeto.") style "nb_documento_meta" size pequeno
                else:
                    text _("Dá para chamar Joice para um encontro pela conversa com ela, no celular. É opcional e não muda o projeto.") style "nb_documento_texto" size tamanho


screen encontro_convite(chamada=False):
    modal True
    zorder 130
    default programas = encontro_programas()
    default objetos = encontro_objetos()
    default programa = None
    default hora = None
    default objeto = "nada"
    $ maior = texto_maior_ativo()
    $ tam = 28 if maior else 23
    $ fechar = Return(False) if chamada else Hide("encontro_convite")
    key "game_menu" action fechar
    add Solid("#000000c8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        padding (44, 24)
        xsize 1800
        vbox:
            spacing 14
            hbox:
                spacing 18
                add "gui/finais/coracao.png" xysize (54, 54) yalign 0.5
                text _("Um convite para Joice") style "nb_titulo" size 40 yalign 0.5
            viewport:
                xsize 1712
                ysize 780
                id "encontro_rolagem"
                style_prefix "nb"
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vbox:
                    spacing 14
                    text _("Aonde vocês vão?") style "nb_secao" size tam + 4
                    hbox:
                        box_wrap True
                        spacing 16
                        box_wrap_spacing 16
                        for pid, porque in programas:
                            $ p = ENCONTRO_PROGRAMAS[pid]
                            button:
                                style "encontro_opcao"
                                xsize 546
                                id ("encontro_programa_" + pid)
                                selected (programa == pid)
                                action [SetScreenVariable("programa", pid), SetScreenVariable("hora", next((h for h, m in encontro_horas(pid) if m is None), None))]
                                vbox:
                                    spacing 4
                                    text (("✓ " if programa == pid else "") + __(p["titulo"])) style "encontro_opcao_text" size tam + 2 bold True substitute False
                                    text p["desc"] style "encontro_opcao_text" size tam - 2
                                    if porque:
                                        text porque.capitalize() style "encontro_opcao_text" size tam - 4 italic True substitute False
                    if len(programas) < 4:
                        text _("O que vocês viverem abre outros programas.") style "nb_dica" size tam - 2
                    if programa:
                        text _("Quando?") style "nb_secao" size tam + 4
                        hbox:
                            spacing 16
                            for hid, motivo in encontro_horas(programa):
                                button:
                                    style "encontro_opcao"
                                    id ("encontro_hora_" + hid)
                                    selected (hora == hid)
                                    action (SetScreenVariable("hora", hid) if motivo is None else None)
                                    text (("✓ " if hora == hid else "") + __(ENCONTRO_HORAS[hid][0]) + (" · " + motivo if motivo else "")) style "encontro_opcao_text" size tam substitute False
                        text _("O fim de semana fica fora do seu tempo livre: não gasta minutos nem energia.") style "nb_dica" size tam - 2
                        if len(objetos) > 1:
                            text _("Quer levar alguma coisa?") style "nb_secao" size tam + 4
                            hbox:
                                box_wrap True
                                spacing 16
                                box_wrap_spacing 12
                                for oid in objetos:
                                    button:
                                        style "encontro_opcao"
                                        id ("encontro_objeto_" + oid)
                                        selected (objeto == oid)
                                        action SetScreenVariable("objeto", oid)
                                        text (("✓ " if objeto == oid else "") + __(ENCONTRO_OBJETOS[oid][0])) style "encontro_opcao_text" size tam substitute False
            hbox:
                spacing 24
                xalign 0.5
                textbutton _("Agora não"):
                    style "nb_botao"
                    id "encontro_cancelar"
                    action fechar
                textbutton _("Mandar o convite"):
                    style "nb_botao"
                    id "encontro_mandar"
                    action (Function(encontro_mandar, programa, hora, objeto, chamada) if programa and hora else None)
