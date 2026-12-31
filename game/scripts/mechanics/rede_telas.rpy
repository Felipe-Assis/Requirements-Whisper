# rede_telas.rpy
# -------------------------------
# "FECHE A SAÍDA": escolha do modo, barra, faixa, lista, passo a passo e fim
# -------------------------------
# A arena está em rede_arena.rpy e as regras em logic/rede.rpy. Toda ação da
# tela é um Return: o laço em story/interiores/rede.rpy aplica a regra e reabre.

init 5 python:
    # Rostos do painel, recortados das poses com olhos e boca vivos.
    REDE_RETRATOS = {
        "h": Transform(rosto_vivo("images/characters/helena/neutral.png", quem="rede_h"), crop=(357, 18, 330, 330), xysize=(150, 150)),
        "r": Transform(rosto_vivo("images/characters/npc_roommate/preocupado.png", quem="rede_r"), crop=(330, 14, 330, 330), xysize=(150, 150))}

    def rede_t(tamanho):
        return int(tamanho * 1.3) if texto_maior_ativo() else tamanho

    def rede_icone(k):
        return "images/evolucao/rede/ficha_%s@2.webp" % k

    def rede_mede(texto, tam, larg=None, bold=False):
        """Largura do texto em uma linha; com larg, a altura dele quebrado nela."""
        t = Text(texto, size=tam, bold=bold, font=gui.interface_text_font, substitute=False, layout="tex" if larg else "nobreak")
        # Inteiro: para o Ren'Py, largura com vírgula é fração da tela, e o texto não quebra.
        return int(_rede_math.ceil(t.size(width=larg)[1] if larg else t.size()[0]))

    @renpy.pure
    def rede_cabe(texto, tam, larg, alt=None, bold=False):
        """O maior tamanho até tam em que o texto cabe: em uma linha ou, com alt, nessa altura."""
        while tam > 18 and (rede_mede(texto, tam, larg, bold) > alt if alt else rede_mede(texto, tam, None, bold) > larg):
            tam -= 1
        return tam

    def rede_largura_botoes(tempo, tam):
        nomes = (_("Continuar") if tempo else _("Voltar um passo"), _("Lista"), _("Menu"))
        return sum(rede_mede(__(n), tam, bold=True) + 46 for n in nomes) + 12

    def rede_abre(qual, aberto=None, retoma=False):
        """Abre a lista ou o menu e para o jogo; ao fechar, ele volta a andar se andava."""
        return [SetScreenVariable("aberto", qual), SetScreenVariable("retoma", retoma if aberto else not RedeMundo.pausa), Function(rede_pausa, True)]

    # Texto da faixa no fim de cada sala. O título aparece na arena.
    REDE_FIM_SALA = {
        1: (_("Cada segundo passo parou alguém. Só um parou os cinco."),
            _("{b}Mas quatro já tinham entrado antes.{/b} Porta boa não tira quem está dentro.")),
        2: (_("Só que ainda tem ficha saindo. Antes de a porta fechar, alguém cadastrou o próprio aparelho em contas da secretaria."),
            _("{b}Para a rede, parecem pessoas da casa.{/b} Falta descobrir quais."))}

    def rede_explicadas(faixa):
        """Camadas que a lista explica: a da faixa primeiro, depois as já ligadas nesta sala."""
        s = rede
        da_sala = {1: ("senha",) + REDE_DEGRAUS + ("rosto",), 2: ("troca", "papeis", "sessao"), 3: ("registro", "alerta", "backup")}[s["sala"]]
        ligadas = [k for k in da_sala if k == "senha" or k in s["testadas"] or k not in REDE_DEGRAUS and s[k]]
        primeira = [faixa[1]] if faixa and faixa[0] == "ficha" else []
        return primeira + [k for k in reversed(ligadas) if k not in primeira]

    def rede_toques():
        """[(id, chave, x, y, largura, altura, rótulo, ação)] do que se toca no passo a passo.
        x e y são o centro, nas medidas da arena; largura e altura, em pontos da tela."""
        s, lista = rede, []
        if s["sala"] == 1:
            nome = __("Deixar um grupo tentar")
            if s["res"]:
                nome += ". " + __("Da última vez: {resultado}").format(resultado=s["res"]["titulo"])
            lista.append(("rede_grupo", "acao", 168, 636, 384, 128, nome, Return(("grupo",))))
            if s["espera_cel"]:
                lista.append(("rede_celular", "celular", REDE_PORTAS[1] - 57, REDE_FILA_CASA, 130, 130,
                              __("Usar a chave reserva para quem perdeu o celular"), Return(("celular",))))
            if s["limpa"] and s["rosto"] != "aparelho":
                for i, onde, nome in ((0, "aparelho", _("No aparelho da pessoa")), (2, "servidor", _("No servidor da universidade"))):
                    lista.append(("rede_rosto_" + ("ap" if i == 0 else "sv"), onde, REDE_ROSTO[i][0], REDE_ROSTO[i][1] + 14, 240, 180,
                                  __("Onde guardar o rosto de treino?") + " " + __(nome), Return(("rosto", onde))))
        elif s["sala"] == 2:
            lista.append(("rede_minuto", "acao", 150, 618, 250, 190, __("Passar um minuto"), Return(("minuto",))))
        for k, x, y in rede_camadas_da_sala():
            falta, ligada = rede_falta(k), rede_ligada(k)
            nome = __(REDE_CAMADAS[k]["n"])
            if ligada:
                nome = __("Ligado: ") + nome
            elif falta:
                nome += ". " + __(REDE_FALTA[falta][2])
            lista.append(("rede_ligar_" + k, k, x, y + 20, 200, 190, nome,
                          SetScreenVariable("aviso", k) if ligada or falta else Return(("ligar", k))))
        if s["sala"] == 3 and s["registro"]:
            for i, (nome, q, _inv, _exp) in enumerate(REDE_CONTAS):
                if i in s["bloq"] or i in s["conf"]:
                    continue
                rotulo = __("Conferir {conta}").format(conta=__(nome)) + ". " + (__("abriu {q} fichas hoje").format(q=q) if q > 1 else __("abriu 1 ficha hoje"))
                if s["alerta"] and q > 9:
                    rotulo += ". " + __("Alerta")
                lista.append(("rede_conta_%d" % i, None, 170 + i % 3 * 350, 92 + i // 3 * 165, 370, 192, rotulo, Return(("conta", i))))
        return lista

style rede_texto is text:
    font gui.interface_text_font
    color "#eafaf6"
    size 24
style rede_forte is rede_texto:
    color "#ffe2a0"
    bold True
style rede_mono is rede_texto:
    color "#b9d3d8"
    size 20
style rede_botao is button:
    background Solid("#ffe2a0")
    hover_background Solid("#ffffff")
    insensitive_background Solid("#29524c")
    padding (18, 10)
style rede_botao_text is text:
    font gui.interface_text_font
    color "#3b2412"
    insensitive_color "#e4eee6"
    size 24
    bold True
    yalign 0.5
# Na barra e na faixa, altura boa para o dedo no celular.
style rede_barra_bt is rede_botao:
    yminimum 56
    padding (18, 4)
style rede_barra_bt_text is rede_botao_text
# Peça tocável da arena: só o foco aparece.
style rede_toque is button:
    background None
    hover_background Frame("images/evolucao/rede/foco@2.webp", 18, 18)
    padding (0, 0)
style rede_folha is frame:
    background Solid("#fff8e6")
    padding (36, 28)
style rede_papel is text:
    font gui.interface_text_font
    color "#2e2412"
    size 26
style rede_papel_forte is rede_papel:
    color "#8c2a17"
    bold True
style rede_vinho is button:
    background Solid("#8c2a17")
    hover_background Solid("#d8462f")
    insensitive_background Solid("#b9a58a")
    padding (24, 14)
style rede_vinho_text is text:
    font gui.interface_text_font
    color "#ffffff"
    size 26
    bold True

style rede_claro is rede_vinho:
    background Solid("#ead9b4")
    hover_background Solid("#ffffff")
    yminimum 52
    padding (24, 4)
style rede_claro_text is rede_vinho_text:
    color "#2e2412"
    yalign .5

transform rede_surge:
    alpha 0.0
    linear .15 alpha 1.0
transform rede_ja:
    alpha 1.0


# A tela tem três partes: barra (64), arena (870) e faixa de baixo (146). A arena nunca
# fica coberta durante o jogo; a lista e o menu só abrem com ele parado.
screen rede_tela():
    modal True
    zorder 200
    $ s = rede
    $ tempo = s["modo"] == "tempo"
    # "lista", "menu" ou None; retoma: o jogo andava quando abriu.
    default aberto = None
    default retoma = False
    # Passo a passo: camada tocada para reler, ou com cadeado.
    default aviso = None
    add Solid("#08222e")
    if s["fase"] == "fim":
        use rede_fim
    else:
        $ faixa = rede_faixa()
        $ fechar = [SetScreenVariable("aberto", None)] + ([Function(rede_pausa, False)] if retoma else [])
        add REDE_ARENA pos (0, REDE_BARRA) id "rede_arena"
        if not tempo and not faixa and not aberto and not s["trans"]:
            use rede_toques_tela
        use rede_topo(tempo, faixa, aberto, fechar)
        frame:
            id "rede_faixa"
            pos (0, REDE_BARRA + REDE_ALTURA)
            xysize (1920, 1080 - REDE_BARRA - REDE_ALTURA)
            background Solid("#fff8e6" if faixa else "#0b2a30")
            padding (0, 0)
            if faixa:
                use rede_cartao(faixa, aberto)
            elif s["trans"] and not tempo:
                use rede_voz(1284)
                use rede_fechando(aberto)
            elif aviso and not tempo:
                use rede_reler(aviso, aberto)
            else:
                $ res = None if tempo or s["res"] and s["res"].get("passada") else s["res"]
                use rede_voz(1284 if res else 1904)
                if res:
                    use rede_resumo(res, aberto)
        if aberto:
            key "game_menu" action fechar
            use rede_aberto(aberto, tempo, faixa, fechar)
        if aberto != "menu":
            key "K_l" action (fechar if aberto == "lista" else rede_abre("lista", aberto, retoma))
        # Por último: recebe teclado e mouse antes dos botões.
        if tempo and not aberto:
            add REDE_ENTRADA pos (0, REDE_BARRA)


screen rede_topo(tempo, faixa, aberto, fechar):
    $ s = rede
    $ maior = texto_maior_ativo()
    $ livre = not faixa and not s["fim"]
    $ px = 440 if maior else 380
    $ bot = 27 if maior else 24
    frame:
        id "rede_barra"
        xysize (1920, REDE_BARRA)
        background Solid("#0f2e2b")
        padding (0, 0)
        vbox:
            xpos 22
            yalign .5
            spacing -1
            text __("Sala {n} de 3: {sala}").format(n=s["sala"], sala=__(REDE_SALA[s["sala"]])) style "rede_forte" size (26 if maior else 22)
            text __("Fichas que saíram: {b}{n}{/b}").replace("{n}", str(s["saiu"])) style "rede_texto" size (26 if maior else 22) id "rede_saiu"
        add Solid("#1f5a6b") pos (px, 10) xysize (3, 44)
        hbox:
            id "rede_botoes"
            xpos 1908
            xanchor 1.0
            yalign .5
            spacing 10
            if tempo:
                textbutton (_("Continuar") if RedeMundo.pausa and not aberto else _("Pausar")):
                    style "rede_barra_bt"
                    text_size bot
                    id "rede_pausar"
                    sensitive livre and not aberto
                    action Function(rede_pausa, not RedeMundo.pausa)
            else:
                textbutton _("Voltar um passo"):
                    style "rede_barra_bt"
                    text_size bot
                    id "rede_voltar"
                    sensitive bool(s["hist"]) and not faixa and not aberto
                    action Return(("voltar",))
            textbutton _("Lista"):
                style "rede_barra_bt"
                text_size bot
                id "rede_lista_bt"
                alt _("Lista: o que falta, cadastros e explicações. Tecla L.")
                sensitive aberto != "menu"
                action (fechar if aberto else rede_abre("lista"))
            textbutton _("Menu"):
                style "rede_barra_bt"
                text_size bot
                id "rede_menu"
                sensitive livre and aberto != "lista"
                action (fechar if aberto else rede_abre("menu"))
        $ larg = 1920 - px - 34 - rede_largura_botoes(tempo, bot) - 24
        $ frase = __(rede_objetivo(aberto))
        text frase:
            style "rede_texto"
            id "rede_objetivo"
            pos (px + 26, 32)
            yanchor .5
            bold True
            color "#ffffff"
            layout "nobreak"
            substitute False
            size rede_cabe(frase, 36 if maior else 29, larg, bold=True)


screen rede_lista():
    # A lista marca sozinha; o estado vem escrito, não só na cor.
    vbox:
        spacing 7
        text _("Para fechar esta sala") style "rede_forte" size rede_t(26)
        for texto, ok, conta in rede_criterios():
            hbox:
                spacing 12
                fixed:
                    xysize (28, 28)
                    yoffset 2
                    add Solid("#ffe2a0" if ok else "#9fbab4")
                    if ok:
                        text "✓" color "#3b2412" bold True size 24 align (.5, .5)
                    else:
                        add Solid("#08222e", xysize=(22, 22)) align (.5, .5)
                $ linha = __(texto)
                if ok:
                    $ linha += " {b}{color=#ffe2a0}" + __("feito") + "{/color}{/b}"
                elif conta is not None:
                    $ linha += " {b}{color=#ffe2a0}" + __("{a} de 3").format(a=conta).replace(" ", "\u00a0") + "{/color}{/b}"
                text linha style "rede_texto" size rede_t(24)
        null height 2
        # Com uma faixa esperando, o próximo passo está nela, e a lista está por cima.
        $ agora = _("Feche a lista e toque em Continuar.") if rede_faixa() or rede["trans"] and rede["modo"] == "passo" else rede_agora()
        text __(agora).replace("e-mail", "e\u2011mail") style "rede_texto" bold True size rede_t(24) id "rede_agora"


screen rede_ficha_painel():
    $ cores = {"base": "#5fe0c8", "copiada": "#ff6b7f", "vazou": "#ff6b7f", "voltou": "#ffe2a0", "protegida": "#ffe2a0"}
    vbox:
        spacing 6
        hbox:
            spacing 12
            text _("Cadastros") style "rede_forte" size rede_t(26)
            text _("nomes inventados") style "rede_mono" size rede_t(20) yalign .7
        for nome, mat, estado in rede_cadastros():
            frame:
                xysize (690, rede_t(56))
                background Solid("#3a1420" if estado == "copiada" else "#04121a")
                padding (16, 3, 8, 2)
                add Solid(cores[estado], xysize=(10 if estado == "protegida" else 5, rede_t(50))) xpos -14
                text (("{s}" + nome + "{/s}") if estado == "vazou" else nome) style "rede_texto" size rede_t(21)
                frame:
                    xalign 1.0
                    background (Solid("#ff6b7f") if estado == "vazou" else None)
                    padding (8, 0)
                    text REDE_FICHA[estado] style "rede_texto" bold True size rede_t(19):
                        color ("#2a0610" if estado == "vazou" else "#ffc9d0" if estado == "copiada" else "#ffe2a0" if estado in ("voltou", "protegida") else "#cfe3e6")
                text __("mat. {m}  CPF •••.•••-00").format(m=mat) style "rede_mono" size rede_t(17) yalign 1.0
        text ("> " + rede_log()) style "rede_mono" color "#a5e8da" size rede_t(20) substitute False


# ---------------- faixa de baixo ----------------

screen rede_voz(ate):
    # Balão curto com o retrato, fora da arena.
    $ quem, fala = rede["dito"]
    $ texto = "{b}{color=#8c2a17}" + rede_nome(quem) + ":{/color}{/b} " + __(fala)
    add Transform(REDE_RETRATOS[quem], xysize=(130, 130)) pos (14, 8)
    frame:
        id "rede_balao"
        pos (150, 10)
        xysize (ate - 150, 126)
        background Frame("images/evolucao/rede/balao@2.webp", 26, 56, 20, 20)
        padding (46, 4, 22, 6)
        text texto style "rede_papel" color "#1c2b2a" yalign .5 id "rede_fala" size rede_cabe(texto, 34 if texto_maior_ativo() else 27, ate - 150 - 70, 114)


screen rede_resumo(res, aberto):
    # Uma frase com o que aconteceu; o resto fica na lista.
    $ maior = texto_maior_ativo()
    frame:
        pos (1300, 10)
        xysize (604, 126)
        background Solid("#12404d")
        padding (20, 8)
        vbox:
            yalign .5
            spacing 8
            text res["titulo"] style "rede_forte" size rede_cabe(res["titulo"], 33 if maior else 27, 560, bold=True) id "rede_res_titulo" layout "nobreak"
            textbutton _("Ver o que aconteceu"):
                style "rede_barra_bt"
                text_size (29 if maior else 24)
                id "rede_ver"
                alt (__("Ver o que aconteceu") + ". " + " ".join("%s: %s" % (b, c) for _a, b, c in res["linhas"]) + " " + res["nota"])
                sensitive not aberto
                action rede_abre("lista")


screen rede_fechando(aberto):
    # Passo a passo: a sala já foi cumprida, mas só fecha depois de lida a última fala.
    $ maior = texto_maior_ativo()
    $ res = rede["res"]
    # Só na sala 2 o que fecha é um resultado: o minuto em que cada conta levou uma ficha.
    $ titulo = res["titulo"] if rede["sala"] == 2 and res and not res.get("passada") else __("Tudo feito nesta sala")
    default pronto = False
    timer .5 action SetLocalVariable("pronto", True)
    frame:
        pos (1300, 10)
        xysize (604, 126)
        background Solid("#12404d")
        padding (20, 8)
        vbox:
            yalign .5
            spacing 8
            text titulo style "rede_forte" size rede_cabe(titulo, 33 if maior else 27, 560, bold=True) id "rede_res_titulo" layout "nobreak"
            textbutton _("Continuar"):
                style "rede_barra_bt"
                text_size (29 if maior else 24)
                id "rede_fechar"
                default_focus True
                sensitive not aberto
                action (Return(("fechar",)) if pronto else NullAction())


screen rede_faixa_camada(k, larg):
    # Duas linhas: o que faz e o que não faz. O texto inteiro fica na lista.
    $ c = REDE_CAMADAS[k]
    $ maior = texto_maior_ativo()
    $ nomes = [__("O que faz."), __("O que não faz.")]
    $ frases = [__(c["fc"]) if "fc" in c else rede_frase(c["f"]), __(c["lc"]) if "lc" in c else rede_frase(c["l"])]
    $ col = 322 if maior else 262
    $ tam = min(rede_cabe(f, 34 if maior else 27, larg - col) for f in frases)
    add rede_icone(k) pos (30, 27) xysize (92, 92)
    vbox:
        pos (148, 75)
        yanchor .5
        spacing 0
        text c["n"] style "rede_papel_forte" size (36 if maior else 31)
        for nome, frase in zip(nomes, frases):
            hbox:
                text nome style "rede_papel" bold True size tam min_width col
                text frase style "rede_papel" size tam layout "nobreak"


screen rede_cartao(faixa, aberto):
    # O jogo fica parado enquanto a faixa explica.
    $ tipo, qual = faixa
    $ maior = texto_maior_ativo()
    $ acao = Return(("cartao",))
    # Não fecha com o clique que já vinha: espera um instante.
    default pronto = False
    timer .5 action SetLocalVariable("pronto", True)
    fixed:
        at (rede_ja if rede_parado() or _preferences.transitions == 0 else rede_surge)
        add Solid("#ffc65c") xysize (1920, 5)
        if tipo == "ficha":
            use rede_faixa_camada(qual, 1500)
            vbox:
                xpos 1896
                xanchor 1.0
                yalign .55
                spacing 8
                textbutton _("Continuar"):
                    style "rede_vinho"
                    text_size (31 if maior else 26)
                    xalign 1.0
                    id "rede_cartao_ok"
                    default_focus True
                    sensitive not aberto
                    action (acao if pronto else NullAction())
                textbutton _("Ler tudo"):
                    style "rede_claro"
                    text_size (29 if maior else 23)
                    xalign 1.0
                    id "rede_ler"
                    alt (__("Ler tudo") + ". " + " ".join(__(REDE_CAMADAS[qual][p]) for p in "qfl"))
                    sensitive not aberto
                    action rede_abre("lista")
        else:
            $ linhas = REDE_FIM_SALA[qual]
            $ botao = __("Ir para a sala {n}: {sala}").format(n=qual + 1, sala=__(REDE_SALA[qual + 1]))
            if maior:
                # Em duas linhas o botão estreita, e sobra largura para o texto.
                $ botao = botao.replace(": ", ":\n")
            # Do texto: margem de 30, o botão com 48 de respiro, 24 até a borda e 40 entre os dois.
            $ larg = 1920 - 30 - 40 - 24 - 48 - rede_mede(botao, 31 if maior else 26, bold=True)
            vbox:
                pos (30, 75)
                yanchor .5
                xsize larg
                spacing 4
                $ junto = "\n".join(__(l) for l in linhas)
                text junto style "rede_papel" size rede_cabe(junto, 34 if maior else 27, larg, 126) id "rede_fecha_texto"
            textbutton botao:
                style "rede_vinho"
                text_size (31 if maior else 26)
                xpos 1896
                xanchor 1.0
                yalign .55
                id "rede_cartao_ok"
                default_focus True
                sensitive not aberto
                action (acao if pronto else NullAction())


screen rede_reler(k, aberto):
    # Passo a passo: camada já ligada, para reler; ou com cadeado, para saber o que falta.
    $ falta = rede_falta(k)
    $ maior = texto_maior_ativo()
    add Solid("#fff8e6")
    if falta:
        add Solid("#0f2e2b") pos (30, 27) xysize (92, 92)
        add "images/evolucao/rede/icone_cadeado@2.webp" pos (44, 41)
        vbox:
            pos (148, 73)
            yanchor .5
            spacing 4
            text REDE_CAMADAS[k]["n"] style "rede_papel_forte" size (36 if maior else 31)
            text REDE_FALTA[falta][2] style "rede_papel" size (34 if maior else 27) id "rede_falta"
    else:
        use rede_faixa_camada(k, 1500)
    textbutton _("Fechar"):
        style "rede_vinho"
        text_size (31 if maior else 26)
        align (.988, .5)
        id "rede_aviso_ok"
        sensitive not aberto
        action SetScreenVariable("aviso", None)


# ---------------- lista e menu ----------------

screen rede_aberto(qual, tempo, faixa, fechar):
    $ s = rede
    $ tam = rede_t(26)
    button:
        # Segura os cliques fora da lista ou do menu.
        pos (0, REDE_BARRA)
        xysize (1920, 1080 - REDE_BARRA)
        background Solid("#04121a99")
        action NullAction()
        keyboard_focus False
    if qual == "menu":
        frame:
            id "rede_menu_caixa"
            xpos 1908
            xanchor 1.0
            ypos REDE_BARRA + 8
            background Solid("#0f2e2b")
            padding (18, 18)
            vbox:
                spacing 12
                if tempo:
                    textbutton (_("Velocidade: devagar") if persistent.rede_devagar else _("Velocidade: normal")) style "rede_botao" text_size tam xfill False xminimum 430 action ToggleField(persistent, "rede_devagar")
                textbutton _("Refazer a sala") style "rede_botao" text_size tam xminimum 430 id "rede_refazer" action Return(("refazer",))
                textbutton (_("Passo a passo") if tempo else _("Tempo real")) style "rede_botao" text_size tam xminimum 430 id "rede_trocar" action Return(("trocar",))
                textbutton _("Sair") style "rede_botao" text_size tam xminimum 430 id "rede_sair" action Return(("sair",))
                textbutton _("Voltar ao jogo") style "rede_botao" text_size tam xminimum 430 id "rede_menu_fecha" default_focus True action fechar
    else:
        frame:
            id "rede_painel"
            pos (0, REDE_BARRA)
            xysize (1920, 1080 - REDE_BARRA)
            background Solid("#08222e")
            padding (30, 20, 14, 16)
            viewport:
                id "rede_painel_rola"
                # O foco começa na lista: o leitor lê tudo e as setas rolam. Fechar fica à direita dela.
                default_focus 10
                xsize 1650
                mousewheel True
                draggable True
                pagekeys True
                arrowkeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vscrollbar_keyboard_focus False
                hbox:
                    spacing 40
                    vbox:
                        xsize 700
                        spacing 24
                        use rede_lista
                        use rede_ficha_painel
                    vbox:
                        xsize 874
                        spacing 14
                        if not tempo and s["res"]:
                            use rede_resultado
                            add Solid("#1f5a6b") ysize 2
                        if s["sala"] == 1 and s["rosto_erro"]:
                            text _("O servidor foi copiado. Uma senha se troca; um rosto, não. O jogo devolveu o rosto de treino.") style "rede_texto" bold True size rede_t(23)
                        text _("Camadas") style "rede_forte" size rede_t(26)
                        if s["sala"] == 1 and not s["seg"]:
                            text _("Por enquanto, a porta só pede a senha.") style "rede_texto" size rede_t(23)
                        for k in rede_explicadas(faixa):
                            use rede_explica(k)
                        if s["sala"] == 3 and s["registro"]:
                            add Solid("#1f5a6b") ysize 2
                            use rede_contas_lista
            textbutton _("Fechar"):
                style "rede_vinho"
                text_size tam
                xalign 1.0
                xoffset -14
                id "rede_painel_fecha"
                action fechar
        # Da lista para o Fechar. Sem isto, a primeira seta depois do foco inicial cai no primeiro botão da tela.
        for tecla in ("focus_right", "focus_down"):
            key tecla action Function(renpy.set_focus, "rede_tela", "rede_painel_fecha")


screen rede_explica(k):
    $ c = REDE_CAMADAS[k]
    hbox:
        spacing 14
        frame:
            background Solid("#fff8e6")
            padding (6, 6)
            add rede_icone(k) xysize (40, 40)
        vbox:
            xsize 804
            spacing 2
            text c["n"] style "rede_forte" size rede_t(25)
            text (__(c["q"]) + " {b}" + __("O que faz.") + "{/b} " + __(c["f"]) + " {b}" + __("O que não faz.") + "{/b} " + __(c["l"])) style "rede_texto" size rede_t(23)
            if k in rede["vistos"]:
                text REDE_APRENDEU[k] style "rede_texto" color "#a5e8da" size rede_t(23)
            elif k == rede["seg"]:
                text (_("Agora olhe se alguém passa.") if k == "chave" else _("Agora olhe quem ainda passa. O próximo degrau abre depois disso.")) style "rede_texto" color "#a5e8da" size rede_t(23)


screen rede_contas_lista():
    $ s = rede
    text _("Contas conectadas") style "rede_forte" size rede_t(26)
    for i, (nome, q, _inv, _exp) in enumerate(REDE_CONTAS):
        $ linha = "{b}" + __(nome) + "{/b} " + (__("abriu {q} fichas hoje").format(q=q) if q > 1 else __("abriu 1 ficha hoje"))
        if s["alerta"] and q > 9:
            $ linha += "  {b}{color=#ffe2a0}" + __("Alerta") + "{/color}{/b}"
        if i in s["bloq"] or i in s["conf"]:
            $ linha += "  {b}" + (__("Bloqueada") if i in s["bloq"] else __("Conferida")) + "{/b}"
        text linha style "rede_texto" size rede_t(23)


screen rede_resultado():
    $ res = rede["res"]
    $ tam = rede_t(23)
    vbox:
        spacing 7
        if res.get("passada"):
            $ rodada = __("Rodada passada") + (", " + res["com"] if res.get("com") else "")
            text rodada style "rede_mono" size rede_t(20) id "rede_rodada"
        else:
            text _("O que aconteceu") style "rede_mono" size rede_t(20)
        text res["titulo"] style "rede_forte" size rede_t(26)
        for cor, forte, texto in res["linhas"]:
            text ("{b}{color=" + {"traca": "#ffb3a3", "luz": "#ffe2a0", "gente": "#7fd8bf"}[cor] + "}" + forte + "{/color}{/b} " + texto) style "rede_texto" size tam
        if res["nota"]:
            text res["nota"] style "rede_texto" bold True size tam


# ---------------- passo a passo ----------------

screen rede_toques_tela():
    # Cada peça da arena é um botão, com o nome dela para teclado e leitor.
    $ alvo = rede_alvo()
    for nome, chave, x, y, lx, ly, rotulo, acao in rede_toques():
        button:
            id nome
            style "rede_toque"
            pos (int(x * REDE_ESCALA - lx / 2), int(REDE_BARRA + y * REDE_ESCALA - ly / 2))
            xysize (lx, ly)
            alt rotulo
            default_focus (chave == alvo)
            action acao


# ---------------- fim ----------------

screen rede_fim():
    # Fim sem dúvida: a tela inteira muda.
    $ s = rede
    $ tam = rede_t(27)
    default camadas = False
    add Solid("#ffe2a0")
    viewport:
        id "rede_fim_rola"
        area (150, 30, 1640, 910)
        mousewheel True
        draggable True
        pagekeys True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"
        vscrollbar_thumb Solid("#8c2a17")
        vscrollbar_base_bar Solid("#c9a45a")
        vbox:
            spacing 16
            xsize 1580
            frame:
                background Solid("#8c2a17")
                padding (16, 6)
                text _("Fim do jogo") style "rede_vinho_text" size rede_t(24)
            text _("A saída fechou") style "rede_papel_forte" size 84
            $ placar = __("{q} fichas saíram antes disso, com nome, telefone, CPF e foto.").format(q="{b}%d{/b}" % s["saiu"])
            if s["luz"]:
                $ placar += " " + __("Sua luz fez {q} voltarem para a base.").format(q="{b}%d{/b}" % s["luz"])
            text (placar + " " + __("Nenhuma está saindo agora.")) style "rede_papel" size tam
            text _("Para levar com você") style "rede_papel_forte" size rede_t(28)
            for i, (forte, texto) in enumerate(REDE_LICOES):
                text ("%d. {b}%s{/b} %s" % (i + 1, __(forte), __(texto))) style "rede_papel" size tam
            hbox:
                spacing 20
                box_wrap True
                box_wrap_spacing 14
                for figura, rotulo, nome in (("images/evolucao/rede/icone_registro@2.webp", _("Anotado no notebook"), _("Camadas, não muralha")),
                                             ("images/evolucao/rede/conquista.png", _("Conquista"), _("Saída fechada"))):
                    frame:
                        background Solid("#0f2e2b")
                        padding (20, 14)
                        hbox:
                            spacing 16
                            add figura xysize (72, 72) yalign .5
                            vbox:
                                yalign .5
                                text rotulo style "rede_texto" size rede_t(21)
                                text nome style "rede_forte" size rede_t(27)
            hbox:
                spacing 18
                add Transform(REDE_RETRATOS["r"], xysize=(110, 110))
                vbox:
                    yalign .5
                    text rede_nome("r") style "rede_papel_forte" size tam
                    text _("Vou ligar para os outros quarenta e um. Todo mundo que caiu no cartaz da matrícula.") style "rede_papel" size tam xmaximum 1400
            textbutton (_("Esconder as doze camadas") if camadas else _("Ver as doze camadas, uma por uma")):
                style "rede_vinho"
                text_size rede_t(24)
                id "rede_doze"
                action ToggleLocalVariable("camadas")
            if camadas:
                for k in REDE_ORDEM:
                    $ usou = k == "senha" or any(s["viu"].get(m) for m in ("c_" + k, k + "F", k + "L"))
                    frame:
                        background Solid("#fff8e6")
                        padding (20, 12)
                        xfill True
                        vbox:
                            spacing 4
                            hbox:
                                spacing 12
                                add rede_icone(k) xysize (36, 36) yalign .5
                                text REDE_CAMADAS[k]["n"] style "rede_papel_forte" size rede_t(25) yalign .5
                                text (_("Você usou") if usou else _("Não testou")) style "rede_papel" bold True size rede_t(20) yalign .5
                            text ("{b}" + __("O que faz.") + "{/b} " + __(REDE_CAMADAS[k]["f"])) style "rede_papel" size rede_t(23)
                            text ("{b}" + __("O que não faz.") + "{/b} " + __(REDE_CAMADAS[k]["l"])) style "rede_papel" size rede_t(23)
    hbox:
        xpos 150
        ypos 965
        spacing 18
        textbutton _("Terminar") style "rede_vinho" text_size rede_t(26) id "rede_terminar" default_focus True action Return(("sair",))
        textbutton _("Jogar de novo") style "rede_vinho" text_size rede_t(26) action Return(("modo", s["modo"]))
        textbutton (_("Jogar no passo a passo") if s["modo"] == "tempo" else _("Jogar em tempo real")):
            style "rede_vinho"
            text_size rede_t(26)
            action Return(("modo", "passo" if s["modo"] == "tempo" else "tempo"))


# ---------------- como jogar ----------------

screen rede_escolha():
    # Com o movimento desligado, ou na web, o passo a passo vem primeiro.
    modal True
    zorder 200
    $ tam = rede_t(26)
    $ passo_antes = rede_parado() or renpy.variant("web")
    $ parou = rede is not None and rede["fase"] == "jogo" and (rede["sala"] > 1 or bool(rede["testadas"]))
    add Solid("#04121a99")
    frame:
        style "rede_folha"
        align (.5, .5)
        xsize 1240
        vbox:
            spacing 18
            text _("Como você quer jogar?") style "rede_papel_forte" size rede_t(36)
            text _("{b}Tempo real.{/b} Mova com as setas ou WASD e segure Espaço para atirar luz. Com mouse ou dedo, segure onde quer ir: a seta vai e atira sozinha. Pare em cima de uma camada para ligar. P pausa.") style "rede_papel" size tam
            text _("{b}Passo a passo.{/b} Sem pressa: nada anda antes de você tocar. As salas são as mesmas, e você escolhe as peças na própria arena, com mouse, dedo ou teclado. Dá para trocar no meio.") style "rede_papel" size tam
            text _("São três salas. O que fazer agora fica escrito em cima. O botão Lista, ou a tecla L, para o jogo e mostra o que já foi feito. Não dá para perder.") style "rede_papel" size tam
            if parou:
                textbutton __("Continuar da sala {n}: {sala}").format(n=rede["sala"], sala=__(REDE_SALA[rede["sala"]])):
                    style "rede_vinho"
                    text_size tam
                    id "rede_continuar"
                    action Return("continuar")
            hbox:
                spacing 18
                box_wrap True
                box_wrap_spacing 14
                for modo in (("passo", "tempo") if passo_antes else ("tempo", "passo")):
                    textbutton (_("Jogar em tempo real") if modo == "tempo" else _("Jogar no passo a passo")):
                        style "rede_vinho"
                        text_size tam
                        id "rede_modo_" + modo
                        default_focus (modo == ("passo" if passo_antes else "tempo"))
                        action Return(modo)
                textbutton _("Agora não") style "rede_vinho" text_size tam id "rede_nao" action Return("sair")
