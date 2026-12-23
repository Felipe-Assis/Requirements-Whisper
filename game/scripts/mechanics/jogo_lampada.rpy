# "A lâmpada que apagou": achar a lâmpada queimada do varal prendendo a garra no meio das suspeitas.

image bg startup_terraco_apagado = bg_cobrir(JL_PASTA + "bg/terraco_apagado.webp")

init 3 python:
    # O mesmo terraço, sem o varal aceso: mesmos lugares para as pessoas e mesmo som.
    CENARIO_PLANOS["startup_terraco_apagado"] = dict(CENARIO_PLANOS["startup_terraco_noite"], fundo=JL_PASTA + "bg/terraco_apagado.webp")

    LAMP_FERRAMENTAS = {"garra": (800, 838), "nova": (1000, 838)}
    LAMP_FERRAMENTA = (180, 190)

    def lamp_x(i, n):
        return 130 + (i - 0.5) * 1660.0 / n

    def lamp_y(x, fio="seu"):
        """Altura do fio em x. A mesma conta desenha o cabo (tools/jogos_ludicos/arte.py)."""
        meio, queda = JL["lampada"]["fios"][fio]
        return meio - queda * ((x - 960) / 960.0) ** 2

    def lamp_alvo_x(ferramenta, i, n):
        return (lamp_x(i, n) + lamp_x(i + 1, n)) / 2 if ferramenta == "garra" else lamp_x(i, n)

    def lamp_ultimo(ferramenta, n):
        return n - 1 if ferramenta == "garra" else n

    def lamp_perto(ferramenta, x, n):
        return min(range(1, lamp_ultimo(ferramenta, n) + 1), key=lambda i: abs(lamp_alvo_x(ferramenta, i, n) - x))

    def lamp_arrastando(drags):
        x, y = jl_centro(drags[0])
        nome = drags[0].drag_name
        jl_muda_tela("jl_lampada_tela", mao=None, arrasta=nome, cur=lamp_perto(nome, x, store.jl_lampada["n"]) if y < 760 else None)

    def lamp_soltou(drags, drop):
        x, y = jl_centro(drags[0])
        nome = drags[0].drag_name
        if y < 760:
            return ("troca" if nome == "nova" else "garra", lamp_perto(nome, x, store.jl_lampada["n"]))
        jl_volta(drags[0], LAMP_FERRAMENTAS[nome])
        jl_muda_tela("jl_lampada_tela", arrasta=None, cur=None)

    def lamp_pega(e, nome):
        sugere = e["sugere"][1] if e["sugere"] and e["sugere"][0] == nome else None
        inicio = sugere or (e["hi"] if nome == "nova" else e["presa"] or 1)
        return [SetScreenVariable("mao", nome), SetScreenVariable("cur", inicio), Function(rw_audio_sfx, "card_place")]

    def lamp_onde(nome, i):
        return (__("Prender depois da lâmpada {i}") if nome == "garra" else __("Trocar a lâmpada {i}")).format(i=i)

# Depois de RW_AUDIO (logic/audio_local.rpy), como em planos_startup.rpy.
init 25 python:
    RW_AUDIO.setdefault("planos", {})["bg startup_terraco_apagado"] = "bg startup_terraco_noite"

label jl_lampada_jogo:
    $ renpy.dynamic("rw_audio_activity", "_jl_fim")
    $ rw_audio_activity = True
    $ jl_lampada = lamp_novo()
    $ _jl_fim = False
    window hide
    while not _jl_fim:
        $ jl_boca(jl_lampada["fala"])
        call screen jl_lampada_tela
        $ _jl_fim = lamp_jogada(jl_lampada, _return)
    $ jl_concluir("lampada", {"testes": jl_lampada["feitos"][1], "numero": jl_lampada["numeros"][1]})
    $ rw_audio_sfx("applause_small")
    call screen jl_lampada_fim
    window auto
    return

