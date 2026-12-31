# As camadas ficam separadas para que o roteiro controle o movimento.
image bg gente_padaria_tarde = bg_cobrir("images/evolucao/gente/padaria_tarde.png")
image bg gente_padaria_noite = bg_cobrir("images/evolucao/gente/padaria_noite.png")
image bg gente_padaria_balcao = bg_cobrir("images/evolucao/gente/padaria_balcao.png")
image bg gente_padaria_mesa = bg_cobrir("images/evolucao/gente/padaria_mesa.png")

# Na vista geral, o tampo passa por (1350, 447). O vão da porta vai de x=470 a x=810.
image gente_atendente_1 = Transform("images/evolucao/gente/atendente_1.png", xysize=(176, 264), crop=(0, 0, 1024, 1460))
image gente_atendente_2 = Transform("images/evolucao/gente/atendente_2.png", xysize=(176, 264), crop=(0, 0, 1024, 1460))
image gente_passantes = Transform("images/evolucao/gente/passantes.png", xysize=(175, 175))

# Vapor em camadas com base na bebida (1195, 540) e na cesta (1170, 550).
image gente_vapor_cafe = Transform("images/evolucao/convivencia/vapor.webp", zoom=1.25)
image gente_vapor_pao = Composite((700, 240),
    (0, 60), Transform("images/evolucao/convivencia/vapor.webp", xysize=(265, 180), alpha=.46),
    (180, 0), Transform("images/evolucao/convivencia/vapor.webp", xysize=(320, 235), xzoom=-1, alpha=.54),
    (455, 50), Transform("images/evolucao/convivencia/vapor.webp", xysize=(245, 180), alpha=.42))

init 11 python hide:
    SOMBRA_PLANOS["gente_padaria_tarde"] = ((330, 118), (59, 43, 48), .43)
    SOMBRA_PLANOS["gente_padaria_noite"] = ((-210, 78), (53, 39, 43), .36)

image gente_nina cinema_neutral = "images/evolucao/gente/nina_cinema_neutral.png"
image gente_nina cinema_explicando = "images/evolucao/gente/nina_cinema_explicando.png"
image gente_nina cinema_reacao = "images/evolucao/gente/nina_cinema_reacao.png"

init 11 python hide:
    SOMBRA_SOLAS.update({
        "images/evolucao/gente/nina_cinema_neutral.png": ((421.0, 1516, 50.8, -10.5), (600.5, 1509, 82.6, 0)),
        "images/evolucao/gente/nina_cinema_explicando.png": ((421.0, 1518, 51.8, -13.5), (600.0, 1511, 83.2, 0)),
        "images/evolucao/gente/nina_cinema_reacao.png": ((421.5, 1517, 51.3, -10.0), (601.5, 1510, 83.7, 0)),
    })

image bg gente_campo_chegada = bg_cobrir("images/evolucao/gente/campo_chegada.png")
image bg gente_campo_beira = bg_cobrir("images/evolucao/gente/campo_beira.png")
image bg gente_campo_gol = bg_cobrir("images/evolucao/gente/campo_gol.png")
image bg gente_campo_mar = bg_cobrir("images/evolucao/gente/campo_mar.png")

image gente_placar_quebrado = "images/evolucao/gente/placar_quebrado.png"
image gente_placar_consertado = "images/evolucao/gente/placar_consertado.png"
image gente_corrida_1 = "images/evolucao/gente/corrida_1.png"
image gente_corrida_2 = "images/evolucao/gente/corrida_2.png"
image gente_corrida_3 = "images/evolucao/gente/corrida_3.png"
image gente_bola = "images/evolucao/gente/bola.png"
image gente_torcida = "images/evolucao/gente/torcida.png"

# Entre os barcos e a mureta. Na tela, a faixa começa em (0, 555).
image gente_agua = Transform("images/evolucao/gente/campo_mar.png", crop=(0, 524, 1536, 180), xysize=(1920, 225))

init 11 python hide:
    for plano in ("gente_campo_chegada", "gente_campo_beira", "gente_campo_gol"):
        SOMBRA_PLANOS[plano] = SOMBRA_PLANOS["copa_aterro_dia"]
    SOMBRA_PLANOS["gente_campo_mar"] = ((650, 115), (53, 36, 53), .52)

image bg gente_onibus = bg_cobrir("images/evolucao/gente/onibus.png")
image bg gente_metro = bg_cobrir("images/evolucao/gente/metro.png")

# Apoios manuais nas poses sentadas e quando a barra ou as rodas chegam ao chão.

image gente_sergio caminho = "images/evolucao/gente/sergio_caminho.png"
image gente_nara caminho = "images/evolucao/gente/nara_caminho.png"
image gente_italo caminho = "images/evolucao/gente/italo_caminho.png"
image gente_ademar caminho = "images/evolucao/gente/ademar_caminho.png"
image gente_nair caminho = "images/evolucao/gente/nair_caminho.png"
image gente_iara caminho = "images/evolucao/gente/iara_caminho.png"

init 11 python hide:
    SOMBRA_SOLAS.update({
        "images/evolucao/gente/sergio_caminho.png": ((205, 1483, 109, 60), (408, 1509, 105, 54)),
        "images/evolucao/gente/nara_caminho.png": ((211, 1495, 68, 70), (316, 1513, 88, 46)),
        "images/evolucao/gente/italo_caminho.png": ((394, 1509, 58, 11), (624, 1503, 101, -42)),
        "images/evolucao/gente/ademar_caminho.png": ((225, 1493, 110, 48), (449, 1517, 99, 49)),
        "images/evolucao/gente/nair_caminho.png": ((426, 1509, 70, -20), (627, 1491, 98, -40)),
        "images/evolucao/gente/iara_caminho.png": ((376.5, 1515, 55.6, 51.5), (599.5, 1509, 77.2, -38.5)),
    })
