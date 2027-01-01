# planos_reuniao.rpy
# -------------------------------
# SALA DE REUNIÕES DA TORRE EM DOIS PLANOS (co_05_entrevista)
# -------------------------------
# Aberto: "bg torre_reuniao_dia", a arte de sempre. A profundidade vem de cada
# pessoa estar a uma distância: quem chega entra pela porta, ao fundo.
# Próximo: "bg torre_reuniao_mesa", a mesma sala vista de quem está sentado à
# mesa. A mesa fica na frente das pessoas porque a conversa é em volta dela;
# não é moldura para usar em outras cenas.
# Montagem e medidas: tools/cenarios/torre_reuniao.py. Prompts:
# docs/evolucao25d/prompts/torre_reuniao.json.

image bg torre_reuniao_mesa = bg_cobrir("images/bg/profundidade/torre_reuniao_mesa.webp", largura=1920, altura=1080)

image co_supervisora mesa_neutral = "images/characters/co_supervisora/mesa_neutral.png"
image co_supervisora mesa_thinking = "images/characters/co_supervisora/mesa_thinking.png"
image co_solicitante mesa_neutral = "images/characters/co_solicitante/mesa_neutral.png"
image co_solicitante mesa_thinking = "images/characters/co_solicitante/mesa_thinking.png"

# Plano aberto, da câmera para a porta.
transform torre_aberto_perto:
    xanchor 0.5 xpos 1330 yanchor 0.0 ypos 158 zoom 0.6

transform torre_aberto_meio:
    xanchor 0.5 xpos 800 yanchor 0.0 ypos 212 zoom 0.52

transform torre_aberto_porta:
    xanchor 0.5 xpos 330 yanchor 0.0 ypos 268 zoom 0.43

init python:
    def torre_anda(x0, z0, x, z):
        """De um ponto a outro do piso do plano aberto, na perspectiva dos três lugares acima."""
        return pessoa_chega((x0, int(533 + 919 * z0), z0), (x, int(533 + 919 * z), z))

    def torre_chega(x, z):
        """Entra pela porta, à esquerda da tela."""
        return torre_anda(-180, z, x, z)

# Plano próximo: a escala é a da cadeira de cada lugar. As poses "mesa_*" já
# trazem a cadeira; Valéria fica de pé atrás da dela.
transform torre_mesa_de_pe:
    xanchor 0.5 xpos 505 yanchor 0.0 ypos 190 zoom 0.48

transform torre_mesa_centro:
    xanchor 0.5 xpos 930 yanchor 0.0 ypos 285 zoom 0.4967

transform torre_mesa_direita:
    xanchor 0.5 xpos 1575 yanchor 0.0 ypos 175 zoom 0.7292

init 1 python:
    # O tampo é nítido e está pouco à frente das pessoas.
    frente_registra("torre_reuniao_mesa", "torre_reuniao_mesa", perto=110.0, desfoque=0.0)
