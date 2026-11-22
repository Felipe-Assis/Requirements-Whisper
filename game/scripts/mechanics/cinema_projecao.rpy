# O enquadramento 3:2 é coberto em 1920x1080: escala 1,25 e corte vertical de 100 px.
# A área interna mantém barras laterais; nenhum quadro é esticado para a tela larga.
image bg favor_cine_sala_projecao = bg_cobrir("images/favores/bg/cine_sala_projecao.png")
image bg favor_cine_sala_acesa_publico = bg_cobrir("images/favores/bg/cine_sala_acesa_publico.png")
image bg favor_cine_sala_projecao_publico = bg_cobrir("images/favores/bg/cine_sala_projecao_publico.png")
image bg favor_cine_sala_escura_publico = bg_cobrir("images/favores/bg/cine_sala_escura_publico.png")
image bg cafe_esquina_chuva_noite = bg_cobrir("images/bg/cafe_esquina_chuva_noite.png")

init python:
    CINEMA_FILMES = {
        "mare_estrelas": (_("Maré de Estrelas"), (
            ("mare_estrelas_01_nave", _("Uma nave atravessa o silêncio")),
            ("mare_estrelas_02_observatorio", _("Sinais no observatório")),
            ("mare_estrelas_03_aurora", _("A aurora responde · fim")))),
        "ponte_nuvens": (_("A Ponte das Nuvens"), (
            ("ponte_nuvens_01", _("A mensageira cruza a passarela suspensa")),
            ("ponte_nuvens_02", _("O guardião vegetal abre passagem")),
            ("ponte_nuvens_03", _("A cidade-jardim aparece na neblina · fim")))),
        "cidade_orbital": (_("Cidade Orbital"), (
            ("cidade_orbital_01", _("A técnica localiza a falha no anel")),
            ("cidade_orbital_02", _("O drone recompõe a irrigação do jardim")),
            ("cidade_orbital_03", _("Horas depois, o jardim recuperado acompanha as luzes da cidade · fim")))),
    }

label cinema_sessao(filme):
    $ renpy.dynamic("rw_audio_projection")
    $ renpy.dynamic("cinema_titulo", "cinema_quadros", "cinema_arquivo", "cinema_legenda")
    $ cinema_titulo, cinema_quadros = CINEMA_FILMES[filme]
    menu (tipo="conversa"):
        "Assistir a [cinema_titulo]":
            pass
        "Deixar esta sessão para outro momento":
            return False
    # Nenhum tempo ou prêmio é concedido aqui: o dispatcher cobra a etapa uma vez.
    $ rw_audio_projection = True
    show bg favor_cine_sala_projecao_publico
    $ localidades_conteudo_limpar()
    python:
        for cinema_arquivo, cinema_legenda in cinema_quadros:
            if not renpy.loadable("images/favores/cinema/" + cinema_arquivo + ".png"):
                raise Exception("Quadro de cinema ausente: " + cinema_arquivo)
    while cinema_quadros:
        $ cinema_arquivo, cinema_legenda = cinema_quadros[0]
        call screen cinema_quadro("images/favores/cinema/" + cinema_arquivo + ".png", cinema_legenda, abertura=True, fit=cinema_janela_fit())
        if not _return:
            $ rw_audio_projection = False
            show bg favor_cine_sala_acesa_publico
            $ rw_audio_tick()
            return False
        $ cinema_quadros = cinema_quadros[1:]
    $ rw_audio_projection = False
    show bg favor_cine_sala_acesa_publico
    $ rw_audio_tick()
    $ favor_escolher("cineclube", filme + "_assistido", True)
    return True

