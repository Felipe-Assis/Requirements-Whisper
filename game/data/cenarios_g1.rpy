# cenarios_g1.rpy
# -------------------------------
# PLANOS DO CAMPUS E DAS HISTÓRIAS DE JOICE
# -------------------------------
# Cada plano é um bg com nome próprio, como em escritorios_profundidade.rpy: a camada
# da frente, o móvel e o piso saem do nome e acompanham save e rollback. Troca de plano:
#     $ campus_corte("quadro")
#     $ favor_pose("helena", "quadro_neutral", 1010, 0.62)
#     with corte_de_plano
# Arte e medidas: docs/evolucao25d/g1.md. Recorte: tools/cenarios/g1.py.

image bg campus_sala_estudo = "images/evolucao/campus/planos/sala_dia_fundo.webp"
image bg campus_sala_quadro = "images/evolucao/campus/planos/sala_quadro.webp"
image bg campus_sala_quadro_noite = "images/evolucao/campus/planos/sala_quadro_noite.webp"

define favor_colega = Character(_("Colega da optativa"), color="#A9C7E8", image="colega_optativa")
image colega_optativa neutral = "images/characters/colega_optativa/neutral.png"

# Depois de CENARIO_FRENTE, CENARIO_PLANOS e FAVORES_TAGS_CENA (init 6).
init 7 python:
    # A mesa do dia com o livro no lugar do caderno de moda: serve às aulas e à prova.
    CENARIO_FRENTE["campus_sala_estudo"] = dict(CENARIO_FRENTE["campus_sala_dia"],
        meio="images/evolucao/campus/planos/sala_dia_mesa_livro.webp")
    # À noite o móvel fica na master (CENARIO_PLANOS), porque a tira que marca o livro é
    # pousada nele por cena_olhar_adereco_mostrar.
    CENARIO_FRENTE["campus_sala_noite"] = {"arquivo": "images/evolucao/campus/planos/sala_noite_frente.webp",
        "perto": 250.0, "desfoque": 0.0, "some_ao_olhar": True}
    CENARIO_PLANOS["campus_sala_noite"] = {"meio": "images/evolucao/campus/planos/sala_noite_mesa.webp",
        "piso": (380, 1056), "pos": {"esquerda": (560, 0.72), "centro": (960, 0.72), "direita": (1400, 0.72)}}
    for _g1_bg in ("campus_sala_quadro", "campus_sala_quadro_noite"):
        CENARIO_PLANOS[_g1_bg] = {"piso": (470, 835),
            "pos": {"esquerda": (560, 0.62), "centro": (1010, 0.62), "direita": (1420, 0.66)}}

    # O que está escrito ou preso na parede recua com ela.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("campus_quadro_texto",)

    FAVORES_TAGS_CENA = FAVORES_TAGS_CENA + ("colega_optativa", "campus_quadro_texto", "prova_folha")

    CAMPUS_PLANOS = {"quadro": ("campus_sala_quadro", "campus_sala_quadro_noite"),
                     "estudo": ("campus_sala_estudo", "campus_sala_noite")}

    def campus_corte(plano):
        """Corta para outro plano da sala, na luz da hora. A cena mostra quem está nele."""
        cam25_sai(0)
        renpy.scene()
        renpy.show(("bg", CAMPUS_PLANOS[plano][time_period() == "noite"]))

    def g1_pe(x, zoom):
        """Posição de quem está de pé no plano atual, na perspectiva do piso."""
        horizonte, por_zoom = cenario_plano().get("piso", (380, 1056))
        return planos_pessoa(x, int(horizonte + por_zoom * zoom), zoom)

    def favor_pose(nome, pose, x, zoom, y=None):
        """favor_historia_pessoa com lugar próprio; y só para quem está sentado."""
        renpy.hide("favor_pessoa")
        renpy.hide("favor_banco")
        renpy.show("favor_pessoa", what=rosto_vivo("images/characters/%s/%s.png" % (nome, pose), "favor_pessoa", "favor_" + nome),
                   at_list=[g1_pe(x, zoom) if y is None else planos_pessoa(x, y, zoom)])

    def campus_quadro_prova(inteiro=True):
        """'COM CONSULTA' no quadro: a palavra termina com a segunda caneta."""
        texto = _("COM CON{color=#b8322a}SULTA{/color}") if inteiro else _("COM CON")
        letreiro = Text(texto, size=126, color="#26343c", italic=True, layout="nobreak")
        renpy.show("campus_quadro_texto", what=Fixed(
            localidade_material_projetado(Fixed(letreiro, xysize=(1100, 220)), ((318, 262), (776, 168), (776, 262), (318, 324)), (1920, 1080)),
            xysize=(config.screen_width, config.screen_height)))

# Os planos novos soam como a sala. RW_AUDIO é lido em init 20.
init 21 python:
    for _g1_bg, _g1_base in (("campus_sala_estudo", "campus_sala_dia"), ("campus_sala_quadro", "campus_sala_dia"),
                             ("campus_sala_quadro_noite", "campus_sala_noite")):
        RW_AUDIO["bindings"]["bg " + _g1_bg] = RW_AUDIO["bindings"]["bg " + _g1_base]
