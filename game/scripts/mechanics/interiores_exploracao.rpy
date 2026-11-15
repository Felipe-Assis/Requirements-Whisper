init python:
    def interior_exploracao_sprite(sala, objeto, foco=False):
        if objeto == "fonte":
            return interior_objeto_imagem(INTERIOR_SALAS[sala]["fonte"], foco)
        dado = INTERIOR_EXPLORACAO_SPRITES[objeto]
        luz = (-0.12 if time_period() == "noite" else 0.0) + (0.16 if foco else 0.0)
        return Transform(dado["arquivo"], crop=dado["recorte"], xysize=dado["tamanho"],
                         matrixcolor=BrightnessMatrix(luz))

    def interior_exploracao_pos(sala, objeto):
        if objeto == "fonte":
            return INTERIOR_OBJETOS[INTERIOR_SALAS[sala]["fonte"]]["pos"]
        return INTERIOR_EXPLORACAO_POS[sala][objeto]

    def interior_exploracao_fundo(sala):
        if sala == "quarto":
            return "bg quarto_noite" if time_period() == "noite" else "bg quarto_manha"
        return im_bg_disp(im_poi_bg(sala, store.im_semana_atual))

    def interior_exploracao_botao(sala, acao):
        nomes = {"anotar": __("Guardar pergunta no notebook"), "beber": __("Beber água"),
                 "reabastecer": __("Reabastecer a garrafa"), "emprestar": __("Emprestar minha caneta"),
                 "devolver": __("Receber minha caneta de volta")}
        if acao == "anotar" and interior_nota(sala):
            return __("Pergunta já guardada")
        return nomes.get(acao, "")

    def interior_exploracao_mensagem(sala, acao):
        if not interior_acao(sala, acao):
            return
        mensagens = {"anotar": __("Pergunta guardada no notebook · Documentos"),
                     "beber": __("Você bebeu água. A garrafa continua na mochila, agora vazia."),
                     "reabastecer": __("Garrafa reabastecida. Ela continua sendo a mesma garrafa."),
                     "emprestar": __("Caneta emprestada. Ela saiu da mochila e pode ser recebida de volta aqui."),
                     "devolver": __("Seu mentor devolveu a caneta. Ela voltou para a mochila.")}
        renpy.notify(mensagens[acao])

    # Telas modais que são a própria sala e não cobrem seus controles.
    SALA_TELAS_BASE = ("im_interior",)

    def sala_modal_por_cima(ignorar=SALA_TELAS_BASE):
        """Há alguma tela modal além da sala? Portal, currículo, convite, guia, trajeto, agenda...
        Vale para qualquer tela nova sem entrar numa lista: os controles da sala (objetos e portas) ficam
        acima das telas de zorder baixo e, sem isso, apareceriam sobre elas. O atributo `modal` do objeto
        de tela não é documentado; se faltar, o resultado é "nenhuma" e valem as listas de cada botão."""
        for tag in renpy.get_showing_tags("screens", sort=True):
            if tag in ignorar:
                continue
            tela = renpy.get_screen(tag, "screens")
            modal = getattr(tela, "modal", False)
            if tela is not None and modal and not callable(modal):
                return True
        return False

    def interior_exploracao_overlay_visivel():
        if not (renpy.get_screen("im_interior") or renpy.get_screen("quarto_ambiente")):
            return False
        if sala_modal_por_cima():
            return False
        if any(renpy.get_screen(s) for s in ("choice", "input", "quarto_objetos", "interior_observar", "interior_explorar", "inventory_screen", "notebook_registros", "objeto_uso")):
            return False
        sala = interior_sala_atual()
        return bool(sala and any(interior_objeto_visivel(sala, o) for o in INTERIOR_SALAS[sala]["objetos"]))


# A entrada não muda im_local e a inspeção fecha sobre a mesma sala.
screen interior_exploracao_entrada():
    zorder 65
    if not main_menu and not _menu and interior_exploracao_overlay_visivel():
        $ sala = interior_sala_atual()
        textbutton _("Objetos desta sala"):
            style "nb_botao"
            id "interior_explorar_entrada"
            xpos 180
            ypos (130 if sala != "quarto" else 155)
            text_size (30 if texto_maior_ativo() else 25)
            action Call("interior_explorar_sala", sala, from_current=True)

init python:
    config.overlay_screens.append("interior_exploracao_entrada")


screen interior_retomo_contexto(cid, titulo):
    zorder 35
    frame:
        background Solid("#101820f2")
        xpos 400 ypos 118 xsize 1080
        padding (22, 18)
        hbox:
            spacing 22
            if not renpy.showing(cid):
                add im_retrato(cid, 130)
            vbox:
                spacing 8
                text im_nome(cid) style "nb_secao" size 28
                text _("Retomando sua anotação") style "nb_dica" size 24
                text titulo style "nb_texto" size (30 if texto_maior_ativo() else 26) xmaximum 850


