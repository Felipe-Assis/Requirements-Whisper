# Ensaio na corda do Varal: antes da decisão com Dora, o jogador pendura as três impressões de Iara
# num close-up do próprio abrigo, troca a ordem e deixa o vento passar. É só um ensaio: nada é
# gravado no favor, não há pontos nem prazo, e a composição continua sendo a folha "O que aparece hoje".
init python:
    # Recorte do PNG 1536×1024 do abrigo em torno da corda (medida em VARAL_CORDA), ampliado 2×.
    VARAL_ENSAIO_RECORTE = (460, 350, 640, 340)
    VARAL_ENSAIO_ZOOM = 2.0
    VARAL_ENSAIO_FOTO = (240, 160)
    VARAL_ENSAIO_PREGADOR = (22, 54)
    VARAL_ENSAIO_NOMES = {"manha": _("Manhã · a cortina"), "tarde": _("Tarde · a sombra"), "noite": _("Noite · o reflexo")}

    def varal_ensaio_fundo():
        arquivo = "aterro_abrigo_noite" if time_period() == "noite" else "aterro_abrigo_exposicao"
        x, y, w, h = VARAL_ENSAIO_RECORTE
        return Transform(Crop((x, y, w, h), "images/favores/bg/" + arquivo + ".png"),
                         xysize=(int(w * VARAL_ENSAIO_ZOOM), int(h * VARAL_ENSAIO_ZOOM)))

    def varal_ensaio_pregadores():
        """(x, y da corda) de cada pregador no close-up, nas mesmas posições da série na cena."""
        x0, x1, ponta, meio = VARAL_CORDA
        centro = (x0 + x1) / 2.0
        passo = VARAL_FOTO_PASSO / VARAL_ESCALA_BG
        saida = []
        for i in range(3):
            xs = centro + (i - 1) * passo
            t = (xs - centro) / ((x1 - x0) / 2.0)
            ys = meio - (meio - ponta) * t * t
            saida.append((int((xs - VARAL_ENSAIO_RECORTE[0]) * VARAL_ENSAIO_ZOOM),
                          int((ys - VARAL_ENSAIO_RECORTE[1]) * VARAL_ENSAIO_ZOOM)))
        return saida

    def varal_ensaio_pendurar(linha, i, mao):
        """Com uma foto na mão, prende no pregador i (a que estava ali volta ao envelope); sem, retira."""
        linha = list(linha)
        linha[i] = mao
        return tuple(linha)

    def varal_ensaio_leitura(linha):
        presas = tuple(p for p in linha if p)
        if not presas:
            return None
        if len(presas) == 1:
            return _("Sozinha, vira uma foto de janela. Bonita, mas não mostra o dia mudando.")
        if len(presas) == 2:
            return _("Com duas parece que eu quis mostrar um antes e depois. Falta mais um horário pra gente ver o dia passando.")
        if presas == VARAL_PERIODOS:
            return _("Manhã, tarde, noite: dá para ver o dia passando. É isso que eu quero mostrar.")
        if presas == tuple(reversed(VARAL_PERIODOS)):
            return _("Começando pela noite, o dia anda para trás. Curioso, mas quem chega fica procurando o começo.")
        return _("Nessa ordem a luz muda de repente. Quem passa pode achar que eu fotografei três janelas diferentes, em vez de acompanhar a mesma ao longo do dia.")

    def varal_ensaio_movimento():
        return _preferences.transitions != 0 and persistent.vida_movimento

transform varal_ensaio_balanco(atraso=0.0):
    transform_anchor True
    rotate 0
    pause atraso
    ease .35 rotate 7
    ease .45 rotate -5
    ease .4 rotate 3
    ease .5 rotate 0

# Botão discreto sobre a corda enquanto Iara fala em comparar as três; some quando o ensaio abre.
screen varal_ensaio_convite():
    zorder 60
    if not renpy.get_screen("varal_ensaio"):
        textbutton _("Pendurar as três para testar"):
            id "varal_ensaio_abrir"
            style "nb_botao"
            xalign 0.5 ypos 140
            text_size (30 if texto_maior_ativo() else 26)
            action Show("varal_ensaio")

