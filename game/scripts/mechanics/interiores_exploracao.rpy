init python:
    def interior_exploracao_sprite(sala, objeto, foco=False):
        if objeto == "fonte":
            return interior_objeto_imagem(INTERIOR_SALAS[sala]["fonte"], foco)
        dado = INTERIOR_EXPLORACAO_SPRITES[objeto]
        apoio = interior_exploracao_apoio(sala)
        if apoio:
            return objeto_apoiado(dado["arquivo"], apoio[objeto][2], apoio[objeto][3], 0.16 if foco else 0.0, apoio["lado"])
        luz = (-0.12 if time_period() == "noite" else 0.0) + (0.16 if foco else 0.0)
        zoom = INTERIOR_EXPLORACAO_DIA[sala][objeto][2] if interior_exploracao_dia(sala) else 1.0
        return Transform(dado["arquivo"], crop=dado["recorte"], xysize=tuple(int(n * zoom) for n in dado["tamanho"]),
                         matrixcolor=BrightnessMatrix(luz))

    def interior_exploracao_dia(sala):
        if sala == "quarto":
            return interior_exploracao_fundo(sala) == "bg quarto_manha"
        return False

    def interior_exploracao_apoio(sala):
        """Apoios medidos no fundo que a sala mostra agora; None no quarto, que tem medidas próprias."""
        if sala == "quarto":
            return None
        fundo = im_poi_bg(sala, store.im_semana_atual) or ""
        return next((dados for nome, dados in INTERIOR_EXPLORACAO_APOIO.items() if fundo.startswith(nome)), None)

    def interior_exploracao_pos(sala, objeto):
        if interior_exploracao_dia(sala):
            return INTERIOR_EXPLORACAO_DIA[sala][objeto][:2]
        if objeto == "fonte":
            return INTERIOR_OBJETOS[INTERIOR_SALAS[sala]["fonte"]]["pos"]
        apoio = interior_exploracao_apoio(sala)
        if apoio:
            x, base, largura, altura = apoio[objeto]
            return (int(x - largura / 2.0), base - altura)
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
            if _return == "pagina":
                call pagina_joice_abrir from _pagina_joice_abrir_sala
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
    $ painel_x = 40 if sala == "quarto" else (interior_exploracao_apoio(sala) or {}).get("painel", 1260)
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


