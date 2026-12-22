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

# Plano próximo: a escala é a da cadeira de cada lugar. As poses "mesa_*" já
# trazem a cadeira; Valéria fica de pé atrás da dela.
transform torre_mesa_de_pe:
    xanchor 0.5 xpos 505 yanchor 0.0 ypos 190 zoom 0.48

transform torre_mesa_centro:
    xanchor 0.5 xpos 930 yanchor 0.0 ypos 285 zoom 0.4967

transform torre_mesa_direita:
    xanchor 0.5 xpos 1575 yanchor 0.0 ypos 175 zoom 0.7292

init 1 python:
    # O tampo é nítido e está pouco à frente das pessoas. O plano aberto não tem
    # nada na frente: sai a coluna registrada em cenario_frente.rpy.
    frente_registra("torre_reuniao_mesa", "torre_reuniao_mesa", perto=110.0, desfoque=0.0)
    CENARIO_FRENTE.pop("torre_reuniao_dia", None)
