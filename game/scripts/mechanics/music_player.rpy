# Recompensa própria: não entra nas trocas nem pode ser enviada ao quarto.
label rw_player_reward_offer:
    $ rw_player_reward_offered = True
    "{i}Depois do favor, oferecem um pequeno tocador que estava guardado. Você pode ficar com ele para escolher as músicas encontradas pelo caminho.{/i}"
    menu:
        "Receber o tocador":
            $ rw_player_receive()
            "{i}O tocador ficou na mochila. Abra o aparelho e escolha uma música do caminho. Ele não muda o volume das preferências.{/i}"
        "Deixar para pegar depois":
            "{i}A recompensa continua disponível na mochila quando você quiser recebê-la.{/i}"
    return

# Aparelho: visor com a arte da família de lugar e legenda à esquerda; lista
# das músicas encontradas à direita. Tocar uma linha da lista continua sendo o
# atalho direto; Anterior/Próxima só folheiam o visor, sem som e sem tocar.
# origem="epilogo": aberto pelo quarto final, sem Mochila por trás. Voltar e
# Esc só escondem o aparelho; o quarto chama rw_player_devolver_roteiro() ao
# seguir. Sem pausa própria: o canal "music" também carrega o roteiro e os
# silêncios da prova e da projeção.
style player_corpo is frame:
    background Solid("#1a2229")
    padding (44, 36)

style player_moldura is frame:
    background Solid("#06090c")
    padding (10, 10)

style player_legenda is frame:
    background Solid("#0f1d22")
    padding (22, 16)
    xfill True

style player_titulo is text:
    color "#e4f6ef"
    bold True

style player_linha is text:
    color "#b9d3cb"

style player_estado is text:
    color "#ffffff"

screen music_player(origem=None):
    modal True
    zorder 110
    default visor = rw_player_inicio_visor()
    default ajuda = False
    $ epilogo = origem == "epilogo"
    $ pequeno = renpy.variant("small")
    $ maior = texto_maior_ativo()
    $ tam = (30 if maior else 24) + (4 if pequeno else 0)
    $ faixas = rw_player_faixas()
    $ escolhida = rw_player_escolhida()
    # Um load ou uma chave que saiu do manifesto não deixa o visor órfão.
    $ atual = visor if visor in faixas else (faixas[0] if faixas else None)
    # Texto maior e tela pequena encolhem a capa antes de qualquer controle.
    $ vw = 448 if pequeno else (640 if maior else 768)
    $ vh = vw * 9 // 16
    $ largura = 1840 if pequeno else 1720
    # No small a capa encolhe, mas a coluna guarda largura para três botões
    # tocáveis; a capa fica centrada na moldura.
    $ coluna = 900 if pequeno else vw + 20
    $ lista_w = largura - 88 - coluna - 48
    $ anterior = rw_player_vizinha(atual, -1)
    $ proxima = rw_player_vizinha(atual, 1)
    key "game_menu" action Hide("music_player")
    if epilogo:
        key "K_i" action Hide("music_player")
    else:
        key "K_i" action [Hide("music_player"), If(_menu, Return(), Hide("inventory_screen"))]
    timer 0.5 repeat True action Function(rw_player_atualizar, _update_screens=False)
    add Solid("#000000b8")
    frame:
        style "player_corpo"
        align (0.5, 0.5)
        xsize largura
        vbox:
            spacing 18
            hbox:
                xfill True
                text _("Tocador") style "nb_titulo" yalign 0.5
                hbox:
                    xalign 1.0
                    spacing 14
                    textbutton (_("Fechar a ajuda") if ajuda else _("Como usar")):
                        style "nb_botao"
                        text_size tam
                        id "player_ajuda"
                        selected ajuda
                        action ToggleScreenVariable("ajuda")
                    textbutton (_("Voltar ao quarto") if epilogo else _("Voltar à mochila")):
                        style "nb_botao"
                        text_size tam
                        id "player_voltar"
                        action Hide("music_player")
            hbox:
                spacing 48
                vbox:
                    xsize coluna
                    spacing 16
                    frame:
                        style "player_moldura"
                        id "player_visor"
                        xfill True
                        vbox:
                            xfill True
                            add Transform(rw_player_capa(atual), xysize=(vw, vh), fit="contain") xalign 0.5
                            frame:
                                style "player_legenda"
                                vbox:
                                    spacing 6
                                    if atual:
                                        text rw_player_title(atual) style "player_titulo" size tam + 8 substitute False
                                    else:
                                        text _("Nenhuma música ainda") style "player_titulo" size tam + 8
                                    text rw_player_linha(atual) style "player_linha" size tam - 2 substitute False
                                    text rw_player_estado(atual) style "player_estado" size tam id "player_estado" substitute False
                    hbox:
                        spacing 12
                        textbutton _("Anterior"):
                            style "nb_botao"
                            text_size tam
                            id "player_anterior"
                            activate_sound None
                            sensitive anterior is not None
                            action SetScreenVariable("visor", anterior)
                        textbutton (_("Escolhida") if atual is not None and atual == escolhida else _("Tocar")):
                            style "nb_botao"
                            text_size tam
                            id "player_tocar"
                            activate_sound None
                            sensitive atual is not None and atual != escolhida
                            action Function(rw_player_tocar, atual)
                        textbutton _("Próxima"):
                            style "nb_botao"
                            text_size tam
                            id "player_proxima"
                            activate_sound None
                            sensitive proxima is not None
                            action SetScreenVariable("visor", proxima)
                    if ajuda or not persistent.rw_player_dica_vista:
                        frame:
                            style "nb_cartao"
                            id "player_dica"
                            vbox:
                                spacing 8
                                text _("Toque numa música da lista para ouvir agora. Anterior e Próxima só folheiam o visor; Tocar começa a música que está nele.") style "nb_texto" size tam
                                if ajuda:
                                    text _("Silêncios da história fazem uma pausa na sua escolha, que vale até o fim do dia. O volume segue as preferências.") style "nb_dica" size tam - 2
                vbox:
                    xsize lista_w
                    spacing 14
                    text (_("Músicas encontradas nesta partida ({n})").format(n=len(faixas))) style "nb_secao" size tam substitute False
                    viewport:
                        id "player_lista"
                        ysize (560 if maior or pequeno else 640)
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
                            for key in faixas:
                                textbutton ((_("Escolhida · ") if key == escolhida else "") + rw_player_title(key)):
                                    style "nb_botao"
                                    text_size tam
                                    id ("player_faixa_" + key)
                                    xfill True
                                    activate_sound None
                                    selected key == escolhida
                                    action [SetScreenVariable("visor", key), Function(rw_player_tocar, key)]
                            if not faixas:
                                text _("Quando uma música começar na história, ela fica aqui, mesmo com o volume zerado.") style "nb_texto" size tam id "player_vazio"
                    textbutton _("Voltar à trilha da história"):
                        style "nb_botao"
                        text_size tam
                        id "player_automatico"
                        activate_sound None
                        sensitive escolhida is not None
                        action Function(rw_player_soltar)
                    if pequeno:
                        text _("Arraste a lista para ver mais músicas. Toque numa delas para ouvir.") style "nb_dica" size tam - 2
                    elif epilogo:
                        text _("Setas escolhem, Enter toca. PgUp/PgDn percorrem a lista; Esc volta ao quarto.") style "nb_dica" size tam - 2
                    else:
                        text _("Setas escolhem, Enter toca. PgUp/PgDn percorrem a lista; Esc volta à mochila.") style "nb_dica" size tam - 2