# Objetos de uma cena da campanha: a fala dá a pista, o jogador toca no objeto
# (ou usa a lista) e volta à cena quando quiser. Mesmo visual de interior_explorar.
init python:
    def _cena_olhar_peca(item, origem, escala, com_texto, maior=False):
        tipo = item["tipo"]
        ox, oy = origem
        if tipo == "rotulo":
            if not com_texto:
                return None
            x, y = item["pos"]
            return Transform(Text(__(item["texto"]), size=int(item.get("tam", 21) * (1.12 if maior else 1)),
                                  color=item.get("cor", "#f4eee3"), bold=True),
                             pos=(int((x - ox) * escala), int((y - oy) * escala)))
        # Na escala da sala só os cartões (e peças marcadas com "sala") aparecem, sem texto.
        if not com_texto and tipo != "nota" and not item.get("sala"):
            return None
        x, y, w, h = item["rect"]
        pw, ph = max(1, int(w * escala)), max(1, int(h * escala))
        tam = int(item.get("tam", 18) * (1.12 if maior else 1))
        if not com_texto and item.get("sala_texto"):
            com_texto, tam = True, item.get("tam_sala", tam)
        if tipo == "marca":
            # Marca de fita de um papel que não está mais aqui.
            cor = "#e8eef080"
            partes = [Transform(Solid(cor), xysize=(pw, 2)), Transform(Solid(cor), xysize=(pw, 2), ypos=ph - 2),
                      Transform(Solid(cor), xysize=(2, ph)), Transform(Solid(cor), xysize=(2, ph), xpos=pw - 2),
                      Transform(Solid("#d9c79aa0"), xysize=(int(pw * 0.3), max(4, int(ph * 0.16))), xalign=0.5, ypos=-3)]
        elif tipo == "tarja":
            partes = [Solid("#1d1d1f")]
        else:
            fundo = {"folha": "#f7f4ec", "fita": "#e6d3a3", "selo": "#151827e8"}.get(tipo, item.get("cor", "#f2d65c"))
            sombra = max(2, int(escala * 1.6))
            partes = [Transform(Solid("#00000055"), xysize=(pw, ph), pos=(sombra, sombra)),
                      Transform(Solid(fundo), xysize=(pw, ph))]
            if com_texto and item.get("texto"):
                folha = tipo == "folha"
                cor_texto = "#ffffff" if tipo == "selo" else "#5a4a2a" if tipo == "fita" else "#28241d"
                partes.append(Transform(Text(__(item["texto"]), size=tam, color=cor_texto,
                                             text_align=(0.0 if folha else 0.5), xmaximum=max(10, pw - 16)),
                                        xalign=(0.0 if folha else 0.5), yalign=(0.0 if folha else 0.5),
                                        xoffset=(10 if folha else 0), yoffset=(10 if folha else 0)))
        peca = Fixed(*partes, xysize=(pw, ph))
        cx, cy = int((x - ox) * escala + pw / 2.0), int((y - oy) * escala + ph / 2.0)
        return Transform(peca, rotate=(item.get("giro") or None), pos=(cx, cy), anchor=(0.5, 0.5))

    def _cena_olhar_desenhar(lista, origem, escala, com_texto, tamanho, maior=False):
        pecas = [p for p in (_cena_olhar_peca(i, origem, escala, com_texto, maior) for i in lista) if p is not None]
        return Fixed(*pecas, xysize=tamanho)

    def cena_olhar_zoom(cena, obj, caixa=(720, 480)):
        dados = CENA_OLHAR[cena]
        zx, zy, zw, zh = _cena_olhar_campo(cena, obj, "zoom")
        escala = min(caixa[0] / float(zw), caixa[1] / float(zh))
        tamanho = (int(zw * escala), int(zh * escala))
        escurecer = dados["objetos"][obj].get("escurecer", 0.0)
        fundo = Transform(dados["arquivo"], crop=(zx, zy, zw, zh), xysize=tamanho,
                          matrixcolor=(BrightnessMatrix(-escurecer) if escurecer else None))
        desenho = _cena_olhar_campo(cena, obj, "desenho") or []
        return Fixed(fundo, _cena_olhar_desenhar(desenho, (zx, zy), escala, True, tamanho, texto_maior_ativo()),
                     xysize=tamanho)

    def cena_olhar_adereco_dd(st, at, cena, proximo=False):
        dados = CENA_OLHAR[cena]
        gesto = dados.get("adereco_gesto", "")
        if not proximo:
            dados = dados.get("plano_aberto", dados)
        feito = cena_olhar_feito(cena, gesto)
        lista = dados.get("adereco_feito" if feito else "adereco") or []
        escala, corte = dados.get("escala", 1.25), dados.get("corte", (0, 80))
        return _cena_olhar_desenhar(lista, corte, escala, False, (config.screen_width, config.screen_height)), None

    def cena_olhar_adereco_mostrar(cena):
        # Fica na camada master: sai com o próximo `scene` e os personagens passam na frente.
        dados = CENA_OLHAR.get(cena, {})
        if dados.get("adereco") or dados.get("adereco_feito"):
            renpy.show("cena_olhar_adereco", what=DynamicDisplayable(cena_olhar_adereco_dd, cena, bool(cenario_meio())),
                       zorder=(NO_MEIO_ZORDER if cenario_meio() else 0))

    def cena_olhar_cantos(w, h, forte=False):
        cor = "#ffe9a8" if forte else "#f4eee3d0"
        esp, lado = (4 if forte else 3), min(30, int(min(w, h) * 0.35))
        partes = []
        for x, y in ((0, 0), (w - lado, 0), (0, h - esp), (w - lado, h - esp)):
            partes.append(Transform(Solid(cor), xysize=(lado, esp), pos=(x, y)))
        for x, y in ((0, 0), (w - esp, 0), (0, h - lado), (w - esp, h - lado)):
            partes.append(Transform(Solid(cor), xysize=(esp, lado), pos=(x, y)))
        return Fixed(*partes, xysize=(w, h))

transform cena_olhar_pulso:
    alpha 1.0
    ease 1.2 alpha 0.35
    ease 1.2 alpha 1.0
    repeat


label cena_olhar(cena):
    # Avanço rápido não para numa sala opcional.
    if cena not in CENA_OLHAR or renpy.is_skipping():
        return
    window hide
    call screen cena_olhar(cena)
    window auto
    return


