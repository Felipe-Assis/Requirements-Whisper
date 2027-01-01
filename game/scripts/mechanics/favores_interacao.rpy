# Favores no tempo livre: a etapa escolhida no mapa roda aqui; as salas dos favores
# ganham portas clicáveis e uma tela de objetos. Regras em logic/favores_mundo.rpy.

default favores_epilogo_visto = False

# Chamado por im_executar quando a opção do mapa é um favor. A viagem acontece
# sempre (o jogador foi até lá); o custo da etapa só entra depois do aceite, e
# uma etapa interrompida depois de iniciada é cobrada uma vez.
label favor_executar(op):
    $ renpy.dynamic("fx_alvo", "fx_resultado", "fx_vem", "rw_audio_story", "rw_audio_label")
    $ fx_alvo = favor_op_preparar(op)
    if fx_alvo is None:
        return
    $ fx_vem = favor_quem_vem(fx_alvo, op)
    call im_deslocar(op) from _favor_deslocar
    $ rw_audio_story = fx_alvo["label"]
    $ renpy.dynamic(ladeira_missao=fx_alvo["favor"] == "robo")
    $ im_mostrar_local(op)
    $ lugar_titulo_chegar(ladeira_titulo(op["poi"]))
    $ favor_op_abrir(fx_alvo, op)
    if fx_vem:
        # A pessoa estava em outro lugar do mapa: a cena espera por ela.
        $ renpy.say(None, __("{{i}}{nome} avisa pelo celular que está a caminho e chega pouco depois de você.{{/i}}").format(nome=fx_vem[0]))
    call expression fx_alvo["label"] pass (etapa=fx_alvo["arg"]) from _favor_conteudo
    $ fx_resultado = _return
    $ localidades_conteudo_limpar()
    $ favor_op_fechar(fx_alvo, op, fx_resultado)
    if rw_player_reward_available() and not rw_player_reward_offered:
        call rw_player_reward_offer from _rw_player_reward_offer
    $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, im_semana_atual))
    return

# Uma única vez no epílogo, só para quem tem algo a lembrar (conclusões, empréstimos, jardim).
label favores_epilogo_oferecer:
    if favores_epilogo_visto:
        return
    if not favores_aceitos and not favor_jardim_dados():
        return
    $ favores_epilogo_visto = True
    call favores_historias_epilogo from _favores_epilogo
    return

# ---------------- portas ----------------

init python:
    def favor_portas_visiveis():
        if not renpy.get_screen("im_interior") or sala_modal_por_cima():
            return []
        if any(renpy.get_screen(s) for s in ("choice", "input", "inventory_screen", "notebook_registros", "objeto_uso",
                                              "interior_explorar", "favor_explorar", "quarto_objetos")):
            return []
        sala = favor_sala_atual()
        if not sala or not store.im_semana_atual:
            return []
        return favor_portas(sala, store.im_semana_atual)

    def favor_objetos_botao_visivel():
        if not renpy.get_screen("im_interior") or sala_modal_por_cima():
            return False
        if any(renpy.get_screen(s) for s in ("choice", "input", "inventory_screen", "notebook_registros", "objeto_uso",
                                              "interior_explorar", "favor_explorar")):
            return False
        sala = favor_sala_atual()
        return bool(sala and favor_sala_com_objetos(sala))

    def favor_objeto_imagem(objeto, foco=False):
        brilho = 0.16 if foco else 0.0
        if objeto["pos"] and objeto.get("mover"):
            return favor_quarto_peca(objeto["caminho"], objeto["pos"], objeto["tam"], brilho)
        if objeto["pos"] and objeto["caminho"] in OBJETOS_APOIO:
            return objeto_apoiado(objeto["caminho"], *objeto["tam"], brilho=brilho)
        return favor_peca_imagem(objeto["caminho"], objeto["tam"], brilho)

    def favor_quarto_peca(caminho, pos, tam, brilho=0.0):
        """O que fica sobre um móvel do quarto aparece deitado, com sombra; o do mural fica como está."""
        if pos not in [s[:2] for s in FAVORES_QUARTO_SLOTS["mesa"]]:
            return favor_peca_imagem(caminho, tam, brilho - (0.12 if time_period() == "noite" else 0.0))
        pecas = caminho if isinstance(caminho, (tuple, list)) else (caminho,)
        largura = int(tam[0] / len(pecas))
        cor = BrightnessMatrix(brilho)
        if quarto_tom():
            cor = quarto_tom() * cor
        saida = []
        for c in pecas:
            if c in OBJETOS_APOIO:
                saida.append(objeto_apoiado(c, largura, tam[1], brilho, tom=quarto_tom()))
            else:  # Cartão desenhado e página do ateliê ocupam o arquivo inteiro.
                sombra = Transform(Solid("#000000"), xysize=(largura, tam[1]), alpha=0.35, pos=(2, 2))
                saida.append(Fixed(sombra, Transform(c, xysize=(largura, tam[1]), matrixcolor=cor), xysize=(largura, tam[1])))
        return HBox(*saida)

    def favor_peca_imagem(caminho, tam, brilho=0.0):
        """Uma peça ou várias lado a lado (tupla), no tamanho pedido."""
        if isinstance(caminho, (tuple, list)):
            largura = int(tam[0] / len(caminho))
            return HBox(*[Transform(c, xysize=(largura, tam[1]), fit="contain", matrixcolor=BrightnessMatrix(brilho))
                          for c in caminho])
        return Transform(caminho, xysize=tam, fit="contain", matrixcolor=BrightnessMatrix(brilho))

    def favor_quarto_visivel():
        """O quarto à vista (cena ou lembrança): os objetos deixados lá reaparecem sempre."""
        return (not store.main_menu and not store._menu
                and (renpy.showing("bg quarto_manha") or renpy.showing("bg quarto_noite")))

