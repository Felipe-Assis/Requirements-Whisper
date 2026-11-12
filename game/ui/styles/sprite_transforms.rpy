# sprite_transforms.rpy
# -------------------------------
# TRANSFORMS DE SPRITES
# -------------------------------
# Reusable sprite-position transforms used by `show <char> at <transform>`.

transform sprite_zoom:
    zoom 0.55
    xalign 0.5
    yalign 1.0

# O corredor da baia Compasso fica entre as mesas frontais.
transform compasso_esquerda:
    xanchor 0.5 xpos 500
    yanchor 1.0 ypos 960
    zoom 0.5

transform compasso_direita:
    xanchor 0.5 xpos 1000
    yanchor 1.0 ypos 960
    zoom 0.5

transform compasso_centro:
    xanchor 0.5 xpos 750
    yanchor 1.0 ypos 960
    zoom 0.5

transform compasso_meio_esquerda:
    xanchor 0.5 xpos 650
    yanchor 1.0 ypos 960
    zoom 0.5

transform compasso_meio_direita:
    xanchor 0.5 xpos 850
    yanchor 1.0 ypos 960
    zoom 0.5

# Busto remoto fica acima até da caixa ampliada (topo em y648).
transform retrato_remoto:
    xanchor 0.0
    xpos 80
    yanchor 1.0
    ypos 624
    zoom 0.6

# Pé no piso do plano médio, antes da mesa em primeiro plano.
transform campus_pessoa:
    xanchor 0.5
    xpos 960
    yanchor 1.0
    ypos 660
    zoom 0.31

transform clinica_profissional:
    xanchor 0.5
    xpos 530
    yanchor 1.0
    ypos 840
    zoom 0.43

# O balcão cobre a parte inferior; o recorte termina na borda do tampo.
transform recepcao_balcao:
    crop (0, 0, 1024, 800)
    zoom 0.28
    xanchor 0.5
    xpos 1060
    yanchor 1.0
    ypos 520

transform left_zoom:
    xalign 0.0
    yalign 1.0
    zoom 0.6


transform left_zoom_2:
    xalign 0.2
    yalign 1.0
    zoom 0.6

transform center_zoom:
    xalign 0.5
    yalign 1.0
    zoom 0.6

transform right_zoom:
    xalign 1.0
    yalign 1.0
    zoom 0.6

transform right_zoom2:
    xalign 0.8
    yalign 1.0
    zoom 0.6
