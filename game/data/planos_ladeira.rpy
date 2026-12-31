# Rua da Ladeira ? Na porta de casa
# scene bg ladeira_b2
# $ cam25_foco(0.3, 0.35, 1.12, prof=0.0, desfoque=0.0)
# $ cam25_sai()
# Para tirar a pessoa com a pipa, a linha e a sombra numa s? troca:
# scene expression ladeira_quadro(ocultar=("pipa",)) as bg

init python:
    LADEIRA_PESSOAS = ("moto", "tranca", "birosca", "domino", "subida", "pipa")
    LADEIRA_PLANOS = ("ladeira_b2",)

    def ladeira_quadro(ocultar=(), topo=0):
        """Recorte 16:9. topo vai de 0 (pipa ? vista) a 160 (mais ch?o), em px da arte."""
        pessoas = LADEIRA_PESSOAS
        camadas = []
        # S? os planos distantes recuam. Os p?s, balc?o, sombra e piso andam juntos.
        for nome in ("ceu", "morro", "casas", "chao", "muro") + pessoas:
            if nome in pessoas and nome in ocultar:
                continue
            arquivo = "images/planos_g2/ladeira/" + nome + ".webp"
            plano = Transform(arquivo, crop=(0, topo, 1536, 864), zoom=1.25)
            recuo = {"ceu": 950, "morro": 420, "casas": 110}.get(nome)
            if recuo:
                # O zzoom s? ? v?lido com a perspectiva da c?mera ativa.
                plano = ConditionSwitch("cam25_camera and cam_ativo",
                    Transform(plano, zpos=-recuo, zzoom=True, xalign=0.5, yalign=0.5),
                    "True", Transform(plano, zpos=0, zzoom=False, xalign=0.5, yalign=0.5))
            camadas.append(plano)
        return Fixed(*camadas)

    renpy.image("bg ladeira_b2", ladeira_quadro())

init 2 python:
    for _ladeira_luz in ("",):
        CENARIO_PLANOS["ladeira_b2" + _ladeira_luz] = {"piso": (415, 1460), "pos": {}}

init 21 python:
    for _ladeira_nome in LADEIRA_PLANOS:
        for _ladeira_luz in ("",):
            RW_AUDIO["bindings"].setdefault("bg " + _ladeira_nome + _ladeira_luz,
                RW_AUDIO["bindings"].get("bg favor_pontes_entrada" + _ladeira_luz)
                or RW_AUDIO["bindings"]["bg favor_pontes_entrada"])
