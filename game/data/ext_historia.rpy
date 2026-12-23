# ext_historia.rpy
# -------------------------------
# PLANOS E TELAS DAS EXTENSÕES DE JOSEPH, VINÍCIUS E KAUÃ E DOS ENCONTROS DA SEMANA 7
# -------------------------------
# Só o que as cenas de evolucao_joseph, evolucao_vinicius, evolucao_kaua e encontros_semana7 usam.
# As poses estão em characters.rpy e as ilustrações em cgs.rpy.

# A mesinha do café da torre, vista de quem está sentado do lado de cá.
image bg cafe_torre_mesa_noite = "images/planos/cafe_torre_mesa_fundo.webp"
# A mesa da cozinha da república com o risoto servido.
image bg cozinha_risoto_noite = "images/planos/g3/cozinha_mesa_fundo_noite.webp"
# A mesa do coworking com o notebook virado para quem o usa, do lado de lá.
image bg startup_mesa_visita_noite = "images/planos/startup_mesa_noite_fundo.webp"

# O refeitório do projeto visto da mesa, com as três bandejas à frente.
image bg refeitorio_almoco_sonia = "images/planos/refeitorio_almoco_fundo.webp"

init 2 python:
    CENARIO_PLANOS["refeitorio_almoco_sonia"] = {
        "meio": "images/planos/refeitorio_mesa_meio.webp", "meio_perto": 120.0, "piso": (343, 1367),
        "pos": {"esquerda": (560, 0.85), "centro": (960, 0.85), "direita": (1500, 0.85)}}

    CENARIO_PLANOS["cafe_torre_mesa_noite"] = {
        "meio": "images/planos/cafe_torre_mesa_meio.webp", "meio_perto": 120.0, "piso": (360, 1100),
        "pos": {"esquerda": (400, 0.8), "centro": (960, 0.7), "direita": (1450, 0.8)}}

    CENARIO_PLANOS["cozinha_risoto_noite"] = dict(CENARIO_PLANOS["favor_cozinha_mesa_g3_noite"],
        meio="images/planos/cozinha_risoto_meio_noite.webp")

    def visita_cozinha(x, z):
        """De pé na cozinha da república, na perspectiva do piso dela."""
        return planos_pessoa(x, int(303 + 1270 * z), z)

    def visita_nitido(x, z):
        return visita_foco(x, int(303 + 1270 * z), z, 0.0)

    def visita_desfocado(x, z):
        """Quem está perto da câmera e não é o assunto da vez."""
        return visita_foco(x, int(303 + 1270 * z), z, 5.0)

# Depois de planos_startup.rpy. "tela" sai porque nada é projetado no notebook de costas.
init 3 python:
    CENARIO_PLANOS["startup_mesa_visita_noite"] = dict(
        {k: v for k, v in CENARIO_PLANOS["startup_coworking_mesa_noite"].items() if k != "tela"},
        meio="images/planos/startup_mesa_visita_meio_noite.webp")
    CENARIO_FRENTE["startup_mesa_visita_noite"] = CENARIO_FRENTE["startup_coworking_mesa_noite"]

init 21 python:
    RW_AUDIO["bindings"]["bg refeitorio_almoco_sonia"] = RW_AUDIO["bindings"]["bg refeitorio_tarde_ocupado"]
    RW_AUDIO["bindings"]["bg startup_mesa_visita_noite"] = RW_AUDIO["bindings"]["bg startup_coworking_noite"]
    RW_AUDIO["bindings"]["bg cafe_torre_mesa_noite"] = RW_AUDIO["bindings"]["bg cafe_torre_terreo_noite"]
    RW_AUDIO["bindings"]["bg cozinha_risoto_noite"] = RW_AUDIO["bindings"]["bg favor_republica_cozinha_noite"]

transform visita_foco(x, y, z, b):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 1.0 ypos y
    zoom z
    ease (0.7 if persistent.vida_movimento and _preferences.transitions else 0) blur b

