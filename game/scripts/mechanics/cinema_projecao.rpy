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
        call screen cinema_quadro("images/favores/cinema/" + cinema_arquivo + ".png", cinema_legenda, abertura=True)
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
screen cinema_quadro(arquivo, legenda, abertura=False):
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
    menu (tipo="conversa"):
        "Assistir a Maré de Estrelas":
            pass
        "Continuar só com a visita à cabine":
            return False
    $ rw_audio_projection = True
    show bg favor_cine_sala_projecao
    call screen cinema_quadro("images/favores/cinema/mare_estrelas_01_nave.png", _("Maré de Estrelas · uma nave atravessa o silêncio"), abertura=True)
    if not _return:
        $ rw_audio_projection = False
        show bg favor_cine_sala_acesa
        $ rw_audio_tick()
        return False
    call screen cinema_quadro("images/favores/cinema/mare_estrelas_02_observatorio.png", _("Maré de Estrelas · sinais no observatório"), abertura=True)
    if not _return:
        $ rw_audio_projection = False
        show bg favor_cine_sala_acesa
        $ rw_audio_tick()
        return False
    call screen cinema_quadro("images/favores/cinema/mare_estrelas_03_aurora.png", _("Maré de Estrelas · a aurora responde · fim da apresentação"), abertura=True)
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
