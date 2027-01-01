# Presente do primeiro favor: não entra nas trocas nem pode ser enviada ao quarto.
label rw_player_reward_offer:
    $ rw_player_reward_offered = True
    # O ícone chega com a oferta: quem deixa para depois pega o tocador no celular.
    $ rw_app_apresentar("primeiro_favor", cel_rota(), cel_semana())
    "{i}Depois do favor, oferecem um pequeno tocador que estava guardado. Você pode ficar com ele para escolher as músicas encontradas pelo caminho.{/i}"
    menu:
        "Receber o tocador":
            $ rw_player_receive()
            "{i}O tocador ficou na mochila. Abra o aparelho e escolha uma música do caminho. Ele não muda o volume das preferências.{/i}"
        "Deixar para pegar depois":
            "{i}O tocador fica guardado até você querer. É só abrir Tocador no celular.{/i}"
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
                    text (__("Músicas encontradas nesta partida ({n})").format(n=len(faixas))) style "nb_secao" size tam substitute False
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


# -------------------------------
# O APLICATIVO TOCADOR: uma linha por música, com os jeitos dela dentro
# -------------------------------
# Usa a mesma coleção e a mesma escolha do aparelho acima. Só entra música que já tocou na partida;
# de uma música conhecida, o jeito ainda não ouvido aparece como falta, sem título de outra.

