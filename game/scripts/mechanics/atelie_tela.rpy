# atelie_tela.rpy
# -------------------------------
# A TELA DO ATELIÊ
# -------------------------------
# O papel fica à esquerda, as ferramentas no meio e a peça à direita. Tudo o que o pincel
# faz também dá para fazer pela lista de partes ou com as setas. O motor está em logic/atelie.rpy.

init python:
    def atelie_mesa_nova(obra):
        m = atelie_mao()
        m.update(obra=obra, em_branco=atelie_nova(obra), aba="tinta", desafio="livre", parte=None, tipo="marcador", letra=None, titulo="", comparar=0, fala=None, feita=False)
        # A tigela começa com a cor que o jogador disse a Joice.
        sua = favor_historia_valor("pagina_joice", "cor_sua")
        m["cor"] = next((c for k, _nome, c in ATELIE_TINTAS if k == sua), m["cor"])
        return m

    def atelie_abre(m, obra):
        m.update(obra=obra, em_branco=atelie_nova(obra), parte=None, desfeitos=[], ultimo=None, recusa=False, fala=None, titulo="", feita=False)
        atelie_poe_na_mesa(m)

    def atelie_aba(m, aba):
        m["aba"], m["parado"], m["teclado"] = aba, aba == "edicao", False
        m["fala"] = {"digital": _("“No computador a cor fica separada do desenho. Se errar, não estraga o traço.”"),
                     "edicao": _("“Aqui você mexe na imagem já pronta: filtro, corte, moldura.”")}.get(aba)

    def atelie_poe(m, chave, valor):
        m[chave], m["fala"] = valor, None

    def atelie_enche(v, m):
        if m["parte"]:
            m["fala"] = None
            atelie_balde(v, m, m["parte"])
        else:
            m["fala"] = _("“Escolhe primeiro uma parte do desenho na lista.”")

    def atelie_mescla(v, m, modo):
        v["mescla"][m["camada"]], m["fala"] = modo, ATELIE_FALAS_MESCLA[modo]

    def atelie_filtro(v, m, filtro):
        v["editar"]["filtro"], m["fala"] = filtro, ATELIE_FALAS_FILTRO[filtro]
        if filtro == "duotone":
            escura = atelie_luz(m["cor"]) < .35
            v["editar"]["duo"] = (m["cor"] if escura else "#2b1b4d", "#ffd9a0" if escura else m["cor"])

    def atelie_moldura(v, m, moldura):
        v["editar"]["moldura"], v["editar"]["cor"] = moldura, m["cor"]

    def atelie_espelha(v, m):
        e = v["editar"]
        if e["espelho"] or atelie_pode_espelhar(v):
            e["espelho"], m["fala"] = not e["espelho"], None
        else:
            m["fala"] = _("“Se espelhar assim, a minha assinatura sai ao contrário. Recorta um pedaço sem a assinatura e aí espelha.”")

    def atelie_letra(m):
        return m["letra"] or atelie_letra_boa(m["tipo"], m["cor"])

    def atelie_guarda(v, m):
        """Põe a peça no catálogo; as mais novas ficam na frente."""
        atelie_pecas.insert(0, atelie_peca_nova(v, m["tipo"], m["cor"], atelie_letra(m), m["titulo"]))
        m["feita"], m["fala"] = True, ATELIE_PECAS[m["tipo"]][1]

style atelie_botao is nb_botao:
    padding (12, 8)
style atelie_botao_text is nb_botao_text

screen atelie_grupo(titulo, itens, atual, acao, prefixo, tam):
    text __(titulo) style "nb_secao" size (tam - 1)
    hbox:
        box_wrap True
        spacing 8
        box_wrap_spacing 8
        for chave, nome in itens:
            textbutton (("✓ " if atual == chave else "") + __(nome)):
                id (prefixo + str(chave))
                style "atelie_botao"
                text_size (tam - 3)
                selected atual == chave
                action Function(*(acao + (chave,)))

