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


screen conquistas_cartao(c, tam):
    # Capa da conquista: faixa de cor com o ícone da origem e, abaixo, título e descrição.
    frame:
        background Solid("#16212a")
        xsize 410
        padding (0, 0)
        vbox:
            fixed:
                xysize (410, 128)
                add Solid(c["cor"])
                if c.get("icone"):
                    add Transform(c["icone"], xysize=(84, 84), fit="contain") align (0.5, 0.5)
            frame:
                background None
                padding (18, 14)
                xsize 410
                vbox:
                    spacing 6
                    text c["title"] style "nb_secao" size tam
                    text c["desc"] style "nb_texto" size (tam - 4)
                    text c["origem"] style "nb_dica" size (tam - 6)


screen conquistas_consulta():
    $ secoes = conquistas_biblioteca()
    $ tam_conquista = 34 if texto_maior_ativo() else 28
    $ obtidas = sum(len(lista) for _titulo, lista in secoes)

    text _("Conquistas desta partida") style "nb_secao" size (tam_conquista + 2)
    text _("Lembranças de escolhas e encontros que aconteceram nesta rota. Não são uma certificação de competência."):
        style "nb_dica"
        size tam_conquista
        xmaximum 1300

    if not secoes:
        text _("Nenhuma conquista obtida por enquanto. Elas aparecem aqui conforme você vive a história."):
            style "nb_texto"
            id "notebook_conquistas_vazio"
            size tam_conquista
            xmaximum 1300
    else:
        text _("{n} obtidas até agora").format(n=obtidas) style "nb_dica" size tam_conquista

    for titulo, lista in secoes:
        text titulo style "nb_secao" size tam_conquista
        hbox:
            box_wrap True
            spacing 18
            box_wrap_spacing 18
            xmaximum 1340
            for c in lista:
                use conquistas_cartao(c, tam_conquista)

    text _("As conquistas ainda não obtidas ficam ocultas para preservar as descobertas da história."):
        style "nb_dica"
        size tam_conquista
        xmaximum 1300
