# O objeto abre sobre a mochila: Esc/I fecha só esta camada e devolve o foco.
screen objeto_uso(item_id):
    modal True
    zorder 130
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action Hide("objeto_uso")
    key "K_i" action Hide("objeto_uso")

    add Solid("#000000b0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1080
        vbox:
            spacing 24
            text ITENS_NOME[item_id] style "nb_titulo"
            hbox:
                spacing 32
                add ("item " + item_id + "_idle") xysize (220, 220) yalign 0.5
                vbox:
                    spacing 18
                    xsize 620
                    text objeto_estado(item_id) style "nb_secao" size tam id "objeto_estado"
                    if item_id == "garrafinha":
                        text _("Água na garrafa") style "nb_texto" size tam
                        bar:
                            value (1 if garrafinha_cheia else 0)
                            range 1
                            xsize 520
                            ysize 22
                            left_bar Solid("#75c8f0")
                            right_bar Solid("#35434f")
                        text _("A garrafa continua na mochila depois de beber.") style "nb_texto" size tam
                    else:
                        text _("Você pode emprestá-la quando alguém precisar durante uma conversa. A pessoa devolve antes de vocês se despedirem.") style "nb_texto" size tam
                        if caneta_gestos:
                            $ nomes_gestos = ", ".join(im_nome(cid) for cid in sorted(caneta_gestos))
                            text _("Quem já usou sua caneta: [nomes_gestos].") style "nb_dica"

            if item_id == "garrafinha":
                hbox:
                    spacing 20
                    textbutton _("Beber água"):
                        style "nb_botao"
                        id "objeto_beber"
                        sensitive item_garrafinha and garrafinha_cheia
                        action Function(ui_manter_tela, rw_audio_use, beber_agua, "water_drink")
                    textbutton _("Reabastecer"):
                        style "nb_botao"
                        id "objeto_reabastecer"
                        sensitive pode_reabastecer_garrafinha()
                        action Function(ui_manter_tela, rw_audio_use, reabastecer_garrafinha, "water_fill")
                if not garrafinha_cheia and not pode_reabastecer_garrafinha():
                    text _("Dá para encher a garrafa no café, quando está aberto, ou na casa da Joice, durante a visita.") style "nb_dica"
            textbutton _("Voltar à mochila (Esc ou I)"):
                style "nb_botao"
                id "objeto_voltar"
                default_focus True
                action Hide("objeto_uso")


# Chamado apenas no meio de uma conversa escrita. Não cobra nem recompensa:
# o motor da intermissão continua responsável pelo resultado da conversa.
label objeto_emprestimo_caneta(destinatario):
    if not pode_emprestar_caneta(destinatario):
        return
    $ renpy.dynamic("objeto_nome")
    $ objeto_nome = im_nome(destinatario)
    "{i}[objeto_nome] procura uma caneta para fazer uma anotação.{/i}"
    menu (tipo="conversa"):
        "Emprestar a caneta":
            if emprestar_caneta(destinatario):
                "{i}Você tira a caneta azul da mochila e entrega a [objeto_nome].{/i}"
                $ renpy.say(getattr(store, destinatario), __("Valeu! É só uma anotação, já te devolvo."))
        "Continuar com a minha caneta":
            "{i}[objeto_nome] encontra outra caneta entre as coisas e a conversa segue.{/i}"
    return

label objeto_devolver_caneta(destinatario):
    if caneta_emprestada_para == destinatario:
        $ renpy.dynamic("objeto_nome")
        $ objeto_nome = im_nome(destinatario)
        "{i}[objeto_nome] termina de escrever e estende a caneta de volta.{/i}"
        $ devolver_caneta(destinatario)
        "{i}Você guarda a caneta na mochila.{/i}"
        $ renpy.say(getattr(store, destinatario), __("Obrigada pelo empréstimo. Salvou a anotação."))
    return
