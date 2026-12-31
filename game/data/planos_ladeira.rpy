# Rua da Ladeira • Na porta de casa
# scene bg ladeira_b2
# $ cam25_foco(0.3, 0.35, 1.12, prof=0.0, desfoque=0.0)
# $ cam25_sai()
# Para tirar a pessoa com a pipa, a linha e a sombra numa só troca:
# scene expression ladeira_quadro(ocultar=("pipa",)) as bg

init python:
    LADEIRA_PESSOAS = ("moto", "tranca", "birosca", "domino", "subida", "pipa")
    LADEIRA_PLANOS = ("ladeira_b2", "ladeira_janela", "ladeira_balcao")

    def ladeira_luz(passeio=False):
        """Guarde o sufixo uma vez ao entrar, para os cortes da visita terem a mesma luz."""
        if passeio and time_period() == "noite":
            return "_noite"
        return "_dourada" if sol_baixo() else ""

    def ladeira_quadro(noite=False, ocultar=(), topo=0, dourada=False):
        """Recorte 16:9. topo vai de 0 (pipa à vista) a 160 (mais chão), em px da arte."""
        luz = "_noite" if noite else ("_dourada" if dourada else "")
        pessoas = ("birosca", "domino") if noite else LADEIRA_PESSOAS
        camadas = []
        # Só os planos distantes recuam. Os pés, balcão, sombra e piso andam juntos.
        for nome in ("ceu", "morro", "casas", "chao", "muro") + pessoas:
            if nome in pessoas and nome in ocultar:
                continue
            arquivo = "images/planos_g2/ladeira/" + nome + luz + ".webp"
            plano = Transform(arquivo, crop=(0, topo, 1536, 864), zoom=1.25)
            recuo = {"ceu": 950, "morro": 420, "casas": 110}.get(nome)
            if recuo:
                # O zzoom só é válido com a perspectiva da câmera ativa.
                plano = ConditionSwitch("cam25_camera and cam_ativo",
                    Transform(plano, zpos=-recuo, zzoom=True, xalign=0.5, yalign=0.5),
                    "True", Transform(plano, zpos=0, zzoom=False, xalign=0.5, yalign=0.5))
            camadas.append(plano)
        return Fixed(*camadas)

    renpy.image("bg ladeira_b2", ladeira_quadro())
    renpy.image("bg ladeira_b2_dourada", ladeira_quadro(dourada=True))
    renpy.image("bg ladeira_b2_noite", ladeira_quadro(noite=True))

    for _ladeira_nome in ("ladeira_janela", "ladeira_balcao"):
        for _ladeira_luz in ("", "_dourada", "_noite"):
            renpy.image("bg " + _ladeira_nome + _ladeira_luz,
                "images/planos_g2/%s_fundo%s.webp" % (_ladeira_nome, _ladeira_luz))

init 2 python:
    for _ladeira_luz in ("", "_dourada", "_noite"):
        CENARIO_PLANOS["ladeira_b2" + _ladeira_luz] = {"piso": (415, 1460), "pos": {}}

init 21 python:
    for _ladeira_nome in LADEIRA_PLANOS:
        for _ladeira_luz in ("", "_dourada", "_noite"):
            RW_AUDIO["bindings"].setdefault("bg " + _ladeira_nome + _ladeira_luz,
                RW_AUDIO["bindings"].get("bg favor_pontes_entrada" + _ladeira_luz)
                or RW_AUDIO["bindings"]["bg favor_pontes_entrada"])
