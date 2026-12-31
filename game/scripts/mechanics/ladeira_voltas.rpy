# O quadro é o mesmo da tira. Os riscos novos ficam no chão, a leitura e a vez na folha.
init python:
    LADEIRA_JOGADAS = {
        "conta": (1, _("Como você vai contar os três pares de pulo e palma?"),
                  (("tampas", _("A cada palma eu viro uma tampinha. Pode ser?")), ("bolas", _("E se a gente fizer três bolinhas? Eu risco uma por vez.")))),
        "gol": (2, _("Metade da tampa ficou de fora. Vale o terceiro ponto?"),
                (("toca", _("Pra mim, se encostou já é gol. Pode deixar esse risco aí.")), ("inteira", _("Pra mim só vale se a tampa entrar inteira. Me empresta o giz?")))),
        "placar": (2, _("Quando a bola cair, o que fica no placar?"),
                   (("pontos", _("Deixa os pontos aí! A bola caiu, mas esses vocês já fizeram.")), ("seguidas", _("E se contar as seguidas à parte? Aí só elas voltam a zero.")))),
        "pista": (3, _("As duas tampas querem passar pela mesma casa. Como evitar a batida?"),
                  (("recuo", _("Eu encosto a minha aqui do lado. Dá pra tu passar agora?")), ("dupla", _("Me empresta o giz? Vou fazer outra pista pra gente passar junto.")))),
        "pombo": (3, _("A gota caiu dentro da linha de giz, perto do bico. Como o jogo sabe que acertou?"),
                  (("tirar", _("Quem fez o jogo que mandou, ó: pombo molhou, pombo sumiu!")), ("perto", _("Viu a caixa em volta dele? Se a gota cai ali dentro, já vale!")))),
        "troca": (4, _("A menina leu TROCA e pegou a sua tampa. O que vai ficar escrito na estrela?"),
                  (("peças", _("Eu gostei do jeito que ela fez! Vamos trocar as tampinhas mesmo?")), ("lugares", _("Vamos trocar de lugar? Eu levanto primeiro pra ela sentar aqui.")))),
    }

    def ladeira_jogada(tipo, escolha, passo):
        if tipo != "pulo":
            return LADEIRA_JOGADAS[tipo]
        if not escolha:
            regra = __("Pula uma vez e bate três palmas. Palmas dadas: {n}.").format(n=max(0, passo - 1))
            acao = _("Pular") if passo == 0 else _("Bater palma")
        else:
            regra = __("Repete três vezes: pula, bate uma palma e marca. Pares feitos: {n}.").format(n=passo // 3)
            marca = _("Virar uma tampinha") if escolha == "tampas" else _("Riscar uma bolinha")
            acao = (_("Pular"), _("Bater palma"), marca)[passo % 3]
        return 1, regra, (("seguir", acao),)

screen ladeira_chao(tipo, escolha=None, passo=0):
    modal True
    zorder 120
    $ volta, regra, opcoes = ladeira_jogada(tipo, escolha, passo)
    $ t = 42 if texto_maior_ativo() else 35
    add robo_fundo("largo")
    fixed:
        pos (48, 44)
        xysize (1081, 886)
        fixed:
            at Transform(zoom=1.15)
            xysize (940, 770)
            add robo_img("robo_largo") xysize (940, 770)
            if ladeira_luz() == "_dourada":
                add Solid("#ff9b3033")
            if volta == 1:
                $ marcadas = passo // 3 if escolha else max(0, passo - 1)
                for i in range(3):
                    $ x = 275 + 130 * i
                    if escolha == "bolas":
                        add "images/evolucao/robo/volta_bola.svg" pos (x-46, 339)
                    else:
                        add robo_img("robo_tampa") xysize (96, 96) pos (x-48, 337)
                    if i < marcadas:
                        if escolha == "bolas":
                            add Transform(Solid("#213869"), xysize=(11, 108), rotate=40, anchor=(0.5, 0.5)) pos (x, 385)
                        else:
                            text str(i + 1) pos (x, 385) anchor (0.5, 0.5) size 52 bold True color ROBO_TINTA
                if tipo == "pulo":
                    $ feito = passo % 3 if escolha else min(1, passo)
                    if escolha:
                        frame:
                            background robo_cartolina(0, False)
                            pos (115, 100)
                            xysize (660, 94)
                            text _("3 VEZES") id "ld_vezes" align (0.5, 0.5) color ROBO_TINTA bold True size 36
                    $ palma = _("BATE PALMA") if escolha else _("BATE PALMA ×3")
                    for i, gesto in enumerate((_("PULA"), palma)):
                        frame:
                            background robo_cartolina(i, feito == i)
                            pos (115 + 295*i, 200)
                            xysize (285 if i == 0 else 365, 110)
                            text __(gesto) id ("ld_gesto_%s" % i) align (0.5, 0.5) color ROBO_TINTA bold True size 34
            elif volta == 2:
                add "images/evolucao/robo/volta_gol.svg" pos (181, 94)
                add robo_img("robo_tampa") xysize (112, 112) pos (349, 264)
                frame:
                    background robo_cartolina(1, False)
                    pos (240, 505)
                    xysize (450, 138)
                    $ placar = __("2 ou 3?") if tipo == "gol" else ("3" if escolha == "toca" else "2")
                    text __("Pontos: {n}").format(n=placar) align (0.5, 0.5) size 48 bold True color ROBO_TINTA
            elif tipo == "pista":
                add "images/evolucao/robo/volta_pista.svg" pos (145, 115)
                for i, xy in enumerate(((275, 385), (405, 255))):
                    add robo_img("robo_tampa") xysize (96, 96) anchor (0.5, 0.5) pos xy
                    text str(i+1) anchor (0.5, 0.5) pos xy size 50 bold True color ROBO_TINTA
            elif tipo == "pombo":
                add robo_img("robo_tampa") xysize (198, 198) pos (268, 221)
                add "images/evolucao/robo/volta_pombo.svg" pos (210, 145)
            else:
                add "images/evolucao/robo/volta_estrela.svg" pos (145, 89)
                text _("TROCA") pos (405, 328) anchor (0.5, 0.5) size 56 bold True color ROBO_TINTA
                for x in (225, 485):
                    add robo_img("robo_tampa") xysize (100, 100) pos (x, 535)
    frame:
        background robo_folha()
        pos (1160, 44)
        xysize (710, 886)
        padding (40, 34)
        vbox:
            xsize 630
            spacing (18 if texto_maior_ativo() else 24)
            hbox:
                spacing 10
                for pessoa in ("yasmin", "samuel", "aline"):
                    fixed:
                        xysize (100, 100)
                        add Solid("#526c70")
                        add Transform(JL_RETRATOS[pessoa], xysize=(100, 100))
                text _("Sua vez") size (t + 4) color "#854015" bold True yalign 0.5 xoffset 22
            text __(LADEIRA_TITULOS[volta]) size (t + 10) bold True color ROBO_TINTA
            text __(regra) size t color ROBO_TINTA
            for i, (valor, frase) in enumerate(opcoes):
                use robo_botao_acao(__(frase), Return(valor), "ld_" + valor, t, 630, foco=i==0, voz=__(regra) + " " + __(frase))
    # O aviso de jogo salvo ocupa a ponta direita desta linha.
    fixed:
        pos (1160, 946)
        xysize (460, 100)
        use robo_botao_acao(_("Parar por agora"), Return("parar"), "ld_parar", t, 460, principal=False, foco=False)
    key "K_s" action ShowMenu("save")
