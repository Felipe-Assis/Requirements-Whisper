# escritorios_profundidade.rpy
# -------------------------------
# CHEGADA NOS ESCRITÓRIOS DAS ROTAS STARTUP E CORPORATIVO, EM PLANOS
# -------------------------------
# Fundo, personagens, móvel e primeiríssimo plano são imagens separadas
# (tools/cenarios/planos.py). O móvel fica na frente de quem está em cena;
# por isso a personagem fica dentro da sala, e não colada sobre ela.

image bg startup_coworking_chegada = "images/planos/startup_chegada_fundo.webp"
image bg compasso_escritorio_chegada = "images/planos/compasso_chegada_fundo.webp"

image st_mentora chegada = "images/characters/st_mentora/chegada.png"
image st_mobile chegada = "images/characters/st_mobile/chegada.png"
image co_mentora chegada = "images/characters/co_mentora/chegada.png"
image co_legado chegada = "images/characters/co_legado/chegada.png"

# Depois do registro de CENARIO_FRENTE (cenario_frente.rpy).
init 1 python:
    # "piso": (linha do horizonte, quanto o pé desce por unidade de zoom). Quem está
    # mais longe fica menor e pisa mais alto, na mesma perspectiva do fundo.
    # "pos": x e zoom de cada posição usual das cenas.
    CENARIO_MEIO = {
        "startup_coworking_chegada": {
            "arquivo": "images/planos/startup_chegada_meio.webp", "piso": (460, 1105),
            "pos": {"esquerda": (610, 0.84), "centro": (980, 0.80), "direita": (1440, 0.74)},
        },
        "compasso_escritorio_chegada": {
            "arquivo": "images/planos/compasso_chegada_meio.webp", "piso": (380, 1196),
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

    def cenario_meio():
        """Dados do móvel do cenário em cena, ou None."""
        return CENARIO_MEIO.get(" ".join(renpy.get_attributes("bg", layer="master") or ()))

    def planos_posicao(padrao, x=None):
        """A posição usual (left_zoom, center_zoom, right_zoom) na perspectiva do cenário.
        x troca só o lugar, para a cena abrir espaço entre a pessoa e um objeto."""
        dados = cenario_meio()
        lugar = {left_zoom: "esquerda", center_zoom: "centro", right_zoom: "direita"}.get(padrao)
        if not dados or not lugar:
            return padrao
        usual, z = dados["pos"][lugar]
        x = usual if x is None else x
        horizonte, por_zoom = dados["piso"]
        return planos_pessoa(x, int(horizonte + por_zoom * z), z)

    def meio_sincroniza():
        # Como em frente_sincroniza: entra e sai na mesma transição do fundo.
        dados = cenario_meio()
        if dados and any(artefato_tela in (renpy.get_at_list(t, layer="master") or [])
                         for t in renpy.get_showing_tags("master")):
            dados = None
        if bool(dados) != renpy.showing("cenario_meio"):
            if dados:
                renpy.show("cenario_meio", what=Image(dados["arquivo"]), zorder=MEIO_ZORDER)
            else:
                renpy.hide("cenario_meio")

    config.start_interact_callbacks.append(meio_sincroniza)

transform planos_pessoa(x, y, z):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 1.0 ypos y
    zoom z
