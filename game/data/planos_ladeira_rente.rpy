# E. O giro termina antes de a tampinha tocar o chão.
transform ladeira_tampinha:
    subpixel True
    xalign 0.5 yalign 0.5
    yoffset -180 rotate -360
    easein 0.42 yoffset 0 rotate 0
    easeout 0.08 yoffset -9
    easein 0.08 yoffset 0

transform ladeira_contato:
    alpha 0.0
    pause 0.32
    linear 0.10 alpha 1.0

transform ladeira_orelha:
    subpixel True
    xalign 1.0 yalign 1.0
    blur 5.0

transform ladeira_orelha_mexe:
    pause 0.25
    easeout 0.16 yoffset -14
    easein 0.25 yoffset 0

init python:
    def ladeira_rente(luz="", pingo=False, cair=False, animar=True):
        noite = luz == "_noite"
        if noite:
            luz = ""
        pasta = "images/planos_g2/ladeira/rente/"
        itens = []
        for nome in ("cimento", "giz", "sombra", "tampa"):
            p = Transform(pasta + nome + luz + ".webp", crop=(0, 110, 1536, 864), zoom=1.25)
            if nome == "cimento" and animar and not noite:
                # A copa está alta: de perto, a sombra dela anda mais.
                p = RwAr(pasta + nome + luz + ".webp", LADEIRA_AR + "rente" + luz, (0, 110, 1536, 974), (0, 110, 1536), sombra=3.2,
                    parado=p, lugar=("ladeira_rente" + luz, LADEIRA_PERTO))
            if cair and persistent.vida_movimento and _preferences.transitions:
                if nome == "tampa":
                    p = ladeira_tampinha(p)
                elif nome == "sombra":
                    p = ladeira_contato(p)
            itens.append(p)
        if noite:
            # Os recortes do giz e da tampa trazem um pouco do cimento. Ilumine os três juntos.
            itens = [Transform(Fixed(*itens), matrixcolor=TintMatrix("#505382")),
                Transform(LADEIRA_AR + "rente_luz.webp", zoom=1.25, blend="add")]
        if pingo:
            arquivo = pasta + "orelha" + luz + ".webp"
            orelha = ladeira_orelha(ladeira_anoitecer(arquivo) if noite else arquivo)
            if persistent.vida_movimento and _preferences.transitions:
                orelha = ladeira_orelha_mexe(orelha)
            itens.append(orelha)
        return Fixed(*itens)

    for _luz_rente in ("", "_dourada", "_noite"):
        renpy.image("bg ladeira_rente" + _luz_rente, ladeira_rente(_luz_rente, animar=False))

init 21 python:
    for _luz_rente in ("", "_dourada", "_noite"):
        RW_AUDIO["bindings"]["bg ladeira_rente" + _luz_rente] = RW_AUDIO["bindings"]["bg favor_pontes_entrada"]