init python:
    # A mesma matriz vale para o quadro e para o preto das faixas: o preto dos dois
    # fica igual (cerca de 13 de 255) e a imagem deixa de parecer um painel aceso.
    # Saturação e contraste um pouco menores tiram o brilho de tela de celular dos
    # filmes noturnos; o tom quente imita a lâmpada. Curta e filmes usam a mesma.
    CINEMA_COR = SaturationMatrix(0.88) * ContrastMatrix(0.90) * TintMatrix("#fff6ec")

    # Cor da luz que a tela joga na sala, por quadro. Gerada por tools/arte/cinema_fx.py.
    CINEMA_LUZ = {
        "mare_estrelas_01_nave": "#48a8d0",
        "mare_estrelas_02_observatorio": "#826faa",
        "mare_estrelas_03_aurora": "#528cc7",
        "ponte_nuvens_01": "#5599c3",
        "ponte_nuvens_02": "#6badad",
        "ponte_nuvens_03": "#6aa9ae",
        "cidade_orbital_01": "#a47476",
        "cidade_orbital_02": "#a07985",
        "cidade_orbital_03": "#9f807a",
        "cine_quadro_portao": "#ae906a",
        "cine_quadro_toalha": "#c28e57",
        "cine_quadro_frutas": "#b09969",
        "cine_quadro_onibus": "#a29a76",
    }

    def cinema_luz(arquivo):
        nome = arquivo.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        return CINEMA_LUZ.get(nome, "#b8a890")

transform cinema_cor:
    matrixcolor CINEMA_COR

transform cinema_halo(cor):
    matrixcolor TintMatrix(cor)
    alpha 0.30
    blend "add"

# A caixa fica sobre a tela pintada de cine_sala_* (x 556-1572, y 121-556). A capa
# preta passa 10 px da caixa, com rampa nos 6 px de fora: cobre o filete claro da
# tela pintada e tira a quina de monitor. O quadro continua 1010 x 435, sem esticar.
screen cinema_quadro(arquivo, legenda, abertura=False, fit="contain"):
    modal True
    zorder 110
    $ maior = persistent.texto_maior
    $ pequeno = renpy.variant("small")
    # As teclas vêm antes dos botões: o botão focado recebe o Enter primeiro.
    key "K_RETURN" action Return(True)
    key "K_SPACE" action Return(True)
    key "K_ESCAPE" action Return(False if abertura else True)
    add "images/favores/cinema/fx/cinema_fx_halo.png":
        xpos 215
        ypos -14
        xysize (1700, 900)
        at cinema_halo(cinema_luz(arquivo))
    add AlphaMask(Solid("#000", xysize=(1030, 455)), "images/favores/cinema/fx/cinema_fx_borda.png"):
        xpos 550
        ypos 112
        at cinema_cor
    fixed:
        xpos 560
        ypos 122
        xysize (1010, 435)
        add Solid("#000") at cinema_cor
        if fit == "cover":
            add cinema_quadro_cheio(arquivo) at cinema_cor
        else:
            add Transform(arquivo, fit="contain", xysize=(1010, 435)) xalign 0.5 yalign 0.5 at cinema_cor
    frame:
        xalign 0.5
        yalign 0.88
        xmaximum (1800 if pequeno else 1400)
        padding (28, 20)
        vbox:
            spacing 15
            text legenda size (tamanho_texto_maior(gui.text_size, 42) if maior else gui.text_size)
            hbox:
                spacing (48 if pequeno else 36)
                box_wrap True
                box_wrap_spacing 15
                textbutton _("Próximo quadro"):
                    id "cinema_proximo"
                    action Return(True)
                    default_focus True
                    yminimum (88 if pequeno else 0)
                    text_size (tamanho_texto_maior(gui.interface_text_size, 40) if maior else gui.interface_text_size)
                if abertura:
                    textbutton _("Encerrar exibição"):
                        id "cinema_encerrar"
                        action Return(False)
                        yminimum (88 if pequeno else 0)
                        text_size (tamanho_texto_maior(gui.interface_text_size, 40) if maior else gui.interface_text_size)

label cinema_abertura:
    $ renpy.dynamic("rw_audio_projection")
    $ renpy.hide("celina")
    # A conferência da janela volta a este menu; quem não a escolhe segue como antes.