# Quem entra pela lateral, perto da câmera.
transform visita_entra(x, y, z):
    subpixel True
    xanchor 0.5 xpos 2300
    yanchor 1.0 ypos y
    zoom z
    ease (1.5 if persistent.vida_movimento and _preferences.transitions else 0) xpos x

# Kauã do outro lado da mesa: a pose original olha para a esquerda da tela.
transform visita_mesa_espelho(x, topo, z):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 0.0 ypos topo
    zoom z xzoom -1.0

# -------------------------------
# O QUE APARECE ESCRITO NAS CENAS
# -------------------------------
# Tudo o que está nestas telas também é dito ou narrado: servem para acompanhar, não para interagir.
init python:
    # Relato do defeito no quadro de escritorio_tarde_quadro: (etapa em que a linha entra, texto, cor).
    JOSEPH_QUADRO = (
        (1, _("Retorno: dia 10, 21h30"), "#22406e"),
        (2, _("20h: dia 10. 21h: dia 11"), "#22406e"),
        (3, _("Esperado: dia 10"), "#2f6f4e"),
        (3, _("Obtido: dia 11"), "#b23a2c"),
        (3, _("Só a partir das 21h"), "#22406e"),
    )

    def joseph_quadro(etapa):
        """O quadro branco, com as linhas até esta etapa. A tag recua com o fundo na câmera 2.5D."""
        partes = [(0, 0), Solid("#00000000", xysize=(1200, 900))]
        y = 60
        for entra, texto, cor in JOSEPH_QUADRO:
            if entra <= etapa:
                partes += [(60, y), Text(texto, size=74, color=cor, bold=True, layout="nobreak")]
            y += 160
        store.quadro_cena_id = ""
        renpy.show("quadro_cena", what=localidade_material_projetado(Composite((1200, 900), *partes),
                   QUADRO_S14_QUADS["escritorio_tarde_quadro"], (1920, 1080)),
                   behind=[t for t in renpy.get_showing_tags("master") if t not in ("bg", "quadro_cena")])

    LOJA_LIMITE = 80
    LOJA_FRASES = {
        "xampu": _("Plataforma inteligente de saúde financeira para potencializar a jornada do universitário!"),
        "promessa": _("Nunca mais termine o mês no vermelho."),
        "lista": _("Gastos, categorias, metas, gráficos, avisos, modo offline e mais."),
        "acao": _("Anote um gasto em segundos. Errou? Exclua e veja o total corrigido."),
    }

    # (como estava no campo do nome, nome, cuidado, preferência). Nomes inventados por Kauã.
    SALAO_CLIENTES = (
        (_("Lourdes ALERGIA AMÔNIA"), _("Lourdes"), _("alergia a amônia"), ""),
        (_("Téia só quinta"), _("Téia"), "", _("só quinta")),
        (_("Rosa mãe da Rosinha"), _("Rosa"), "", _("mãe da Rosinha")),
        (_("Cida CORTAR POUCO"), _("Cida"), "", _("cortar pouco")),
        (_("Nena chega antes"), _("Nena"), "", _("chega antes")),
        (_("Dalva ÁGUA MORNA"), _("Dalva"), _("água morna"), ""),
    )
    SALAO_DIAS = (_("SEG"), _("TER"), _("QUA"), _("QUI"), _("SEX"), _("SÁB"))

transform visita_papel:
    on show:
        alpha 0.0
        ease 0.35 alpha 1.0
    on hide:
        ease 0.25 alpha 0.0

# A receita como Sônia a escreveu no almoço da semana 5.
screen receita_sonia():
    zorder 20
    frame at visita_papel:
        xpos 150 ypos 96
        xsize 540
        background Solid("#f7f5effa")
        padding (30, 24)
        vbox:
            spacing 12
            text _("RISOTO") size hud_tam(34) bold True color "#22406e" font gui.interface_text_font
            for linha in (_("REFOGUE A CEBOLA."), _("PONHA O ARROZ."), _("CALDO AOS POUCOS."), _("NO FIM, QUEIJO.")):
                text linha size hud_tam(28) color "#22406e" font gui.interface_text_font

