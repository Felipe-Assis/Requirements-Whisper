# As camadas ficam separadas para que o roteiro controle o movimento.
image bg gente_padaria_tarde = bg_cobrir("images/evolucao/gente/padaria_tarde.webp")
image bg gente_padaria_noite = bg_cobrir("images/evolucao/gente/padaria_noite.webp")
image bg gente_padaria_balcao = bg_cobrir("images/evolucao/gente/padaria_balcao.webp")
image bg gente_padaria_mesa = bg_cobrir("images/evolucao/gente/padaria_mesa.webp")

# Na vista geral, o tampo passa por (1350, 447). O vão da porta vai de x=470 a x=810.
image gente_atendente_1 = Transform("images/evolucao/gente/atendente_1.webp", xysize=(176, 264), crop=(0, 0, 1024, 1460))
image gente_atendente_2 = Transform("images/evolucao/gente/atendente_2.webp", xysize=(176, 264), crop=(0, 0, 1024, 1460))
image gente_passantes = Transform("images/evolucao/gente/passantes.webp", xysize=(175, 175))

# Vapor em camadas com base na bebida (1195, 540) e na cesta (1170, 550).
image gente_vapor_cafe = Transform("images/evolucao/convivencia/vapor.webp", zoom=1.25)
image gente_vapor_pao = Composite((700, 240),
    (0, 60), Transform("images/evolucao/convivencia/vapor.webp", xysize=(265, 180), alpha=.46),
    (180, 0), Transform("images/evolucao/convivencia/vapor.webp", xysize=(320, 235), xzoom=-1, alpha=.54),
    (455, 50), Transform("images/evolucao/convivencia/vapor.webp", xysize=(245, 180), alpha=.42))

init 11 python hide:
    SOMBRA_PLANOS["gente_padaria_tarde"] = ((330, 118), (59, 43, 48), .43)
    SOMBRA_PLANOS["gente_padaria_noite"] = ((-210, 78), (53, 39, 43), .36)

image favor_nina cinema_neutral = "images/evolucao/gente/nina_cinema_neutral.png"
image favor_nina cinema_explicando = "images/evolucao/gente/nina_cinema_explicando.png"
image favor_nina cinema_reacao = "images/evolucao/gente/nina_cinema_reacao.png"

# O figurino mantém o rosto e os pés das poses originais. Só o retrato muda de origem.
init 11 python hide:
    for pose in ("neutral", "explicando", "reacao"):
        base = "images/characters/favor_nina/alternativo_%s.png" % pose
        passeio = "images/evolucao/gente/nina_passeio_%s.png" % pose
        SOMBRA_SOLAS[passeio] = SOMBRA_SOLAS[base]
        ROSTOS[passeio] = ROSTOS[base]
    ROSTOS["images/evolucao/gente/nina_passeio_portrait.png"] = {
        nome: dict(peca, pos=[peca["pos"][0] - 238, peca["pos"][1]])
        for nome, peca in ROSTOS["images/evolucao/gente/nina_passeio_neutral.png"].items()
    }

image gente_nina passeio_neutral = rosto_vivo("images/evolucao/gente/nina_passeio_neutral.png", "favor_nina")
image gente_nina passeio_explicando = rosto_vivo("images/evolucao/gente/nina_passeio_explicando.png", "favor_nina")
image gente_nina passeio_reacao = rosto_vivo("images/evolucao/gente/nina_passeio_reacao.png", "favor_nina")
image gente_nina passeio_portrait = rosto_vivo("images/evolucao/gente/nina_passeio_portrait.png", "favor_nina")

init 11 python hide:
    SOMBRA_SOLAS.update({
        "images/evolucao/gente/nina_cinema_neutral.png": ((421.0, 1516, 50.8, -10.5), (600.5, 1509, 82.6, 0)),
        "images/evolucao/gente/nina_cinema_explicando.png": ((421.0, 1518, 51.8, -13.5), (600.0, 1511, 83.2, 0)),
        "images/evolucao/gente/nina_cinema_reacao.png": ((421.5, 1517, 51.3, -10.0), (601.5, 1510, 83.7, 0)),
    })