# Passagem entre salas, sempre rotulada, com destaque no mouse e no foco do teclado. Porta que existe no fundo
# é um retângulo sobre ela; sem porta visível vira um atalho de saída (pílula fora da arte). A lista de salas
# da tela continua sendo o caminho alternativo.
screen favor_portas_overlay():
    zorder 62
    if not main_menu and not _menu:
        $ portas = favor_portas_visiveis()
        for destino, rect, rotulo in portas:
            $ atalho = favor_porta_atalho(rect)
            button:
                id ("favor_porta_" + destino)
                pos (rect[0], rect[1])
                xysize (rect[2], rect[3])
                background (Solid("#101820ee") if atalho else Solid("#ffffff2a"))
                hover_background (Solid("#24424fff") if atalho else Solid("#ffffff55"))
                action Return(("visitar", destino))
                alt ((__("Atalho para {sala}. Não gasta minutos.") if atalho else __("Porta para {sala}. Não gasta minutos.")).format(sala=__(rotulo)))
                vbox:
                    xalign 0.5
                    yalign (0.5 if atalho else 0.95)
                    frame:
                        background (None if atalho else Solid("#101820dd"))
                        padding (10, 6)
                        xalign 0.5
                        text ((u"→ " + rotulo) if atalho else rotulo) size (24 if texto_maior_ativo() else 20) color "#f4eee3" text_align 0.5 xmaximum (rect[2] - 20) substitute False

# Objetos que você deixou à vista no quarto, em qualquer cena que mostre o quarto.
screen favores_quarto_ambiente():
    # Camada própria: a câmera leva os objetos junto com o fundo.
    layer "quarto"
    if favor_quarto_visivel() and not cg_ativa:
        $ mural = quarto_mural_progresso()
        if mural:
            frame:
                pos QUARTO_MURAL_LISTA
                xsize 324
                padding (10, 8)
                background Solid("#eee4c9" if time_period() != "noite" else "#c7b695")
                vbox:
                    spacing 3
                    for linha in mural:
                        text linha size 19 color "#253e43" substitute False
        for imagem, posicao, tamanho in favor_quarto_desenho():
            add favor_quarto_peca(imagem, posicao, tamanho):
                pos posicao
                anchor (0.5, 1.0)

screen favor_objetos_entrada():
    zorder 65
    if not main_menu and not _menu and favor_objetos_botao_visivel():
        textbutton _("Objetos desta sala"):
            style "nb_botao"
            id "favor_explorar_entrada"
            xpos 180
            ypos 130
            text_size (30 if texto_maior_ativo() else 25)
            action Call("favor_explorar_sala", favor_sala_atual(), from_current=True)

init python:
    config.overlay_screens.append("favor_portas_overlay")
    config.overlay_screens.append("favor_objetos_entrada")
    config.overlay_screens.append("favores_quarto_ambiente")

label favor_explorar_sala(sala):
    window hide
    call screen favor_explorar(sala)
    window auto
    return

