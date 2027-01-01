# F. A curva. O recorte deixa os picos dentro da tela e reserva o lado esquerdo à dupla.
# scene expression ladeira_laje(luz, aponta="samuel") as bg
# $ cam25_foco(0.45, 0.49, 1.09, t=0, prof=0.0, desfoque=0.0)
# $ cam25_foco(0.51, 0.49, 1.09, t=4.0, prof=0.0, desfoque=0.0)
# $ cam25_sai()

# Bento e Pingo acabam de subir a curva e param; quem está na laje só chama depois.
transform laje_sobe:
    subpixel True
    offset (46, -15)
    linear 7.0 offset (0, 0)

init python:
    LAJE_ACASOS = {"rajada": 5.5, "aves": 24.0}
    LAJE_SOLTAS = {"bando": (112, 190)}
    LAJE_BARCO = {"lugar": (1040, 348), "casco": (10, 24.5), "vel": 2.6, "some": 1600, "volta": 715}

    def laje_viva(nome, luz, parado, lugar):
        """A camada da vista com o que se mexe nela."""
        pasta, ar = "images/planos_g2/ladeira/laje/", LADEIRA_AR + "laje"
        k = {"quadro": (0, 78, 1536), "parado": parado, "lugar": lugar}
        if nome == "ceu":
            return RwNuvens(pasta + "ceu%s.webp" % luz, {"ceu": ar + luz + "_ceu.webp", "nuvens": ar + luz + "_nuvens.webp",
                "volta": 3072, "vel": (6.5, 3.5)}, caixa=(0, 0, 1536, 360), **k)
        if nome == "agua":
            agua = {"agua": ar + "_baia" + luz + "_agua.webp", "onde": (0, 300, 1536, 540), "horizonte": 319,
                "sol": (1.0, .84, .58) if luz else (.95, 1.0, 1.0), "barco": dict(LAJE_BARCO, arquivo=ar + "_barco%s.webp" % luz)}
            if luz:
                agua["reflexo"] = pasta + "reflexo_dourada.webp"
            return RwBaia(pasta + "baia%s.webp" % luz, agua, caixa=(0, 322, 1536, 520), **k)
        caixa, k2 = {
            "baia": ((0, 120, 1536, 540), {"solta": 3, "nuvem": (.16, 210.0, .10, 0)}),
            "cidade": ((0, 120, 1536, 600), {"solta": 3, "nuvem": (.26, 230.0, .14, 60)}),
            "copas": ((0, 130, 1536, 780), {"solta": 3, "nuvem": (.26, 260.0, .15, 0)}),
            "curva": ((0, 320, 1536, 880), {"solta": 1, "nuvem": (.22, 330.0, .17, -90)}),
            "pontes": ((480, 340, 1440, 860), {"solta": 1, "nuvem": (.22, 330.0, .17, -90)}),
            "rabiola": ((1040, 480, 1280, 680), {"solta": 2}),
            "mureta": ((0, 660, 1536, 1024), {}),
        }[nome]
        return RwAr(pasta + nome + luz + ".webp", ar + "_" + nome + luz, caixa, **dict(k, **k2))

    def ladeira_laje(luz="", dupla=True, aponta=None, curva=False, animar=True):
        """aponta pode ser 'samuel' ou 'yasmin'. curva inclui Bento e Pingo lá embaixo."""
        pasta = "images/planos_g2/ladeira/laje/"
        movimento = animar and persistent.vida_movimento and _preferences.transitions
        lugar = ("ladeira_laje" + luz, LAJE_ACASOS)
        camadas = []
        for nome, z in (("ceu", 900), ("baia", 620), ("reflexo", 620), ("barco", 620),
                        ("cidade", 375), ("copas", 225), ("curva", 115), ("pontes", 65),
                        ("rabiola", 65), ("mureta", 0)):
            if nome == "reflexo" and (animar or not luz) or nome == "barco" and animar:
                continue
            parado = lambda nome: Transform(pasta + nome + luz + ".webp", crop=(0, 78, 1536, 864), zoom=1.25)
            plano = parado(nome)
            if animar:
                plano = laje_viva(nome, luz, plano, lugar)
                if nome == "baia":
                    # A água e o barco por cima do morro e da baía, na mesma distância.
                    agua = [parado("reflexo")] * bool(luz) + [parado("barco")]
                    camadas += [ladeira_recuo(plano, z), ladeira_recuo(laje_viva("agua", luz, Fixed(*agua), lugar), z)]
                    camadas.append(ladeira_recuo(RwSoltas(LAJE_SOLTAS, quadro=(0, 78, 1536), lugar=lugar), z))
                    continue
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
