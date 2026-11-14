# Recompensa própria: não entra nas trocas nem pode ser enviada ao quarto.
label rw_player_reward_offer:
    $ rw_player_reward_offered = True
    "{i}Depois do favor, oferecem um pequeno tocador que estava guardado. Você pode ficar com ele para escolher as músicas encontradas pelo caminho.{/i}"
    menu:
        "Receber o tocador":
            $ rw_player_receive()
            "{i}Você guarda o tocador na mochila. Ele não muda o volume que você escolheu nas preferências.{/i}"
        "Deixar para pegar depois":
            "{i}A recompensa continua disponível na mochila quando você quiser recebê-la.{/i}"
    return

screen music_player():
    modal True
    zorder 110
    $ tam = 30 if texto_maior_ativo() else 24
    key "game_menu" action Hide("music_player")
    key "K_i" action [Hide("music_player"), If(_menu, Return(), Hide("inventory_screen"))]
    add Solid("#000000b0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1180
        vbox:
            spacing 16
            hbox:
                xfill True
                text _("Tocador") style "nb_titulo" yalign 0.5
                textbutton _("Voltar à mochila"):
                    style "nb_botao"
                    id "player_voltar"
                    xalign 1.0
                    action Hide("music_player")
            if rw_player_selected:
                text (_("Escolhida até o fim do dia: {faixa}").format(faixa=rw_player_title(rw_player_selected))) style "nb_texto" size tam substitute False
            else:
                text _("Tocando a trilha da história.") style "nb_texto" size tam
            text _("Silêncios da história fazem uma pausa na sua escolha. O volume segue as preferências.") style "nb_dica"
            textbutton _("Voltar à trilha da história"):
                style "nb_botao"
                id "player_automatico"
                sensitive rw_player_selected is not None
                action Function(rw_player_choose, None)
            text _("Músicas encontradas nesta partida") style "nb_secao"
            viewport:
                id "player_lista"
                ysize (390 if tam > 24 else 450)
                xfill True
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    spacing 8
                    xfill True
                    for key in rw_player_found:
                        if key != "menu" and key in RW_AUDIO_ASSETS["music"]:
                            textbutton ((_("Escolhida · ") if key == rw_player_selected else "") + rw_player_title(key)):
                                style "nb_botao"
                                text_size tam
                                id ("player_faixa_" + key)
                                xfill True
                                selected key == rw_player_selected
                                action Function(rw_player_choose, key)
                    if not rw_player_found:
                        text _("As músicas aparecem aqui quando começam durante a história, mesmo com volume zero.") style "nb_texto" size tam
            text _("Setas escolhem, Enter toca. PgUp/PgDn percorrem a lista; Esc volta à mochila.") style "nb_dica"