image bg gente_campo_chegada = bg_cobrir("images/evolucao/gente/campo_chegada.webp")
image bg gente_campo_beira = bg_cobrir("images/evolucao/gente/campo_beira.webp")
image bg gente_campo_gol = bg_cobrir("images/evolucao/gente/campo_gol.webp")
image bg gente_campo_mar = bg_cobrir("images/evolucao/gente/campo_mar.webp")

# Preserve as coordenadas do recorte na oficina e o zoom do roteiro em campo.
image gente_placar_quebrado = Transform("images/evolucao/gente/placar_quebrado.webp", xysize=(1536, 1024))
image gente_placar_consertado = Transform("images/evolucao/gente/placar_consertado.webp", xysize=(1536, 1024))
# O cartão verde já virado. Sem o conserto de quem joga, o seguinte fica preso por um aro só.
image gente_placar_virado = Transform("images/evolucao/gente/placar_virado.webp", xysize=(1536, 1024))
image gente_placar_torto = Transform("images/evolucao/gente/placar_torto.webp", xysize=(1536, 1024))
image gente_placar_cartao:
    Transform("images/evolucao/gente/placar_consertado.webp", crop=(458, 94, 228, 305), xysize=(415, 556))
    yanchor 0.0
    pause 0.5
    easein 0.4 yzoom 0.0
image gente_placar_virado_vivo = Composite((1536, 1024), (0, 0), "gente_placar_virado", (834, 171), "gente_placar_cartao")
image gente_placar_torto_vivo = Composite((1536, 1024), (0, 0), "gente_placar_torto", (834, 171), "gente_placar_cartao")
image gente_corrida_1 = "images/evolucao/gente/corrida_1.webp"
image gente_corrida_2 = "images/evolucao/gente/corrida_2.webp"
image gente_corrida_3 = "images/evolucao/gente/corrida_3.webp"
image gente_bola = Transform("images/evolucao/gente/bola.webp", xysize=(1254, 1254))
image gente_torcida = "images/evolucao/gente/torcida.webp"

# Entre os barcos e a mureta. Na tela, a faixa começa em (0, 555).
image gente_agua = Transform("images/evolucao/gente/campo_mar.webp", crop=(0, 524, 1536, 180), xysize=(1920, 225))

init 11 python hide:
    for plano in ("gente_campo_chegada", "gente_campo_beira", "gente_campo_gol"):
        SOMBRA_PLANOS[plano] = SOMBRA_PLANOS["copa_aterro_dia"]
    SOMBRA_PLANOS["gente_campo_mar"] = ((650, 115), (53, 36, 53), .52)

image bg gente_onibus = bg_cobrir("images/evolucao/gente/onibus.webp")
image bg gente_metro = bg_cobrir("images/evolucao/gente/metro.webp")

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

image gente_nina parado = "images/evolucao/gente/nina_parado.png"
image gente_antonio parado = "images/evolucao/gente/antonio_parado.png"
image gente_rafa parado = "images/evolucao/gente/rafa_parado.png"
image gente_joice parado = "images/evolucao/gente/joice_parado.png"
image gente_italo parado = "images/evolucao/gente/italo_parado.png"
image gente_rayane parado = "images/evolucao/gente/rayane_parado.png"
image gente_cesar parado = "images/evolucao/gente/cesar_parado.png"
image gente_kaua parado = "images/evolucao/gente/kaua_parado.png"
image gente_joice torcendo = "images/evolucao/gente/joice_torcendo.png"
image gente_nina comemorando = "images/evolucao/gente/nina_comemorando.png"
image gente_nina jogando = "images/evolucao/gente/nina_jogando.png"
image gente_antonio comemorando = "images/evolucao/gente/antonio_comemorando.png"
image gente_antonio jogando = "images/evolucao/gente/antonio_jogando.png"
image gente_rafa comemorando = "images/evolucao/gente/rafa_comemorando.png"
image gente_rafa jogando = "images/evolucao/gente/rafa_jogando.png"
image gente_joice comemorando = "images/evolucao/gente/joice_comemorando.png"
image gente_joice jogando = "images/evolucao/gente/joice_jogando.png"
image gente_italo comemorando = "images/evolucao/gente/italo_comemorando.png"
image gente_italo jogando = "images/evolucao/gente/italo_jogando.png"
image gente_rayane comemorando = "images/evolucao/gente/rayane_comemorando.png"
image gente_rayane jogando = "images/evolucao/gente/rayane_jogando.png"
image gente_cesar comemorando = "images/evolucao/gente/cesar_comemorando.png"
image gente_cesar jogando = "images/evolucao/gente/cesar_jogando.png"
image gente_kaua comemorando = "images/evolucao/gente/kaua_comemorando.png"
image gente_kaua jogando = "images/evolucao/gente/kaua_jogando.png"

