# "Shiu!": esconder a equipe na sala vista de cima e conferir com os olhos de quem vai entrar.

init python:
    SHIU_SALA = (40, 108)
    SHIU_CELULA = 100
    SHIU_PECA = (100, 112)

    SHIU_ARTIGOS = {"cesar": _("o {cesar}"), "lucas": _("o {lucas}"), "daiana": _("a {daiana}"), "balao": _("os balões"), "bolo": _("o bolo"), "som": _("a caixa de som")}

    def shiu_peca_pos(e, k):
        """Canto da peça na tela: na sala, se já tem lugar; senão, na bandeja."""
        if k in e["pos"]:
            c, l = e["pos"][k]
            return SHIU_SALA[0] + c * SHIU_CELULA, SHIU_SALA[1] + min(l * SHIU_CELULA - 4, 800 - SHIU_PECA[1])
        i = SHIU_ORDEM.index(k)
        return 1330 + (i % 3) * 196, 424 + (i // 3) * 122

    def shiu_celula_em(x, y):
        return int((x - SHIU_SALA[0]) // SHIU_CELULA), int((y - SHIU_SALA[1]) // SHIU_CELULA)

    def shiu_arrastando(drags):
        celula = shiu_celula_em(*jl_centro(drags[0]))
        jl_muda_tela("jl_shiu_tela", mao=None, arrasta=drags[0].drag_name, cur=celula if shiu_na_sala(celula) else None)

    def shiu_soltou(drags, drop):
        k = drags[0].drag_name
        celula = shiu_celula_em(*jl_centro(drags[0]))
        if shiu_na_sala(celula) and store.jl_shiu["pos"].get(k) != celula:
            return ("poe", k) + celula
        if not shiu_na_sala(celula) and k in store.jl_shiu["pos"]:
            return ("tira", k)
        jl_volta(drags[0], shiu_peca_pos(store.jl_shiu, k))
        jl_muda_tela("jl_shiu_tela", arrasta=None, cur=None)

    def shiu_proxima(e):
        return next((k for k in SHIU_ORDEM if k not in e["pos"]), None)

    def shiu_pega(e, k):
        """Peça na mão, por clique ou Enter. O cursor sai de onde ela está ou de um canto livre."""
        inicio = e["pos"].get(k) or next(c for c in ((2, 4), (2, 3), (6, 3), (2, 1), (7, 3), (10, 3), (6, 6)) if not shiu_quem_esta(e, c))
        return [SetScreenVariable("mao", k), SetScreenVariable("cur", inicio), Function(rw_audio_sfx, "card_place")]

    def shiu_anda(cur, dx, dy):
        c = max(0, min(SHIU["grade"][0] - 1, cur[0] + dx)), max(0, min(SHIU["grade"][1] - 1, cur[1] + dy))
        return SetScreenVariable("cur", c)

    def shiu_onde(e, k, cur):
        dono = shiu_quem_esta(e, cur)
        aviso = __("tem um móvel") if shiu_movel(cur) else __("ocupado") if dono not in (None, k) else ""
        return __("Na mão: {nome}. Coluna {c}, linha {l}{aviso}.").format(nome=shiu_nome(k), c=cur[0] + 1, l=cur[1] + 1, aviso=", " + aviso if aviso else "")

label jl_shiu_jogo:
    $ renpy.dynamic("rw_audio_activity", "_jl_fim")
    $ rw_audio_activity = True
    $ jl_shiu = shiu_novo()
    $ _jl_fim = False
    window hide
    while not _jl_fim:
        $ jl_boca(jl_shiu["fala"])
        call screen jl_shiu_tela
        $ _jl_fim = shiu_jogada(jl_shiu, _return)
    $ rw_audio_ui("epilogo_interruptor")
    call screen jl_shiu_escuro
    $ jl_concluir("shiu", "limpo" if not shiu_visiveis(jl_shiu) and not shiu_rindo(jl_shiu) else "segunda")
    call screen jl_shiu_fim
    window auto
    return

screen jl_shiu_peca(k, visto=False, rindo=False, na_mao=False):
    $ t = 24 if texto_maior_ativo() else 20
    frame:
        xysize SHIU_PECA
        padding (0, 0)
        background (Solid("#ffe2a0") if na_mao else None)
        hover_background Solid("#ffe2a0")
        add jl_img("shiu_" + k) xysize (92, 92) fit "contain" xalign 0.5 ypos 3
        frame:
            background Solid("#a3261c" if visto else "#0b2522")
            padding (5, 0)
            align (0.5, 1.0)
            text (shiu_nome(k) if k != "som" else _("Som")) size t color "#ffffff"
        if visto or rindo:
            frame:
                background Solid("#a3261c" if visto else "#f3c14b")
                padding (7, 0)
                align (1.0, 0.0)
                text ("!" if visto else _("hihi")) size 22 bold True color ("#ffffff" if visto else "#0b2522")

screen jl_shiu_tela():
    modal True
    zorder 120
    $ e = jl_shiu
    $ t = 30 if texto_maior_ativo() else 25
    $ vistos = e["viu"][e["vendo"]] if e["vendo"] else ()
    $ pronto = shiu_pronto(e)
    $ falta = 6 - len(e["pos"])
    default mao = None
    default cur = None
    default foco = None
    default arrasta = None

    add Solid("#123a35")
    use jl_missao(_("Shiu!"), jl_txt(_("Festa surpresa: esconda os seis para que {mateus} não veja nada da porta nem do bebedouro.")))

    fixed:
        pos SHIU_SALA
        xysize (1200, 800)
        add JL_PASTA + "bg/shiu_sala.webp"
        if e["vendo"]:
            add jl_img("shiu_olhar_" + e["vendo"]) at (jl_surge if jl_movimento() else jl_parado)
            frame:
                style "jl_etiqueta"
                if e["vendo"] == "porta":
                    pos (8, 300)
                else:
                    pos (610, 740)
                text jl_txt(_("{mateus} olha daqui")) size t color "#ffe2a0"
        if e["sugere"] and e["sugere"][1]:
            frame:
                pos (e["sugere"][1][0] * 100, e["sugere"][1][1] * 100)
                xysize (100, 100)
                background Solid("#f3c14b99")
                text _("aqui") size 26 bold True color "#0b2522" align (0.5, 0.5)
        if cur and (mao or arrasta):
            $ livre = not shiu_movel(cur) and shiu_quem_esta(e, cur) in (None, mao or arrasta)
            frame:
                pos (cur[0] * 100, cur[1] * 100)
                xysize (100, 100)
                padding (5, 5)
                background Solid("#2f8f5b" if livre else "#a3261c")
                add Solid("#d8f5e299" if livre else "#ffd6cfcc")
                if not livre:
                    text "✕" size 48 bold True color "#a3261c" align (0.5, 0.5)

        # Com uma peça na mão, cada quadrado da sala recebe o clique.
        if mao:
            for c in range(SHIU["grade"][0]):
                for l in range(SHIU["grade"][1]):
                    button:
                        pos (c * 100, l * 100)
                        xysize (100, 100)
                        padding (0, 0)
                        background None
                        keyboard_focus False
                        hovered SetScreenVariable("cur", (c, l))
                        action Return(("poe", mao, c, l))
                        alt ""

    # Lado direito: critérios, bandeja e botões.
    frame:
        style "jl_painel"
        pos (1264, 108)
        xysize (632, 300)
        use jl_criterios(shiu_criterios(e), t)
    if falta:
        add Solid("#0b252280") pos (1264, 416) size (632, 256)
    else:
        frame:
            style "jl_painel"
            pos (1264, 416)
            xysize (632, 256)
            text (_("Tudo escondido. Pode apagar a luz.") if pronto else _("Todos no lugar. Agora olhe da porta e do bebedouro.")) style "jl_texto" size (t + 4) align (0.5, 0.5) text_align 0.5
    frame:
        style "jl_painel"
        pos (1264, 680)
        xysize (632, 388)
        padding (16, 14)
        vbox:
            spacing 10
            hbox:
                spacing 10
                for olho, nome in (("porta", _("Olhar da porta")), ("agua", _("Olhar do bebedouro"))):
                    textbutton nome:
                        style "jl_botao"
                        text_size min(t, 27)
                        xysize (255 if olho == "porta" else 335, 62)
                        id "jl_olha_" + olho
                        sensitive bool(e["pos"]) and not mao
                        selected e["vendo"] == olho
                        default_focus (not falta and not pronto and e["viu"][olho] is None)
                        action Return(("olha", olho))
            textbutton jl_txt(_("Apagar a luz e chamar {mateus}") if pronto else _("Chamar {mateus} assim mesmo") if not falta else _("Chamar {mateus} (faltam {n})"), n=falta):
                style ("jl_principal" if pronto else "jl_botao")
                text_size t
                xysize (600, 66)
                id "jl_chama"
                sensitive not falta and not mao
                default_focus pronto
                action Return(("chama",))
            hbox:
                spacing 10
                textbutton _("Desfazer"):
                    style "jl_botao"
                    text_size t
                    xysize (190, 60)
                    id "jl_desfaz"
                    sensitive bool(e["pilha"]) and not mao
                    action Return(("desfaz",))
                textbutton _("Dica"):
                    style "jl_botao"
                    text_size t
                    xysize (110, 60)
                    id "jl_dica"
                    sensitive not mao
                    action Return(("dica",))
                textbutton _("A equipe esconde"):
                    style "jl_botao"
                    text_size min(t, 27)
                    xysize (280, 60)
                    id "jl_equipe"
                    sensitive not mao
                    action Return(("equipe",))
            text (shiu_onde(e, mao, cur) + " " + __("Enter solta, Esc desiste.") if mao and cur else __("Arraste cada um até a sala. Ou clique na peça e depois no lugar. No teclado: setas e Enter.")):
                style "jl_texto"
                size (t - 2)
                color "#cfe3dc"
                id "jl_como"

    fixed:
        pos (40, 916)
        use jl_voz(e["fala"], t, 1200, 152)

    draggroup:
        for k in SHIU_ORDEM:
            drag:
                drag_name k
                id "jl_peca_" + k
                pos shiu_peca_pos(e, k)
                draggable True
                droppable False
                drag_offscreen True
                default_focus (k == shiu_proxima(e))
                dragging shiu_arrastando
                dragged shiu_soltou
                clicked ([SetScreenVariable("mao", None), SetScreenVariable("cur", None)] if mao == k else shiu_pega(e, k))
                hovered SetScreenVariable("foco", k)
                unhovered SetScreenVariable("foco", None)
                alt shiu_nome(k) + (". " + __("Na sala, coluna {c}, linha {l}").format(c=e["pos"][k][0] + 1, l=e["pos"][k][1] + 1) if k in e["pos"] else ". " + __("Na bandeja"))
                fixed:
                    xysize SHIU_PECA
                    at (jl_encaixa if e["ultima"] == k and jl_movimento() and not arrasta else jl_parado)
                    use jl_shiu_peca(k, k in vistos, k in ("cesar", "lucas") and shiu_rindo(e), mao == k)

    if mao and cur:
        for teclas, dx, dy in (("K_LEFT", -1, 0), ("K_RIGHT", 1, 0), ("K_UP", 0, -1), ("K_DOWN", 0, 1)):
            key [teclas, "repeat_" + teclas] action shiu_anda(cur, dx, dy)
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action Return(("poe", mao) + tuple(cur))
        key "game_menu" action [SetScreenVariable("mao", None), SetScreenVariable("cur", None)]
    elif foco:
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action shiu_pega(e, foco)

# A luz apaga e os passos chegam. Se alguém aparecia, Mateus finge que não viu e entra de novo.
screen jl_shiu_escuro():
    modal True
    zorder 120
    $ e = jl_shiu
    $ t = 38 if texto_maior_ativo() else 33
    $ vistos = shiu_visiveis(e)
    $ limpo = not vistos and not shiu_rindo(e)
    default passo = 0
    $ falas = [("", __("A luz apaga. Passos no corredor. Ninguém respira."))]
    if not limpo:
        $ falas.append(("mateus", __("Eu não ouvi ninguém rindo. Vou sair e entrar de novo.") if not vistos else jl_txt(_("Eu não vi {quem}. Vou sair e entrar de novo."), quem=__(" nem ").join(jl_txt(SHIU_ARTIGOS[k]) for k in vistos[:2]))))
    $ ultimo = passo >= len(falas) - 1
    $ segue = Return("fim") if ultimo else [SetScreenVariable("passo", passo + 1), Function(rw_audio_sfx, "door_enter"), Function(jl_boca, falas[min(passo + 1, len(falas) - 1)])]
    add JL_PASTA + "bg/shiu_sala.webp" xysize (1920, 1280) yalign 0.5
    add Solid("#050a14ee") at (jl_surge(0.5) if jl_movimento() and passo == 0 else jl_parado)
    if passo:
        # A fresta da porta.
        add Solid("#ffe2a040") pos (0, 380) size (520, 330)
    on "show" action Function(rw_audio_sfx, "walk_wood")
    fixed:
        pos (360, 440)
        use jl_voz(falas[passo], t, 1200, 200)
    textbutton _("Continuar"):
        style "jl_principal"
        text_size t
        id "jl_continuar"
        xalign 0.5
        ypos 690
        default_focus True
        action segue

screen jl_shiu_fim():
    modal True
    zorder 120
    $ limpo = jl_feitos.get("shiu") == "limpo"
    add JL_PASTA + "bg/shiu_sala.webp" xysize (1920, 1280) yalign 0.5
    use jl_fim_painel(__("Ninguém viu nada") if limpo else __("Surpresa em duas tentativas"), [
        jl_txt(_("Nem da porta, nem do bebedouro: a sala parece vazia. {joseph} já está trazendo {mateus} de volta.")) if limpo
            else jl_txt(_("{mateus} fingiu muito bem e voltou para o corredor. A festa é a mesma, e {joseph} vai trazer ele de novo.")),
        __("Conquista: Shiu! A foto da festa ganha uma legenda nova no mural do quarto.")])
