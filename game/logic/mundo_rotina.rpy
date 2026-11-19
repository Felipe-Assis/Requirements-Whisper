# Salas e compromissos usam os POIs e o registro semanal do tempo livre.
default campus_assuntos_conversados = {}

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

    def campus_ultima_visita(acao, rota=None):
        semanas = store.im_feitas.get(im_rota(rota), {})
        return max((s for s, reg in semanas.items() if any(a == acao for p, a, alvo in reg.get("acoes", []))), default=0)

    def campus_titulo_grupo(rota=None):
        if campus_ultima_visita("grupo", rota):
            return __("Reencontrar o grupo · acompanhamento")
        return __(IM_ACOES["grupo"]["nome"])

    def campus_convite_pendente():
        convite = store.biblioteca_convite
        if not convite or convite[0] != current_route():
            return False
        semana = convite[1]
        return semana > store.im_semana_atual or (semana == store.im_semana_atual
            and not im_bloco_concluido(semana, "principal", convite[0]))

    def campus_novidade():
        rota = current_route()
        if not campus_ultima_visita("grupo", rota):
            return None
        vistos = store.campus_assuntos_conversados.get(rota, set())
        leitura = campus_ultima_visita("biblioteca_companhia", rota)
        if leitura and ("leitura", leitura) not in vistos:
            return ("leitura", leitura), _("Gostei de dividir a mesa de leitura com você. Quer sentar aqui comigo de novo?")
        for tema, nota in store.universidade_caderno.get(rota, {}).items():
            chave = ("folha", tema)
            if nota.get("aplicacao") and chave not in vistos:
                ideia = dict(UNIVERSIDADE_TEMAS[tema]["ideias"])[nota["ideia"]]
                return chave, __("Você trouxe “{ideia}” para o estágio. Me mostra no caderno o que aconteceu quando tentou?").format(ideia=__(ideia))
        if getattr(store, "laboratorio_observado", False) and ("bancada",) not in vistos:
            return ("bancada",), _("Você anotou que um lembrete sumiu quando cancelou na bancada. Me mostra onde dá para ver a diferença?")
        convite = store.biblioteca_convite
        if convite and convite[0] == rota:
            semana = convite[1]
            vigente = campus_convite_pendente()
            chave = ("convite" if vigente else "convite_passado", semana)
            if chave not in vistos:
                fala = (__("Nossa leitura na biblioteca continua combinada para o tempo livre da semana {n}.").format(n=semana)
                        if vigente else _("Aquela leitura ficou para outra ocasião. Podemos marcar de novo quando for bom para você."))
                return chave, fala
        return None

    def campus_registrar_assunto(chave):
        store.campus_assuntos_conversados.setdefault(current_route(), set()).add(chave)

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
        return [{"acao": acao, "titulo": im_rotulo(acao, "campus_sala", rota=rota),
                 "janela": inicio + "–" + fim, "minutos": IM_ACOES[acao]["min"],
                 "feita": im_ja_feita(semana, acao, "campus_sala", "campus_sala", rota)}
                for acao in ("aula", "grupo") if acao in acoes]

    def mundo_progresso():
        feitos, total = registros_contagem()
        return feitos, total
