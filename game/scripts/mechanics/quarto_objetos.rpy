# Os recortes excluem margens transparentes da geração. Fundo e objetos
# compartilham perspectiva/luz; a coleta e seus minutos ficam na cena.
init python:
    QUARTO_OBJETOS = {
        "notebook": {
            "nome": _("Notebook"),
            "arquivo": "images/evolucao/quarto/notebook_fechado_mesa_manha.webp",
            "recorte": (0, 0, 516, 108),
            "tamanho": (172, 36), "pos": (1250, 454),
            "dica": _("Na escrivaninha. Primeiro, o currículo."),
        },
        "celular": {
            "nome": _("Celular"),
            "arquivo": "images/evolucao/quarto/celular_em_pe_manha.webp",
            "recorte": (0, 0, 180, 230),
            "tamanho": (180, 230), "pos": (153, 420),
            "dica": _("No criado-mudo. Chegaram oportunidades de estágio."),
        },
    }

    # O quarto da noite (epílogo) é visto de outro ângulo e tem recortes próprios.
    QUARTO_OBJETOS_NOITE = {
        "notebook": {"arquivo": "images/evolucao/quarto/notebook_fechado_manha.png",
                     "recorte": (80, 190, 2010, 374), "tamanho": (210, 39), "pos": (1574, 558)},
        "celular": {"arquivo": "images/evolucao/quarto/celular_manha.png",
                    "recorte": (84, 216, 2012, 386), "tamanho": (95, 18), "pos": (225, 652)},
    }

    def quarto_mural_progresso():
        # Semana e reservas não comprovam aprendizagem nem entrega.
        rota = current_route()
        marcos = {
            "saude": ("saude_reg_inspecao", __("Fagerström revisado")),
            "startup": ("st_reg_metricas", __("Métricas combinadas")),
            "corporativo": ("co_reg_transicao", __("Transição registrada")),
        }
        registro, titulo = marcos.get(rota, (None, ""))
        linhas = [titulo] if registro in store.registros else []
        entrega = projeto_entrega(rota)
        if entrega:
            linhas.append(__("Demonstração · revisão {n}").format(n=entrega["revisao"]))
        return linhas

    def quarto_objeto_imagem(oid, destaque=False, objetos=QUARTO_OBJETOS):
        dados = objetos[oid]
        return Transform(dados["arquivo"], crop=dados["recorte"],
                         xysize=dados["tamanho"],
                         matrixcolor=BrightnessMatrix(0.18) if destaque else None)

label quarto_pegar(alvo):
    if alvo not in QUARTO_OBJETOS or getattr(store, "item_" + alvo, False):
        return
    hide screen quarto_ambiente
    window hide
    call screen quarto_objetos(alvo)
    show screen quarto_ambiente(alvo)
    window auto
    return

screen quarto_ambiente(oculto=None):
    # Abaixo da caixa de fala: o criado-mudo está perto da câmera e desce até ela.
    zorder -1
    for oid, dados in QUARTO_OBJETOS.items():
        if oid != oculto and not getattr(store, "item_" + oid, False):
            add quarto_objeto_imagem(oid) pos dados["pos"]
    # Foto que o jogador deixou no mural numa partida anterior (epilogo_vivo.rpy).
    # Não dá item, ponto nem registro; sai com um toque.
    $ lembranca = epi_lembranca()
    if lembranca:
        frame:
            pos QUARTO_MURAL_FOTO
            background Solid("#efe6d2")
            padding (8, 8)
            add epi_foto(lembranca["cg"], 300, 169)
        textbutton _("Tirar a foto do mural"):
            style "epi_etiqueta"
            id "quarto_foto_tirar"
            anchor (0.5, 0.0)
            pos (QUARTO_MURAL_FOTO[0] + 155, QUARTO_MURAL_FOTO[1] + 252)
            text_size epi_tam(22)
            action Function(epi_tirar_lembranca)
            alt (_("Tirar a foto do mural: {legenda}").format(legenda=epi_legenda(lembranca["cg"])))

screen quarto_objetos(alvo):
    modal True
    zorder 30
    key "K_RETURN" action Return(alvo)
    key "K_KP_ENTER" action Return(alvo)
    default foco = ""
    $ objeto = QUARTO_OBJETOS[alvo]
    $ tam = 32 if texto_maior_ativo() else 26

    for oid, dados in QUARTO_OBJETOS.items():
        if not getattr(store, "item_" + oid, False):
            if oid == alvo:
                imagebutton:
                    id ("quarto_obj_" + oid)
                    pos dados["pos"]
                    idle quarto_objeto_imagem(oid)
                    hover quarto_objeto_imagem(oid, True)
                    action Return(oid)
                    hovered SetScreenVariable("foco", oid)
                    unhovered SetScreenVariable("foco", "")
                    alt (_("Pegar {nome}. {dica}").format(nome=dados["nome"], dica=dados["dica"]))
            else:
                add quarto_objeto_imagem(oid) pos dados["pos"]

    if foco:
        $ focado = QUARTO_OBJETOS[foco]
        frame:
            pos (focado["pos"][0], focado["pos"][1] - 56)
            background Solid("#152e38df")
            padding (12, 7)
            text focado["nome"] size 24 color "#f4eee3"

    frame:
        align (0.5, 0.92)
        xsize 960
        background Solid("#f4eee3f5")
        padding (28, 20)
        vbox:
            spacing 10
            text _("Antes de sair") size 34 color "#17343e"
            text objeto["dica"] size tam color "#17343e"
            hbox:
                spacing 24
                textbutton (_("Pegar {nome}").format(nome=objeto["nome"])):
                    style "nb_botao"
                    id "quarto_pegar"
                    action Return(alvo)
                    default_focus True
                text _("Clique no objeto ou pressione Enter."):
                    size 22 color "#405c62" yalign 0.5