screen varal_ensaio():
    modal True
    zorder 140
    default linha = (None, None, None)
    default mao = None
    default vento = 0
    default soprando = False
    $ tam = 34 if texto_maior_ativo() else 28
    $ tam_botao = 30 if texto_maior_ativo() else 26
    $ pregadores = varal_ensaio_pregadores()
    $ fw, fh = VARAL_ENSAIO_FOTO
    $ pw, ph = VARAL_ENSAIO_PREGADOR
    $ leitura = varal_ensaio_leitura(linha)
    key "game_menu" action Hide("varal_ensaio")

    add Solid("#000000e0")

    # Close-up da corda: o mesmo fundo do abrigo, as mesmas três posições da série na cena.
    fixed:
        xysize (1280, 680)
        xalign 0.5 ypos 40
        add varal_ensaio_fundo()
        for i, (cx, cy) in enumerate(pregadores):
            $ foto = linha[i]
            $ rotulo = (__(VARAL_ENSAIO_NOMES[foto]) if foto else _("Pregador livre"))
            if vento % 2 == 1:
                use varal_ensaio_vaga(i, cx, cy, foto, mao, linha, rotulo, soprando, 1)
            elif vento:
                use varal_ensaio_vaga(i, cx, cy, foto, mao, linha, rotulo, soprando, 2)
            else:
                use varal_ensaio_vaga(i, cx, cy, foto, mao, linha, rotulo, False, 0)
            add Transform(Crop((1200, 195, 175, 420), "images/favores/objetos/varal_linha.png"), xysize=(pw, ph)):
                pos (cx - pw // 2, cy - int(ph * 0.4))
        if soprando:
            text _("Uma rajada atravessa o abrigo. Os pregadores seguram.") style "nb_dica" size tam:
                xalign 0.5 yalign 0.96 outlines [(2, "#000000c0", 0, 0)]

    frame:
        style "nb_painel"
        xfill True ysize 340 yalign 1.0
        padding (32, 24)
        hbox:
            spacing 28
            vbox:
                spacing 8
                xsize 560
                text _("Envelope de Iara") style "nb_secao" size tam
                hbox:
                    spacing 14
                    for p in VARAL_PERIODOS:
                        if p in linha:
                            frame:
                                background Solid("#ffffff10")
                                xysize (172, 156)
                                text _("Na corda") style "nb_dica" size (tam - 6) align (0.5, 0.5)
                        else:
                            button:
                                id "varal_ensaio_envelope_" + p
                                style "nb_botao"
                                padding (6, 6)
                                xysize (172, 156)
                                selected mao == p
                                alt __(VARAL_ENSAIO_NOMES[p])
                                action SetScreenVariable("mao", None if mao == p else p)
                                vbox:
                                    spacing 4
                                    add Transform(varal_foto_caminho(p), xysize=(160, 107))
                                    text (_("Na mão") if mao == p else __(VARAL_ENSAIO_NOMES[p]).split(" · ")[0]) style "nb_botao_text" size (tam - 8)
            vbox:
                spacing 10
                xsize 720
                if leitura:
                    text _("Iara") style "nb_secao" size tam
                    text leitura style "nb_texto" size tam
                elif mao:
                    text _("Toque num pregador para prender a foto.") style "nb_texto" size tam
                else:
                    text _("Escolha uma foto do envelope e toque num pregador da corda.") style "nb_texto" size tam
                if vento and leitura:
                    text _("Com vento, ninguém para para ler etiqueta: a ordem precisa se explicar sozinha.") style "nb_dica" size (tam - 4)
                text _("É um ensaio. A montagem continua sendo combinada com Dora.") style "nb_dica" size (tam - 6)
            vbox:
                spacing 12
                textbutton _("Deixar o vento passar"):
                    id "varal_ensaio_vento"
                    style "nb_botao"
                    text_size tam_botao
                    xfill True
                    sensitive any(linha)
                    action [SetScreenVariable("vento", vento + 1), SetScreenVariable("soprando", True)]
                textbutton _("Recolher as fotos"):
                    id "varal_ensaio_recolher"
                    style "nb_botao"
                    text_size tam_botao
                    xfill True
                    sensitive any(linha)
                    action [SetScreenVariable("linha", (None, None, None)), SetScreenVariable("mao", None), SetScreenVariable("vento", 0), SetScreenVariable("soprando", False)]
                textbutton _("Voltar à conversa"):
                    id "varal_ensaio_voltar"
                    style "nb_botao"
                    text_size tam_botao
                    xfill True
                    action Hide("varal_ensaio")

    if soprando:
        timer 2.2 action SetScreenVariable("soprando", False)

# Uma vaga do varal. `rodada` separa as duas ramificações do vento: cada rajada cria um
# displayable novo, e o balanço recomeça. Com movimento reduzido, a rajada é uma inclinação fixa.
screen varal_ensaio_vaga(i, cx, cy, foto, mao, linha, rotulo, soprando, rodada):
    $ fw, fh = VARAL_ENSAIO_FOTO
    button:
        id "varal_ensaio_vaga_%d" % i
        pos (cx, cy - 3) anchor (0.5, 0.0)
        xysize (fw + 12, fh + 12)
        padding (6, 6)
        background (None if foto else Solid("#ffffff1c"))
        hover_background Solid(gui.accent_color)
        alt rotulo
        sensitive bool(foto or mao)
        action [SetScreenVariable("linha", varal_ensaio_pendurar(linha, i, mao)), SetScreenVariable("mao", None)]
        if rodada and foto and varal_ensaio_movimento():
            at varal_ensaio_balanco(i * 0.12)
        elif soprando and foto:
            at Transform(rotate=(4 if i % 2 == 0 else -3), transform_anchor=True)
        if foto:
            add Transform(varal_foto_caminho(foto), xysize=(fw, fh))
        else:
            text (_("Prender aqui") if mao else "") style "nb_dica" align (0.5, 0.5)
