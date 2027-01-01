default selected_item_description = ""

# Tabela de dados dos itens da Mochila (Fase 4.3), na ordem de exibição.
define ITENS_ORDER = KIT_ESSENCIAL

# Nome curto que aparece embaixo de cada item.
define ITENS_NOME = {
    "notebook": _("Notebook"),
    "celular": _("Celular"),
    "bloco_de_notas": _("Bloco de notas"),
    "caneta": _("Caneta"),
    "garrafinha": _("Garrafinha"),
}

# Descrição mostrada quando o item recebe foco (mouse ou teclado).
define ITENS_DESC = {
    "notebook": _("{b}Notebook{/b}{vspace=10}{i}Ferramenta essencial de qualquer dev. Carregado de códigos, sonhos e deadlines.{/i}{vspace=10}Abra para consultar os registros do projeto."),
    "celular": _("{b}Celular{/b}{vspace=10}{i}Usado para comunicação com colegas de equipe, anotações rápidas e, claro, memes no grupo.{/i}{vspace=10}Abra para ver os contatos e conversar."),
    "bloco_de_notas": _("{b}Bloco de Notas{/b}{vspace=10}{i}Útil para anotar requisitos durante entrevistas ou reuniões importantes.{/i}"),
    "caneta": _("{b}Caneta Azul{/b}{vspace=10}{i}Companheira fiel para anotar qualquer coisa, inclusive ideias geniais ou rabiscos.{/i}{vspace=10}Abra para consultar seu estado e os empréstimos."),
    "garrafinha": _("{b}Garrafinha de Água{/b}{vspace=10}{i}Hidratação é vida. Não esqueça de beber água!{/i}{vspace=10}Abra para beber ou reabastecer no café ou na copa."),
}

# Tile de item: fundo escuro; com foco (mouse ou teclado), fundo na cor de
# destaque, para a navegação pelas setas ficar visível.
style inv_tile is button:
    background Solid("#1f2730")
    hover_background Solid(gui.accent_color)
    padding (12, 12)
    xsize 200

style inv_tile_text is nb_texto:
    size 22
    hover_color "#101820"
    xalign 0.5
    text_align 0.5

# Tile unico parametrizado. Celular abre os contatos, notebook abre os
# registros da rota (notebook_screen.rpy); caneta e garrafinha abrem seu uso.
# hovered tambem dispara no foco por teclado, entao a descricao aparece ao
# navegar com as setas.
screen inventory_tile(item_id):
    if getattr(store, "item_" + item_id):
        button:
            style "inv_tile"
            id ("inv_" + item_id)
            alt ITENS_DESC[item_id]
            hovered SetVariable("selected_item_description", ITENS_DESC[item_id])
            unhovered SetVariable("selected_item_description", "")
            if item_id == "celular":
                action [Hide("inventory_screen"), Call("celular_abrir")]
            elif item_id == "notebook":
                action [Hide("inventory_screen"), Show("notebook_registros")]
            elif item_id in ("garrafinha", "caneta"):
                action Show("objeto_uso", item_id=item_id)
            else:
                action NullAction()
            vbox:
                spacing 8
                xalign 0.5
                add ("item " + item_id + "_idle") xalign 0.5
                text ITENS_NOME[item_id] style "inv_tile_text" size (31 if renpy.variant("touch") else 22)
                if item_id == "garrafinha":
                    text (_("Cheia") if garrafinha_cheia else _("Vazia")) style "inv_tile_text"