screen cena_olhar(cena):
    modal True
    zorder 125
    on "show" action Function(renpy.retain_after_load)
    default aberto = None
    default foco = None
    $ dados = CENA_OLHAR[cena]
    $ grande = texto_maior_ativo()
    $ animar = im_animacoes_ligadas()
    $ tam = 32 if grande else 27
    $ voltar = [SetScreenVariable("aberto", None), SetScreenVariable("foco", None)]
    key "game_menu" action (voltar if aberto else Return("seguir"))
    key "K_BACKSPACE" action (voltar if aberto else Return("seguir"))

    if aberto is None:
        add Solid("#07131b2a")
        for obj in [o for o in dados["ordem"] if cena_olhar_area(cena, o)]:
            $ x, y, w, h = cena_olhar_area(cena, obj)
            $ visto = cena_olhar_visto(cena, obj)
            $ bw, bh = w + 28, h + 28
            button:
                id ("cena_olhar_" + obj)
                xpos x - 14 ypos y - 14
                xysize (bw, bh)
                padding (0, 0)
                background None
                hover_background Solid("#fff2c822")
                idle_foreground (At(cena_olhar_cantos(bw, bh), cena_olhar_pulso) if animar and not visto else cena_olhar_cantos(bw, bh))
                hover_foreground cena_olhar_cantos(bw, bh, True)
                hovered SetScreenVariable("foco", obj)
                unhovered SetScreenVariable("foco", None)
                alt (_("Olhar: {nome}").format(nome=cena_olhar_nome(cena, obj)))
                action [Function(ui_manter_tela, cena_olhar_examinar, cena, obj), SetScreenVariable("aberto", obj), SetScreenVariable("foco", None)]
                null width bw height bh
            if foco == obj:
                frame:
                    xpos x - 14
                    ypos ((y + h + 22) if y < 200 else (y - 64))
                    background Solid("#152e38ed")
                    padding (14, 8)
                    text cena_olhar_nome(cena, obj) size (28 if grande else 24) color "#f4eee3"

    frame:
        background Solid("#101820eb")
        xpos 180 ypos 24 xmaximum 1380
        padding (24, 14)
        vbox:
            spacing 4
            text dados["nome"] style "nb_titulo" size (40 if grande else 36)
            text _("Toque num objeto marcado ou use a lista. Pode seguir quando quiser.") style "nb_dica" size (27 if grande else 24)

    if aberto:
        add Solid("#000000b4")
        frame:
            style "nb_painel"
            xalign 0.5 ypos 150
            xsize 1580 ysize 540
            padding (30, 28)
            hbox:
                spacing 36
                frame:
                    background Solid("#0c141b")
                    padding (0, 0)
                    xysize (720, 480)
                    add cena_olhar_zoom(cena, aberto) align (0.5, 0.5)
                viewport:
                    xsize 730
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    style_prefix "nb"
                    vbox:
                        xsize 700
                        spacing 20
                        text cena_olhar_nome(cena, aberto) style "nb_secao" size (36 if grande else 32)
                        text cena_olhar_texto(cena, aberto) style "nb_texto" size tam
                        $ gesto = cena_olhar_gesto(cena, aberto)
                        if gesto:
                            textbutton gesto["botao"]:
                                style "nb_botao"
                                id ("cena_olhar_gesto_" + gesto["id"])
                                text_size tam
                                action Function(ui_manter_tela, cena_olhar_fazer, cena, gesto["id"])
                        textbutton _("Voltar à sala · Esc"):
                            style "nb_botao"
                            id "cena_olhar_voltar"
                            text_size tam
                            action voltar

    frame:
        background Solid("#101820f0")
        xpos 40 yalign 0.975
        padding (20, 12)
        hbox:
            spacing 12
            text _("Olhar:") style "nb_dica" size (27 if grande else 24) yalign 0.5
            for obj in dados["ordem"]:
                textbutton ((_("✓ ") if cena_olhar_visto(cena, obj) else "") + cena_olhar_nome(cena, obj)):
                    style "nb_botao"
                    id ("cena_olhar_lista_" + obj)
                    text_size (27 if grande else 23)
                    selected aberto == obj
                    action [Function(ui_manter_tela, cena_olhar_examinar, cena, obj), SetScreenVariable("aberto", obj), SetScreenVariable("foco", None)]
    frame:
        background Solid("#101820f0")
        xalign 0.98 yalign 0.975
        padding (16, 12)
        textbutton (_("Seguir") if aberto else _("Seguir · Esc")):
            style "nb_botao"
            id "cena_olhar_seguir"
            text_size (29 if grande else 25)
            action Return("seguir")
