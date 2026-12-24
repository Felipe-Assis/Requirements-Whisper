default selected_contact_description = ""

transform grayscale_icon:
    matrixcolor Matrix([
        0.3, 0.6, 0.1,
        0.3, 0.6, 0.1,
        0.3, 0.6, 0.1
    ])
    alpha 0.8

# Tile de contato: com foco (mouse ou teclado), fundo na cor de destaque.
# Nome, disponibilidade e amizade vêm escritos; o cinza do retrato
# indisponível é só reforço.
style contato_tile is button:
    background Solid("#1f2730")
    hover_background Solid(gui.accent_color)
    insensitive_background Solid("#171f27")
    padding (10, 12)
    xsize 210

style contato_tile_text is nb_texto:
    size 22
    hover_color "#101820"
    xalign 0.5
    text_align 0.5

# Um único tile de contato, parametrizado por cid (id canônico do contato).
# Lê o estado via getattr(store, ...) e os dados (nome/desc) de AMIGOS_DATA.
# Substitui os 10 blocos copy-paste que existiam antes.
screen contact_tile(cid):
    $ _contato = getattr(store, "contato_" + cid)
    if _contato:
        $ _maior = texto_maior_ativo()
        $ _disponivel = chat_contato_disponivel(cid)
        # Com conversa salva, quem está indisponível abre só para leitura;
        # o chat decide o envio por chat_roteiro_acessivel.
        $ _reler = not _disponivel and bool(chat_historicos.get(cid))
        $ _amizade = getattr(store, "amizade_" + cid)
        $ _laco = amizade_no_maximo(_amizade)
        $ _fracao = __("{v}/10").format(v=amizade_fmt(_amizade))
        $ _alt_amizade = __("amizade {v} de 10").format(v=amizade_fmt(_amizade)) + (", " + __("laço firme") if _laco else "")
        $ _nome = AMIGOS_DATA[cid]["name"]
        $ _desc = AMIGOS_DATA[cid]["desc"]
        $ _par = cid == "joice" and namorando()
        button:
            style "contato_tile"
            if _par:
                background Frame("gui/finais/moldura_par.png", 14, 14)
                hover_background Frame("gui/finais/moldura_par_foco.png", 14, 14)
            id ("contato_" + cid)
            if _disponivel:
                alt (_nome + ", " + (namoro_desde_texto() + ", " if _par else "") + _alt_amizade)
            elif _reler:
                alt (__("{nome}, indisponível agora. Ver histórico da conversa.").format(nome=_nome) + " " + _alt_amizade)
            else:
                alt (__("{nome}, indisponível agora").format(nome=_nome) + ", " + _alt_amizade)
            if _disponivel or _reler:
                if _disponivel:
                    hovered [SetVariable("selected_contact_description", "{b}%s{/b}\n%s" % (_nome, _desc))]
                else:
                    hovered [SetVariable("selected_contact_description", "{b}%s{/b}\n%s" % (_nome, __("Indisponível agora. Você pode reler a conversa, mas não enviar mensagem.")))]
                unhovered [SetVariable("selected_contact_description", "")]
                # Call, não Jump: aberta por "call screen" numa cena, o
                # return de chat_amigo volta para a cena; com Jump ele
                # encerrava a cena e pulava o resto dela.
                action [SetVariable("amigo_selecionado", cid), Hide("contacts_screen"), Call("chat_amigo")]
            else:
                action None
            vbox:
                spacing 4
                xalign 0.5
                fixed:
                    xysize (140, 140)
                    if _disponivel:
                        add Transform(AMIGOS_DATA[cid]["portrait"], xysize=(140, 140), fit="contain") id ("contato_retrato_" + cid) align (0.5, 0.5)
                    else:
                        add Transform(AMIGOS_DATA[cid]["portrait"], xysize=(140, 140), fit="contain") at grayscale_icon id ("contato_retrato_" + cid) align (0.5, 0.5)
                    if _par:
                        add "gui/finais/coracao.png" xysize (52, 52) pos (102, -4) id "contato_coracao"
                text _nome style "contato_tile_text" size (28 if _maior else 22) bold True
                if _disponivel:
                    text _("Disponível") style "contato_tile_text" size (24 if _maior else 20)
                else:
                    text _("Indisponível agora") style "contato_tile_text" size (24 if _maior else 20) color "#c0c8d0"
                    if _reler:
                        text _("Ver histórico") style "contato_tile_text" size (24 if _maior else 20) underline True id ("contato_reler_" + cid)
                hbox:
                    spacing 6
                    xalign 0.5
                    text "♥" size 18 color HUD_COR_AMIZADE yalign 0.5 prefer_emoji False
                    bar:
                        value _amizade
                        range 10
                        xsize 80
                        ysize 10
                        left_bar friendship_color(_amizade)
                        right_bar "#55606b"
                        thumb None
                        yalign 0.5
                    text _fracao style "contato_tile_text" size (22 if _maior else 18) yalign 0.5 id ("contato_amizade_" + cid)
                # Marca escrita do máximo: não depende da cor da barra.
                if _par:
                    text namoro_desde_texto().capitalize() style "contato_tile_text" size (22 if _maior else 18) color "#f7b4cb" hover_color "#3b1022" id "contato_par" substitute False
                elif _laco:
                    text _("Laço firme") style "contato_tile_text" size (22 if _maior else 18) italic True id ("contato_laco_" + cid)


screen contacts_screen():
    tag contacts
    modal True
    zorder 110

    $ ordem = [cid for cid in chat_contatos_ordem() if getattr(store, "contato_" + cid, False)]
    $ maior = texto_maior_ativo()
    $ colunas = 3 if len(ordem) <= 6 else 5
    $ linhas = max(1, (len(ordem) + colunas - 1) // colunas)
    $ largura = colunas * 210 + (colunas - 1) * 20 + 28

    key "game_menu" action Return()

    add Solid("#000000b0")

    frame:
        style "nb_painel"
        align (0.5, 0.5)
        ysize 1000

        vbox:
            spacing 18
            xsize largura

            hbox:
                xfill True
                text _("Contatos") style "nb_titulo" yalign 0.5
                textbutton _("Fechar"):
                    style "nb_botao"
                    text_size (32 if maior else 28)
                    xalign 1.0
                    id "contatos_fechar"
                    action Return()

            viewport:
                id "contatos_rolagem"
                style_prefix "nb"
                xsize largura
                ysize 550
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_keyboard_focus True
                grid colunas linhas:
                    spacing 20
                    xsize (largura - 28)
                    for cid in ordem:
                        use contact_tile(cid)
                    for vazio in range(colunas * linhas - len(ordem)):
                        null width 210

            frame:
                style "nb_cartao"
                ysize 150
                if selected_contact_description:
                    text "[selected_contact_description]" style "nb_texto" size (28 if maior else 22)
                else:
                    text _("Escolha alguém disponível para conversar. De quem está indisponível, você pode reler a conversa, mas não enviar mensagem agora.") style "nb_texto" size (28 if maior else 22) color "#c0c8d0"

            text _("Setas escolhem · Enter conversa · PgUp/PgDn rolam · Esc fecha."):
                style "nb_dica"
                size (26 if maior else 22)
