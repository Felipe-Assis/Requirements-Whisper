# cenas_cafes.rpy
# -------------------------------
# CAFÉ E REFEITÓRIO EM DOIS PLANOS
# -------------------------------
# A cena abre no plano aberto, com o fundo de sempre e corpo inteiro, e corta uma
# vez para o plano próximo destes fundos. A arte sai de tools/cenarios/cafes.py.
# Os fundos têm nome próprio: as visitas do tempo livre não mudam.
#
# Café: a pessoa aceita o convite e se senta ao balcão, que corre para o fundo.
# As poses "cafe" são quadros do tamanho da tela, já cortados pela borda do
# balcão e com a sombra de contato. Mostre-as em cafe_lugar.
# Refeitório: salão aberto, sem móvel na frente. A profundidade vem da distância
# entre as pessoas: refeitorio_perto, refeitorio_meio e refeitorio_fundo.

image bg empresa_cafe_tarde_balcao = bg_cobrir("images/bg/profundidade/empresa_cafe_tarde_balcao.webp", largura=1672, altura=941)
image bg refeitorio_tarde_perto = bg_cobrir("images/bg/profundidade/refeitorio_tarde_perto.webp", largura=1672, altura=941)

image developer_coding cafe neutral = "images/characters/developer_coding/cafe_neutral.png"
image developer_coding cafe serious = "images/characters/developer_coding/cafe_serious.png"
image developer_coding cafe thinking = "images/characters/developer_coding/cafe_thinking.png"
image developer_test cafe enthusiastic = "images/characters/developer_test/cafe_enthusiastic.png"
image developer_test cafe confident = "images/characters/developer_test/cafe_confident.png"
image developer_test cafe thinking = "images/characters/developer_test/cafe_thinking.png"
image developer_quality cafe positive = "images/characters/developer_quality/cafe_positive.png"
image developer_ai cafe positive = "images/characters/developer_ai/cafe_positive.png"
image developer_quality bandeja positive = "images/characters/developer_quality/refeitorio_bandeja.png"

transform cafe_lugar:
    xanchor 0.0 xpos 0
    yanchor 0.0 ypos 0
    zoom 1.0

# Zoom e altura saem da perspectiva do fundo: linha do olho a 1,34 m do piso
# (y=362 na tela) e pessoa de 1,72 m. Quem fica mais longe encolhe e sobe junto
# com o piso; mudar só o zoom faria a pessoa flutuar.
transform refeitorio_perto:
    xanchor 0.5 xpos 540
    yanchor 0.0 ypos 60
    zoom 0.862

transform refeitorio_meio:
    xanchor 0.5 xpos 1230
    yanchor 0.0 ypos 176
    zoom 0.53

transform refeitorio_fundo:
    xanchor 0.5 xpos 900
    yanchor 0.0 ypos 236
    zoom 0.358

# A pose com a bandeja é um recorte até as coxas: fica entre perto e meio, para a
# bandeja aparecer acima da caixa de fala e o corte ficar atrás dela.
transform refeitorio_bandeja:
    xanchor 0.5 xpos 1200
    yanchor 0.0 ypos 136
    zoom 0.735

init 1 python:
    # Objetos sobre o balcão: andam só um pouco mais que as pessoas.
    frente_registra("empresa_cafe_balcao", "empresa_cafe_tarde_balcao", perto=60.0, desfoque=0.0)
    # Folhas do canteiro, só à esquerda; já vêm desfocadas na arte.
    frente_registra("refeitorio_planta", "refeitorio_tarde_perto", perto=140.0, desfoque=0.0)

    # As placas do refeitório são da parede: recuam com o fundo.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("servico_local",)

    # Objeto colado na câmera, já desfocado na arte. Fica na camada "frente", por
    # cima do balcão, e corre mais que ele quando a câmera anda.
    FRENTE_COLADA = {"empresa_cafe_tarde_balcao": "images/frente/empresa_cafe_balcao_perto.webp"}
    # Quanto ele anda a mais que o resto da camada.
    FRENTE_COLADA_EXTRA = 1.2

    def frente_colada_segue(trans, st, at):
        camera = renpy.game.context().scene_lists.camera_transform.get("frente")
        estado = getattr(camera, "state", None)
        x = getattr(estado, "xoffset", 0.0) or 0.0
        y = getattr(estado, "yoffset", 0.0) or 0.0
        z = getattr(estado, "zoom", 1.0) or 1.0
        trans.subpixel = True
        trans.align = (0.5, 0.5)
        trans.xoffset, trans.yoffset = x * FRENTE_COLADA_EXTRA, y * FRENTE_COLADA_EXTRA
        trans.zoom = 1.0 + (z - 1.0) * FRENTE_COLADA_EXTRA
        # Parada, só confere de vez em quando se a câmera saiu do lugar.
        return 0 if store.cam_ativo or x or y or z != 1.0 else 0.1

    def frente_colada_sincroniza():
        # Depois de frente_sincroniza, que limpa a camada quando o fundo muda.
        nome = " ".join(renpy.get_attributes("frente", layer="frente") or ())
        if nome in FRENTE_COLADA and not renpy.showing("frente_colada", layer="frente"):
            renpy.show("frente_colada", what=Transform(Image(FRENTE_COLADA[nome]), function=frente_colada_segue), layer="frente")

    config.start_interact_callbacks.append(frente_colada_sincroniza)
