# rede_telas.rpy
# -------------------------------
# "FECHE A SAÍDA": escolha do modo, painel, cartões, passo a passo e fim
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
# Botão claro com contorno: ação de menos peso ou camada desligada.
style rede_vazio is rede_botao:
    background Frame(Solid("#ffe2a0"), 0, 0)
style rede_vazio_text is rede_botao_text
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

transform rede_surge:
    alpha 0.0
    linear .15 alpha 1.0
transform rede_ja:
    alpha 1.0


screen rede_tela():
    modal True
    zorder 200
    $ s = rede
    $ maior = texto_maior_ativo()
    add Solid("#08222e")
    if s["fase"] == "fim":
        use rede_fim
    else:
        $ tempo = s["modo"] == "tempo"
        $ larg = (1248 if maior else 1456) if tempo else 896
        $ alt = larg * 9 // 16
        use rede_topo(tempo)
        add REDE_ARENAS[larg][0] pos (0, 72)
        if tempo:
            use rede_voz(0, 72 + alt, larg, 1008 - alt)
            frame:
                pos (larg, 72)
                xysize (1920 - larg, 1008)
                background Solid("#08222e")
                padding (22, 14, 18, 8)
                vbox:
                    spacing 14
                    use rede_lista
                    use rede_ficha_painel(False)
        else:
            use rede_voz(0, 72 + alt, larg, 255)
            frame:
                pos (0, 72 + alt + 255)
                xysize (larg, 1008 - alt - 255)
                background Solid("#08222e")
                padding (22, 10)
                use rede_ficha_painel(True)
            use rede_passos(larg)
        if s["cartao"]:
            use rede_cartao(larg if tempo else 1920, tempo)
        # Por último: recebe teclado e mouse antes dos botões.
        if tempo:
            add REDE_ARENAS[larg][1] pos (0, 72)


screen rede_topo(tempo):
    $ s = rede
    $ tam = rede_t(24)
    # No tempo real são cinco botões: só o contador cresce com o texto maior.
    $ bot = 24 if tempo else tam
    frame:
        xysize (1920, 72)
        background Solid("#0f2e2b")
        padding (22, 0)
        hbox:
            yalign 0.5
            spacing 34
            text __("Sala {n} de 3: {sala}").format(n=s["sala"], sala=__(REDE_SALA[s["sala"]])) style "rede_forte" size tam yalign 0.5
            text __("Fichas que saíram: {b}{n}{/b}").replace("{n}", str(s["saiu"])) style "rede_texto" size tam yalign 0.5 id "rede_saiu"
        hbox:
            xalign 1.0
            yalign 0.5
            spacing 12
            if tempo:
                textbutton (_("Continuar") if RedeMundo.pausa else _("Pausar")):
                    style "rede_botao"
                    text_size bot
                    id "rede_pausar"
                    sensitive not s["cartao"] and not s["fim"]
                    action Function(rede_pausa, not RedeMundo.pausa)
                textbutton (_("Velocidade: devagar") if persistent.rede_devagar else _("Velocidade: normal")):
                    style "rede_botao"
                    text_size bot
                    sensitive not s["cartao"]
                    action ToggleField(persistent, "rede_devagar")
            else:
                textbutton _("Voltar um passo"):
                    style "rede_botao"
                    text_size bot
                    sensitive bool(s["hist"]) and not s["cartao"]
                    action Return(("voltar",))
            textbutton _("Refazer a sala"):
                style "rede_botao"
                text_size bot
                sensitive not s["cartao"] and not s["fim"]
                action Return(("refazer",))
            textbutton (_("Passo a passo") if tempo else _("Tempo real")):
                style "rede_botao"
                text_size bot
                id "rede_trocar"
                sensitive not s["cartao"] and not s["fim"]
                action Return(("trocar",))
            textbutton _("Sair"):
                style "rede_botao"
                text_size bot
                id "rede_sair"
                sensitive not s["cartao"] and not s["fim"]
                action Return(("sair",))


