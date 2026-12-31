# As camadas ficam separadas para que o roteiro controle o movimento.
image bg gente_padaria_tarde = Transform("images/evolucao/gente/padaria_tarde.png", xysize=(1920, 1080), fit="cover")
image bg gente_padaria_noite = Transform("images/evolucao/gente/padaria_noite.png", xysize=(1920, 1080), fit="cover")
image bg gente_padaria_balcao = Transform("images/evolucao/gente/padaria_balcao.png", xysize=(1920, 1080), fit="cover")
image bg gente_padaria_mesa = Transform("images/evolucao/gente/padaria_mesa.png", xysize=(1920, 1080), fit="cover")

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
