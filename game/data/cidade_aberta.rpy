# Os espaços públicos não herdam salas, pessoas ou materiais de outra rota.
init 4 python:
    IM_ACOES.update({
        "visita_publica": {"min": 15, "energia": 0, "nome": _("Conhecer o espaço público"), "recompensa": _("Conhecer a cidade")},
        "oficina": {"min": 45, "energia": -1, "nome": _("Oficina aberta · ideias para o bairro"), "recompensa": _("Experiência e escolha guardada")},
    })
    IM_ORDEM_ACOES.extend(["visita_publica", "oficina"])
    MAPA_ICONE_ACAO.update({"visita_publica": "observando", "oficina": "estudando"})
    CIDADE_POIS_PUBLICOS = [
        {"id": "cidade_instituto", "nome": _("Instituto · entrada pública"), "lugar": "instituto",
         "sub": _("entrada · informações de atendimento, sem acesso aos consultórios"),
         "bg": "fachada_instituto_tarde", "abre": 1, "acoes": ["visita_publica"], "icone": "observando"},
        {"id": "cidade_casarao", "nome": _("Casarão · mesa aberta do café"), "lugar": "casarao",
         "sub": _("térreo · troca de ideias aberta ao bairro"),
         "bg": "cafe_casarao_dia", "abre": 1, "acoes": ["visita_publica"], "icone": "cafe"},
        {"id": "cidade_torre", "nome": _("Torre Vértice · café público"), "lugar": "torre_vertice",
         "sub": _("térreo · café e informações para visitantes"),
         "bg": "cafe_torre_terreo_dia", "abre": 1, "acoes": ["visita_publica"], "icone": "cafe"},
        {"id": "cidade_oficina", "nome": _("Aceleradora · oficina aberta"), "lugar": "aceleradora",
         "sub": _("auditório · oficina opcional para qualquer estudante"),
         "bg": "demo_day_auditorio", "abre": 2, "acoes": ["oficina"], "icone": "estudando"},
    ]
    for _cidade_rota in ("saude", "startup", "corporativo"):
        ROUTES[_cidade_rota]["mapa"]["pois"].extend(dict(p) for p in CIDADE_POIS_PUBLICOS)
