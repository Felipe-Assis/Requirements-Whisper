# Consulta da partida atual: as cenas continuam sendo responsáveis por conceder conquistas.
init python:
    def notebook_conquistas():
        if not notebook_projeto_escolhido():
            return []
        resultado = []
        vistos = set()
        for catalogo, origem in ((route_achievements(), _("Projeto")),
                                 (conquistas_extra(), _("Tempo livre"))):
            for conquista in catalogo:
                if conquista["id"] in vistos or not achievement_unlocked(conquista):
                    continue
                vistos.add(conquista["id"])
                resultado.append({
                    "id": conquista["id"],
                    "title": conquista["title"],
                    "desc": conquista["desc"],
                    "origem": origem,
                })
        return resultado


screen conquistas_consulta():
    $ obtidas = notebook_conquistas()
    $ tam_conquista = 34 if texto_maior_ativo() else 28

    text _("Conquistas desta partida") style "nb_secao" size (tam_conquista + 2)
    text _("Lembranças de escolhas e encontros que aconteceram nesta rota. Não são uma certificação de competência."):
        style "nb_dica"
        size tam_conquista
        xmaximum 1300

    if not obtidas:
        text _("Nenhuma conquista obtida por enquanto. Elas aparecem aqui conforme você vive a história."):
            style "nb_texto"
            id "notebook_conquistas_vazio"
            size tam_conquista
            xmaximum 1300

    for conquista in obtidas:
        frame:
            style "nb_cartao"
            vbox:
                spacing 8
                text conquista["title"] style "nb_secao" size (tam_conquista + 2)
                text conquista["desc"] style "nb_texto" size tam_conquista xmaximum 1300
                text (__(conquista["origem"]) + __(" · obtida")) style "nb_dica" size tam_conquista

    text _("As conquistas ainda não obtidas ficam ocultas para preservar as descobertas da história."):
        style "nb_dica"
        size tam_conquista
        xmaximum 1300
