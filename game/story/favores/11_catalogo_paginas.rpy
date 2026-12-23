# Catálogo do Sérgio: as duas páginas da loja como miniaturas que dá para abrir.
# Abrir só amplia, "Escolher esta abertura" só marca e Confirmar é a única saída que aplica.
# A tela usa a tag favor_folha e os mesmos parâmetros (titulo, cartoes, opcoes) da folha de
# favores: os pilotos dos testes e o autopiloto continuam achando e respondendo a escolha.

init python:
    CATALOGO_PECAS = {
        "luminaria": {"nome": _("Luminária verde"), "estado": _("Reservada até sexta"),
                      "historia": _("Fio trocado por Rosa. Cúpula original, com marca."),
                      "acao": _("Perguntar sobre a reserva"), "cartao": "sergio_cartao_luminaria"},
        "caixa": {"nome": _("Caixa de costura"), "estado": _("Disponível para consulta"),
                  "historia": _("Fecho reparado. Risco visível na tampa."),
                  "acao": _("Perguntar sobre a peça"), "cartao": "sergio_cartao_caixa"},
        "vaso": {"nome": _("Vaso azul"), "estado": _("Exemplo já entregue"),
                 "historia": _("A foto mostra um reparo feito, não uma peça em estoque."),
                 "acao": _("Conhecer o reparo"), "cartao": "sergio_cartao_vaso"},
    }
    CATALOGO_ROTULOS = {"catalogo": _("A · Pelo que dá para consultar agora"),
                        "vitrine": _("B · Peças e histórias juntas")}
    # Ensaio: onde a pessoa da ligação acha a resposta em cada página. Nada disso é gravado.
    CATALOGO_LIGACOES = (
        {"peca": "luminaria", "pergunta": _("Oi, a luminária verde ainda está aí?"),
         "catalogo": (_("Resposta aqui · 2º bloco"), _("[NOME_FAVOR_SERGIO]: Achou em dois passos. Não viu a história do fio.")),
         "vitrine": (_("Resposta aqui · 1ª tela"), _("[NOME_FAVOR_SERGIO]: Leu a história antes. Chegou no ‘reservada’ do mesmo jeito."))},
        {"peca": "vaso", "pergunta": _("E aquele vaso azul da foto, vocês vendem?"),
         "catalogo": (_("Resposta aqui · 3º bloco"), _("[NOME_FAVOR_SERGIO]: Está no arquivo de reparos. Ninguém confunde com estoque.")),
         "vitrine": (_("Resposta aqui · 1ª tela"), _("[NOME_FAVOR_SERGIO]: ‘Já entregue’ no próprio cartão, junto do reparo."))},
    )
    CATALOGO_PAPEL = "#efe2c6"
    CATALOGO_TINTA = "#3a2c20"
    CATALOGO_MARCA = "#1d5a73"

    def catalogo_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def catalogo_cartao(peca, tam):
        caminho = favor_historia_asset(CATALOGO_PECAS[peca]["cartao"], "artefatos")
        return Transform(caminho, xysize=tam, fit="contain") if caminho else Null(*tam)

    def catalogo_atender(n):
        if n:
            rw_audio_sfx("phone_ring_soft")

    def catalogo_expositor_imagem(formato):
        """Expositor do balcão no arranjo da abertura confirmada, ou None."""
        if formato not in ("catalogo", "vitrine"):
            return None
        return favor_historia_asset("sergio_expositor_" + formato, "objetos")

    def catalogo_mostrar_expositor():
        """No retorno, o expositor repete no balcão o arranjo da página confirmada."""
        caminho = catalogo_expositor_imagem(favor_historia_valor("catalogo", "formato"))
        if caminho:
            renpy.show("catalogo_expositor", what=Transform(caminho, xysize=(440, 300), fit="contain"),
                       at_list=[store.catalogo_expositor_retorno], zorder=NO_MEIO_ZORDER)

transform catalogo_pisca:
    alpha 1.0
    linear .15 alpha .25
    linear .15 alpha 1.0

transform catalogo_parado:
    alpha 1.0

transform catalogo_miniatura_viva:
    on idle, selected_idle, insensitive:
        ease .12 zoom 1.0
    on hover, selected_hover:
        ease .12 zoom 1.03

transform catalogo_expositor_retorno:
    # Em cima do balcão, ao lado de Sérgio; acima da caixa de fala.
    xpos 480
    xanchor 0.5
    ypos 700
    yanchor 1.0

