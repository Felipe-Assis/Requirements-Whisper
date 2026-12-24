# favores_joice_trio.rpy
# -------------------------------
# FAVORES DE GUTO, DANILO E BENTO COM JOICE: imagens, ilustrações, planos e ajudantes
# -------------------------------
# Roteiros em story/favores/18_conta_sopa.rpy, 19_camisas.rpy e 20_plaquinha.rpy. As peças
# montadas (panela, plaquinha, arara, cadarço) saem de tools/cenarios/favores_trio.py.
# Bento não tem nome próprio de imagem: entra pelo arquivo, com g2_bento("guia_neutral").

# Os dois Joões do time: só atravessam o gramado e não têm fala.
image joao_atrasado correndo = "images/characters/joaos/atrasado.png"
image joao_goleiro verde = "images/characters/joaos/goleiro.png"
image joao_goleiro vinho = "images/characters/joaos/goleiro_vinho.png"
image favor_animal pingo_cadarco = "images/favores/animais/pingo_cadarco.webp"

# O ateliê com as oito camisas na arara.
image bg atelie_livre_camisas = "images/favores/bg/planos/atelie_livre_camisas.webp"
image bg atelie_livre_camisas_noite = "images/favores/bg/planos/atelie_livre_camisas_noite.webp"
image bg atelie_mesa_camisas = "images/favores/bg/planos/atelie_mesa_camisas.webp"
image bg atelie_mesa_camisas_noite = "images/favores/bg/planos/atelie_mesa_camisas_noite.webp"
# A calçada do Centro Pontes de perto, com o portão ao fundo.
image bg pontes_calcada = "images/planos_g2/pontes_calcada_fundo.webp"
image bg pontes_calcada_noite = "images/planos_g2/pontes_calcada_fundo_noite.webp"

# Depois de CENARIO_PLANOS e FAVORES_TAGS_CENA (init 7) e do piso dos planos de Joice (init 8).
init 9 python:
    for _tr_luz in ("", "_noite"):
        for _tr_plano in ("atelie_livre", "atelie_mesa"):
            CENARIO_PLANOS[_tr_plano + "_camisas" + _tr_luz] = CENARIO_PLANOS[_tr_plano + _tr_luz]
        CENARIO_PLANOS["pontes_calcada" + _tr_luz] = {"piso": (-144, 1480), "pos": {}}
    # A cozinha de pé, nas distâncias que o jantar já usava.
    G1_PISO["favor_republica_cozinha"] = (112, 1391)
    FAVORES_TAGS_CENA = FAVORES_TAGS_CENA + ("joao_atrasado", "joao_goleiro", "trio_objeto", "trio_objeto_b")
    # Panela, tigela e sacola estão apoiadas em móveis pintados no fundo: recuam com ele.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("trio_objeto", "trio_objeto_b")
    # O recorte dos Joões é menor que o dos outros: o zoom não diz a distância.
    G2_SEM_RECUO = G2_SEM_RECUO | {("joao_atrasado", "correndo"), ("joao_goleiro", "verde"), ("joao_goleiro", "vinho")}
    TRIO_TELAS = ("planilha_sopa", "lista_camisas", "placa_pingo")

    def trio_tela(nome=None, estado=None, lado="esquerda"):
        """Mostra o material da conversa ao lado das pessoas. Sem nome, guarda o que estiver aberto."""
        for tela in TRIO_TELAS:
            if tela != nome and renpy.get_screen(tela):
                renpy.hide_screen(tela)
        if nome:
            renpy.show_screen(nome, estado, lado)

    def trio_cg(cid):
        """A ilustração na luz da hora. As pessoas saem antes, para não se fundirem com as pintadas."""
        trio_tela()
        g2_some()
        cam25_sai(0)
        renpy.with_statement(g2_entra)
        cg_mostrar(cid + ("_noite" if time_period() == "noite" else ""))

    def trio_objeto(arquivo, x, y, largura, tag="trio_objeto", zorder=0, giro=0):
        """Objeto apoiado no cenário: centro em x, base em y. `giro` acompanha um tampo inclinado."""
        caminho = arquivo if "/" in arquivo else "images/favores/objetos/" + arquivo
        if caminho in OBJETOS_APOIO:
            area = OBJETOS_APOIO[caminho][0]
            altura = int(round(area[3] * largura / float(area[2])))
            peca = objeto_apoiado(caminho, largura, altura)
        else:
            l, a = renpy.image_size(caminho)
            altura = int(a * largura / float(l))
            peca = Transform(caminho, xysize=(largura, altura), matrixcolor=objeto_tom())
        canto = (int(x - largura / 2), int(y - altura))
        if giro:
            # Gira em torno do meio da base.
            s, c = math.sin(math.radians(giro)), math.cos(math.radians(giro))
            canto = (int(x + altura / 2.0 * s - (largura * c + altura * abs(s)) / 2.0),
                     int(y - altura / 2.0 * c - (altura * c + largura * abs(s)) / 2.0))
            peca = Transform(peca, rotate=giro, rotate_pad=False, subpixel=True)
        # Do tamanho da tela: é assim que a câmera recua o objeto junto com o fundo (CAM25_NO_FUNDO).
        renpy.show(tag, what=Composite((config.screen_width, config.screen_height), canto,
                                       peca), zorder=zorder)

    def trio_corre(x0, zoom0, x, zoom, t=1.7):
        """Vem correndo do gramado, na perspectiva do piso; sem movimento, já chegou. O recorte dos
        Joões tem dois terços da altura dos outros."""
        horizonte, por_zoom = cenario_plano().get("piso", (380, 1056))
        fim = (x, int(horizonte + por_zoom * zoom), zoom * 1.5)
        if not gestos_movimento():
            return planos_pessoa(*fim)
        return trio_corrida(x0, int(horizonte + por_zoom * zoom0), zoom0 * 1.5, *fim, t=t)

    def trio_fecha(antes):
        """Fim de qualquer uma das três histórias, em qualquer saída."""
        trio_tela()
        g3_fecha(antes)
        favor_cena_restaurar(antes)

transform trio_corrida(x0, y0, z0, x, y, z, t=1.7):
    subpixel True
    xanchor 0.5 yanchor 1.0
    xpos x0 ypos y0 zoom z0 yoffset 0
    parallel:
        easeout t xpos x ypos y zoom z
    parallel:
        block:
            linear 0.13 yoffset -14
            linear 0.13 yoffset 0
            repeat 6

# ---------------------------------------------------------------- material da conversa
# Papel claro e texto do jogo: traduz, cresce com o texto maior e é lido em voz alta.

style trio_papel is frame:
    background Solid("#f7f1e3")
    padding (24, 18)

style trio_texto is text:
    font gui.interface_text_font
    color "#26343c"
    size 25

style trio_titulo is trio_texto:
    bold True
    color "#ffffff"

style trio_nota is trio_texto:
    italic True
    color "#5a3a1c"

# Moldura comum: faixa com o título em cima, conteúdo embaixo.
screen trio_folha(titulo, lado, largura, cor="#26343c"):
    frame:
        background Solid("#1a2226")
        padding (6, 6)
        xpos (48 if lado == "esquerda" else 1872)
        xanchor (0.0 if lado == "esquerda" else 1.0)
        ypos 118
        vbox:
            frame:
                background Solid(cor)
                padding (24, 12)
                xsize largura
                text titulo style "trio_titulo" size (32 if texto_maior_ativo() else 26)
            frame:
                style "trio_papel"
                xsize largura
                transclude
