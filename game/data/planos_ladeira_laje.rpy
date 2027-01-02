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

    def laje_viva(nome, luz, parado, lugar, noite=False):
        """A camada da vista com o que se mexe nela."""
        pasta, ar = "images/planos_g2/ladeira/laje/", LADEIRA_AR + "laje"
        k = {"quadro": (0, 78, 1536), "parado": parado, "lugar": lugar}
        if nome == "ceu":
            return RwNuvens(pasta + "ceu%s.webp" % luz, {"ceu": ar + luz + "_ceu.webp", "nuvens": ar + luz + "_nuvens.webp",
                "volta": 3072, "vel": (6.5, 3.5)}, caixa=(0, 0, 1536, 360), **k)
        if nome == "agua":
            agua = {"agua": ar + "_baia" + luz + "_agua.webp", "onde": (0, 300, 1536, 540), "horizonte": 319,
                "sol": (1.0, .84, .58) if luz else (.95, 1.0, 1.0), "barco": dict(LAJE_BARCO, arquivo=ar + "_barco%s.webp" % luz)}
            if noite:
                agua["sol"] = (.25, .24, .20)
                agua["reflexo"] = ar + "_reflexo.webp"
            elif luz:
                agua["reflexo"] = pasta + "reflexo_dourada.webp"
            return RwBaia(pasta + "baia%s.webp" % luz, agua, caixa=(0, 322, 1536, 520), **k)
        caixa, k2 = {
            "baia": ((0, 120, 1536, 540), {"solta": 3, "nuvem": (.16, 210.0, .10, 0)}),
            "cidade": ((0, 120, 1536, 600), {"solta": 3, "nuvem": (.26, 230.0, .14, 60)}),
            "copas": ((0, 130, 1536, 780), {"solta": 3, "nuvem": (.26, 260.0, .15, 0)}),
            "curva": ((0, 320, 1536, 880), {"solta": 1, "nuvem": (.22, 330.0, .17, -90)}),
            "pontes": ((480, 340, 1440, 860), {"solta": 1, "nuvem": (.26, 260.0, .15, 0)}),
            "rabiola": ((1040, 480, 1280, 680), {"solta": 2}),
            "mureta": ((0, 660, 1536, 1024), {}),
        }[nome]
        if noite:
            k2.pop("nuvem", None)
        return RwAr(pasta + nome + luz + ".webp", ar + "_" + nome + luz, caixa, cada=.03, **dict(k, **k2))

    def ladeira_laje(luz="", dupla=True, aponta=None, curva=False, animar=True):
        """aponta pode ser 'samuel' ou 'yasmin'. curva inclui Bento e Pingo lá embaixo."""
        noite = luz == "_noite"
        if noite:
            luz = ""
        pasta = "images/planos_g2/ladeira/laje/"
        movimento = animar and persistent.vida_movimento and _preferences.transitions
        lugar = ("ladeira_laje" + luz, LAJE_ACASOS)
        camadas = []
        parado = lambda nome: Transform(pasta + nome + luz + ".webp", crop=(0, 78, 1536, 864), zoom=1.25)
        for z, nomes in ((900, ("ceu",)), (620, ("baia", "reflexo", "barco")), (375, ("cidade",)), (225, ("copas",)),
                         (115, ("curva",)), (65, ("pontes", "rabiola")), (0, ("mureta",))):
            planos = [parado(nome) for nome in nomes if luz or nome != "reflexo"]
            if noite and "baia" in nomes:
                planos.insert(1, Transform(LADEIRA_AR + "laje_reflexo.webp", crop=(0, 78, 1536, 864), zoom=1.25))
            if animar and "baia" in nomes:
                # A água e o barco por cima do morro e da baía.
                planos = [laje_viva("baia", luz, planos[0], lugar, noite), laje_viva("agua", luz, Fixed(*planos[1:]), lugar, noite),
                    RwSoltas(LAJE_SOLTAS, quadro=(0, 78, 1536), lugar=lugar)]
            elif animar:
                planos = [laje_viva(nome, luz, plano, lugar, noite) for nome, plano in zip(nomes, planos)]
            if curva and "curva" in nomes:
                bento = Fixed(
                    Transform("images/planos/sombra.webp", xysize=(108, 17), pos=(1735, 838), anchor=(0.5, 0.5)),
                    Transform(pasta + "bento.webp", pos=(1735, 837), anchor=(0.5, 1.0)))
                planos.append(laje_sobe(bento) if movimento else bento)
            camada = Fixed(*planos) if len(planos) > 1 else planos[0]
            if noite:
                # A luz fica fora do filtro azul, mas recua com o prédio que a emite.
                base = nomes[0]
                camada = Transform(camada, matrixcolor=TintMatrix("#36477a")) if base == "ceu" else ladeira_anoitecer(camada)
                if base in ("baia", "cidade", "pontes"):
                    arquivo = LADEIRA_AR + "laje_luz_" + base + ".webp"
                    luzes = Transform(arquivo, crop=(0, 78, 1536, 864), zoom=1.25)
                    if animar and base != "pontes":
                        luzes = RwAr(arquivo, LADEIRA_AR + "laje_luz_noite", (0, 200, 1536, 540),
                            (0, 78, 1536), noite=True, parado=luzes, lugar=lugar, cada=.1)
                    camada = Fixed(camada, luzes)
            camadas.append(ladeira_recuo(camada, z))

        if dupla:
            for pessoa, x, y, escala in (("samuel", 220, 960, 0.36), ("yasmin", 560, 1000, 0.39)):
                pose = "costas_apontando" if aponta == pessoa else "costas"
                arquivo = "images/characters/%s/%s.png" % (pessoa, pose)
                camadas.append(Transform("images/planos/sombra.webp", xysize=(181, 32),
                    anchor=(0.5, 0.5), pos=(x, y)))
                camadas.append(Transform(ladeira_anoitecer(arquivo) if noite else arquivo, zoom=escala, anchor=(0.5, 1514.0/1536), pos=(x, y)))
        return Fixed(*camadas)

    for _luz_laje in ("", "_dourada", "_noite"):
        renpy.image("bg ladeira_laje" + _luz_laje, ladeira_laje(_luz_laje, dupla=False, animar=False))

init 21 python:
    for _luz_laje in ("", "_dourada", "_noite"):
        RW_AUDIO["bindings"]["bg ladeira_laje" + _luz_laje] = RW_AUDIO["bindings"]["bg favor_pontes_entrada"]
