# placa_kaua.rpy
# O aviso de 2010 que o Kauã emoldurou. Quem joga escolhe o texto da plaquinha na sexta da semana 2
# (co_08), e o quadro fica na parede do calendário da Ingrid da semana 3 até o fim.

# "tombado", "semana" ou "jorge". Vazio: save de antes desta escolha, e a parede fica sem quadro.
default co_placa_kaua = ""

init python:
    CO_PLACAS = {"tombado": _("Patrimônio tombado"), "semana": _("Era para trocar na semana seguinte"),
                 "jorge": _("Pergunte ao [NOME_CO_LEGADO] antes")}

    def co_placa_material(placa):
        """O quadro inteiro, 1200x760: papel impresso, moldura dourada e plaquinha."""
        return Composite((1200, 760),
            (0, 0), Solid("#3b2a12", xysize=(1200, 760)), (8, 8), Solid("#d8a23a", xysize=(1184, 744)),
            (8, 8), Solid("#f0cd74", xysize=(1184, 14)), (8, 8), Solid("#f0cd74", xysize=(14, 744)),
            (52, 52), Solid("#8a5f1c", xysize=(1096, 520)), (62, 62), Solid("#f7f3e8", xysize=(1076, 500)),
            (120, 120), letreiro_texto("--", 80, 60, 60, "#7a7466", centro=False),
            (120, 190), letreiro_texto("-- NAO MEXER - JT 2010", 960, 170, 96, "#29313a", centro=False, uma_linha=True),
            (120, 370), letreiro_texto("--", 80, 60, 60, "#7a7466", centro=False),
            (180, 606), Solid("#3b2a12", xysize=(840, 112)), (186, 612), Solid("#f0cd74", xysize=(828, 100)),
            (206, 618), letreiro_texto(__(CO_PLACAS[placa]), 788, 88, 52, "#33230c", uma_linha=True))

    def _co_placa_dd(st, at):
        return co_placa_material(co_placa_kaua or "tombado"), None

image quadro_kaua = DynamicDisplayable(_co_placa_dd)

# O pilar do calendário só aparece no plano das telas. O quadro entra no próprio fundo: a câmera, a
# troca de plano, o save e a volta já cuidam dele, e as cenas não precisam mostrar nada.
# As declarações "image" valem no init 500.
init 501 python:
    for _co_luz, _co_arte, _co_tom in (("manha", "compasso_chegada_fundo", "#fff6ec"), ("tarde", "compasso_chegada_fundo", "#fff6ec"),
                                       ("poente", "compasso_telas_poente_fundo", "#d2bfb4"), ("noite", "compasso_telas_noite_fundo", "#8f909c")):
        _co_arte = "images/planos/%s.webp" % _co_arte
        renpy.image(("bg", "compasso_escritorio_telas_" + _co_luz), ConditionSwitch(
            "co_placa_kaua", Composite((1920, 1080), (0, 0), _co_arte,
                (379, 259), Transform("quadro_kaua", xysize=(112, 71), matrixcolor=TintMatrix(_co_tom))),
            "True", _co_arte))
    del _co_luz, _co_arte, _co_tom

# Semana 3, segunda, depois do almoço: a primeira vez que o quadro aparece na parede.
label co_placa_parede:
    if not co_placa_kaua:
        return
    $ _co_placa = renpy.substitute(__(CO_PLACAS[co_placa_kaua]))
    show quadro_kaua at corp_artefato zorder 45
    with dissolve
    "{i}O “NAO MEXER” de 2010 já está na parede, impresso, com moldura dourada. Do lado do calendário da [NOME_CO_QUALIDADE] não coube, e ele ficou logo em cima.{/i}"
    "{i}Na plaquinha, bem alinhado: “[_co_placa]”.{/i}"
    hide quadro_kaua
    with dissolve
    return
