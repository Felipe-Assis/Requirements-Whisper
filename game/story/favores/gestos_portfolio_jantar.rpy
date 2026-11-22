# Leva 3 · FAV: dois gestos com arte que já existia.
#
# Portfólio de Nara: as duas aberturas da vitrine viram miniaturas com as obras reais na ordem
# de cada proposta. Tocar marca, só "Confirmar esta abertura" aplica, e o valor gravado continua
# "tema" ou "processo". O visitante de ensaio só mostra onde o olhar para primeiro; não grava nada.
#
# Jantar: a mesa extensível aberta ou recolhida e o caminho de quem leva a panela até a pia.
# É uma prévia opcional antes da tarefa. "Pôr a mesa assim" devolve "mesa", o mesmo valor do menu;
# voltar devolve False e o menu reaparece. Não gasta tempo, energia nem mexe na panela emprestada.
#
# As duas telas usam a tag favor_folha e os parâmetros (titulo, cartoes, opcoes, origem) da folha
# de favores, para que os pilotos dos testes e o autopiloto continuem respondendo por ela.

init python:
    NARA_PAPEL = "#f1e6d4"
    NARA_TINTA = "#3f2a4f"
    NARA_MARCA = "#6d3f86"

    # Obras na ordem de cada abertura. "tentativas" são duas impressões da mesma janela.
    NARA_OBRAS = {
        "janela": ("nara_obra_janela", _("Janela às seis")),
        "casa": ("nara_obra_casa", _("Histórias pequenas")),
        "ave": ("nara_obra_ave", _("Arara")),
        "tentativas": ("nara_obra_janela", _("Duas tentativas")),
    }
    NARA_VITRINES = {
        "tema": {
            "rotulo": _("A · Por tema"),
            "placa": "nara_placa_tema",
            "placa_texto": _("Placa: histórias pequenas primeiro"),
            "obras": ("janela", "casa", "ave"),
            "nota_ultima": _("em Encomendas"),
            "visitante": _("O visitante para na janela às seis. A arara aparece depois, na seção de encomendas."),
        },
        "processo": {
            "rotulo": _("B · Pelo processo"),
            "placa": "nara_placa_processo",
            "placa_texto": _("Placa: como as histórias são feitas"),
            "obras": ("tentativas", "janela", "ave"),
            "nota_ultima": _("outro uso da técnica"),
            "visitante": _("O visitante para nas duas impressões lado a lado. Nenhuma das duas é apresentada como erro."),
        },
    }

    JANTAR_PISO = "#ddd0bd"
    JANTAR_BANCADA = "#71806a"
    JANTAR_MADEIRA = "#b07a45"
    JANTAR_EXTENSAO = "#d3a46f"
    JANTAR_TINTA = "#2f2a24"
    JANTAR_BLOQUEIO = "#8a2f2a"

    # Só fatos que a cena já disse sobre cada cardápio; a prévia não promete outro efeito.
    JANTAR_CARDAPIO_NOTA = {
        "prato": _("Cardápio combinado: um prato só. A proposta já pedia mesa recolhida e cadeiras fora da passagem."),
        "turnos": _("Cardápio combinado: dois momentos. Colega e Guto cuidam do serviço e da limpeza do segundo."),
        "partes": _("Cardápio combinado: só contribuições confirmadas. Pão, fruta e a salada que já estava pronta."),
    }

    def gestos_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def gestos_imagem(nome, pasta, tam):
        caminho = favor_historia_asset(nome, pasta)
        return Transform(caminho, xysize=tam, fit="contain") if caminho else Null(*tam)

    def nara_obra(chave, tam):
        nome = NARA_OBRAS[chave][0]
        if chave != "tentativas":
            return gestos_imagem(nome, "artefatos", tam)
        # A impressão desalinhada fica atrás, deslocada; as duas continuam visíveis e dentro do quadro.
        w, h = tam
        menor = (int(w * .86), int(h * .86))
        atras = Transform(gestos_imagem(nome, "artefatos", menor), alpha=.75)
        frente = gestos_imagem(nome, "artefatos", menor)
        return Fixed(At(atras, Transform(xpos=0, ypos=0)),
                     At(frente, Transform(xpos=w - menor[0], ypos=h - menor[1])),
                     xysize=tam)

    def jantar_cardapio_nota():
        return JANTAR_CARDAPIO_NOTA.get(favor_historia_valor("jantar", "cardapio"))

