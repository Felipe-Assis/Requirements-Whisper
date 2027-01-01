# Materiais destas cenas usam a projeção já adotada pelo coworking.
# Permanecem no master, atrás do elenco; scene remove a camada na saída.
init python:
    # O atlas conserva a sombra de contato. O texto é composto antes da projeção.
    LETREIRO_RECORTES = {
        "lousa": (38, 202, 621, 232),
        "aviso": (762, 46, 403, 502),
        "nota": (145, 749, 361, 350),
        "folha": (759, 667, 418, 524),
    }
    # O Quicksand do SDK não tem o ponto médio nem o indicador ordinal.
    LETREIRO_FONTE = (FontGroup().add("fonts/letreiros/Quicksand-Bold.ttf", 32, 126)
                       .add("fonts/letreiros/Quicksand-Bold.ttf", 192, 221)
                       .add("fonts/letreiros/Quicksand-Bold.ttf", 223, 255)
                       .add("fonts/letreiros/DejaVuSans.ttf", None, None))

    def letreiro_suporte(tipo, w, h, cor=None):
        atlas = "images/letreiros/suportes.png"
        if cor and renpy.display.draw and renpy.get_renderer_info()["renderer"] == "sw":
            # O desenho por software ignora matrixcolor. Preserve o contraste dos selos.
            tinta = im.matrix.desaturate() * im.matrix.colorize("#342929", cor)
            return Transform(im.MatrixColor(im.Crop(atlas, LETREIRO_RECORTES[tipo]), tinta), xysize=(w, h))
        arte = Transform(atlas, crop=LETREIRO_RECORTES[tipo])
        tinta = ColorizeMatrix("#342929", cor) * SaturationMatrix(0.0) if cor else None
        return Transform(arte, xysize=(w, h), matrixcolor=tinta)

    def letreiro_texto(texto, w, h, tam, cor, centro=True, uma_linha=False):
        # A largura varia com a tradução, a revisão da bancada e o nome de quem joga.
        linha = Text(texto, font=LETREIRO_FONTE, size=tam, color=cor,
                     layout="nobreak" if uma_linha else "tex", xmaximum=w, text_align=0.5 if centro else 0.0)
        return Fixed(Transform(linha, xysize=(w, h), fit="scale-down",
                               xalign=0.5 if centro else 0.0, yalign=0.5), xysize=(w, h))

    def letreiro_lousa(texto, distante=False):
        titulo, _, detalhe = __(texto).partition("\n")
        if distante:
            return Composite((660, 250), (0, 0), letreiro_suporte("lousa", 660, 250),
                (55, 42), letreiro_texto(titulo, 530, 148, 112, "#ffdf9c", uma_linha=True),
                (163, 192), Solid("#f3efda99", xysize=(315, 7)))
        return Composite((660, 250), (0, 0), letreiro_suporte("lousa", 660, 250),
            (52, 30), letreiro_texto(titulo, 536, 78, 64, "#ffdf9c"),
            (52, 108), letreiro_texto(detalhe, 536, 96, 43, "#f3efda"))

    def _folha_de_mesa(titulo):
        # Na perspectiva da mesa só o título é legível.
        partes = [(0, 0), letreiro_suporte("folha", 600, 820),
                  (83, 80), letreiro_texto(titulo, 450, 140, 92, "#35434a", uma_linha=True)]
        for i, largura in enumerate((410, 354, 295, 394, 309, 367)):
            partes += [(91, 268 + i * 69), Solid("#536069aa", xysize=(largura, 16))]
        return Composite((600, 820), *partes)

    def polo_pauta_material():
        folha = _folha_de_mesa(_("ByeByeFumo"))
        return localidade_material_projetado(folha, ((650, 568), (817, 540), (953, 574), (782, 608)))

    def saude_entrevista_material():
        folha = _folha_de_mesa(_("Entrevista"))
        return Composite((1920, 1080),
            (0, 0), localidade_material_projetado(folha, ((520, 658), (687, 610), (839, 657), (674, 711)), (1672, 941)),
            (0, 0), localidade_material_projetado(folha, ((890, 553), (1026, 516), (1154, 553), (1015, 592)), (1672, 941)))

    def campus_aula_material():
        quadro = Text(_("Aula aberta\n\nComparar · experimentar · escolher\n\nMensagem ≠ estado\nExemplos fictícios"), font="DejaVuSans.ttf", size=42, color="#465454", xmaximum=720)
        if campus_na_mesa():
            return localidade_material_projetado(quadro, ((1300, 150), (1440, 113), (1440, 335), (1300, 335)), (1672, 941))
        partes = [(0, 0), localidade_material_projetado(quadro, ((1003, 64), (1428, 56), (1428, 263), (1003, 271)), (1672, 941))]
        partes += campus_aula_folhas(745)
        return Composite((1920, 1080), *partes)

    def campus_aula_material_dd(st, at):
        return campus_aula_material(), None

    def campus_aula_folhas(topo):
        partes = []
        for i, tema in enumerate((_("Hierarquia"), _("Critérios"), _("Capacidade"))):
            folha = Composite((300, 450), (0, 0), letreiro_suporte("folha", 300, 450),
                (39, 28), letreiro_texto(tema, 226, 76, 40, "#37434a"))
            x = 780 + i * 115
            partes += [(0, 0), localidade_material_projetado(folha,
                ((x, topo), (x+90, topo-7), (x+125, topo+95), (x+25, topo+105)), (1672, 941))]
        return partes

    # ---- Varal de Iara: fotos e pregadores na corda do abrigo ----
    # Medido nos 5 PNG 1536×1024 do abrigo (aterro_abrigo, _exposicao, _noite, copa_aterro_dia, _noite;
    # docs/arte/varal-serie-2026-11-13/integracao/medicao-corda.json): corda quase reta entre os painéis,
    # x 516–1040, y 465 nas pontas e 469,7 no meio. Os fundos entram com fit="cover" (1536×1024 → 1920×1280):
    # na cena, `scene bg` usa o default_transform (yalign 1.0) e perde 200 px no alto; na tela do mapa o
    # `add` fica no topo e não perde nada. Por isso a mesma corda está em y≈387 na cena e ≈587 no mapa.
    VARAL_CORDA = (516.0, 1040.0, 465.0, 469.7)
    VARAL_ESCALA_BG = 1920.0 / 1536
    VARAL_DESLOC_Y = {"cena": -200.0, "mapa": 0.0}
    VARAL_FOTO_LARGURA = 150
    VARAL_FOTO_PASSO = 195
    VARAL_PREGADOR = (14, 34)
    VARAL_PERIODOS = ("manha", "tarde", "noite")

    def varal_corda_y(x, contexto="cena"):
        """y (1920×1080) da corda do abrigo no x dado; contexto: 'cena' ou 'mapa'."""
        x0, x1, ponta, meio = VARAL_CORDA
        t = (x / VARAL_ESCALA_BG - (x0 + x1) / 2) / ((x1 - x0) / 2)
        return (meio - (meio - ponta) * t * t) * VARAL_ESCALA_BG + VARAL_DESLOC_Y[contexto]

    def varal_periodos():
        """O que está de fato na linha. O retorno confirmado permite as três juntas; não antecipar a troca."""
        composicao = favor_historia_valor("varal_chuva", "composicao")
        troca = favor_historia_valor("varal_chuva", "etapa_posterior") == "troca_realizada"
        if composicao == "rodizio" and troca:
            return VARAL_PERIODOS
        return ("tarde",) if composicao == "historia" else ()

    def varal_foto_caminho(periodo):
        return "images/favores/artefatos/varal_impressao_" + periodo + ".png"

    def varal_exposicao_layout(contexto="cena", periodos=None, tamanho=None):
        """Posições (1920×1080) de cada foto e pregador: o pregador monta sobre a corda e a foto pende dele."""
        periodos = varal_periodos() if periodos is None else periodos
        centro = (VARAL_CORDA[0] + VARAL_CORDA[1]) / 2 * VARAL_ESCALA_BG
        saida = []
        for i, periodo in enumerate(periodos):
            xc = centro + (i - (len(periodos) - 1) / 2.0) * VARAL_FOTO_PASSO
            y_corda = varal_corda_y(xc, contexto)
            larg, alt = tamanho(varal_foto_caminho(periodo)) if tamanho else renpy.image_size(varal_foto_caminho(periodo))
            h = round(VARAL_FOTO_LARGURA * alt / float(larg))
            saida.append({"periodo": periodo, "foto": (round(xc - VARAL_FOTO_LARGURA / 2.0), round(y_corda - 2), VARAL_FOTO_LARGURA, h),
                          "pregador": (round(xc - VARAL_PREGADOR[0] / 2.0), round(y_corda - VARAL_PREGADOR[1] * 0.4), VARAL_PREGADOR[0], VARAL_PREGADOR[1])})
        return saida

    def varal_exposicao_material(st, at, contexto="cena"):
        partes = [(0, 0), Solid("#00000000", xysize=(1920, 1080))]
        for item in varal_exposicao_layout(contexto):
            x, y, w, h = item["foto"]
            partes += [(x, y), Transform(varal_foto_caminho(item["periodo"]), xysize=(w, h))]
            x, y, w, h = item["pregador"]
            partes += [(x, y), Transform(Crop((1200, 195, 175, 420), "images/favores/objetos/varal_linha.png"), xysize=(w, h))]
        return Composite((1920, 1080), *partes), None

    def varal_serie_dados():
        """Folha de inspeção da série: só o que está na linha; o resto fica com Iara."""
        periodos = varal_periodos()
        if not periodos:
            return None
        nomes = {"manha": _("manhã · a cortina"), "tarde": _("tarde · a sombra"), "noite": _("noite · o reflexo dela no vidro fechado")}
        if len(periodos) == len(VARAL_PERIODOS):
            periodo_texto = __("Na linha: {a}; {b}; {c}.").format(a=__(nomes["manha"]), b=__(nomes["tarde"]), c=__(nomes["noite"]))
        else:
            periodo_texto = __("Na linha: {a}. As outras duas janelas ficam protegidas com Iara.").format(a=__(nomes["tarde"]))
        return {"titulo": _("Janela de Iara · três horários"),
                "origem": _("Fotografias de Iara no varal do abrigo"),
                "cartoes": [(_("Autoria"), _("Fotografias de Iara. Cada impressão continua sendo dela; Dora cuida da montagem e da identificação.")),
                            (_("Períodos"), periodo_texto),
                            (_("Como olhar"), _("A mesma janela em horários diferentes: o que muda de uma foto para a outra é a luz, não o lugar."))],
                "imagem": tuple(varal_foto_caminho(p) for p in periodos)}

image polo_pauta = polo_pauta_material()
image saude_entrevista = saude_entrevista_material()
image campus_aula_material = DynamicDisplayable(campus_aula_material_dd)
image campus_aula_folhas = ConditionSwitch(
    "renpy.showing('bg campus_sala_noite')", Transform(Composite((1920, 1080), *campus_aula_folhas(770)), matrixcolor=TintMatrix("#e9bc97")),
    True, Composite((1920, 1080), *campus_aula_folhas(770)))
image varal_exposicao = DynamicDisplayable(varal_exposicao_material)
