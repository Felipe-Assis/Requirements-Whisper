# Consulta da partida atual: as cenas continuam sendo responsáveis por conceder conquistas.
init python:
    def notebook_conquistas():
        if not notebook_projeto_escolhido():
            return []
        resultado = []
        vistos = set()
        for catalogo, origem in ((route_achievements(), _("Projeto")),
                                 ([a for a in conquistas_extra() if not a.get("cena")], _("Tempo livre")),
                                 ([a for a in conquistas_extra() if a.get("cena")], _("Cenas"))):
            for conquista in catalogo:
                if conquista["id"] in vistos or not achievement_unlocked(conquista):
                    continue
                vistos.add(conquista["id"])
                resultado.append({
                    "id": conquista["id"],
                    "title": conquista["title"],
                    "desc": conquista["desc"],
                    "origem": origem,
                    "icone": conquista.get("icone"),
                })
        return resultado