label cinema_abertura_escolha:
    menu (tipo="conversa"):
        "Assistir a Maré de Estrelas":
            pass
        "Ver com Celina como a cópia cabe na tela":
            call cinema_janela_conferir
            jump cinema_abertura_escolha
        "Continuar só com a visita à cabine":
            return False
    $ rw_audio_projection = True
    show bg favor_cine_sala_projecao
    call screen cinema_quadro("images/favores/cinema/mare_estrelas_01_nave.png", _("Maré de Estrelas · uma nave atravessa o silêncio"), abertura=True, fit=cinema_janela_fit())
    if not _return:
        $ rw_audio_projection = False
        show bg favor_cine_sala_acesa
        $ rw_audio_tick()
        return False
    call screen cinema_quadro("images/favores/cinema/mare_estrelas_02_observatorio.png", _("Maré de Estrelas · sinais no observatório"), abertura=True, fit=cinema_janela_fit())
    if not _return:
        $ rw_audio_projection = False
        show bg favor_cine_sala_acesa
        $ rw_audio_tick()
        return False
    call screen cinema_quadro("images/favores/cinema/mare_estrelas_03_aurora.png", _("Maré de Estrelas · a aurora responde · fim da apresentação"), abertura=True, fit=cinema_janela_fit())
    $ rw_audio_projection = False
    show bg favor_cine_sala_acesa
    $ rw_audio_tick()
    return _return

label cinema_curta(publico=False):
    $ renpy.dynamic("rw_audio_projection")
    $ renpy.hide("celina")
    $ rw_audio_projection = True
    $ renpy.show("bg favor_cine_sala_projecao" + ("_publico" if publico else ""))
    call screen cinema_quadro("images/favores/artefatos/cine_quadro_portao.png", _("Quando a rua acorda · o portão se levanta"))
    call screen cinema_quadro("images/favores/artefatos/cine_quadro_toalha.png", _("Mãos estendem uma toalha"))
    call screen cinema_quadro("images/favores/artefatos/cine_quadro_frutas.png", _("A banca de frutas começa o dia"))
    call screen cinema_quadro("images/favores/artefatos/cine_quadro_onibus.png", _("O ônibus vira a esquina · fim da cópia de 12 minutos · montagem de Rita"))
    $ rw_audio_projection = False
    $ renpy.show("bg favor_cine_sala_escura" + ("_publico" if publico else ""))
    $ rw_audio_tick()
    "{i}A tela escurece. A cópia recebida termina aqui.{/i}"
    $ renpy.show("bg favor_cine_sala_acesa" + ("_publico" if publico else ""))
    return

# CIN-2 · janela da projeção. A tela do cineclube (1010 x 435) é mais larga que as
# cópias (1672 x 941). "Preencher" amplia para 1010 x 569 e corta 110 px nativos em
# cima e embaixo. A escolha só vale para Maré e os filmes alternativos: a curta de
# Rita nunca recebe fit e fica sempre inteira, como ela montou e autorizou.
init python:
    CINEMA_JANELA_QUADROS = tuple(a for a, legenda in CINEMA_FILMES["mare_estrelas"][1])

    # Falas escritas olhando o recorte real de cada quadro: (inteira, cheia).
    CINEMA_JANELA_FALAS = {
        "mare_estrelas_01_nave": (
            _("Assim a vela cabe inteira. A faixa escura fica, mas nada da cópia sai."),
            _("Lá do fundo fica enorme. Só que a ponta da vela sai da tela.")),
        "mare_estrelas_02_observatorio": (
            _("A cruz no alto da cúpula aparece inteira, e as botas ficam no chão."),
            _("Ela fica mais perto. A cruz da cúpula perde a ponta e o chão quase some.")),
        "mare_estrelas_03_aurora": (
            _("O mapa de estrelas aparece com a borda de baixo inteira."),
            _("A aurora enche a tela. Sai a borda de baixo do mapa e um pedaço do céu.")),
    }

    def cinema_janela_fit():
        # Sem a chave (saves antigos ou visita não feita), a cópia continua inteira.
        return "cover" if favor_historia_valor("cineclube", "janela") == "cheia" else "contain"

    def cinema_quadro_cheio(arquivo):
        return Transform(arquivo, crop=(0, 110, 1672, 721), xysize=(1010, 435))

    def cinema_janela_fala(quadro, escolha):
        falas = CINEMA_JANELA_FALAS.get(quadro)
        if falas:
            return falas[escolha == "cheia"]
        if escolha == "cheia":
            return _("Fica maior, sem faixa. O que estava bem em cima e bem embaixo sai.")
        return _("Cabe tudo o que veio na cópia.")

    def cinema_moldura(borda, fundo, espessura):
        lado = 32
        miolo = lado - 2 * espessura
        return Frame(Composite((lado, lado), (0, 0), Solid(borda, xysize=(lado, lado)),
                               (espessura, espessura), Solid(fundo, xysize=(miolo, miolo))),
                     espessura + 2, espessura + 2)