init 11 python hide:
    SOMBRA_SOLAS.update({
        "images/evolucao/gente/nina_parado.png": ((421.0, 1513, 47.5, 6.5), (602.5, 1508, 76.1, -16.0)),
        "images/evolucao/gente/antonio_parado.png": ((326.5, 1518, 82.6, 49.0), (662.0, 1515, 109.1, -47.5)),
        "images/evolucao/gente/rafa_parado.png": ((384.5, 1497, 84.8, 29.0), (610.0, 1509, 62.6, -26.0)),
        "images/evolucao/gente/joice_parado.png": ((363.5, 1509, 68.6, 22.5), (636.5, 1509, 71.8, -32.0)),
        "images/evolucao/gente/italo_parado.png": ((379.5, 1513, 56.7, 18.5), (636.5, 1506, 103.1, -39.0)),
        "images/evolucao/gente/rayane_parado.png": ((310.0, 1514, 74.5, 42.0), (637.0, 1510, 99.4, -30.5)),
        "images/evolucao/gente/cesar_parado.png": ((379.0, 1498, 98.3, 45.5), (661.0, 1510, 78.8, -33.0)),
        "images/evolucao/gente/kaua_parado.png": ((377.5, 1498, 88.0, 38.5), (664.0, 1509, 75.6, -37.0)),
        "images/evolucao/gente/joice_torcendo.png": ((378.5, 1514, 56.7, 0), (616.0, 1514, 58.3, 0)),
        "images/evolucao/gente/nina_comemorando.png": ((371.0, 1512, 50.8, 26.5), (627.5, 1510, 78.3, -31.0)),
        "images/evolucao/gente/nina_jogando.png": ((141.0, 1509, 67.0, 60.0), (840.5, 1503, 108.5, -74.0)),
        "images/evolucao/gente/antonio_comemorando.png": ((328.0, 1517, 83.2, 43.5), (668.0, 1515, 110.2, -43.5)),
        "images/evolucao/gente/antonio_jogando.png": ((156, 1507, 47, 0),) * 2,
        "images/evolucao/gente/rafa_comemorando.png": ((345.5, 1506, 83.7, 47.0), (676.5, 1511, 83.7, -50.0)),
        "images/evolucao/gente/rafa_jogando.png": ((625, 1518, 70, 0),) * 2,
        "images/evolucao/gente/joice_comemorando.png": ((361.5, 1510, 68.6, 21.5), (650.0, 1510, 72.4, -34.0)),
        "images/evolucao/gente/joice_jogando.png": ((234, 1512, 75, 0),) * 2,
        "images/evolucao/gente/italo_comemorando.png": ((380.5, 1515, 57.8, 9.5), (636.5, 1507, 105.3, -43.0)),
        "images/evolucao/gente/italo_jogando.png": ((679, 1487, 105, 0),) * 2,
        "images/evolucao/gente/rayane_comemorando.png": ((310.5, 1515, 74.0, 37.5), (650.0, 1512, 95.0, -35.5)),
        "images/evolucao/gente/rayane_jogando.png": ((546, 1514, 94, 0),) * 2,
        "images/evolucao/gente/cesar_comemorando.png": ((373.0, 1501, 99.4, 44.5), (660.0, 1513, 85.3, -34.5)),
        "images/evolucao/gente/cesar_jogando.png": ((765, 1510, 60, 0),) * 2,
        "images/evolucao/gente/kaua_comemorando.png": ((378.5, 1498, 88.0, 32.0), (664.5, 1506, 78.3, -35.0)),
        "images/evolucao/gente/kaua_jogando.png": ((712, 1490, 72, 0),) * 2,
    })