label interior_explorar_sala(sala):
    if not interior_pode_acessar(sala):
        return
    window hide
    $ renpy.dynamic("interior_seguir", "interior_joice_ja_visivel")
    $ interior_seguir = True
    while interior_seguir and interior_pode_acessar(sala):
        call screen interior_explorar(sala, em_cena=True)
        if _return == "joice_caderno" and sala == "joice_casa":
            call screen joice_caderno
            $ interior_joice_caderno_registrar()
        elif _return == "pedir_agua" and sala == "joice_casa":
            $ interior_joice_ja_visivel = renpy.showing("joice")
            if not interior_joice_ja_visivel:
                $ config.show(joice_sprite("neutral"), at_list=[right_zoom], tag="joice")
            window show
            joice "Pode encher sua garrafinha. Só deixa os desenhos deste lado da mesa, longe da água."
            window hide
            $ interior_joice_permitir_agua()
            if not interior_joice_ja_visivel:
                hide joice
        else:
            $ interior_seguir = False
    window auto
    return


screen interior_explorar(sala, em_cena=False):
    on "show" action Function(renpy.retain_after_load)
    modal True
    zorder 125
    $ selecionado = interior_exploracao_selecoes.get(sala)
    $ detalhe_aberto = bool(selecionado and interior_objeto_visivel(sala, selecionado))
    default foco = None
    default folha = False
    $ tam = 32 if texto_maior_ativo() else 27
    $ dado = INTERIOR_SALAS[sala]
    $ painel_x = 40 if sala == "quarto" else 1260
    $ fechar = Return() if em_cena else Hide("interior_explorar")
    key "game_menu" action (SetScreenVariable("folha", False) if folha else fechar)
    key "K_BACKSPACE" action (SetScreenVariable("folha", False) if folha else fechar)

    add interior_exploracao_fundo(sala)
    add Solid("#07131b18")
    frame:
        background Solid("#101820eb")
        xpos 180 ypos 24 xsize 1380
        padding (24, 16)
        vbox:
            spacing 5
            text dado["nome"] style "nb_titulo" size 38
            text _("Objetos da sala · examinar não cobra novamente o tempo da atividade") style "nb_dica" size 24

    if not folha:
        for objeto in dado["objetos"]:
            if interior_objeto_visivel(sala, objeto):
                $ posicao = interior_exploracao_pos(sala, objeto)
                if objeto == "caneta" and caneta_emprestada_para:
                    textbutton (_("Caneta emprestada para {nome}").format(nome=im_nome(caneta_emprestada_para))):
                        pos posicao
                        style "nb_botao"
                        text_size (26 if texto_maior_ativo() else 22)
                        id "interior_hotspot_caneta"
                        action [Function(ui_manter_tela, interior_selecionar_objeto, sala, objeto), SetScreenVariable("folha", False)]
                else:
                    imagebutton:
                        pos posicao
                        id ("interior_hotspot_" + objeto)
                        idle interior_exploracao_sprite(sala, objeto)
                        hover interior_exploracao_sprite(sala, objeto, True)
                        focus_mask True
                        hovered SetScreenVariable("foco", objeto)
                        unhovered SetScreenVariable("foco", None)
                        alt interior_objeto_nome(sala, objeto)
                        action (Return("joice_caderno") if objeto == "joice_caderno" else [Function(ui_manter_tela, interior_selecionar_objeto, sala, objeto), SetScreenVariable("folha", False)])
                if foco == objeto and not folha:
                    frame:
                        pos (posicao[0], posicao[1] - 52)
                        background Solid("#152e38ed")
                        padding (12, 7)
                        text interior_objeto_nome(sala, objeto) size 24 color "#f4eee3"

        frame:
            style "nb_painel"
            xpos painel_x ypos 150 xsize 620 ysize (760 if detalhe_aberto else None)
            padding (24, 22)
            vbox:
                spacing 14
                text _("Examinar") style "nb_secao" size 30
                hbox:
                    spacing 8
                    box_wrap True
                    for objeto in dado["objetos"]:
                        if interior_objeto_visivel(sala, objeto):
                            textbutton interior_objeto_nome(sala, objeto):
                                style "nb_botao"
                                text_size (27 if texto_maior_ativo() else 23)
                                id ("interior_lista_" + objeto)
                                selected selecionado == objeto
                                action (Return("joice_caderno") if objeto == "joice_caderno" else [Function(ui_manter_tela, interior_selecionar_objeto, sala, objeto), SetScreenVariable("folha", False)])
                if detalhe_aberto:
                    viewport:
                        yfill True
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        style_prefix "nb"
                        vbox:
                            xsize 540
                            spacing 18
                            if selecionado and interior_objeto_visivel(sala, selecionado):
                                text interior_objeto_nome(sala, selecionado) style "nb_secao" size tam
                                if selecionado in ("fonte", "bloco", "mural"):
                                    textbutton _("Ler em folha maior"):
                                        style "nb_botao"
                                        id "interior_ler_folha"
                                        action SetScreenVariable("folha", True)
                                if selecionado == "joice_caderno":
                                    textbutton _("Abrir o caderno com Joice"):
                                        style "nb_botao"
                                        id "interior_joice_caderno_abrir"
                                        action Return("joice_caderno")
                                elif selecionado == "referencias_cores":
                                    add Transform(INTERIOR_EXPLORACAO_SPRITES["referencias_cores"]["arquivo"], crop=INTERIOR_EXPLORACAO_SPRITES["referencias_cores"]["recorte"], xysize=(150, 230), fit="contain") xalign 0.5
                                if selecionado == "bloco":
                                    textbutton interior_exploracao_botao(sala, "anotar"):
                                        style "nb_botao"
                                        id "interior_guardar_pergunta"
                                        sensitive interior_acao_disponivel(sala, "anotar")
                                        action Function(ui_manter_tela, interior_exploracao_mensagem, sala, "anotar")
                                    if not interior_fonte_disponivel(sala):
                                        text _("Primeiro, faça a observação ou o estudo deste material na atividade da sala. A inspeção não substitui esse encontro.") style "nb_dica" size 24
                                    elif not item_caneta:
                                        text _("Você precisa da sua caneta para guardar uma nova anotação. Se ela está emprestada, receba-a de volta.") style "nb_dica" size 24
                                    if interior_nota(sala):
                                        text _("A pergunta está no notebook. Ela pode ser retomada numa conversa com quem participa deste assunto.") style "nb_dica" size 24
                                elif selecionado == "garrafa":
                                    if sala == "joice_casa":
                                        textbutton (_("Joice já ofereceu água") if interior_joice_agua_autorizada else _("Pedir água a Joice")):
                                            style "nb_botao"
                                            id "interior_joice_pedir_agua"
                                            sensitive interior_acao_disponivel(sala, "pedir_agua")
                                            action Return("pedir_agua")
                                    for acao in ("beber", "reabastecer"):
                                        if acao in dado["acoes"]:
                                            textbutton interior_exploracao_botao(sala, acao):
                                                style "nb_botao"
                                                id ("interior_acao_" + acao)
                                                sensitive interior_acao_disponivel(sala, acao)
                                                action Function(ui_manter_tela, interior_exploracao_mensagem, sala, acao)
                                elif selecionado == "caneta":
                                    for acao in ("emprestar", "devolver"):
                                        textbutton interior_exploracao_botao(sala, acao):
                                            style "nb_botao"
                                            id ("interior_acao_" + acao)
                                            sensitive interior_acao_disponivel(sala, acao)
                                            action Function(ui_manter_tela, interior_exploracao_mensagem, sala, acao)
                                    if not interior_acao_disponivel(sala, "emprestar") and not caneta_emprestada_para:
                                        text _("O empréstimo depende da presença do seu mentor nesta sala. Um contato disponível no celular pode estar longe.") style "nb_dica" size 24
                                text interior_objeto_texto(sala, selecionado) style "nb_texto" size tam
                else:
                    text _("Clique num objeto ou use Tab e Enter na lista.") style "nb_dica" size (26 if texto_maior_ativo() else 23)
                    if dado["fonte"] and not interior_fonte_disponivel(sala):
                        text _("O material do projeto aparece depois da observação ou do estudo desta sala. Os outros objetos continuam disponíveis.") style "nb_dica" size 24

        frame:
            background Solid("#101820eb")
            xpos 40 ypos 930
            padding (16, 10)
            textbutton _("Voltar à sala · Esc"):
                style "nb_botao"
                id "interior_explorar_voltar"
                action fechar

    if folha and selecionado:
        add Solid("#000000d0")
        frame:
            style "nb_painel"
            align (0.5, 0.5)
            xsize 1540 ysize 980
            vbox:
                spacing 18
                text interior_objeto_nome(sala, selecionado) style "nb_titulo"
                viewport:
                    yfill True
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    style_prefix "nb"
                    frame:
                        style "nb_documento"
                        xsize 1400
                        text interior_objeto_texto(sala, selecionado) style "nb_documento_texto" size tam
                textbutton _("Voltar ao objeto · Esc"):
                    style "nb_botao"
                    id "interior_explorar_fechar_folha"
                    action SetScreenVariable("folha", False)
