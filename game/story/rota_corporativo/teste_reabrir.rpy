# teste_reabrir.rpy
# Semana 8: como a reabertura do Edson no sábado apareceu no celular dele e na fila da central. Só mostra.
init 1 python:
    _co_motivo = _("O notebook do Wellington voltou a perder a VPN na porta da subestação.")
    TESTES_ANIMADOS["co_reabrir"] = {
        "rota": "corporativo", "titulo": _("Reabrir o 48213"), "lugar": _("Central de atendimento"),
        "sala": ("co_solicitante", "co_supervisora"), "app": "chamado",
        "lados": (("compasso", _("Celular de quem abriu")), ("compasso", _("Fila da central"))),
        "quadros": [
            {"t": _("Sábado à tarde"), "a": {"resolvido": True, "texto": TA_MODELO_VPN, "reabrir": True}, "b": {"resolvido": True, "texto": TA_MODELO_VPN},
                "fala": ("co_solicitante", _("Tava assim, Resolvido. E o Wellington sem VPN do meu lado."))},
            {"t": _("Escrever o motivo"), "a": {"motivo": _co_motivo}, "eb": (None, _("Ainda não chegou")),
                "fala": ("co_solicitante", _("Escrevi na porta da subestação, com uma mão só."))},
            {"t": _("Reabrir"), "dedo": "reabrir",
                "a": {"resolvido": False, "reabrir": False, "historico": [_("Sexta: resolvido pela central"), _("Sábado à tarde: reaberto")]},
                "b": {"resolvido": False, "motivo": _co_motivo},
                "ea": (True, _("Voltou para a fila")), "eb": (True, _("Motivo novo, solução anterior guardada")),
                "fala": ("co_supervisora", _("Chegou com o motivo, e o que a gente fez da outra vez continua ali embaixo."))}],
    }
    del _co_motivo