screen rede_lista():
    # A lista marca sozinha; o estado vem escrito, não só na cor.
    vbox:
        spacing 7
        text _("Para fechar esta sala") style "rede_forte" size rede_t(24)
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
                    $ linha += " {b}{color=#ffe2a0}" + __("{a} de 3").format(a=conta) + "{/color}{/b}"
                text linha style "rede_texto" size rede_t(23)
        null height 2
        add Solid("#1f5a6b", ysize=2)
        text __(rede_agora()).replace("e-mail", "e\u2011mail") style "rede_texto" bold True size rede_t(23) id "rede_agora"


screen rede_ficha_painel(duas):
    $ cores = {"base": "#5fe0c8", "copiada": "#ff6b7f", "vazou": "#ff6b7f", "voltou": "#ffe2a0", "protegida": "#ffe2a0"}
    vbox:
        spacing 6
        hbox:
            spacing 12
            text _("Cadastros") style "rede_forte" size rede_t(23)
            text _("nomes inventados") style "rede_mono" yalign .7
        vpgrid:
            cols (2 if duas else 1)
            spacing 6
            for nome, mat, estado in rede_cadastros():
                frame:
                    xysize ((420 if duas else 424 if not texto_maior_ativo() else 630), rede_t(56))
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
        # No passo a passo a lista é baixa: um registro em duas linhas sairia da tela.
        text ("> " + rede_log()) style "rede_mono" color "#a5e8da" size rede_t(17 if duas else 19) substitute False


screen rede_voz(px, py, lx, ly):
    $ quem, fala = rede["dito"]
    frame:
        pos (px, py)
        xysize (lx, ly)
        background Solid("#0b2a30")
        padding (20, 14)
        hbox:
            spacing 20
            fixed:
                xysize (142, 142)
                add Solid("#0c2b38")
                add Transform(REDE_RETRATOS[quem], xysize=(142, 142))
            vbox:
                spacing 4
                text rede_nome(quem) style "rede_forte" size rede_t(24)
                text fala style "rede_texto" size rede_t(26 if lx > 1000 else 23) xmaximum lx - 210 id "rede_fala"


screen rede_camada_texto(k):
    # O que é, o que faz e o que não faz.
    $ c = REDE_CAMADAS[k]
    $ tam = rede_t(25)
    hbox:
        spacing 14
        add rede_icone(k) xysize (48, 48) yalign .5
        text c["n"] style "rede_papel_forte" size rede_t(32) yalign .5
    text c["q"] style "rede_papel" size tam
    text ("{b}" + __("O que faz.") + "{/b} " + __(c["f"])) style "rede_papel" size tam
    text ("{b}" + __("O que não faz.") + "{/b} " + __(c["l"])) style "rede_papel" size tam


