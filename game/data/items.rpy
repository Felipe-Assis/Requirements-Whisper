# items.rpy
# optimize_bounds=False: o recorte automático destas imagens encosta só em uma parte das bordas, e o motor
# lia fora da memória ao reduzi-las no desenho por software (queda 0xc0000005, docs/APRENDIZADOS.md).

# Alarme
image item alarme = Transform(Image("items/alarme.png", optimize_bounds=False), zoom=0.35)
image item alarme_small = Transform(Image("items/alarme.png", optimize_bounds=False), zoom=0.2)
image item alarme_idle = Transform(Image("items/alarme.png", optimize_bounds=False), xysize=(128, 128))
image item alarme_hover = Transform(Image("items/alarme.png", optimize_bounds=False), xysize=(128, 128))

# Armário
image item armario = Transform("items/armario.png", zoom=0.35)
image item armario_small = Transform("items/armario.png", zoom=0.2)
image item armario_idle = Transform("items/armario.png", xysize=(128, 128))
image item armario_hover = Transform("items/armario.png", xysize=(128, 128))

# Bloco de notas
image item bloco_de_notas = Transform("images/evolucao/objetos/bloco_de_notas.png", xysize=(440, 440), fit="contain")
image item bloco_de_notas_small = Transform("images/evolucao/objetos/bloco_de_notas.png", xysize=(220, 220), fit="contain")
image item bloco_de_notas_idle = Transform("images/evolucao/objetos/bloco_de_notas.png", xysize=(128, 128), fit="contain")
image item bloco_de_notas_hover = Transform("images/evolucao/objetos/bloco_de_notas.png", xysize=(128, 128), fit="contain")

# Caneta
image item caneta = Transform("images/evolucao/objetos/caneta.png", xysize=(440, 440), fit="contain")
image item caneta_small = Transform("images/evolucao/objetos/caneta.png", xysize=(220, 220), fit="contain")
image item caneta_idle = Transform("images/evolucao/objetos/caneta.png", xysize=(128, 128), fit="contain")
image item caneta_hover = Transform("images/evolucao/objetos/caneta.png", xysize=(128, 128), fit="contain")

# Celular
image item celular = Transform("images/evolucao/objetos/celular.png", xysize=(440, 440), fit="contain")
image item celular_small = Transform("images/evolucao/objetos/celular.png", xysize=(220, 220), fit="contain")
image item celular_idle = Transform("images/evolucao/objetos/celular.png", xysize=(128, 128), fit="contain")
image item celular_hover = Transform("images/evolucao/objetos/celular.png", xysize=(128, 128), fit="contain")

# Mochila (ícone principal do inventário)
image mochila = "items/mochila.png"
image item mochila = Transform("items/mochila.png", zoom=0.35)
image item mochila_small = Transform("items/mochila.png", zoom=0.2)
image item mochila_idle = Transform("items/mochila.png", xysize=(128, 128))
image item mochila_hover = Transform("items/mochila.png", xysize=(128, 128))

# Mochila aberta vazia
image item mochila_aberta_vazia = Transform("items/mochila_aberta_vazia.png", zoom=0.35)
image item mochila_aberta_vazia_small = Transform("items/mochila_aberta_vazia.png", zoom=0.2)
image item mochila_aberta_vazia_idle = Transform("items/mochila_aberta_vazia.png", xysize=(128, 128))
image item mochila_aberta_vazia_hover = Transform("items/mochila_aberta_vazia.png", xysize=(128, 128))