# Cabine: painel escuro e quente, texto creme, foco âmbar de lâmpada. O selecionado
# leva "●", a palavra "Selecionada" e borda creme; o foco, borda âmbar mais grossa.
define CINEMA_CABINE_TEXTO = "#efe4d2"

style cinema_cabine_painel is frame:
    background Solid("#17120eeb")
    padding (24, 16)

style cinema_cabine_botao is button:
    background cinema_moldura("#6b5f54", "#1f1813", 2)
    hover_background cinema_moldura("#f0b45a", "#2c2219", 4)
    selected_background cinema_moldura("#efe4d2", "#2a221b", 3)
    selected_hover_background cinema_moldura("#f0b45a", "#352a1f", 4)
    padding (22, 12)
    xminimum 0

style cinema_cabine_botao_text is button_text:
    color "#efe4d2"
    hover_color "#f0b45a"
    selected_color "#efe4d2"
    selected_hover_color "#f0b45a"
    yalign 0.5

style cinema_cabine_texto is text:
    color "#efe4d2"

style cinema_cabine_apoio is text:
    color "#c9b9a3"

transform cinema_janela_corte(animar):
    on appear, show:
        alpha (0.0 if animar else 1.0)
        linear (0.2 if animar else 0.0) alpha 1.0

# O tracejado marca sempre a borda da cópia: dentro da caixa em "inteira",
# passando da tela em "cheia".
screen cinema_tracejado(x, y, w, h):
    for dx in range(0, w, 28):
        add Solid(CINEMA_CABINE_TEXTO, xysize=(min(14, w - dx), 3)) pos (x + dx, y)
        add Solid(CINEMA_CABINE_TEXTO, xysize=(min(14, w - dx), 3)) pos (x + dx, y + h - 3)
    for dy in range(0, h, 28):
        add Solid(CINEMA_CABINE_TEXTO, xysize=(3, min(14, h - dy))) pos (x, y + dy)
        add Solid(CINEMA_CABINE_TEXTO, xysize=(3, min(14, h - dy))) pos (x + w - 3, y + dy)

screen cinema_janela_opcao(valor, titulo, descricao, escolha, tam, tam_apoio, largura):
    button:
        style "cinema_cabine_botao"
        xsize largura
        yminimum 88
        selected (escolha == valor)
        action [SetScreenVariable("escolha", valor), SetScreenVariable("mexeu", True)]
        default_focus (escolha == valor)
        vbox:
            spacing 4
            hbox:
                spacing 14
                text ("●" if escolha == valor else "○") style "cinema_cabine_botao_text" size tam
                text titulo style "cinema_cabine_botao_text" size tam bold True
                if escolha == valor:
                    text _("Selecionada") style "cinema_cabine_apoio" size tam_apoio yalign 0.5
            text descricao style "cinema_cabine_apoio" size tam_apoio

