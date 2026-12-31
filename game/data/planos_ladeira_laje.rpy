# F. A curva. O recorte deixa os picos dentro da tela e reserva o lado esquerdo à dupla.
# scene expression ladeira_laje(luz, aponta="samuel") as bg
# $ cam25_foco(0.45, 0.49, 1.09, t=0, prof=0.0, desfoque=0.0)
# $ cam25_foco(0.51, 0.49, 1.09, t=4.0, prof=0.0, desfoque=0.0)
# $ cam25_sai()

transform laje_barco:
    subpixel True
    linear 22.0 xoffset 64

transform laje_brilho:
    ease 2.0 alpha 0.60
    ease 2.4 alpha 1.0
    repeat

transform laje_fita:
    subpixel True
    ease 1.1 xoffset -2.0 yoffset 1.0
    ease 1.4 xoffset 0.0 yoffset 0.0
    repeat

# Bento e Pingo acabam de subir a curva e param; quem está na laje só chama depois.
transform laje_sobe:
    subpixel True
    offset (46, -15)
    linear 7.0 offset (0, 0)

init python:
    def ladeira_laje(luz="", dupla=True, aponta=None, curva=False, animar=True):
        """aponta pode ser 'samuel' ou 'yasmin'. curva inclui Bento e Pingo lá embaixo."""
        pasta = "images/planos_g2/ladeira/laje/"
        movimento = animar and persistent.vida_movimento and _preferences.transitions
        camadas = []
        for nome, z in (("ceu", 900), ("baia", 620), ("reflexo", 620), ("barco", 620),
                        ("cidade", 375), ("copas", 225), ("curva", 115), ("pontes", 65),
                        ("rabiola", 65), ("mureta", 0)):
            if nome == "reflexo" and not luz:
                continue
            plano = Transform(pasta + nome + luz + ".webp", crop=(0, 78, 1536, 864), zoom=1.25)
            if movimento:
                efeito = {"barco": laje_barco, "reflexo": laje_brilho, "rabiola": laje_fita}.get(nome)
                if efeito:
                    plano = efeito(plano)
            if curva and nome == "curva":
                bento = Fixed(
                    Transform("images/planos/sombra.webp", xysize=(108, 17), pos=(1735, 838), anchor=(0.5, 0.5)),
                    Transform(pasta + "bento.webp", pos=(1735, 837), anchor=(0.5, 1.0)))
                plano = Fixed(plano, laje_sobe(bento) if movimento else bento)
            camadas.append(ladeira_recuo(plano, z))

        if dupla:
            for pessoa, x, y, escala in (("samuel", 220, 960, 0.36), ("yasmin", 560, 1000, 0.39)):
                pose = "costas_apontando" if aponta == pessoa else "costas"
                arquivo = "images/characters/%s/%s.png" % (pessoa, pose)
                camadas.append(Transform("images/planos/sombra.webp", xysize=(181, 32),
                    anchor=(0.5, 0.5), pos=(x, y)))
                camadas.append(Transform(arquivo, zoom=escala, anchor=(0.5, 1514.0/1536), pos=(x, y)))
        return Fixed(*camadas)

    for _luz_laje in ("", "_dourada"):
        renpy.image("bg ladeira_laje" + _luz_laje, ladeira_laje(_luz_laje, dupla=False, animar=False))

init 21 python:
    for _luz_laje in ("", "_dourada"):
        RW_AUDIO["bindings"]["bg ladeira_laje" + _luz_laje] = RW_AUDIO["bindings"]["bg favor_pontes_entrada"]
