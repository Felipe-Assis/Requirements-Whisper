# Materiais destas cenas usam a projeção já adotada pelo coworking.
# Permanecem no master, atrás do elenco; scene remove a camada na saída.
init python:
    def polo_pauta_material():
        folha = Composite((600, 820), (0, 0), Solid("#eee8d8", xysize=(600, 820)),
            (40, 45), Text(_("ByeByeFumo\nReunião inicial\n\nRequisitos\nEspecificação\nArquitetura\nCodificação\nTestes\nImplantação"), size=44, color="#35434a", xmaximum=520))
        return localidade_material_projetado(folha, ((650, 568), (817, 540), (953, 574), (782, 608)))

    def saude_entrevista_material():
        folha = Composite((600, 800), (0, 0), Solid("#eee9dc", xysize=(600, 800)),
            (45, 45), Text(_("Entrevista\n\nRotina\nDificuldades\nPerguntas abertas\n\nAnotações da equipe"), size=45, color="#414b4c", xmaximum=510))
        return Composite((1920, 1080),
            (0, 0), localidade_material_projetado(folha, ((520, 658), (687, 610), (839, 657), (674, 711)), (1672, 941)),
            (0, 0), localidade_material_projetado(folha, ((890, 553), (1026, 516), (1154, 553), (1015, 592)), (1672, 941)))

    def campus_aula_material():
        quadro = Text(_("Aula aberta\n\nComparar · experimentar · escolher\n\nMensagem ≠ estado\nExemplos fictícios"), size=42, color="#465454", xmaximum=720)
        partes = [(0, 0), localidade_material_projetado(quadro, ((1003, 64), (1428, 56), (1428, 263), (1003, 271)), (1672, 941))]
        for i, tema in enumerate((_("Hierarquia"), _("Critérios"), _("Capacidade"))):
            folha = Composite((300, 450), (0, 0), Solid("#ede6d8", xysize=(300, 450)),
                (20, 25), Text(tema, size=38, color="#37434a", xmaximum=260))
            x = 780 + i * 115
            partes += [(0, 0), localidade_material_projetado(folha,
                ((x, 745), (x+90, 738), (x+125, 840), (x+25, 850)), (1672, 941))]
        return Composite((1920, 1080), *partes)

    def varal_exposicao_material(st, at):
        # O retorno confirmado permite as três juntas; não antecipar a troca.
        composicao = favor_historia_valor("varal_chuva", "composicao")
        troca = favor_historia_valor("varal_chuva", "etapa_posterior") == "troca_realizada"
        imagens = ("manha", "tarde", "noite") if composicao == "rodizio" and troca else (("tarde",) if composicao == "historia" else ())
        partes = [(0, 0), Solid("#00000000", xysize=(1920, 1080))]
        for i, periodo in enumerate(imagens):
            # Medido nas capturas 1920×1080 diurna/noturna: corda em y≈385.
            # As folhas ficam entre os painéis e acima do diálogo ampliado.
            partes += [(670 + i * 220, 390 + i * 2), Transform("images/favores/artefatos/varal_impressao_" + periodo + ".png", xysize=(175, 130), fit="contain")]
            partes += [(750 + i * 220, 375 + i * 2), Transform(Crop((1200, 195, 175, 420), "images/favores/objetos/varal_linha.png"), xysize=(12, 30))]
        return Composite((1920, 1080), *partes), None

image polo_pauta = polo_pauta_material()
image saude_entrevista = saude_entrevista_material()
image campus_aula_material = campus_aula_material()
image varal_exposicao = DynamicDisplayable(varal_exposicao_material)