# Contorno de 4 px e texto: a cor nunca é o único sinal de onde está a resposta.
screen catalogo_destaque(ativo, marca, k, t):
    frame:
        background (Solid(CATALOGO_MARCA) if ativo else None)
        padding (max(3, int(4 * k)), max(3, int(4 * k)))
        vbox:
            if ativo:
                frame:
                    background Solid(CATALOGO_MARCA)
                    padding (int(8 * k), int(2 * k), int(8 * k), int(5 * k))
                    at (catalogo_pisca if catalogo_movimento() else catalogo_parado)
                    text marca size max(14, int(15 * t)) color "#ffffff" bold True
            frame:
                background Solid(CATALOGO_PAPEL)
                padding (int(6 * k), int(6 * k))
                transclude

screen catalogo_selo(texto, k, t):
    frame:
        background Solid(CATALOGO_TINTA)
        padding (2, 2)
        frame:
            background Solid("#f7efdc")
            padding (int(8 * k), int(3 * k))
            text texto size int(13 * t) color CATALOGO_TINTA bold True

# Ação real no lugar do antigo "Comprar": só desenho, não é botão do jogo.
screen catalogo_acao(texto, k, t):
    frame:
        background Solid("#6b4f36")
        padding (int(10 * k), int(4 * k))
        text texto size int(12 * t) color "#fff8ea"

screen catalogo_bloco(titulo, peca, k, t, grande, alvo, marca):
    $ d = CATALOGO_PECAS[peca]
    vbox:
        spacing int(3 * k)
        text titulo size int(14 * t) color "#7a5b3a" bold True
        use catalogo_destaque(alvo == peca, marca, k, t):
            # O que dá para consultar ganha o cartão grande; Reservados e Arquivo viram linhas de lista.
            if grande:
                vbox:
                    xsize int(300 * k)
                    spacing int(7 * k)
                    add catalogo_cartao(peca, (int(300 * k), int(200 * k)))
                    text d["nome"] size int(22 * t) color CATALOGO_TINTA bold True
                    use catalogo_selo(d["estado"], k, t)
                    use catalogo_acao(d["acao"], k, t)
            else:
                hbox:
                    spacing int(12 * k)
                    add catalogo_cartao(peca, (int(84 * k), int(56 * k)))
                    vbox:
                        xsize int(250 * k)
                        spacing int(5 * k)
                        text d["nome"] size int(16 * t) color CATALOGO_TINTA bold True
                        use catalogo_selo(d["estado"], k, t)
                        use catalogo_acao(d["acao"], k, t)

screen catalogo_vitrine_cartao(peca, k, t, alvo, marca):
    $ d = CATALOGO_PECAS[peca]
    use catalogo_destaque(alvo == peca, marca, k, t):
        vbox:
            xsize int(204 * k)
            spacing int(6 * k)
            add catalogo_cartao(peca, (int(204 * k), int(136 * k)))
            text d["nome"] size int(16 * t) color CATALOGO_TINTA bold True
            frame:
                background Solid("#f8f1e1")
                xfill True
                padding (int(6 * k), int(4 * k))
                text d["historia"] size int(13 * t) color "#5b4634" italic True
            use catalogo_selo(d["estado"], k, t)
            use catalogo_acao(d["acao"], k, t)

# k escala o desenho; t, o texto (maior quando a página está aberta e o texto maior está ligado).
screen catalogo_pagina(formato, k=1.0, t=None, ligacao=None, altura=None):
    $ t = t or k
    $ alvo = ligacao["peca"] if ligacao else None
    $ marca = ligacao[formato][0] if ligacao else ""
    frame:
        background Solid(CATALOGO_PAPEL)
        xsize int(760 * k)
        if altura:
            ysize altura
        padding (int(20 * k), int(14 * k))
        vbox:
            spacing int(10 * k)
            hbox:
                xfill True
                text _("Loja de [NOME_FAVOR_SERGIO] · Galeria Estação") size int(16 * t) color "#6b5847" bold True
                text _("Consultas por telefone ou no balcão") size int(12 * t) color "#6b5847" xalign 1.0 yalign 0.5
            add Solid("#b59c7a") xysize (int(720 * k), 2)
            if formato == "catalogo":
                hbox:
                    spacing int(34 * k)
                    use catalogo_bloco(_("Para consultar agora"), "caixa", k, t, True, alvo, marca)
                    vbox:
                        spacing int(18 * k)
                        use catalogo_bloco(_("Reservados"), "luminaria", k, t, False, alvo, marca)
                        use catalogo_bloco(_("Arquivo de reparos"), "vaso", k, t, False, alvo, marca)
            else:
                text _("Peças únicas, cada uma com a sua história") size int(14 * t) color "#7a5b3a" bold True
                hbox:
                    spacing int(10 * k)
                    for peca in ("luminaria", "caixa", "vaso"):
                        use catalogo_vitrine_cartao(peca, k, t, alvo, marca)