# Prévia sem custo: nada é gravado até "Usar nas sessões alternativas".
screen cinema_janela(atual="inteira"):
    modal True
    zorder 110
    default escolha = ("cheia" if atual == "cheia" else "inteira")
    default indice = 0
    default mexeu = False
    $ maior = persistent.texto_maior
    $ pequeno = renpy.variant("small")
    $ animar = _preferences.transitions != 0 and persistent.vida_movimento
    $ quadro = CINEMA_JANELA_QUADROS[indice]
    $ arquivo = "images/favores/cinema/" + quadro + ".png"
    $ tam = tamanho_texto_maior(gui.text_size, 42) if maior else gui.text_size
    $ tam_apoio = tamanho_texto_maior(gui.interface_text_size - 4, 36) if maior else gui.interface_text_size - 4
    $ largura_painel = 1840 if pequeno else 1500
    $ largura_opcao = (largura_painel - 48 - 24) // 2
    $ largura_proximo = (480 if maior else 440) if pequeno else (400 if maior else 340)
    key "K_ESCAPE" action Return(None)
    add "bg favor_cine_sala_projecao"
    add "images/favores/cinema/fx/cinema_fx_halo.png":
        xpos 215
        ypos -14
        xysize (1700, 900)
        at cinema_halo(cinema_luz(arquivo))
    if escolha == "cheia":
        add Transform(arquivo, xysize=(1010, 569), matrixcolor=CINEMA_COR, alpha=0.25):
            pos (560, 55)
            at cinema_janela_corte(animar)
    add AlphaMask(Solid("#000", xysize=(1030, 455)), "images/favores/cinema/fx/cinema_fx_borda.png"):
        xpos 550
        ypos 112
        at cinema_cor
    fixed:
        xpos 560
        ypos 122
        xysize (1010, 435)
        add Solid("#000") at cinema_cor
        if escolha == "cheia":
            add cinema_quadro_cheio(arquivo) at cinema_cor
        else:
            add Transform(arquivo, fit="contain", xysize=(1010, 435)) xalign 0.5 yalign 0.5 at cinema_cor
    if escolha == "cheia":
        use cinema_tracejado(560, 55, 1010, 569)
        text _("Fica fora da tela") style "cinema_cabine_texto" size tam_apoio outlines [(2, "#000", 0, 0)] xcenter 1065 ycenter 88
        text _("Fica fora da tela") style "cinema_cabine_texto" size tam_apoio outlines [(2, "#000", 0, 0)] xcenter 1065 ycenter 591
    else:
        use cinema_tracejado(678, 122, 773, 435)
    frame:
        style "cinema_cabine_painel"
        xalign 0.5
        ypos 632
        xsize largura_painel
        ypadding (10 if pequeno else 16)
        vbox:
            spacing (8 if pequeno else 12)
            hbox:
                spacing 24
                use cinema_janela_opcao("inteira", _("Imagem inteira"), _("Faixas nos lados. Nada sai."), escolha, tam, tam_apoio, largura_opcao)
                use cinema_janela_opcao("cheia", _("Preencher a tela"), _("Sem faixas. Topo e base saem."), escolha, tam, tam_apoio, largura_opcao)
            hbox:
                spacing 24
                text (cinema_janela_fala(quadro, escolha) if mexeu else _("A tela é mais larga que a cópia. Mostro tudo com faixas, ou encho e corto em cima e embaixo.")):
                    style "cinema_cabine_texto"
                    size tam
                    xsize (largura_painel - 48 - 24 - largura_proximo)
                    yalign 0.5
                button:
                    style "cinema_cabine_botao"
                    xsize largura_proximo
                    yminimum 88
                    yalign 0.5
                    action [SetScreenVariable("indice", (indice + 1) % len(CINEMA_JANELA_QUADROS)), SetScreenVariable("mexeu", True)]
                    vbox:
                        text _("Próximo quadro") style "cinema_cabine_botao_text" size tam
                        text __("Quadro {} de {}").format(indice + 1, len(CINEMA_JANELA_QUADROS)) style "cinema_cabine_apoio" size tam_apoio
            hbox:
                spacing 24
                textbutton _("Usar nas sessões alternativas"):
                    style "cinema_cabine_botao"
                    text_style "cinema_cabine_botao_text"
                    text_size tam
                    yminimum 88
                    action Return(escolha)
                textbutton _("Voltar sem mudar"):
                    style "cinema_cabine_botao"
                    text_style "cinema_cabine_botao_text"
                    text_size tam
                    yminimum 88
                    action Return(None)

label cinema_janela_conferir:
    call screen cinema_janela(favor_historia_valor("cineclube", "janela", "inteira"))
    if _return in ("inteira", "cheia"):
        $ favor_escolher("cineclube", "janela", _return)
        favor_celina "Combinado. Nas sessões alternativas eu projeto assim."
        favor_celina "A da Rita continua inteira. Foi desse jeito que ela montou e autorizou."
    return