transform gestos_parado:
    alpha 1.0

transform nara_vitrine_viva:
    on idle, selected_idle, insensitive:
        ease .12 zoom 1.0
    on hover, selected_hover:
        ease .12 zoom 1.02

transform jantar_panela_anda(x0, x1, y, passagem=0):
    xanchor 0.5
    yanchor 0.5
    ypos y
    xpos x0
    linear 1.1 xpos x1

transform jantar_panela_fica(x1, y):
    xanchor 0.5
    yanchor 0.5
    ypos y
    xpos x1

# ---------------------------------------------------------------- Portfólio

screen nara_vitrine_obra(chave, primeira, ultima_nota, visitante, t):
    vbox:
        spacing 4
        xsize 232
        # A faixa existe sempre, para a ordem ser legível sem o ensaio e sem depender de cor.
        if primeira:
            frame:
                background Solid(NARA_MARCA if visitante else NARA_PAPEL)
                padding (8, 2)
                text (_("O visitante para aqui") if visitante else _("Primeira imagem")) size int(15 * t) color ("#ffffff" if visitante else NARA_TINTA) bold True
        else:
            null height int(24 * t)
        frame:
            background (Solid(NARA_MARCA) if primeira and visitante else None)
            padding (4, 4)
            add nara_obra(chave, (220, 146))
        text NARA_OBRAS[chave][1] size int(17 * t) color NARA_TINTA bold True
        if ultima_nota:
            text ultima_nota size int(14 * t) color NARA_TINTA italic True

screen nara_vitrine(formato, t, visitante):
    $ v = NARA_VITRINES[formato]
    frame:
        background Solid(NARA_PAPEL)
        xsize 800
        padding (18, 14)
        vbox:
            spacing 10
            hbox:
                spacing 14
                add gestos_imagem(v["placa"], "objetos", (150, 100))
                vbox:
                    yalign 0.5
                    spacing 4
                    text v["rotulo"] size int(22 * t) color NARA_TINTA bold True
                    text v["placa_texto"] size int(16 * t) color NARA_TINTA
            add Solid("#b9a58a") xysize (764, 2)
            hbox:
                spacing 6
                for i, chave in enumerate(v["obras"]):
                    if i:
                        text "→" size int(22 * t) color NARA_TINTA yalign 0.45
                    use nara_vitrine_obra(chave, i == 0, v["nota_ultima"] if i == 2 else None, visitante, t)