screen jl_lampada_bulbo(i, n, fio, imagem, altura, etiqueta="", cor="#0b2522e6", acesa=False):
    $ x = lamp_x(i, n)
    $ y = lamp_y(x, fio)
    $ t = 28 if texto_maior_ativo() else 24
    if acesa:
        add jl_img("lampada_halo") anchor (0.5, 0.5) pos (int(x), int(y + altura * 0.64)) xysize (int(altura * 1.9), int(altura * 1.9))
    add jl_img("lampada_" + imagem) anchor (0.5, 0.0) pos (int(x), int(y - 6)) ysize altura fit "contain"
    if etiqueta:
        frame:
            background Solid(cor)
            padding (8, 0)
            anchor (0.5, 0.0)
            pos (int(x), int(y + altura - 2))
            text etiqueta size t bold True color ("#0b2522" if cor.startswith("#ffe") else "#ffffff")

screen jl_lampada_tela():
    modal True
    zorder 120
    $ e = jl_lampada
    $ n = e["n"]
    $ t = 30 if texto_maior_ativo() else 25
    $ achou = lamp_achou(e)
    $ altura = 150 if n == 8 else 116
    $ mexe = jl_movimento()
    default mao = None
    default cur = None
    default foco = None
    default arrasta = None

    add ("bg startup_terraco_apagado" if not (e["passou"] and e["rodada"] == 1) else "bg startup_terraco_noite")
    if not (e["passou"] and e["rodada"] == 1):
        $ meio, queda = JL["lampada"]["fios"]["seu"]
        add jl_img("lampada_fio_seu") ypos meio - queda - 10
        for i in range(1, n + 1):
            $ acesa = i <= e["acesas"]
            $ boa = i <= e["lo"] or i > e["hi"]
            if e["passou"]:
                use jl_lampada_bulbo(i, n, "seu", "acesa", altura, "", acesa=True)
            elif achou and i == e["hi"]:
                use jl_lampada_bulbo(i, n, "seu", "queimada", altura, _("é ela"), "#a3261c")
            else:
                use jl_lampada_bulbo(i, n, "seu", "acesa" if acesa else "apagada", altura, "✓" if boa else str(i), "#1f6b4a" if boa else "#ffe2a0", acesa)
        if e["presa"]:
            $ x = int(lamp_alvo_x("garra", e["presa"], n))
            add jl_img("lampada_garra") anchor (0.5, 0.0) pos (x, int(lamp_y(x)) - 12) ysize 130 fit "contain" at (jl_encaixa if mexe else jl_parado)
        if e["rodada"] == 1:
            $ meio, queda = JL["lampada"]["fios"]["davi"]
            add jl_img("lampada_fio_davi") ypos meio - queda - 10
            for i in range(1, n + 1):
                use jl_lampada_bulbo(i, n, "davi", "apagada", 80, "✓" if i <= e["davi"] else "", "#1f6b4a")
            for texto, y in ((_("Seu cordão"), 118), (jl_txt(_("Cordão do {davi}: testou {n} de 16, uma por uma"), n=e["davi"]), 664)):
                frame:
                    style "jl_etiqueta"
                    xalign 0.5
                    ypos y
                    text texto size t color "#ffe2a0"

    # Onde a ferramenta vai prender.
    if cur and (mao or arrasta) and not e["passou"]:
        $ nome = mao or arrasta
        $ x = int(lamp_alvo_x(nome, cur, n))
        add Solid("#ffe2a0") anchor (0.5, 0.0) pos (x, int(lamp_y(x)) - 40) size (6, 40)
        if mao:
            add jl_img("lampada_garra" if nome == "garra" else "lampada_acesa") anchor (0.5, 0.0) pos (x, int(lamp_y(x)) - 6) ysize 150 fit "contain" alpha 0.85
        frame:
            background Solid("#ffe2a0")
            padding (12, 4)
            anchor (0.5, 1.0)
            pos (max(230, min(1690, x)), int(lamp_y(x)) - 40)
            text lamp_onde(nome, cur) size t bold True color "#0b2522"
    if mao:
        for i in range(1, lamp_ultimo(mao, n) + 1):
            button:
                xysize (int(1660 / n), 640)
                pos (int(lamp_alvo_x(mao, i, n) - 830 / n), 100)
                background None
                keyboard_focus False
                hovered SetScreenVariable("cur", i)
                action Return(("troca" if mao == "nova" else "garra", i))
                alt ""

    use jl_missao(_("A lâmpada que apagou"), _("Uma lâmpada queimou e a festa ficou sem varal: ache qual é e troque antes da pizza."))

    fixed:
        pos (40, 812)
        use jl_voz(e["fala"], t, 720, 256)
    frame:
        style "jl_painel"
        pos (776, 812)
        xysize (424, 256)
        if e["passou"]:
            textbutton (_("Acender o cordão grande") if e["rodada"] == 0 else _("Chamar para a festa")):
                style "jl_principal"
                text_size t
                align (0.5, 0.5)
                xmaximum 384
                id "jl_segue"
                default_focus True
                action Return(("segue",))
    frame:
        style "jl_painel"
        pos (1216, 812)
        xysize (664, 256)
        vbox:
            spacing 12
            use jl_criterios(lamp_criterios(e), t)
            hbox:
                spacing 10
                textbutton _("Desfazer"):
                    style "jl_botao"
                    text_size t
                    id "jl_desfaz"
                    sensitive bool(e["pilha"]) and not e["passou"] and not mao
                    action Return(("desfaz",))
                textbutton _("Dica"):
                    style "jl_botao"
                    text_size t
                    id "jl_dica"
                    sensitive not e["passou"] and not mao
                    action Return(("dica",))
                textbutton jl_txt(_("Deixar com {otavio}")):
                    style "jl_botao"
                    text_size t
                    id "jl_equipe"
                    sensitive not e["passou"] and not mao
                    action Return(("equipe",))
            if not e["passou"]:
                text (_("Setas escolhem, Enter prende, Esc desiste.") if mao else _("Arraste até o varal. Ou clique na peça e no lugar. No teclado: setas e Enter.")) style "jl_texto" size (t - 3) color "#cfe3dc" id "jl_como"

    if not e["passou"]:
        draggroup:
            for nome, rotulo in (("garra", _("Garra: testa")), ("nova", _("Nova: troca"))):
                $ chama = (nome == "nova") == achou
                drag:
                    drag_name nome
                    id "jl_" + nome
                    pos LAMP_FERRAMENTAS[nome]
                    droppable False
                    drag_offscreen True
                    default_focus chama
                    dragging lamp_arrastando
                    dragged lamp_soltou
                    clicked ([SetScreenVariable("mao", None), SetScreenVariable("cur", None)] if mao == nome else lamp_pega(e, nome))
                    hovered SetScreenVariable("foco", nome)
                    unhovered SetScreenVariable("foco", None)
                    alt rotulo
                    frame:
                        xysize LAMP_FERRAMENTA
                        padding (6, 6)
                        background Solid("#ffe2a0" if mao == nome else "#24504a" if chama else "#24504a00")
                        hover_background Solid("#ffe2a0")
                        add jl_img("lampada_" + ("garra" if nome == "garra" else "acesa")) xysize (150, 132) fit "contain" xalign 0.5
                        frame:
                            background Solid("#0b2522")
                            padding (6, 0)
                            align (0.5, 1.0)
                            text rotulo size (t - 3) color "#ffffff"

    if mao and cur:
        for teclas, d in ((["K_LEFT", "repeat_K_LEFT", "K_DOWN"], -1), (["K_RIGHT", "repeat_K_RIGHT", "K_UP"], 1)):
            key teclas action SetScreenVariable("cur", max(1, min(lamp_ultimo(mao, n), cur + d)))
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action Return(("troca" if mao == "nova" else "garra", cur))
        key "game_menu" action [SetScreenVariable("mao", None), SetScreenVariable("cur", None)]
    elif foco and not e["passou"]:
        key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action lamp_pega(e, foco)

screen jl_lampada_fim():
    modal True
    zorder 120
    $ testes = jl_feitos["lampada"]["testes"]
    add "bg startup_terraco_noite"
    use jl_fim_painel(__("O terraço acendeu"), [
        (jl_txt(_("Você usou {testes} para achar uma lâmpada entre dezesseis. No mesmo tempo, {davi} olhou {n} das dele."), testes=lamp_testes(testes), n=jl_lampada["davi"])
            if testes is not None else jl_txt(_("{otavio} achou a queimada cortando as suspeitas pela metade. O varal está aceso de novo."))),
        __("Conquista: Metade por vez. A lâmpada queimada, a de número {n}, vai para o seu quarto.").format(n=jl_feitos["lampada"]["numero"])])