# A frase da loja de aplicativos, com o contador de letras.
screen loja_frase(qual):
    zorder 20
    $ frase = __(LOJA_FRASES[qual])
    frame at visita_papel:
        xpos 1310 ypos 96
        xsize 560
        background Solid("#f7f5effa")
        padding (26, 20)
        vbox:
            spacing 10
            text _("GranaGo · descrição curta da loja") size hud_tam(20) color "#5a5f66" font gui.interface_text_font
            text frase size hud_tam(29) color "#1f2a33" font gui.interface_text_font
            text "[len(frase)] / [LOJA_LIMITE]" size hud_tam(24) bold True font gui.interface_text_font xalign 1.0 color ("#b23a2c" if len(frase) > LOJA_LIMITE else "#2f6f4e")

# A agenda que Kauã fez aos dezesseis: código com o aviso, ou a semana com e sem a terça.
screen salao_antigo(estado):
    zorder 20
    frame at visita_papel:
        xpos 1040 ypos 96
        xsize 720
        background Solid("#ff8fc4")
        padding (8, 8)
        vbox:
            frame:
                xfill True
                background Solid("#7a2fa0")
                padding (18, 8)
                text _("✂ AGENDA DO SALÃO ✂ versão 2 FINAL") size hud_tam(24) bold True color "#fff27a" font gui.interface_text_font
            frame:
                xfill True
                background Solid("#fff8fc")
                padding (18, 16)
                if estado == "codigo":
                    vbox:
                        spacing 8
                        text _("1  # agenda da madrinha") size hud_tam(25) color "#5a7a5a" font gui.interface_text_font
                        text _("2  # feita em duas noites") size hud_tam(25) color "#5a7a5a" font gui.interface_text_font
                        text _("3  # NAO MEXER. SE MEXER A TERCA SOME.") size hud_tam(25) bold True color "#c0267a" font gui.interface_text_font
                else:
                    hbox:
                        spacing 8
                        for i, dia in enumerate(SALAO_DIAS):
                            $ aberto = i > 0 and not (estado == "sem_terca" and i == 1)
                            frame:
                                xysize (105, 96)
                                background Solid("#ffd3e8" if aberto else "#e7dfe4")
                                padding (4, 8)
                                vbox:
                                    xalign 0.5
                                    spacing 6
                                    text dia size hud_tam(22) bold True xalign 0.5 color ("#7a2fa0" if aberto else "#8b7f88") font gui.interface_text_font
                                    text (_("abre") if aberto else _("folga") if i == 0 else _("sumiu")) size hud_tam(19) xalign 0.5 color ("#3d2a44" if aberto else "#6b5f68") font gui.interface_text_font

# Os seis nomes no campo errado, depois do script e com os campos novos.
screen salao_clientes(estado):
    zorder 20
    frame at visita_papel:
        xalign 0.5 ypos 84
        xsize (680 if estado == "campos" else 440)
        background Solid("#f7f5effa")
        padding (20, 14)
        vbox:
            spacing 5
            if estado == "campos":
                hbox:
                    for titulo in (_("Nome"), _("Cuidado"), _("Preferência")):
                        fixed:
                            xsize 210
                            yfit True
                            text titulo size hud_tam(20) bold True color "#7a2fa0" font gui.interface_text_font
            else:
                text _("Nome da cliente") size hud_tam(20) bold True color "#7a2fa0" font gui.interface_text_font
            for sujo, nome, cuidado, preferencia in SALAO_CLIENTES:
                if estado == "campos":
                    hbox:
                        fixed:
                            xsize 210
                            yfit True
                            text nome size hud_tam(21) color "#1f2a33" font gui.interface_text_font
                        fixed:
                            xsize 210
                            yfit True
                            text cuidado size hud_tam(21) bold True color "#b23a2c" font gui.interface_text_font
                        fixed:
                            xsize 210
                            yfit True
                            text preferencia size hud_tam(21) color "#1f2a33" font gui.interface_text_font
                else:
                    text (nome if estado == "limpo" else sujo) size hud_tam(23) color "#1f2a33" font gui.interface_text_font
