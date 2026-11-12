# Salas e compromissos usam os POIs e o registro semanal do tempo livre.
init python:
    def im_rolar_salas(ajuste, passo):
        ajuste.change(max(0, min(ajuste.range, ajuste.value + passo)))

    def im_visita_disponivel(pid, semana, rota=None):
        aberto = any(p["id"] == pid and p["estado"] == "aberto" for p in im_pois(semana, rota))
        minutos = im_trajeto(store.im_local, pid, rota)["minutos"]
        chegada = store.game_hour * 60 + store.game_minute + minutos
        limite = {"biblioteca": 1200, "praia_areia": 1200, "laboratorio": 1080}.get(pid)
        return aberto and minutos <= store.im_minutos and (limite is None or chegada < limite)

    def im_salas_predio(semana, rota=None):
        lugar = im_lugar_do_poi(store.im_local, rota)
        return [p for p in im_pois(semana, rota) if p.get("lugar") == lugar and p["estado"] == "aberto"]

    def campus_colega(rota=None):
        return {"saude": "developer_test", "startup": "st_estudante", "corporativo": "co_dev"}[im_rota(rota)]

    def campus_agenda(semana, rota=None):
        d = im_dados(semana, rota)
        if not d:
            return []
        # O total semanal também inclui outras noites; a janela é deste bloco.
        reg = im_registro_bloco(semana, rota, criar=False)
        inicio = d["inicio"]
        if reg and reg.get("bloco") and semana == store.im_semana_atual and im_rota(rota) == current_route():
            inicio = _im_hm(_im_minutos_do_dia(store.im_fim) - reg["bloco"])
        inicio = im_hora_texto(inicio)
        fim = im_hora_texto(store.im_fim)
        acoes = {op["acao"] for op in im_opcoes(semana, todas=True, rota=rota)
                 if op["poi"] == "campus_sala"}
        return [{"acao": acao, "titulo": __(IM_ACOES[acao]["nome"]),
                 "janela": inicio + "–" + fim, "minutos": IM_ACOES[acao]["min"],
                 "feita": im_ja_feita(semana, acao, "campus_sala", "campus_sala", rota)}
                for acao in ("aula", "grupo") if acao in acoes]

    def mundo_progresso():
        feitos, total = registros_contagem()
        return feitos, total
