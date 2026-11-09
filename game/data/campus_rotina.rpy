# Duas escolhas de vida universitária em cada bloco, sem nota ou moeda nova.
# A sala ocupa o Polo de Tecnologia já existente no mapa da cidade.
init 4 python:
    IM_ACOES.update({
        "aula": {"min": 60, "energia": -1, "nome": _("Participar da aula aberta"), "recompensa": _("Vivência universitária")},
        "grupo": {"min": 45, "energia": -1, "nome": _("Estudar com o grupo"), "recompensa": _("Conversa e amizade")},
    })
    IM_ORDEM_ACOES.extend(["aula", "grupo"])
    MAPA_ICONE_ACAO.update({"aula": "estudando", "grupo": "conversando"})
    CAMPUS_POI = {
            "id": "campus_sala", "nome": _("Sala de estudo da faculdade"),
            "lugar": "predio_projeto", "sub": _("térreo · sala aberta do campus"),
            "bg": "campus_sala_dia", "bg_noite": "campus_sala_noite",
            "abre": 1, "acoes": ["aula", "grupo"], "icone": "estudando",
        }
    for _campus_rota in ("saude", "startup", "corporativo"):
        ROUTES[_campus_rota]["mapa"]["pois"].append(dict(CAMPUS_POI))

image bg campus_sala_dia = Transform("images/evolucao/campus/campus_mesa.png", xysize=(1920, 1080), fit="cover")
image bg campus_sala_noite = Transform("images/evolucao/campus/campus_noite_mesa.png", xysize=(1920, 1080), fit="cover")