screen atelie_tela():
    modal True
    zorder 130
    default m = atelie_mesa_nova(atelie_abertos()[-1])
    on "show" action [Function(atelie_poe_na_mesa, m), Function(renpy.retain_after_load)]
    default ajuda = False
    default campo_titulo = DictInputValue(m, "titulo", default=False, returnable=False)
    $ v = atelie_versao(m["obra"], m["em_branco"])
    $ e = v["editar"]
    $ nome, altura, partes = ATELIE_OBRAS[m["obra"]]
    $ tam = 32 if texto_maior_ativo() else 27
    $ letra = atelie_letra(m)
    $ medida = atelie_contraste(ATELIE_LETRAS[letra][1], atelie_fundo_letra(m["tipo"], m["cor"]))
    $ criterios, dica = atelie_criterios(v, m["desafio"])
    $ criterios = criterios + [(medida >= 4.5, _("Letra que dá para ler"))]
    $ reacao, pose = atelie_reacao(v, m)
    key "game_menu" action (SetDict(m, "teclado", False) if m["teclado"] else Return(bool(atelie_pecas)))
    if m["teclado"]:
        key "K_TAB" action SetDict(m, "teclado", False)
    add Solid("#6d4526")
    if m["aba"] == "edicao":
        $ pronta, pw, ph = atelie_pronta(v)
        $ zoom = min(600.0 / pw, 958.0 / ph)
        fixed:
            pos (26, 96)
            xysize (600, 958)
            add Transform(pronta, xysize=(int(pw * zoom), int(ph * zoom))) align (0.5, 0.0)
    text __(nome) pos (26, 30) size (tam + 8) bold True color "#ffffff"
    hbox:
        pos (650, 20)
        spacing 8
        for aba, rotulo in (("tinta", _("Tinta")), ("digital", _("Digital")), ("edicao", _("Edição"))):
            textbutton __(rotulo):
                id ("atelie_aba_" + aba)
                style "nb_botao"
                xsize 226
                text_size tam
                selected m["aba"] == aba
                action Function(atelie_aba, m, aba)
    viewport:
        style_prefix "nb"
        pos (650, 96)
        xysize (696, 970)
        mousewheel True
        draggable True
        scrollbars "vertical"
        frame:
            background Solid("#0f2a27")
            padding (18, 16)
            xsize 664
            vbox:
                spacing 12
                if m["aba"] != "edicao":
                    text _("Tinta") style "nb_secao" size (tam - 1)
                    hbox:
                        spacing 10
                        for chave, rotulo, cor in ATELIE_TINTAS:
                            button:
                                id ("atelie_tinta_" + chave)
                                background Solid("#ffffff")
                                hover_background Solid("#ffe2a0")
                                padding (5, 5)
                                xysize (60, 60)
                                alt __("Pôr uma gota de {cor}").format(cor=__(rotulo))
                                action [Function(atelie_gota, m, chave), Function(atelie_poe, m, "feita", False)]
                                add Solid(cor)
                    hbox:
                        spacing 12
                        frame:
                            background Solid("#ffffff")
                            padding (5, 5)
                            xysize (90, 56)
                            add Solid(m["cor"]) alt (__("Cor no pincel: {cor}").format(cor=__(atelie_nome_cor(m["cor"]))))
                        textbutton _("Lavar a tigela"):
                            id "atelie_lavar"
                            style "atelie_botao"
                            text_size (tam - 3)
                            sensitive bool(m["gotas"])
                            action SetDict(m, "gotas", [])
                        textbutton _("Guardar a cor"):
                            id "atelie_guardar_cor"
                            style "atelie_botao"
                            text_size (tam - 3)
                            sensitive m["cor"] not in m["guardadas"]
                            action SetDict(m, "guardadas", ([m["cor"]] + m["guardadas"])[:6])
                    hbox:
                        spacing 10
                        for i, cor in enumerate(m["guardadas"]):
                            button:
                                id ("atelie_guardada_%d" % i)
                                background Solid("#ffffff" if cor != m["cor"] else "#ffe2a0")
                                hover_background Solid("#ffe2a0")
                                padding (5, 5)
                                xysize (52, 52)
                                alt __("Usar a cor {cor}").format(cor=__(atelie_nome_cor(cor)))
                                action [Function(atelie_poe, m, "cor", cor), SetDict(m, "gotas", [])]
                                add Solid(cor)
                    textbutton (_("Tirar o degradê") if m["cor2"] else _("Degradê: guardar esta como segunda cor")):
                        id "atelie_degrade"
                        style "atelie_botao"
                        text_size (tam - 3)
                        action SetDict(m, "cor2", None if m["cor2"] else m["cor"])
                    if m["cor2"]:
                        use atelie_grupo(_("Direção do degradê"), (("baixo", _("De cima para baixo")), ("lado", _("De lado a lado")), ("centro", _("Do centro"))), m["direcao"], (atelie_poe, m, "direcao"), "atelie_direcao_", tam)
                    use atelie_grupo(_("Ferramenta"), (("balde", _("Balde")), ("pincel", _("Pincel")), ("borracha", _("Borracha")), ("conta", _("Conta-gotas"))), m["ferramenta"], (atelie_poe, m, "ferramenta"), "atelie_", tam)
                    use atelie_grupo(_("Tipo de tinta"), (("aquarela", _("Aquarela")), ("acrilica", _("Acrílica")), ("chapada", _("Cor chapada"))), m["textura"], (atelie_poe, m, "textura"), "atelie_", tam)
                    if m["ferramenta"] in ("pincel", "borracha"):
                        text _("Tamanho do pincel") style "nb_secao" size (tam - 1)
                        bar value DictValue(m, "largura", range=72, offset=8, step=6) xsize 560 ysize 32 alt _("Tamanho do pincel")
                        textbutton (("✓ " if m["dentro"] else "○ ") + __("Não passar da linha")):
                            id "atelie_dentro"
                            style "atelie_botao"
                            text_size (tam - 3)
                            action ToggleDict(m, "dentro")
                    if m["aba"] == "digital":
                        use atelie_grupo(_("Camada"), ((0, _("Cor")), (1, _("Luz e sombra"))), m["camada"], (atelie_poe, m, "camada"), "atelie_camada_", tam)
                        use atelie_grupo(_("Como a camada se mistura"), (("normal", _("Normal")), ("multiplicar", _("Multiplicar")), ("tela", _("Tela")), ("sobrepor", _("Sobrepor"))), v["mescla"][m["camada"]], (atelie_mescla, v, m), "atelie_mescla_", tam)
                        text _("Força da camada") style "nb_secao" size (tam - 1)
                        bar value DictValue(v["forca"], m["camada"], range=100, step=5) xsize 560 ysize 32 alt _("Força da camada")
                        text _("Força do lápis") style "nb_secao" size (tam - 1)
                        bar value DictValue(v, "lapis", range=80, offset=20, step=5) xsize 560 ysize 32 alt _("Força do lápis")
                    use atelie_grupo(_("Pintar por partes"), partes, m["parte"], (atelie_poe, m, "parte"), "atelie_parte_", tam)
                    hbox:
                        spacing 8
                        textbutton _("Encher a parte"):
                            id "atelie_encher"
                            style "atelie_botao"
                            text_size (tam - 3)
                            action Function(atelie_enche, v, m)
                        textbutton (_("Limpar a parte") if m["parte"] else _("Limpar a camada")):
                            id "atelie_limpar"
                            style "atelie_botao"
                            text_size (tam - 3)
                            sensitive bool(v["gestos"])
                            action Function(atelie_limpa, v, m, m["parte"])
                    textbutton (_("Setas movem, Enter pinta, Tab sai") if m["teclado"] else _("Pincel no teclado")):
                        id "atelie_teclado"
                        style "atelie_botao"
                        text_size (tam - 3)
                        selected m["teclado"]
                        action ToggleDict(m, "teclado")
                    hbox:
                        spacing 8
                        textbutton _("Desfazer"):
                            id "atelie_desfazer"
                            style "atelie_botao"
                            text_size (tam - 3)
                            sensitive bool(v["gestos"])
                            action [Function(atelie_desfaz, v, m), SetDict(m, "ultimo", None)]
                        textbutton _("Refazer"):
                            id "atelie_refazer"
                            style "atelie_botao"
                            text_size (tam - 3)
                            sensitive bool(m["desfeitos"])
                            action Function(atelie_refaz, v, m)
                    text _("Comparar com o desenho dela") style "nb_secao" size (tam - 1)
                    bar value DictValue(m, "comparar", range=100, step=10) xsize 560 ysize 32 alt _("Comparar com o desenho dela")
                else:
                    use atelie_grupo(_("Filtro"), (("nada", _("Sem filtro")), ("duotone", _("Duas cores")), ("sepia", _("Sépia")), ("traco", _("Só o traço")), ("pixel", _("Pixel"))), e["filtro"], (atelie_filtro, v, m), "atelie_filtro_", tam)
                    for chave, rotulo in (("brilho", _("Brilho")), ("contraste", _("Contraste")), ("saturacao", _("Saturação"))):
                        text __(rotulo) style "nb_secao" size (tam - 1)
                        bar value DictValue(e, chave, range=100, offset=-50, step=5) xsize 560 ysize 32 alt __(rotulo)
                    use atelie_grupo(_("Recorte"), (("inteiro", _("Inteiro")), ("quadrado", _("Quadrado")), ("busto", _("Só em cima")), ("detalhe", _("Detalhe"))), e["corte"], (atelie_corte, v), "atelie_corte_", tam)
                    use atelie_grupo(_("Moldura"), (("nada", _("Sem moldura")), ("fina", _("Fina")), ("foto", _("Foto antiga")), ("colorida", _("Na cor atual"))), e["moldura"], (atelie_moldura, v, m), "atelie_moldura_", tam)
                    hbox:
                        spacing 8
                        textbutton _("Girar"):
                            id "atelie_girar"
                            style "atelie_botao"
                            text_size (tam - 3)
                            action SetDict(e, "giro", (e["giro"] + 90) % 360)
                        textbutton _("Espelhar"):
                            id "atelie_espelhar"
                            style "atelie_botao"
                            text_size (tam - 3)
                            action Function(atelie_espelha, v, m)
                        textbutton _("Voltar ao que era"):
                            id "atelie_zerar"
                            style "atelie_botao"
                            text_size (tam - 3)
                            action Function(e.update, atelie_edicao_nova())
                    text _("Texto na imagem") style "nb_secao" size (tam - 1)
                    $ campo = DictInputValue(e, "texto", default=False, returnable=False)
                    button:
                        id "atelie_texto"
                        background Solid("#fffdf6")
                        hover_background Solid("#ffe2a0")
                        padding (14, 8)
                        xsize 560
                        alt _("Texto na imagem. Enter para escrever.")
                        action [SetDict(m, "teclado", False), campo.Toggle()]
                        input value campo length 28 exclude "[]{}" size tam color "#26191c"
    use pagina_lado(_("O ateliê de Joice"), _("Pinte por cima do lápis de Joice e transforme em uma peça para o catálogo. O desenho original não muda."),
                    criterios, pose, m["fala"] or reacao,
                    ajuda=(_("Escolha uma tinta e clique numa parte do desenho. Pôr duas gotas mistura as cores. Quando gostar, faça a peça.") if ajuda else None),
                    fim=(__("{peca} no catálogo! Já são {n}.").format(peca=__(ATELIE_PECAS[m["tipo"]][0]), n=len(atelie_pecas)) if m["feita"] else None)):
        text __(dica) id "atelie_dica" style "nb_dica" size tam
        if m["desafio"] == "cliente":
            hbox:
                spacing 12
                frame:
                    background Solid("#ffffff")
                    padding (4, 4)
                    xysize (70, 44)
                    add Solid(ATELIE_PEDIDOS[m["obra"]][2])
                text __(ATELIE_PEDIDOS[m["obra"]][3]) style "nb_texto" size (tam - 2) xsize 390
        add Transform(atelie_peca_imagem({"versao": v, "tipo": m["tipo"], "fundo": m["cor"], "letra": letra, "titulo": m["titulo"].strip() or __(nome)}), xysize=(300, 300)) xalign 0.5
        use atelie_grupo(_("O que vai virar?"), [(k, p[0]) for k, p in ATELIE_PECAS.items()], m["tipo"], (atelie_poe, m, "tipo"), "atelie_peca_", tam)
        use atelie_grupo(_("Letra"), [(k, l[0]) for k, l in ATELIE_LETRAS.items()], letra, (atelie_poe, m, "letra"), "atelie_letra_", tam)
        text _("Título") style "nb_secao" size (tam - 1)
        button:
            id "atelie_titulo"
            background Solid("#fffdf6")
            hover_background Solid("#ffe2a0")
            padding (14, 8)
            xfill True
            alt _("Título da peça. Enter para escrever.")
            action [SetDict(m, "teclado", False), campo_titulo.Toggle()]
            input value campo_titulo length 26 exclude "[]{}" size tam color "#26191c"
        textbutton _("Fazer a peça"):
            id "atelie_fazer"
            style "nb_botao"
            xfill True
            text_size tam
            sensitive all(c[0] for c in criterios)
            action Function(atelie_guarda, v, m)
        use atelie_grupo(_("Desenho"), [(o, ATELIE_OBRAS[o][0]) for o in atelie_abertos()], m["obra"], (atelie_abre, m), "atelie_obra_", tam)
        use atelie_grupo(_("Desafio"), (("livre", _("Modo livre")), ("cliente", _("Pedido de cliente")), ("tres", _("Só três cores"))), m["desafio"], (atelie_poe, m, "desafio"), "atelie_desafio_", tam)
        textbutton _("Ver uma orientação"):
            id "pagina_ajuda"
            style "nb_botao"
            xfill True
            text_size tam
            action SetScreenVariable("ajuda", True)
        textbutton (_("Guardar e sair · Esc") if atelie_pecas else _("Deixar com Joice · Esc")):
            id "pagina_deixar"
            style "nb_botao"
            xfill True
            text_size tam
            action Return(bool(atelie_pecas))
    # Por último na tela: com o pincel no teclado, o papel recebe o Enter antes do botão em foco.
    if m["aba"] != "edicao":
        add Atelie(v, m, m["comparar"] / 100.0) id "atelie_papel" pos (26, 96) alt (__("{nome}, desenho de Joice. Para pintar sem mouse, use a lista de partes ou o pincel no teclado.").format(nome=__(nome)))
