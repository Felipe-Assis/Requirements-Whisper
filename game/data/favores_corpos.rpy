# Somente lotes entregues; os retratos continuam separados da presença local.
image favor_nair neutral = "images/characters/favor_nair/neutral.png"
image favor_nair explicando = "images/characters/favor_nair/explicando.png"
image favor_nair reacao = "images/characters/favor_nair/reacao.png"
image favor_nair alternativo_neutral = "images/characters/favor_nair/alternativo_neutral.png"
image favor_nair alternativo_explicando = "images/characters/favor_nair/alternativo_explicando.png"
image favor_nair alternativo_reacao = "images/characters/favor_nair/alternativo_reacao.png"
image favor_ademar neutral = "images/characters/favor_ademar/neutral.png"
image favor_ademar explicando = "images/characters/favor_ademar/explicando.png"
image favor_ademar reacao = "images/characters/favor_ademar/reacao.png"
image favor_ademar alternativo_neutral = "images/characters/favor_ademar/alternativo_neutral.png"
image favor_ademar alternativo_explicando = "images/characters/favor_ademar/alternativo_explicando.png"
image favor_ademar alternativo_reacao = "images/characters/favor_ademar/alternativo_reacao.png"
image favor_nina neutral = "images/characters/favor_nina/neutral.png"
image favor_nina explicando = "images/characters/favor_nina/explicando.png"
image favor_nina reacao = "images/characters/favor_nina/reacao.png"
image favor_nina alternativo_neutral = "images/characters/favor_nina/alternativo_neutral.png"
image favor_nina alternativo_explicando = "images/characters/favor_nina/alternativo_explicando.png"
image favor_nina alternativo_reacao = "images/characters/favor_nina/alternativo_reacao.png"

image favor_dora neutral = "images/characters/favor_dora/neutral.png"
image favor_dora explicando = "images/characters/favor_dora/explicando.png"
image favor_dora reacao = "images/characters/favor_dora/reacao.png"
image favor_dora alternativo_neutral = "images/characters/favor_dora/alternativo_neutral.png"
image favor_dora alternativo_explicando = "images/characters/favor_dora/alternativo_explicando.png"
image favor_dora alternativo_reacao = "images/characters/favor_dora/alternativo_reacao.png"
image favor_iara neutral = "images/characters/favor_iara/neutral.png"
image favor_iara explicando = "images/characters/favor_iara/explicando.png"
image favor_iara reacao = "images/characters/favor_iara/reacao.png"
image favor_iara alternativo_neutral = "images/characters/favor_iara/alternativo_neutral.png"
image favor_iara alternativo_explicando = "images/characters/favor_iara/alternativo_explicando.png"
image favor_iara alternativo_reacao = "images/characters/favor_iara/alternativo_reacao.png"
image favor_lia neutral = "images/characters/favor_lia/neutral.png"
image favor_lia explicando = "images/characters/favor_lia/explicando.png"
image favor_lia reacao = "images/characters/favor_lia/reacao.png"
image favor_lia alternativo_neutral = "images/characters/favor_lia/alternativo_neutral.png"
image favor_lia alternativo_explicando = "images/characters/favor_lia/alternativo_explicando.png"
image favor_lia alternativo_reacao = "images/characters/favor_lia/alternativo_reacao.png"
image favor_guto neutral = "images/characters/favor_guto/neutral.png"
image favor_guto explicando = "images/characters/favor_guto/explicando.png"
image favor_guto reacao = "images/characters/favor_guto/reacao.png"
image favor_guto alternativo_neutral = "images/characters/favor_guto/alternativo_neutral.png"
image favor_guto alternativo_explicando = "images/characters/favor_guto/alternativo_explicando.png"
image favor_guto alternativo_reacao = "images/characters/favor_guto/alternativo_reacao.png"

# Apoios iniciais para canvas 1024×1536; validar superfícies na janela SDK.
# Atrás da mesa da feira (data/planos_g2.rpy): a toalha cobre da cintura para baixo.
transform favor_corpo_feira:
    subpixel True
    xanchor 0.5 xpos 1620
    yanchor 1.0 ypos 1180
    zoom 0.66

transform favor_corpo_cinema:
    xanchor 0.5 xpos 1280
    yanchor 1.0 ypos 1000
    zoom 0.47

transform favor_corpo_atelie:
    xanchor 0.5 xpos 580
    yanchor 1.0 ypos 970
    zoom 0.54

transform favor_corpo_varal_esquerda:
    xanchor 0.5 xpos 540
    yanchor 1.0 ypos 960
    zoom 0.55

transform favor_corpo_varal_direita:
    xanchor 0.5 xpos 1280
    yanchor 1.0 ypos 960
    zoom 0.55

transform favor_corpo_cozinha_esquerda:
    xanchor 0.5 xpos 580
    yanchor 1.0 ypos 960
    zoom 0.5

# Guto: compensar a linha dos pés medida sem alterar os PNGs.
transform favor_corpo_cozinha_direita(apoio=0):
    xanchor 0.5 xpos 1300
    yanchor 1.0 ypos (960 + int(round(apoio * 0.5)))
    zoom 0.5
