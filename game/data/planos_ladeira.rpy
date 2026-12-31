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

transform ladeira_acende:
    alpha 0
    pause 0.5
    linear 0.85 alpha 1.0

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
        if not recuo:
            return plano
        # Sem o zero explícito, a volta herda o zpos anterior sem perspectiva.
        return ConditionSwitch("cam25_camera and cam_ativo",
            Transform(plano, zpos=-recuo, zzoom=True, xalign=0.5, yalign=0.5),
            "True", Transform(plano, zpos=0, zzoom=False, xalign=0.5, yalign=0.5))

    def ladeira_escada(luz, giz=None):
        """Plano médio: a escada, a birosca e o chão onde a dupla para."""
        quadro = ladeira_quadro(dourada=luz == "_dourada", topo=160, animar=True, giz=giz)
        return Fixed(Transform(quadro, crop=(537, 445, 1130, 635), xysize=(1920, 1080)))

    def ladeira_janela(luz="", aceno=False):
        fundo = "images/planos_g2/ladeira_janela_fundo" + luz + ".webp"
        if luz == "_noite":
            return Image(fundo)
        pasta = "images/planos_g2/ladeira/"
        pano = Image(pasta + "cortina" + luz + ".webp")
        if not aceno:
            return Fixed(fundo, pano)
        mao = Image(pasta + "mao" + luz + ".webp")
        if persistent.vida_movimento and _preferences.transitions:
            mao = ladeira_aceno(mao)
            pano = ladeira_brisa(3, 0, 2.2)(pano)
        return Fixed(fundo, mao, pano)

    def ladeira_quadro(noite=False, ocultar=(), topo=0, dourada=False, animar=False, fim=False, giz=None):
        """Recorte 16:9. topo vai de 0 (pipa à vista) a 160 (mais chão), em px da arte. giz: "metade" ou "inteiro"."""
        luz = "_noite" if noite else ("_dourada" if dourada else "")
        pessoas = ("birosca", "domino") if noite else LADEIRA_PESSOAS
        camadas = []
        movimento = animar and persistent.vida_movimento and _preferences.transitions
        planos = ("ceu", "morro", "casas", "chao", "muro")
        if not noite:
            planos = ("ceu", "morro", "casas", "chao", "sombra", "muro", "varal")
            # O riscado das crianças, debaixo da sombra da árvore.
            if giz and renpy.loadable("images/planos_g2/ladeira/giz_" + giz + luz + ".webp"):
                planos = planos[:4] + ("giz_" + giz,) + planos[4:]
            if "pipa" not in ocultar:
                planos += ("linha",)
        # Só os planos distantes recuam. Os pés, balcão, sombra e piso andam juntos.
        for nome in planos + pessoas:
            if nome in pessoas and nome in ocultar:
                continue
            arquivo = "images/planos_g2/ladeira/" + nome + luz + ".webp"
            plano = Transform(arquivo, crop=(0, topo, 1536, 864), zoom=1.25)
            recuo = {"ceu": 950, "morro": 420, "casas": 110}.get(nome)
            if movimento and not fim and nome in ("linha", "varal", "sombra"):
                brisa = {"linha": (1, -1, 2.0), "varal": (1, 1, 1.6), "sombra": (2, 0, 2.6)}
                plano = ladeira_brisa(*brisa[nome])(plano)
            camadas.append(ladeira_recuo(plano, recuo))
            if fim and nome == "casas" and not noite:
                acesa = Transform("images/planos_g2/ladeira/acesa.webp", crop=(0, topo, 1536, 864), zoom=1.25)
                camadas.append(ladeira_recuo(ladeira_acende(acesa) if movimento else acesa, recuo))
        if fim and not noite:
            # As duas primeiras jogadas terminam em E3, junto à borda da amarelinha.
            y = int(1095 - 1.25 * topo)
            for numero, x in ((1, 1205), (2, 1142)):
                camadas.append(Transform("images/planos_g2/ladeira/rente/tampa" + luz + ".webp",
                    crop=(685, 458, 175, 125), zoom=0.105, pos=(x, y)))
                tinta = Text(str(numero), size=36, bold=True, outlines=[], color="#ffe4bb" if dourada else "#11234b")
                camadas.append(Transform(tinta, zoom=0.21, anchor=(0.5, 0.5), pos=(x + 9, y + 4)))
        return Fixed(*camadas)

    renpy.image("bg ladeira_b2", ladeira_quadro())
    renpy.image("bg ladeira_b2_dourada", ladeira_quadro(dourada=True))
    renpy.image("bg ladeira_b2_noite", ladeira_quadro(noite=True))

    for _ladeira_luz in ("", "_dourada", "_noite"):
        renpy.image("bg ladeira_janela" + _ladeira_luz, ladeira_janela(_ladeira_luz))
        renpy.image("bg ladeira_balcao" + _ladeira_luz,
            "images/planos_g2/ladeira_balcao_fundo%s.webp" % _ladeira_luz)

init 2 python:
    for _ladeira_luz in ("", "_dourada", "_noite"):
        CENARIO_PLANOS["ladeira_b2" + _ladeira_luz] = {"piso": (415, 1460), "pos": {}}

init 21 python:
    for _ladeira_nome in LADEIRA_PLANOS:
        for _ladeira_luz in ("", "_dourada", "_noite"):
            RW_AUDIO["bindings"].setdefault("bg " + _ladeira_nome + _ladeira_luz,
                RW_AUDIO["bindings"].get("bg favor_pontes_entrada" + _ladeira_luz)
                or RW_AUDIO["bindings"]["bg favor_pontes_entrada"])