screen inventory_screen():
    tag inventory
    modal True
    zorder 100

    # Aberta por ShowMenu: Return() encerra o menu. Por Show (testes), Hide.
    $ fechar_mochila = If(_menu, Return(), Hide("inventory_screen"))
    $ toque = renpy.variant("touch")
    $ tam = (34 if texto_maior_ativo() else 31) if toque else (30 if texto_maior_ativo() else 24)
    key "game_menu" action fechar_mochila
    key "K_i" action fechar_mochila

    add PAINEL_VEU

    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1180

        vbox:
            spacing 20

            hbox:
                xfill True
                vbox:
                    yalign 0.5
                    text _("Mochila") style "nb_titulo"
                    text mochila_resumo() style "nb_dica" id "mochila_resumo"
                textbutton _("Fechar (Esc ou I)"):
                    style "painel_botao"
                    text_size (tam if toque else menu_tam())
                    if toque:
                        yminimum 112
                        text_yalign .5
                    xalign 1.0
                    id "inventory_fechar"
                    action fechar_mochila

            viewport:
                id "inventory_conteudo"
                ymaximum (380 if toque else 460 if tam > 24 else 520)
                xfill True
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    spacing 20
                    xfill True
                    hbox:
                        spacing 18
                        for item_id in ITENS_ORDER:
                            use inventory_tile(item_id)
                    if rw_player_owned:
                        textbutton _("Tocador · escolher uma música encontrada"):
                            style "painel_botao"
                            id "inventory_tocador"
                            action Show("music_player")
                    elif rw_player_reward_available() and not renpy.has_screen("app_tocador"):
                        # Com o aplicativo Tocador, a novidade chega pelo celular.
                        textbutton _("Recompensa disponível · receber o tocador"):
                            style "painel_botao"
                            id "inventory_receber_tocador"
                            action Function(rw_player_receive_action)
                    use favores_mochila_secao
                    if not any(getattr(store, "item_" + i) for i in ITENS_ORDER) and not favores_mochila_dados() and not rw_player_owned and not rw_player_reward_available():
                        text _("A Mochila está vazia.") style "nb_texto" size tam id "inventory_vazia"

            if caneta_emprestada_para:
                text objeto_estado("caneta") style "nb_texto" size tam

            # Descrição do item com foco; altura fixa para a tela não pular.
            frame:
                style "nb_cartao"
                ysize (266 if toque else 220 if tam > 24 else 180)
                if selected_item_description:
                    text "[selected_item_description]" style "nb_texto" size tam
                else:
                    text _("Passe o mouse ou use as setas para ver a descrição de um item.") style "nb_texto" size tam color "#c0c8d0"

            text _("Setas escolhem um item, Enter usa, Esc ou I fecha."):
                style "nb_dica" size tam

# Botão de acesso ao inventário
screen inventory_button():
    # A imagem mantém o tamanho da faixa superior nos dois modos de entrada.
    zorder 71
    if inventory_enabled:
        $ toque = renpy.variant("touch")
        add Solid("#0f1a22d9") pos (16, HUD_TOPO) xysize (HUD_ALTURA, HUD_ALTURA)
        imagebutton:
            idle "item mochila_idle"
            hover mochila_hover_imagem()
            action [Function(hud_dica_mochila, False), ShowMenu("inventory_screen")]
            alt (_("Mochila") + ". " + mochila_resumo())
            tooltip mochila_resumo()
            hovered Function(hud_dica_mochila, True)
            unhovered Function(hud_dica_mochila, False)
            id "hud_mochila"
            at hud_mochila_escala
            # O contorno da fechada mantém o foco do mouse estável na borda.
            focus_mask "item mochila_idle"
            if toque:
                # A escala da HUD reduz 212 para 112. A margem mantém o ícone na mesma posição.
                pos (0, 0)
                xysize (212, 212)
                padding (42, 30, 42, 54)
                focus_mask None
            else:
                xpos 22
                ypos (HUD_TOPO + 6)
                xysize (128, 128)
        # O mesmo resumo escrito aparece no hover e no foco por teclado.
        $ dica_mochila = GetTooltip("inventory_button")
        if dica_mochila:
            frame:
                background Solid("#0f1a22ee")
                padding (12, 6)
                pos (16, HUD_TOPO + HUD_ALTURA + 6)
                text dica_mochila size hud_tam(18) color "#f2efe6" id "mochila_dica"
