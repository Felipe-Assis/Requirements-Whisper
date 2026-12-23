# escritorios_profundidade.rpy
# -------------------------------
# ESCRITÓRIOS DAS ROTAS STARTUP E CORPORATIVO EM DOIS PLANOS
# -------------------------------
# "_aberto": a sala inteira, gente de corpo inteiro e nada na frente. É o plano da
# chegada e de quando as pessoas circulam.
# "_chegada": o plano próximo, à mesa. Fundo, personagens, móvel e primeiríssimo plano
# são imagens separadas (tools/cenarios/planos_escritorios.py) e o móvel fica na frente de quem está
# em cena. É o plano de quando a conversa se junta em volta de um objeto.
#
# O plano em uso é o próprio nome do bg: posições, móvel, tela do notebook e objetos do
# cena_olhar saem dele, e por isso acompanham save, carregamento e rollback. Um corte é
#     $ cam25_corta()
#     scene bg startup_coworking_chegada
#     show st_mentora neutral at planos_posicao(left_zoom)   # quem continua em cena
#     with corte_de_plano

image bg startup_coworking_aberto = bg_cobrir("images/bg/startup_coworking_manha.png")
# O calendário da Ingrid é o mesmo recorte nos dois planos.
image bg compasso_escritorio_aberto = Composite((1920, 1080), (0, 0), bg_cobrir("images/bg/compasso_escritorio_manha_ocupado.png"),
    (871, 262), "images/planos/calendario.webp")
image bg startup_coworking_chegada = "images/planos/startup_chegada_fundo.webp"
image bg compasso_escritorio_chegada = "images/planos/compasso_chegada_fundo.webp"

define corte_de_plano = Dissolve(0.8)

image st_mentora chegada = "images/characters/st_mentora/chegada.png"
image st_mobile chegada = "images/characters/st_mobile/chegada.png"
image co_mentora chegada = "images/characters/co_mentora/chegada.png"
image co_legado chegada = "images/characters/co_legado/chegada.png"

# Depois do registro de CENARIO_FRENTE (cenario_frente.rpy).
init 1 python:
    # "piso": (linha do horizonte, quanto o pé desce por unidade de zoom). Quem está
    # mais longe fica menor e pisa mais alto, na mesma perspectiva do fundo.
    # "pos": x e zoom de cada posição usual das cenas.
    # "meio": o móvel na frente das pessoas. Sem ele, os pés aparecem e ganham sombra.
    # "tela": quatro cantos da tela do notebook, tamanho da arte e largura do material.
    # "aberto": o notebook virado para nós. Na mesa ele fica de costas, para quem está atrás
    # dela, e só vira quando a cena mostra o que há na tela.
    CENARIO_PLANOS = {
        "startup_coworking_aberto": {
            "piso": (470, 1146),
            "pos": {"esquerda": (520, 0.48), "centro": (600, 0.48), "direita": (870, 0.48)},
            "tela": (((1161, 582), (1253, 594), (1227, 690), (1142, 669)), (1536, 1024), 960),
        },
        "compasso_escritorio_aberto": {
            "piso": (420, 1250),
            "pos": {"esquerda": (580, 0.48), "centro": (800, 0.48), "direita": (1040, 0.48)},
        },
        "startup_coworking_chegada": {
            "meio": "images/planos/startup_chegada_meio.webp", "piso": (460, 1105),
            "pos": {"esquerda": (610, 0.84), "centro": (980, 0.80), "direita": (1440, 0.74)},
            "tela": (((1077, 534), (1280, 534), (1265, 656), (1061, 656)), (1920, 1080), 1410),
            "aberto": "images/planos/startup_chegada_notebook_aberto.webp",
        },
        "compasso_escritorio_chegada": {
            "meio": "images/planos/compasso_chegada_meio.webp", "piso": (380, 1196),
            "pos": {"esquerda": (730, 0.82), "centro": (1110, 0.78), "direita": (1470, 0.75)},
        },
    }
    # Acima dos personagens (zorder 0); o que é pousado no móvel vem logo depois.
    MEIO_ZORDER, NO_MEIO_ZORDER = 40, 41

    # "some_ao_olhar": as peças coladas na câmera cobririam os objetos do cena_olhar.
    CENARIO_FRENTE["startup_coworking_chegada"] = {
        "arquivo": "images/planos/startup_chegada_frente.webp", "perto": 420.0, "desfoque": 2.0, "some_ao_olhar": True}
    CENARIO_FRENTE["compasso_escritorio_chegada"] = {
        "arquivo": "images/planos/compasso_chegada_frente.webp", "perto": 420.0, "desfoque": 2.0, "some_ao_olhar": True}

    def plano_nome():
        return " ".join(renpy.get_attributes("bg", layer="master") or ())

    def cenario_plano(nome=None):
        """Dados do plano em cena (ou do bg pedido); vazio nos outros cenários."""
        return CENARIO_PLANOS.get(nome or plano_nome(), {})

    def cenario_meio():
        """Arquivo do móvel na frente das pessoas, ou None."""
        return cenario_plano().get("meio")

    def planos_posicao(padrao, x=None):
        """A posição usual (left_zoom, center_zoom, right_zoom) na perspectiva do plano.
        x troca só o lugar, para a cena abrir espaço entre a pessoa e um objeto."""
        dados = cenario_plano()
        lugar = {left_zoom: "esquerda", center_zoom: "centro", right_zoom: "direita"}.get(padrao)
        if not dados or not lugar:
            return padrao
        usual, z = dados["pos"][lugar]
        x = usual if x is None else x
        horizonte, por_zoom = dados["piso"]
        return planos_pessoa(x, int(horizonte + por_zoom * z), z)

    def _planos_pes():
        """(x, y, zoom) de quem está de pé no plano aberto."""
        pes = []
        for tag in renpy.get_showing_tags("master"):
            for t in renpy.get_at_list(tag, layer="master") or []:
                lugar = getattr(getattr(t, "context", None), "context", {})
                if set(("x", "y", "z")) == set(lugar):
                    pes.append((lugar["x"], lugar["y"], lugar["z"]))
        return sorted(pes)

    def planos_sincroniza():
        # Como em frente_sincroniza: entra e sai na mesma transição do fundo.
        dados = cenario_plano()
        if dados and any(artefato_tela in (renpy.get_at_list(t, layer="master") or [])
                         for t in renpy.get_showing_tags("master")):
            dados = {}
        meio = dados.get("meio")
        if bool(meio) != bool(renpy.showing("cenario_meio")):
            if meio:
                renpy.show("cenario_meio", what=Image(meio), zorder=MEIO_ZORDER)
            else:
                renpy.hide("cenario_meio")
        # O nome guarda onde estão os pés: só troca a sombra quando alguém entra, sai ou anda.
        pes = _planos_pes() if dados and not meio else []
        nome = tuple("p%d_%d" % (x, y) for x, y, z in pes)
        if nome != tuple(renpy.get_attributes("planos_sombra", layer="master") or ()):
            renpy.hide("planos_sombra")
            if pes:
                sombras = [Transform("images/planos/sombra.webp", zoom=z * 1.6, anchor=(0.5, 0.5), pos=(x, int(y - 30 * z)))
                           for x, y, z in pes]
                renpy.show(("planos_sombra",) + nome, what=Fixed(*sombras, xysize=(config.screen_width, config.screen_height)),
                           behind=[t for t in renpy.get_showing_tags("master") if t not in CAM25_NO_FUNDO])

    config.start_interact_callbacks.append(planos_sincroniza)

transform planos_pessoa(x, y, z):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 1.0 ypos y
    zoom z