init 22 python:
    TOCADOR_JEITOS = ("calma", "média", "agitada")
    TOCADOR_JEITOS_NOMES = {"calma": _("calma"), "média": _("média"), "agitada": _("agitada"), "valsa": _("valsa"), "": _("original")}
    TOCADOR_GENTE = {"joice": NOME_JOICE, "emily": NOME_DEVELOPER_REQUIREMENTS, "taina": NOME_ST_MENTORA, "valeria": NOME_CO_MENTORA}
    TOCADOR_LUGARES = {"quarto": _("Seu quarto"), "trajeto": _("No caminho"), "campus": _("Campus"), "refeitorio": _("Refeitório"),
        "cafe": _("Café da esquina"), "orla": _("Aterro"), "cineclube": _("Cineclube"), "galeria": _("Galeria Estação"), "feira": _("Feira da praça"),
        "academia": _("Academia do bairro"), "pontes": _("Centro Pontes"), "joice": _("Com a Joice"), "republica": _("República"),
        "saude": _("Equipe de saúde"), "startup": _("Casarão da GranaGo"), "corporativo": _("Grupo Vértice"), "caminho": _("Pelo caminho")}

    def _tocador_musicas():
        """{título: {jeito: chave}}. A faixa sem jeito no nome ocupa o que falta entre os três."""
        musicas = {}
        for key, titulo in RW_PLAYER_TITLES.items():
            base, _sep, jeito = titulo.partition(" · ")
            if key in RW_AUDIO_ASSETS["music"]:
                musicas.setdefault(base, {})[jeito] = key
        for jeitos in musicas.values():
            falta = [j for j in TOCADOR_JEITOS if j not in jeitos]
            if "" in jeitos and len(falta) == 1:
                jeitos[falta[0]] = jeitos.pop("")
        return musicas

    TOCADOR_MUSICAS = _tocador_musicas()

    def tocador_de(key):
        """(título, jeito) de uma faixa."""
        for base, jeitos in TOCADOR_MUSICAS.items():
            for jeito, k in jeitos.items():
                if k == key:
                    return base, jeito
        return rw_player_title(key), ""

    def tocador_jeitos(base):
        """[(jeito, chave, já tocou)] na ordem calma, média, agitada."""
        jeitos, achadas = TOCADOR_MUSICAS.get(base, {}), rw_player_faixas()
        ordem = [j for j in TOCADOR_JEITOS if j in jeitos] + [j for j in jeitos if j not in TOCADOR_JEITOS]
        return [(j, jeitos[j], jeitos[j] in achadas) for j in ordem]

    def tocador_pessoa(key):
        return TOCADOR_GENTE.get(key.partition("_")[0]) if key not in ("joice", "joice_chuva", "joice_noite") else NOME_JOICE

    def tocador_listas():
        """(de quem, de onde): títulos com pelo menos um jeito já ouvido, na ordem em que apareceram."""
        gente, lugares = [], []
        for key in rw_player_faixas():
            base = tocador_de(key)[0]
            lista = gente if tocador_pessoa(key) else lugares
            if base not in lista:
                lista.append(base)
        return gente, lugares

    def tocador_origem(key):
        return __(tocador_pessoa(key) or TOCADOR_LUGARES[RW_PLAYER_FAMILIA_DE.get(key, "caminho")])

    def tocador_jeito_nome(jeito):
        return __(TOCADOR_JEITOS_NOMES.get(jeito, jeito))

    def tocador_capa(key, lado, redonda=True):
        quadro = Transform(Transform(rw_player_capa(key), xysize=(1920, 1080)), crop=(420, 0, 1080, 1080), xysize=(lado, lado))
        return AlphaMask(quadro, AtelieDisco(lado, "#ffffff")) if redonda else quadro

    def tocador_fundo(key):
        """A capa borrada e escura, só para dar a cor da música à tela."""
        capa = Transform(Transform(rw_player_capa(key), xysize=(1740, 980)), crop=(564, 60, 612, 858)) if key else Solid("#1c1420")
        return Transform(capa, blur=26, matrixcolor=BrightnessMatrix(-.12) * SaturationMatrix(1.2))

    def tocador_onda(jeito, n, cor):
        """Barrinhas: baixas na calma, altas na agitada. O nome vem sempre ao lado."""
        alto = {"calma": 5, "agitada": 26}.get(jeito, 14)
        partes = []
        for i in range(n):
            h = 4 + int(alto * (((i * 7) % 5) + 1) / 5)
            partes += [(i * 8, 15 - h // 2), Solid(cor, xysize=(4, h))]
        return Composite((n * 8, 32), *partes)

    def tocador_pula(atual, passo):
        proxima = rw_player_vizinha(atual, passo)
        if proxima:
            rw_player_tocar(proxima)

screen tocador_jeitos(base, escolhida, larg):
    $ jeitos = tocador_jeitos(base)
    $ l = (larg - 8 * (len(jeitos) - 1)) // max(1, len(jeitos)) if len(jeitos) > 1 else 180
    hbox:
        spacing 8
        for jeito, key, ouvida in jeitos:
            $ nome = tocador_jeito_nome(jeito)
            $ on = key == escolhida
            if ouvida:
                button:
                    style "app_b"
                    id ("tocador_faixa_" + key)
                    xysize (l, 96)
                    padding (8, 8)
                    background (Solid("#ffffff") if on else app_contorno("#ffffffb0", 3))
                    hover_background app_fundo("#ffd45e")
                    activate_sound None
                    action Function(ui_manter_tela, rw_player_tocar, key)
                    alt (__(base) + ", " + nome + (". " + __("Escolhido") if on else ""))
                    vbox:
                        align (.5, .5)
                        add tocador_onda(jeito, 13, "#1c1420" if on else "#ffffff") xalign .5
                        text nome style "app_t" size app_tam(22) bold on color ("#1c1420" if on else "#ffffff") hover_color "#1c1420" xalign .5
            else:
                frame:
                    style "empty"
                    xysize (l, 96)
                    background app_contorno("#ffffff55", 2)
                    padding (4, 12)
                    vbox:
                        align (.5, .5)
                        text nome style "app_t" size app_tam(22) color "#e9dfe3" xalign .5
                        text _("ainda não tocou") style "app_t" size 22 color "#e9dfe3" xalign .5 layout "nobreak" at app_aperta(.78)

init python:
    def tocador_som(key):
        """"tocando" só com o som começado; antes disso, a escolhida espera."""
        if rw_player_inicio_confirmado() == RW_AUDIO_ASSETS["music"][key]:
            return _("tocando")
        return _("na espera") if key == rw_player_escolhida() else None

screen tocador_linha(base, atual, escolhida, aberta):
    $ jeitos = [j for j in tocador_jeitos(base) if j[2]]
    $ agora = next((j for j in jeitos if j[1] == atual), None)
    $ ref = (agora or jeitos[0])[1]
    $ som = tocador_som(agora[1]) if agora else None
    $ on = aberta == base
    vbox:
        spacing 4
        button:
            style "app_b"
            id ("tocador_musica_" + ref)
            xsize 568
            padding (8, 7)
            background None
            hover_background app_fundo("#4b3a44", "#ffffff", "#ffd45e")
            action SetScreenVariable("aberta", None if on else base)
            alt (__(base) + ". " + tocador_origem(ref) + (". " + __(som).capitalize() if som else "") + ". " + (__("Aberto") if on else __("Abrir")))
            hbox:
                spacing 16
                add tocador_capa(ref, 62) yalign .5
                vbox:
                    yalign .5
                    xsize (360 if som else 460)
                    text base style "app_t" size app_tam(26) bold True color "#ffffff"
                    text (tocador_origem(ref) + (", " + tocador_jeito_nome(agora[0]) if agora and agora[0] else "")) style "app_t" size app_tam(22) color "#f3e6ea"
                if som:
                    vbox:
                        yalign .5
                        if som == "tocando":
                            add tocador_onda(agora[0], 8, "#ffffff") xalign .5
                        text som id "tocador_som" style "app_t" layout "nobreak" size 22 color "#ffffff" at app_aperta(.86)
        if on:
            use tocador_jeitos(base, escolhida, 560)

screen app_tocador(aparelho="celular"):
    modal True
    zorder 115
    $ atual = rw_player_inicio_visor()
    $ escolhida = rw_player_escolhida()
    default aberta = tocador_de(rw_player_inicio_visor())[0] if rw_player_faixas() else None
    default capa = False
    $ gente, lugares = tocador_listas()
    timer 0.5 repeat True action Function(rw_player_atualizar, _update_screens=False)
    use celular_moldura(_("Suas músicas"), "#1c1420", fundo="#1c1420"):
        add Solid("#1c1420")
        add tocador_fundo(atual)
        add Solid("#1c1420a8")
        if not rw_player_owned:
            vbox:
                pos (30, 40)
                xsize 552
                spacing 24
                text _("As músicas que tocam no caminho ficam aqui depois que você ganha o tocador, no primeiro favor.") style "app_t" size app_tam(25) color "#ffffff"
                if rw_player_reward_available():
                    use app_botao(_("Pegar o tocador"), Function(ui_manter_tela, rw_player_receive_action), "tocador_pegar", primeiro=True)
        elif not atual:
            vbox:
                pos (30, 40)
                xsize 552
                spacing 24
                text _("Quando uma música começar na história, ela fica aqui, mesmo com o volume zerado.") id "tocador_vazio" style "app_t" size app_tam(25) color "#ffffff"
        else:
            $ base, jeito = tocador_de(atual)
            viewport:
                id "tocador_rolagem"
                xysize (612, 640)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "app"
                vscrollbar_keyboard_focus False
                vbox:
                    xsize 600
                    if capa:
                        add Transform(Transform(rw_player_capa(atual), xysize=(1920, 1080)), crop=(180, 60, 1560, 900), xysize=(602, 347)) alt __("Ilustração do lugar onde esta música toca")
                        frame:
                            style "empty"
                            padding (22, 16)
                            vbox:
                                xsize 560
                                spacing 12
                                text base style "app_t" size app_tam(36) color "#ffffff"
                                text rw_player_linha(atual) style "app_t" size app_tam(24) color "#ffffff" substitute False
                                use tocador_jeitos(base, escolhida, 560)
                                use app_botao(_("Ver a lista"), SetScreenVariable("capa", False), "tocador_lista", fundo="#ffffff22", letra="#ffffff", h=52, t=23, negrito=False)
                    else:
                        frame:
                            style "empty"
                            padding (18, 8, 0, 20)
                            vbox:
                                spacing 5
                                for rotulo, lista in ((_("De quem"), gente), (_("De onde"), lugares)):
                                    if lista:
                                        text rotulo style "app_t" size app_tam(23) color "#f3dcc0"
                                        for b in lista:
                                            use tocador_linha(b, atual, escolhida, aberta)
            frame:
                style "empty"
                background Solid("#1c1420d8")
                ypos 640
                xysize (612, 154)
                padding (22, 8)
                vbox:
                    spacing 6
                    text rw_player_estado(atual) id "tocador_estado" style "app_t" size 22 color "#ffffff" substitute False
                    if escolhida:
                        button:
                            style "app_b"
                            id "tocador_trilha"
                            padding (10, 5)
                            background pal_sublinhado("#f3dcc0", "#ffffff14", 3)
                            hover_background app_fundo("#ffd45e")
                            activate_sound None
                            action Function(ui_manter_tela, rw_player_soltar)
                            text _("Voltar à trilha da história") style "app_t" size 22 color "#ffffff" hover_color "#1c1420"
            frame:
                style "empty"
                background Solid("#ffffff")
                ypos 754
                xysize (612, 104)
                padding (12, 10)
                hbox:
                    spacing 6
                    button:
                        style "app_b"
                        id "tocador_agora"
                        xysize (432, 84)
                        padding (4, 3)
                        background None
                        hover_background app_fundo("#efe6ea", "#1c1420", "#ffd45e")
                        action ToggleScreenVariable("capa")
                        alt ((__("Ver a lista") if capa else __("Abrir a capa")) + ": " + __(base) + ". " + tocador_jeito_nome(jeito))
                        hbox:
                            spacing 14
                            add tocador_capa(atual, 76, False)
                            vbox:
                                yalign .5
                                xsize 320
                                text base style "app_t" size 25 bold True color "#1c1420" at app_aperta(.9 if len(__(base)) < 20 else .76)
                                text (tocador_jeito_nome(jeito) if jeito else tocador_origem(atual)) style "app_t" size 22 color "#1c1420"
                    for passo, sinal, nome, wid in ((-1, "◂", _("Anterior"), "tocador_anterior"), (1, "▸", _("Próxima"), "tocador_proxima")):
                        button:
                            style "app_b"
                            id wid
                            xysize (70, 84)
                            background None
                            hover_background app_fundo("#ffd45e")
                            activate_sound None
                            sensitive rw_player_vizinha(atual, passo) is not None
                            action Function(ui_manter_tela, tocador_pula, atual, passo)
                            alt nome
                            text sinal style "app_t" size 44 color "#1c1420" insensitive_color "#1c142055" align (.5, .5)