# Objetos reais da sala: só os que existem na arte e cuja condição vale agora.
# Examinar nunca entrega, empresta ou conclui nada.
screen favor_explorar(sala):
    modal True
    zorder 125
    default selecionado = None
    default foco = None
    $ objetos = favor_objetos_visiveis(sala)
    $ tam = 32 if texto_maior_ativo() else 27
    $ painel_x, painel_y, painel_w, painel_h = FAVORES_OBJETOS_PAINEL.get(sala, (1260, 150, 620, 760))
    if sala == "favor_cine_foyer":
        $ painel_x, painel_y, painel_w, painel_h = (40, 180, 300, 720)
    key "game_menu" action Return()
    key "K_BACKSPACE" action Return()

    add im_bg_disp(im_poi_bg(sala, im_semana_atual))
    use localidade_camadas_visita(sala)
    add Solid("#07131b18")
    frame:
        background Solid("#101820eb")
        xpos 180 ypos 24 xsize 1380
        padding (24, 16)
        vbox:
            spacing 5
            text __(FAVORES_SALAS[sala]["nome"]) style "nb_titulo" size 38
            text _("Objetos da sala · examinar não gasta tempo e não leva nada embora") style "nb_dica" size 24

    for objeto in objetos:
        if objeto["pos"]:
            imagebutton:
                id ("favor_objeto_" + objeto["id"])
                pos objeto["pos"]
                xanchor 0.5
                yanchor 1.0
                idle favor_objeto_imagem(objeto)
                hover favor_objeto_imagem(objeto, True)
                focus_mask True
                alt objeto["nome"]
                hovered SetScreenVariable("foco", objeto["id"])
                unhovered SetScreenVariable("foco", None)
                action SetScreenVariable("selecionado", objeto["id"])
            if foco == objeto["id"]:
                frame:
                    pos (objeto["pos"][0], objeto["pos"][1] - objeto["tam"][1] - 12)
                    xanchor 0.5
                    yanchor 1.0
                    background Solid("#152e38ed")
                    padding (12, 7)
                    text objeto["nome"] size 24 color "#f4eee3" substitute False

    frame:
        style "nb_painel"
        xpos painel_x ypos painel_y xsize painel_w ysize painel_h
        padding (24, 22)
        vbox:
            spacing 14
            text _("Examinar") style "nb_secao" size 30
            viewport:
                id "favor_lista_viewport"
                ysize (190 if painel_h < 500 else 170)
                mousewheel True
                draggable True
                arrowkeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    xsize (painel_w - 90)
                    spacing 8
                    for objeto in objetos:
                        textbutton objeto["nome"]:
                            style "nb_botao"
                            id ("favor_lista_" + objeto["id"])
                            text_size (27 if texto_maior_ativo() else 23)
                            selected selecionado == objeto["id"]
                            action SetScreenVariable("selecionado", objeto["id"])
            $ escolhido = next((o for o in objetos if o["id"] == selecionado), None)
            if escolhido and escolhido.get("mover"):
                textbutton (_("Deixar à vista no quarto") if escolhido["mover"] == "quarto" else _("Guardar na mochila")):
                    style "nb_botao"
                    id "favor_mover_item"
                    action Function(ui_manter_tela, favor_item_mover, escolhido["id"], escolhido["mover"])
            viewport:
                yfill True
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    xsize (painel_w - 90)
                    spacing 14
                    if escolhido:
                        text escolhido["nome"] style "nb_secao" size tam substitute False
                        text escolhido["texto"]() style "nb_texto" size tam substitute False
                    else:
                        text _("Clique num objeto ou use Tab e Enter na lista.") style "nb_dica" size (26 if texto_maior_ativo() else 23)

    frame:
        background Solid("#101820eb")
        xpos 40 ypos 930
        padding (16, 10)
        textbutton _("Voltar à sala · Esc"):
            style "nb_botao"
            id "favor_explorar_voltar"
            action Return()

# ---------------- mochila ----------------

screen favores_mochila_secao():
    $ itens = favores_mochila_dados()
    if itens:
        vbox:
            spacing 10
            text _("Lembranças e empréstimos") style "nb_secao"
            viewport:
                id "favores_mochila_itens"
                ysize 250
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                hbox:
                    spacing 18
                    box_wrap True
                    xsize 1090
                    for item in itens:
                        button:
                            style "inv_tile"
                            id ("favor_item_" + item["id"])
                            alt (item["nome"] + ". " + item["estado"])
                            hovered SetVariable("selected_item_description", "{b}" + item["nome"].replace("{", "{{").replace("[", "[[") + "{/b}{vspace=10}" + item["estado"].replace("{", "{{").replace("[", "[[") + "{vspace=10}{i}" + item["favor"].replace("{", "{{").replace("[", "[[") + "{/i}")
                            unhovered SetVariable("selected_item_description", "")
                            action NullAction()
                            vbox:
                                spacing 8
                                xalign 0.5
                                if item["imagem"]:
                                    add Transform(item["imagem"], xysize=(128, 96), fit="contain") xalign 0.5
                                text item["nome"] style "inv_tile_text" size 20 substitute False
                                if item["emprestimo"]:
                                    text _("Emprestado") style "inv_tile_text" size 18