# Mochila aberta com o kit completo (cinco objetos); posse parcial usa a vazia
# mais o resumo escrito, sem mostrar objetos que a pessoa ainda não tem.
image item mochila_aberta_completa = Transform(Image("images/evolucao/jogabilidade/mochila_aberta_completa.png", optimize_bounds=False), zoom=0.35)
image item mochila_aberta_completa_small = Transform(Image("images/evolucao/jogabilidade/mochila_aberta_completa.png", optimize_bounds=False), zoom=0.2)
image item mochila_aberta_completa_idle = Transform(Image("images/evolucao/jogabilidade/mochila_aberta_completa.png", optimize_bounds=False), xysize=(128, 128), fit="contain")
image item mochila_aberta_completa_hover = Transform(Image("images/evolucao/jogabilidade/mochila_aberta_completa.png", optimize_bounds=False), xysize=(128, 128), fit="contain")

# Mochila com água
image item mochila_com_agua = Transform("items/mochila_com_agua.png", zoom=0.35)
image item mochila_com_agua_small = Transform("items/mochila_com_agua.png", zoom=0.2)
image item mochila_com_agua_idle = Transform("items/mochila_com_agua.png", xysize=(128, 128))
image item mochila_com_agua_hover = Transform("items/mochila_com_agua.png", xysize=(128, 128))

# Mochila com notebook
image item mochila_com_notebook = Transform("items/mochila_com_notebook.png", zoom=0.35)
image item mochila_com_notebook_small = Transform("items/mochila_com_notebook.png", zoom=0.2)
image item mochila_com_notebook_idle = Transform("items/mochila_com_notebook.png", xysize=(128, 128))
image item mochila_com_notebook_hover = Transform("items/mochila_com_notebook.png", xysize=(128, 128))


# Notebook fechado
image item notebook = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(440, 440), fit="contain")
image item notebook_idle = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(128, 128), fit="contain")
image item notebook_hover = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(128, 128), fit="contain")


# Notebook aberto
image item notebook_aberto = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(440, 440), fit="contain")
image item notebook_aberto_small = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(220, 220), fit="contain")
image item notebook_aberto_idle = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(128, 128), fit="contain")
image item notebook_aberto_hover = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(128, 128), fit="contain")

# Notebook fechado
image item notebook_fechado = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(440, 440), fit="contain")
image item notebook_fechado_small = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(220, 220), fit="contain")
image item notebook_fechado_idle = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(128, 128), fit="contain")
image item notebook_fechado_hover = Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(128, 128), fit="contain")


# Notebook aberto sobre a mesa do quarto: luz de manhã ou à noite (18h às 6h,
# a mesma regra de time_period). Usado só pelo transform notebook_na_mesa.
image item notebook_mesa = ConditionSwitch(
    # Cozinha acesa: a versão de noite é azulada, da penumbra do quarto.
    "renpy.showing('bg cozinha_noite')", Transform("images/evolucao/jogabilidade/notebook_mesa_manha.png", matrixcolor=TintMatrix("#e2cec4")),
    "time_period() == 'noite'", "images/evolucao/jogabilidade/notebook_mesa_noite.png",
    "True", "images/evolucao/jogabilidade/notebook_mesa_manha.png")


# Garrafinha
image item garrafinha = Transform(ConditionSwitch(
    "garrafinha_cheia", "images/evolucao/objetos/garrafinha.png",
    "True", "images/evolucao/objetos/garrafinha_vazia.png"), xysize=(440, 440), fit="contain")
image item garrafinha_small = Transform(ConditionSwitch(
    "garrafinha_cheia", "images/evolucao/objetos/garrafinha.png",
    "True", "images/evolucao/objetos/garrafinha_vazia.png"), xysize=(220, 220), fit="contain")
image item garrafinha_idle = Transform(ConditionSwitch(
    "garrafinha_cheia", "images/evolucao/objetos/garrafinha.png",
    "True", "images/evolucao/objetos/garrafinha_vazia.png"), xysize=(128, 128), fit="contain")
image item garrafinha_hover = Transform(ConditionSwitch(
    "garrafinha_cheia", "images/evolucao/objetos/garrafinha.png",
    "True", "images/evolucao/objetos/garrafinha_vazia.png"), xysize=(128, 128), fit="contain")