screen nara_vitrines(titulo, cartoes, opcoes, origem=""):
    tag favor_folha
    modal True
    zorder 145
    default selecionada = None
    default visitante = False
    $ maior = texto_maior_ativo() or renpy.variant("small")
    $ tam = 32 if maior else 26
    $ t = 1.2 if maior else 1.0
    $ previas = {valor: previa for valor, _rotulo, previa in opcoes}
    key "game_menu" action Return(False)
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        padding (32, 24)
        vbox:
            spacing 12
            hbox:
                xfill True
                text titulo style "nb_titulo" substitute False
                text origem style "nb_dica" size (tam - 4) xalign 1.0 yalign 0.5 substitute False
            for cabecalho, corpo in cartoes:
                text (__("%s: %s") % (__(cabecalho), __(corpo))) style "nb_dica" size (tam - 4) substitute False

            hbox:
                spacing 40
                for formato in ("tema", "processo"):
                    vbox:
                        xsize 830
                        spacing 8
                        button:
                            id ("nara_vitrine_" + formato)
                            style "nb_botao"
                            padding (14, 14)
                            selected selecionada == formato
                            alt (__(NARA_VITRINES[formato]["rotulo"]) + ". " + previas.get(formato, ""))
                            at (nara_vitrine_viva if gestos_movimento() else gestos_parado)
                            # Tocar de novo na escolhida desmarca; nada é gravado aqui.
                            action SetScreenVariable("selecionada", None if selecionada == formato else formato)
                            use nara_vitrine(formato, t, visitante)
                        text (_("Escolhida · ainda não confirmada") if selecionada == formato else _("Toque para escolher esta abertura")) style "nb_dica" size (tam - 4) color ("#ffffff" if selecionada == formato else "#c0c8d0")
                        text previas.get(formato, "") style "nb_texto" size (tam - 4) substitute False
                        if visitante:
                            text NARA_VITRINES[formato]["visitante"] style "nb_dica" size (tam - 4)

            hbox:
                spacing 22
                textbutton (_("O visitante segue adiante") if visitante else _("Um visitante passa pela vitrine")):
                    id "nara_visitante"
                    style "nb_botao"
                    text_size tam
                    alt _("Ensaio sem efeito: um visitante fictício mostra em que imagem cada vitrine faz o olhar parar.")
                    action ToggleScreenVariable("visitante")
                text _("Ensaio sem efeito. Ao carregar um save, escolha novamente.") style "nb_dica" size (tam - 4) yalign 0.5

            hbox:
                spacing 22
                text (__("Abertura: %s") % __(NARA_VITRINES[selecionada]["rotulo"]) if selecionada else __("Abertura: nenhuma escolhida")):
                    style "nb_texto"
                    size tam
                    yalign 0.5
                    xsize 700
                    substitute False
                textbutton _("Confirmar esta abertura"):
                    id "favor_confirmar"
                    style "nb_botao"
                    text_size tam
                    sensitive selecionada is not None
                    action Return(selecionada)
                textbutton _("Desfazer"):
                    id "favor_desfazer"
                    style "nb_botao"
                    text_size tam
                    sensitive selecionada is not None
                    selected False
                    action SetScreenVariable("selecionada", None)
                textbutton _("Voltar à conversa"):
                    id "favor_voltar"
                    style "nb_botao"
                    text_size tam
                    action Return(False)

# ---------------------------------------------------------------- Jantar

# Planta vista de cima: bancada com fogão e pia, a mesa no meio do piso e a faixa de passagem.
# Medidas do fixed de 1000×600; a extensão aberta invade a faixa por onde a panela passa.
screen jantar_planta(aberta, passou, passagens, t):
    $ faixa_y = 175
    $ fim = 330 if aberta else 770
    fixed:
        xysize (1000, 600)
        add Solid(JANTAR_PISO) xysize (1000, 600)
        add Solid(JANTAR_BANCADA) xysize (1000, 110)
        frame:
            pos (110, 14)
            xysize (160, 82)
            background Solid("#d8dcd4")
            text _("Fogão") size int(20 * t) color JANTAR_TINTA bold True align (0.5, 0.5)
        frame:
            pos (690, 14)
            xysize (160, 82)
            background Solid("#d8dcd4")
            text _("Pia") size int(20 * t) color JANTAR_TINTA bold True align (0.5, 0.5)
        text _("Passagem") size int(16 * t) color JANTAR_TINTA italic True pos (880, faixa_y) yanchor 0.5 xanchor 0.5
        # Mesa: o tampo fixo fica sempre; a extensão só quando aberta.
        if aberta:
            frame:
                pos (380, 140)
                xysize (240, 190)
                background Solid(JANTAR_EXTENSAO)
                text _("Extensão aberta") size int(16 * t) color JANTAR_TINTA bold True align (0.5, 0.5)
        frame:
            pos (380, 330)
            xysize (240, 190)
            background Solid(JANTAR_MADEIRA)
            text _("Mesa") size int(18 * t) color "#ffffff" bold True align (0.5, 0.5)
        if passou:
            # Pontos do caminho até onde a panela consegue chegar.
            for x in range(200, fim, 34):
                add Solid(JANTAR_TINTA + "99") xysize (10, 10) pos (x, faixa_y - 5)
            if aberta:
                for y in range(120, 240, 18):
                    add Solid(JANTAR_BLOQUEIO) xysize (6, 10) pos (366, y)
                frame:
                    pos (160, 236)
                    background Solid(JANTAR_BLOQUEIO)
                    padding (10, 4)
                    text _("Passagem bloqueada") size int(17 * t) color "#ffffff" bold True
            else:
                frame:
                    pos (690, 236)
                    background Solid(JANTAR_TINTA)
                    padding (10, 4)
                    text _("Chega à pia") size int(17 * t) color "#ffffff" bold True
            if gestos_movimento():
                # A contagem muda o argumento do transform: o ATL não herda o estado e o percurso recomeça.
                add gestos_imagem("jantar_panela_funda", "objetos", (110, 76)) at jantar_panela_anda(190, fim, faixa_y, passagens)
            else:
                add gestos_imagem("jantar_panela_funda", "objetos", (110, 76)) at jantar_panela_fica(fim, faixa_y)
        else:
            add gestos_imagem("jantar_panela_funda", "objetos", (110, 76)) at jantar_panela_fica(190, faixa_y)

