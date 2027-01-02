# Rua da Ladeira • Na porta de casa
# scene bg ladeira_b2
# $ cam25_foco(0.3, 0.35, 1.12, prof=0.0, desfoque=0.0)
# $ cam25_sai()
# Para retirar Samuel, a linha e a pipa juntos:
# scene expression ladeira_quadro(ocultar=("pipa",)) as bg

transform ladeira_brisa(dx, dy, t):
    subpixel True
    ease t xoffset dx yoffset dy
    ease t xoffset 0.0 yoffset 0.0
    repeat

transform ladeira_acende(noite=False):
    alpha (1.0 if noite else 0.0)
    pause 0.5
    linear 0.85 alpha (0.0 if noite else 1.0)

transform ladeira_aceno:
    subpixel True
    xoffset -18
    alpha 0.0
    ease 0.38 xoffset 0 alpha 1.0
    ease 0.22 xoffset -9
    ease 0.22 xoffset 0

init python:
    LADEIRA_PESSOAS = ("moto", "tranca", "birosca", "domino", "subida", "pipa")
    LADEIRA_PLANOS = ("ladeira_b2", "ladeira_janela", "ladeira_balcao")

    def ladeira_recuo(plano, recuo):
        return RwRecuo(plano, recuo) if recuo else plano

    # A laje, o chão e os objetos da missão só têm arte neutra e dourada.
    def ladeira_anoitecer(plano):
        return Transform(plano, matrixcolor=TintMatrix("#6977a6"))

    def ladeira_escada(luz, giz=None):
        """Plano médio: a escada, a birosca e o chão onde a dupla para."""
        quadro = ladeira_quadro(noite=luz == "_noite", dourada=luz == "_dourada", topo=160, animar=True, giz=giz)
        return Fixed(Transform(quadro, crop=(537, 445, 1130, 635), xysize=(1920, 1080)))

    def ladeira_janela(luz="", aceno=False, animar=True):
        fundo = "images/planos_g2/ladeira_janela_fundo" + luz + ".webp"
        pasta, noite = "images/planos_g2/ladeira/", luz == "_noite"
        k = {"quadro": (0, 0, 1920), "tam": (1920, 1080), "lugar": ("ladeira_janela" + luz, LADEIRA_PERTO_NOITE if noite else LADEIRA_PERTO)}
        itens = [RwAr(fundo, LADEIRA_AR + "janela" + luz, (0, 0, 1920, 1080), noite=noite, solta=1, sombra=1.5, **k) if animar else fundo]
        if noite and not aceno:
            return itens[0] if animar else Image(fundo)
        if aceno:
            mao = ladeira_anoitecer(Image(pasta + "mao.webp")) if noite else Image(pasta + "mao" + luz + ".webp")
            itens.append(ladeira_aceno(mao) if persistent.vida_movimento and _preferences.transitions else mao)
        # O pano à frente da mão segue o mesmo vento do fundo. À noite usa a máscara da arte neutra.
        nome = "cortina" + ("" if noite else luz)
        pano = pasta + nome + ".webp"
        frente = RwAr(pano, LADEIRA_AR + nome, (480, 60, 760, 920), noite=noite, solta=2, **k) if animar else Image(pano)
        itens.append(ladeira_anoitecer(frente) if noite else frente)
        return Fixed(*itens)

    def ladeira_balcao(luz=""):
        noite = luz == "_noite"
        k = {"quadro": (0, 0, 1920), "tam": (1920, 1080), "lugar": ("ladeira_balcao" + luz, LADEIRA_PERTO_NOITE if noite else
            dict(LADEIRA_PERTO, petalas=9.0))}
        itens = [RwAr("images/planos_g2/ladeira_balcao_fundo%s.webp" % luz, LADEIRA_AR + "balcao" + luz, (0, 0, 1920, 1080),
            noite=noite, solta=1, sombra=1.5, **k)]
        if not noite:
            itens.append(RwBrilho(LADEIRA_AR + "balcao_vidro.webp", (1.0, .86, .66, .22) if luz else (1.0, .98, .90, .26), caixa=(580, 380, 1630, 580), **k))
        itens.append(RwSoltas({"luzinhas": [(794, 208, 34), (1084, 206, 30), (1394, 198, 34)]} if noite else
            {"petalas": (1730, 20, 1860, 150, 980), "tamanho": 1.9}, noite, **k))
        return Fixed(*itens)

    LADEIRA_AR = "images/planos_g2/ladeira/ar/"
    # Nuvens atrás do morro: as da arte, tiradas de lá, e as de trás mais devagar.
    LADEIRA_CEU = {
        "": {"perto": (.42, -6, 10.0, 610), "alto": (.26, 4, 4.5, 300)},
        "_dourada": {"perto": (.42, -6, 10.0, 610), "alto": (.26, 4, 4.5, 300), "cor": (1.0, .86, .72)},
        "_noite": {"perto": (.42, -6, 7.0, 610), "alto": (.26, 4, 3.0, 300)},
    }
    LADEIRA_PIPA = {"pasta": LADEIRA_AR, "no": (1158.4, 64.0), "no_voo": (57.6, 224.0), "braco": ((889.0, 287.0), (921.0, 254.0)),
        "caixa": (845, 240), "cores": {
            "": {"rw.ar_linha": (.97, .97, .95, .85), "rw.ar_rabiola": (1.0, 1.0, 1.0, 1.0)},
            "_dourada": {"rw.ar_linha": (1.0, .90, .74, .80), "rw.ar_rabiola": (1.0, .90, .80, 1.0)}}}
    LADEIRA_SOLTAS = {"solta": [("folha", (70, 90, 330, 230), (822, 985), 3, (6, 9))], "petalas": (1290, 370, 1390, 500, 845)}
    # O que acontece de vez em quando, e quantos segundos dura.
    LADEIRA_ACASOS = {"rajada": 5.5, "petalas": 9.0, "mergulho": 8.0}
    LADEIRA_ACASOS_NOITE = {"rajada": 5.5, "lampada": 1.0}
    # Janela e balcão.
    LADEIRA_PERTO = {"rajada": 5.5}
    LADEIRA_PERTO_NOITE = {"rajada": 5.5, "lampada": 1.0}
    LADEIRA_SOLTAS_NOITE = {"luzinhas": [(1160, 566, 22), (609, 556, 15), (1480, 212, 20)]}

    def ladeira_vivo(nome, luz, quadro, parado, lugar):
        """A camada com vento, pelas máscaras de tools/movimento/ladeira.py."""
        arte = "images/planos_g2/ladeira/%s%s.webp" % ("muro" if nome == "copa" else nome, luz)
        mascaras, caixa, k = {
            "morro": ("morro", (0, 0, 1536, 1024), {"solta": 3, "nuvem": (.28, 250.0, .17, 120)}),
            "casas": ("morro", (0, 0, 1536, 1024), {"solta": 3, "nuvem": (.28, 250.0, .17, 120)}),
            "chao": ("chao", (0, 724, 1536, 1024), {}),
            "sombra": ("chao", (0, 724, 1536, 1024), {}),
            "muro": ("muro", (0, 0, 1424, 1024), {"solta": 1}),
            "varal": ("varal", (328, 388, 1168, 618), {"solta": 1}),
            "copa": ("copa", (0, 0, 768, 320), {"solta": 2}),
        }[nome]
        if luz == "_noite":
            k.pop("nuvem", None)
        return RwAr(arte, LADEIRA_AR + mascaras + luz, caixa, quadro, noite=luz == "_noite", parado=parado, lugar=lugar, cada=.03, **k)

    def ladeira_quadro(noite=False, ocultar=(), topo=0, dourada=False, animar=False, fim=False, giz=None):
        """Recorte 16:9. topo vai de 0 (pipa à vista) a 160 (mais chão), em px da arte. giz: "metade" ou "inteiro"."""
        luz = "_noite" if noite else ("_dourada" if dourada else "")
        pessoas = ("birosca", "domino") if noite else LADEIRA_PESSOAS
        camadas = []
        movimento = animar and persistent.vida_movimento and _preferences.transitions
        quadro = (0, topo, 1536)
        acasos = LADEIRA_ACASOS_NOITE if noite else LADEIRA_ACASOS
        if topo > 100 or "pipa" in ocultar:
            acasos = {nome: dura for nome, dura in acasos.items() if nome != "mergulho"}
        lugar = ("ladeira_largo%s_%d" % (luz, topo), acasos)
        planos = ("ceu", "morro", "casas", "chao", "muro")
        if not noite:
            planos = ("ceu", "morro", "casas", "chao", "sombra", "muro", "varal")
            if "pipa" not in ocultar:
                planos += ("linha",)
        parado = lambda nome: Transform("images/planos_g2/ladeira/" + nome + luz + ".webp", crop=(0, topo, 1536, 864), zoom=1.25)
        for nome in planos + pessoas:
            # Samuel segura a pipa: quando ela voa, os dois são uma peça só.
            if nome in pessoas and nome in ocultar or nome == "pipa" and animar:
                continue
            plano = parado(nome)
            # Só os planos distantes recuam. Os pés, balcão, sombra e piso andam juntos.
            recuo = {"ceu": 950, "morro": 420, "casas": 110}.get(nome)
            if animar:
                if nome == "ceu":
                    plano = RwCeu("images/planos_g2/ladeira/ceu%s.webp" % luz, dict(LADEIRA_CEU[luz], limpo=LADEIRA_AR + "ceu%s.webp" % luz),
                        noite=noite, quadro=quadro, parado=plano, caixa=(0, 0, 1536, 320))
                elif nome == "linha":
                    plano = RwPipa(LADEIRA_PIPA, luz, quadro=quadro, lugar=lugar, parado=Fixed(plano, parado("pipa")))
                elif nome in ("morro", "casas", "chao", "sombra", "muro", "varal"):
                    plano = ladeira_vivo(nome, luz, quadro, plano, lugar)
            camadas.append(ladeira_recuo(plano, recuo))
            if nome == "chao" and giz:
                risco = Transform("images/planos_g2/ladeira/giz_" + giz + ("_dourada" if dourada else "") + ".webp",
                    crop=(0, topo, 1536, 864), zoom=1.25)
                camadas.append(ladeira_anoitecer(risco) if noite else risco)
            if fim and ((not noite and nome == "casas") or (noite and movimento and nome in ("casas", "muro"))):
                acesa = Transform("images/planos_g2/ladeira/acesa.webp", crop=(0, topo, 1536, 864), zoom=1.25)
                # A casa já vem acesa na arte noturna. Retire a sombra só dessa janela.
                if noite:
                    # A última faixa do vidro está no muro, que não recua com as casas.
                    if nome == "muro":
                        acesa = AlphaMask(acesa, parado("muro"))
                    acesa = Transform(acesa, matrixcolor=TintMatrix("#26336a"))
                camadas.append(ladeira_recuo(ladeira_acende(child=acesa, noite=noite) if movimento else acesa, recuo))
        if animar:
            # A copa está mais perto de quem olha: na chegada ela passa mais depressa. Parada, já está pintada no muro.
            camadas.append(ladeira_recuo(ladeira_vivo("copa", luz, quadro, Null(1920, 1080), lugar), -130))
            camadas.append(RwSoltas(LADEIRA_SOLTAS_NOITE if noite else LADEIRA_SOLTAS, noite, quadro=quadro, lugar=lugar))
        if fim:
            # As duas últimas chegadas do tabuleiro: o Bento em E2 e a mesma tira em E3, atrás da amarelinha.
            for numero, x, y in ((4, 1150, 1040), (5, 1165, 1095)):
                y = int(y - 1.25 * topo)
                tampa = Transform("images/planos_g2/ladeira/rente/tampa" + ("_dourada" if dourada else "") + ".webp",
                    crop=(685, 458, 175, 125), zoom=0.105, pos=(x, y))
                camadas.append(ladeira_anoitecer(tampa) if noite else tampa)
                tinta = Text(str(numero), size=36, bold=True, outlines=[], color="#ffe4bb" if dourada or noite else "#11234b")
                camadas.append(Transform(tinta, zoom=0.21, anchor=(0.5, 0.5), pos=(x + 9, y + 4)))
        return Fixed(*camadas)

    renpy.image("bg ladeira_b2", ladeira_quadro())
    renpy.image("bg ladeira_b2_dourada", ladeira_quadro(dourada=True))
    renpy.image("bg ladeira_b2_noite", ladeira_quadro(noite=True))

    for _ladeira_luz in ("", "_dourada", "_noite"):
        renpy.image("bg ladeira_janela" + _ladeira_luz, ladeira_janela(_ladeira_luz, animar=False))
        renpy.image("bg ladeira_balcao" + _ladeira_luz,
            "images/planos_g2/ladeira_balcao_fundo%s.webp" % _ladeira_luz)

init 2 python:
    # A tela da chegada só segura os avisos: nuvem e pipa seguem enquanto a câmera desce.
    RW_MOVIMENTO_SEGUE.add("ladeira_camera")
    for _ladeira_luz in ("", "_dourada", "_noite"):
        CENARIO_PLANOS["ladeira_b2" + _ladeira_luz] = {"piso": (415, 1460), "pos": {}}
        # Quem está no largo pelo mapa. "bg favor_ladeira_largo" fica parado, para a miniatura e a foto.
        renpy.image("vivo favor_ladeira_largo" + _ladeira_luz,
            ladeira_quadro(noite=_ladeira_luz == "_noite", dourada=_ladeira_luz == "_dourada", animar=True))

init 21 python:
    for _ladeira_nome in LADEIRA_PLANOS:
        for _ladeira_luz in ("", "_dourada", "_noite"):
            RW_AUDIO["bindings"].setdefault("bg " + _ladeira_nome + _ladeira_luz,
                RW_AUDIO["bindings"].get("bg favor_pontes_entrada" + _ladeira_luz)
                or RW_AUDIO["bindings"]["bg favor_pontes_entrada"])
