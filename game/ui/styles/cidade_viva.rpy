# cidade_viva.rpy
# -------------------------------
# CIDADE VIVA: como um plano da cidade se move na tela
# -------------------------------
# Cada plano (data/cidade_viva.rpy) é uma arte com três profundidades: a cena, a
# chuva e quem cruza perto da câmera. Tudo para com "Movimento: não" ou com as
# transições desligadas.

# A arte começa ampliada e o xalign fica entre 0 e 1: nunca sobra borda.
transform cidade_olhar(x0, y0, z0, x1, y1, z1, t=9.0):
    subpixel True
    xalign x0 yalign y0 zoom z0
    ease t xalign x1 yalign y1 zoom z1

# Balanço de quem está dentro do ônibus ou do metrô.
transform cidade_balanco:
    subpixel True
    zoom 1.012 xalign 0.5 yalign 0.5
    block:
        ease 0.45 yoffset 2.0
        ease 0.35 yoffset -1.5
        ease 0.60 yoffset 1.0
        ease 0.50 yoffset -2.0
        repeat

transform cidade_cruza(x0, x1, t):
    subpixel True
    yanchor 1.0 ypos 1340
    xpos x0
    parallel:
        linear t xpos x1
    parallel:
        block:
            ease 0.28 yoffset -9.0
            ease 0.28 yoffset 0.0
            repeat 6

transform cidade_cai(t):
    subpixel True
    xoffset 0 yoffset -1080
    linear t yoffset 0
    repeat