screen jantar_mesa_passagem(titulo, cartoes, opcoes=(), origem=""):
    tag favor_folha
    modal True
    zorder 145
    default aberta = True
    default passou = False
    default passagens = 0
    $ maior = texto_maior_ativo() or renpy.variant("small")
    $ tam = 32 if maior else 26
    $ t = 1.2 if maior else 1.0
    $ nota = jantar_cardapio_nota()
    key "game_menu" action Return(False)
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        padding (32, 24)
        vbox:
            spacing 14
            hbox:
                xfill True
                text titulo style "nb_titulo" substitute False
                text origem style "nb_dica" size (tam - 4) xalign 1.0 yalign 0.5 substitute False
            hbox:
                spacing 30
                frame:
                    background Solid(JANTAR_TINTA)
                    padding (4, 4)
                    use jantar_planta(aberta, passou, passagens, t)
                vbox:
                    xsize 640
                    spacing 12
                    add gestos_imagem("jantar_mesa_aberta" if aberta else "jantar_mesa_recolhida", "objetos", (420, 280)) xalign 0.5
                    text (_("Mesa aberta: a extensão ocupa a passagem até a pia.") if aberta else _("Mesa recolhida: a passagem até a pia fica livre.")) style "nb_secao" size tam
                    textbutton (_("Recolher a extensão") if aberta else _("Abrir a extensão")):
                        id "jantar_mexer_mesa"
                        style "nb_botao"
                        xfill True
                        text_size tam
                        default_focus True
                        action [ToggleScreenVariable("aberta"), SetScreenVariable("passou", False)]
                    textbutton _("Passar com a panela"):
                        id "jantar_passar"
                        style "nb_botao"
                        xfill True
                        text_size tam
                        alt _("Ensaio sem efeito: leva a panela do fogão até a pia e mostra onde o caminho para.")
                        # Repetir conta outra passagem; a planta recria a panela e ela anda de novo.
                        action [SetScreenVariable("passou", True), SetScreenVariable("passagens", passagens + 1)]
                    if passou:
                        text (_("A panela para antes da extensão. Quem cozinha precisa contornar a mesa ou esperar alguém levantar.") if aberta else _("A panela chega à pia sem ninguém precisar levantar.")) style "nb_texto" size (tam - 2)
            for cabecalho, corpo in cartoes:
                text (__("%s: %s") % (__(cabecalho), __(corpo))) style "nb_dica" size (tam - 4) substitute False
            if nota:
                text nota style "nb_dica" size (tam - 4) substitute False
            text _("Olhar e mexer aqui não grava nada. A tarefa só muda quando você escolher.") style "nb_dica" size (tam - 4)
            hbox:
                spacing 22
                for valor, rotulo, _previa in opcoes:
                    textbutton rotulo:
                        id "favor_confirmar"
                        style "nb_botao"
                        text_size tam
                        # Pôr a mesa é deixar a passagem livre: só com a extensão recolhida.
                        sensitive not aberta
                        action Return(valor)
                textbutton _("Voltar à conversa"):
                    id "favor_voltar"
                    style "nb_botao"
                    text_size tam
                    action Return(False)