screen rede_cartao(larg, embaixo):
    # O jogo para enquanto o cartão está aberto.
    $ tipo, qual = rede["cartao"]
    $ tam = rede_t(25)
    # Não fecha com o clique que já vinha: espera um instante.
    default pronto = False
    timer .5 action SetLocalVariable("pronto", True)
    button:
        # Segura os cliques fora do cartão.
        pos (0, 72)
        xysize (larg, 1008)
        background Solid("#04121a99")
        action NullAction()
        keyboard_focus False
    frame:
        style "rede_folha"
        at (rede_ja if rede_parado() or _preferences.transitions == 0 else rede_surge)
        xpos larg // 2
        xanchor .5
        ypos (72 + larg * 9 // 16 - 10 if embaixo else 1040)
        yanchor 1.0
        xsize min(1000, larg - 60)
        vbox:
            spacing 12
            if tipo == "ficha":
                use rede_camada_texto(qual)
                if qual in REDE_DEGRAUS:
                    text (_("Agora olhe se alguém passa.") if qual == "chave" else _("Agora olhe quem ainda passa. O próximo degrau abre depois disso.")):
                        style "rede_papel"
                        bold True
                        size tam
            elif qual == 1:
                text _("A porta segurou") style "rede_papel_forte" size rede_t(34)
                text _("Cada segundo passo parou alguém. Só um parou os cinco.") style "rede_papel" size tam
                text _("{b}Mas quatro já tinham entrado antes.{/b} Porta boa não tira quem está dentro.") style "rede_papel" size tam
            else:
                text _("Quem estava dentro saiu") style "rede_papel_forte" size rede_t(34)
                text _("Só que ainda tem ficha saindo. Antes de a porta fechar, alguém cadastrou o próprio aparelho em contas da secretaria.") style "rede_papel" size tam
                text _("{b}Para a rede, parecem pessoas da casa.{/b} Falta descobrir quais.") style "rede_papel" size tam
            textbutton (_("Continuar") if tipo == "ficha" else __("Ir para a sala {n}: {sala}").format(n=qual + 1, sala=__(REDE_SALA[qual + 1]))):
                style "rede_vinho"
                text_size rede_t(26)
                id "rede_cartao_ok"
                default_focus True
                action (Return(("cartao",)) if pronto else NullAction())


# ---------------- passo a passo ----------------

screen rede_passos(px):
    $ s = rede
    $ tam = rede_t(23)
    $ lx = 1920 - px
    frame:
        pos (px, 72)
        xysize (lx, 1008)
        background Solid("#08222e")
        padding (26, 14, 10, 10)
        viewport:
            id "rede_passos_rola"
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vbox:
                spacing 12
                xsize lx - 70
                use rede_lista
                add Solid("#1f5a6b", ysize=2)
                if s["sala"] == 1:
                    text _("Segundo passo da porta") style "rede_forte" size tam
                    for k in REDE_DEGRAUS:
                        $ falta = rede_falta(k)
                        hbox:
                            spacing 16
                            use rede_camada_botao(k, falta, 400 if texto_maior_ativo() else 330)
                            text (REDE_FALTA[falta][2] if falta else REDE_APRENDEU[k] if k in s["vistos"] else _("Liberado. Ligue e deixe um grupo tentar.")):
                                style "rede_texto"
                                size rede_t(20)
                                xmaximum lx - (500 if texto_maior_ativo() else 430)
                                yalign .5
                    if s["seg"] and s["seg"] not in s["vistos"]:
                        # Depois do grupo, o resumo já está ao lado do botão.
                        use rede_explica(s["seg"])
                    elif not s["seg"]:
                        text _("Por enquanto, a porta só pede a senha.") style "rede_texto" size tam
                    hbox:
                        spacing 14
                        box_wrap True
                        box_wrap_spacing 10
                        textbutton _("Deixar um grupo tentar") style "rede_botao" text_size tam id "rede_grupo" action Return(("grupo",))
                        if s["espera_cel"]:
                            textbutton _("Usar a chave reserva para quem perdeu o celular") style "rede_botao" text_size tam id "rede_celular" action Return(("celular",))
                    if s["limpa"] and s["rosto"] != "aparelho":
                        text _("Onde guardar o rosto de treino?") style "rede_forte" size tam
                        hbox:
                            spacing 14
                            box_wrap True
                            box_wrap_spacing 10
                            textbutton _("No aparelho da pessoa") style "rede_botao" text_size tam id "rede_rosto_ap" action Return(("rosto", "aparelho"))
                            textbutton _("No servidor da universidade") style "rede_botao" text_size tam id "rede_rosto_sv" action Return(("rosto", "servidor"))
                        if s["rosto_erro"]:
                            text _("O servidor foi copiado. Uma senha se troca; um rosto, não. O jogo devolveu o rosto de treino.") style "rede_texto" size tam
                elif s["sala"] == 2:
                    text _("Camadas") style "rede_forte" size tam
                    hbox:
                        spacing 14
                        box_wrap True
                        box_wrap_spacing 10
                        for k in ("troca", "papeis", "sessao"):
                            use rede_camada_botao(k, None, None)
                    for k in ("troca", "papeis", "sessao"):
                        if s[k]:
                            use rede_explica(k)
                    textbutton _("Passar um minuto") style "rede_botao" text_size tam id "rede_minuto" action Return(("minuto",))
                else:
                    text _("Camadas") style "rede_forte" size tam
                    hbox:
                        spacing 14
                        box_wrap True
                        box_wrap_spacing 10
                        for k, _x, _y in rede_camadas_da_sala():
                            use rede_camada_botao(k, rede_falta(k), None)
                    if rede_falta("alerta"):
                        text REDE_FALTA["registro"][2] style "rede_texto" size rede_t(20)
                    for k in ("registro", "alerta", "backup"):
                        if s[k]:
                            use rede_explica(k)
                    text _("Contas conectadas") style "rede_forte" size tam
                    for i, (nome, q, _inv, _exp) in enumerate(REDE_CONTAS):
                        hbox:
                            spacing 14
                            $ linha = "{b}" + __(nome) + "{/b} " + ((__("abriu {q} fichas hoje").format(q=q) if q > 1 else __("abriu 1 ficha hoje")) if s["registro"] else __("sem registro"))
                            if s["registro"] and s["alerta"] and q > 9:
                                $ linha += "  {b}{color=#ffe2a0}" + __("Alerta") + "{/color}{/b}"
                            if i in s["bloq"] or i in s["conf"]:
                                text (_("Bloqueada") if i in s["bloq"] else _("Conferida")) style "rede_forte" size tam xsize rede_t(150) yalign .5
                            else:
                                textbutton _("Conferir"):
                                    style "rede_botao"
                                    text_size tam
                                    xsize rede_t(150)
                                    id "rede_conta_%d" % i
                                    alt __("Conferir {conta}").format(conta=__(nome))
                                    sensitive s["registro"]
                                    action Return(("conta", i))
                            text linha style "rede_texto" size tam yalign .5
                if s["sala"] < 3 or s["res"]:
                    add Solid("#1f5a6b", ysize=2)
                    use rede_resultado


screen rede_camada_botao(k, falta, larg):
    # O estado vai escrito no botão: "Ligado", cadeado ou nada.
    $ ligada = rede_ligada(k)
    button:
        style ("rede_botao" if not falta else "rede_vazio")
        if larg:
            xsize larg
        id "rede_ligar_" + k
        background Solid("#04121a" if falta else "#ffe2a0" if ligada else "#12404d")
        hover_background Solid("#ffffff")
        insensitive_background Solid("#04121a" if falta else "#29524c")
        sensitive not falta and not (ligada and k not in REDE_DEGRAUS)
        action Return(("ligar", k))
        hbox:
            spacing 10
            if falta:
                add "images/evolucao/rede/icone_cadeado@2.webp" xysize (rede_t(30), rede_t(30)) yalign .5
            $ nome = __(REDE_CAMADAS[k]["n"]).replace("-", "\u2011")
            text ((__("Ligado: ") + nome) if ligada else nome):
                style "rede_botao_text"
                size rede_t(22)
                color ("#3b2412" if ligada and k in REDE_DEGRAUS else "#eafaf6")
                hover_color "#3b2412"
                insensitive_color "#eafaf6"


screen rede_explica(k):
    $ c = REDE_CAMADAS[k]
    text ("{b}{color=#ffe2a0}" + __(c["n"]) + ".{/color}{/b} " + " ".join(__(c[p]) for p in "qfl")) style "rede_texto" size rede_t(21)


screen rede_resultado():
    $ res = rede["res"]
    $ tam = rede_t(22)
    vbox:
        spacing 7
        text (res["titulo"] if res else _("O que aconteceu")) style "rede_forte" size rede_t(24) id "rede_res_titulo"
        if not res:
            text _("Nada ainda.") style "rede_texto" size tam
        else:
            for cor, forte, texto in res["linhas"]:
                text ("{b}{color=" + {"traca": "#ffb3a3", "luz": "#ffe2a0", "gente": "#7fd8bf"}[cor] + "}" + forte + "{/color}{/b} " + texto) style "rede_texto" size tam
            if res["nota"]:
                text res["nota"] style "rede_texto" bold True size tam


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
            text _("{b}Passo a passo.{/b} Sem pressa e sem movimento. Mesmas salas, só com botões. Dá para trocar no meio.") style "rede_papel" size tam
            text _("São três salas. A lista ao lado marca sozinha o que já foi feito. Não dá para perder.") style "rede_papel" size tam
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