screen catalogo_paginas(titulo, cartoes, opcoes, origem=""):
    tag favor_folha
    modal True
    zorder 145
    default aberta = None
    default selecionada = None
    default ligacao_n = 0
    $ maior = texto_maior_ativo()
    $ tam = 32 if maior or renpy.variant("small") else 26
    $ ligacao = CATALOGO_LIGACOES[ligacao_n - 1] if ligacao_n else None
    $ previas = {valor: previa for valor, _rotulo, previa in opcoes}
    $ proxima = (ligacao_n + 1) % (len(CATALOGO_LIGACOES) + 1)
    $ rotulo_ligacao = (_("Atender a ligação de teste"), _("Outra ligação"), _("Desligar"))[ligacao_n]
    key "game_menu" action (SetScreenVariable("aberta", None) if aberta else Return(False))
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

            if aberta is None:
                hbox:
                    spacing 36
                    for formato in ("catalogo", "vitrine"):
                        vbox:
                            xsize 830
                            spacing 8
                            fixed:
                                xysize (830, 490)
                                button:
                                    id ("catalogo_pagina_" + formato)
                                    style "nb_botao"
                                    padding (16, 16)
                                    align (0.5, 0.0)
                                    selected selecionada == formato
                                    alt (__(CATALOGO_ROTULOS[formato]) + ". " + previas[formato])
                                    at (catalogo_miniatura_viva if catalogo_movimento() else catalogo_parado)
                                    action SetScreenVariable("aberta", formato)
                                    use catalogo_pagina(formato, 1.0, ligacao=ligacao, altura=440)
                            text CATALOGO_ROTULOS[formato] style "nb_secao" size tam
                            if selecionada == formato:
                                text _("Escolhida · ainda não confirmada") style "nb_dica" size (tam - 4) color "#ffffff"
                            if ligacao:
                                text ligacao[formato][1] style "nb_dica" size (tam - 4)
            else:
                $ outra = "vitrine" if aberta == "catalogo" else "catalogo"
                $ k = 1.48
                hbox:
                    spacing 28
                    viewport:
                        id "catalogo_pagina_ampliada"
                        style_prefix "nb"
                        xsize 1160
                        ysize 700
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        use catalogo_pagina(aberta, k, t=(k * 1.2 if maior or renpy.variant("small") else k), ligacao=ligacao)
                    vbox:
                        xsize 500
                        spacing 14
                        text CATALOGO_ROTULOS[aberta] style "nb_secao" size (tam + 2)
                        text previas[aberta] style "nb_texto" size tam substitute False
                        if ligacao:
                            text ligacao[aberta][1] style "nb_dica" size (tam - 2)
                        textbutton (_("Escolhida · confirme abaixo") if selecionada == aberta else _("Escolher esta abertura")):
                            id "catalogo_escolher"
                            style "nb_botao"
                            xfill True
                            text_size tam
                            default_focus True
                            selected selecionada == aberta
                            action SetScreenVariable("selecionada", aberta)
                        textbutton _("Ver a outra página"):
                            id "catalogo_outra"
                            style "nb_botao"
                            xfill True
                            text_size tam
                            action SetScreenVariable("aberta", outra)
                        textbutton _("Voltar às duas páginas"):
                            id "catalogo_fechar"
                            style "nb_botao"
                            xfill True
                            text_size tam
                            action SetScreenVariable("aberta", None)

            hbox:
                spacing 22
                textbutton rotulo_ligacao:
                    id "catalogo_ligacao"
                    style "nb_botao"
                    text_size tam
                    alt _("Ensaio sem efeito: uma pessoa fictícia liga e as páginas mostram onde ela acha a resposta.")
                    action [SetScreenVariable("ligacao_n", proxima), Function(catalogo_atender, proxima)]
                if ligacao:
                    text (__("O telefone toca. “%s”") % __(ligacao["pergunta"])) style "nb_texto" size tam yalign 0.5 substitute False
                else:
                    text _("Abra uma página para ler de perto. Ao carregar um save, escolha novamente.") style "nb_dica" size (tam - 4) yalign 0.5

            hbox:
                spacing 22
                text (__("Página inicial: %s") % __(CATALOGO_ROTULOS[selecionada]) if selecionada else __("Página inicial: nenhuma escolhida")):
                    style "nb_texto"
                    size tam
                    yalign 0.5
                    xsize 760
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
                    # Sem isto, SetScreenVariable(..., None) marcaria o botão enquanto nada está escolhido.
                    selected False
                    action SetScreenVariable("selecionada", None)
                textbutton _("Voltar à conversa"):
                    id "favor_voltar"
                    style "nb_botao"
                    text_size tam
                    action Return(False)
