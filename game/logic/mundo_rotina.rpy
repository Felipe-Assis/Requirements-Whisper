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
        if not campus_ultima_visita("grupo", rota):
            return __(IM_ACOES["grupo"]["nome"])
        motivo = campus_motivo_grupo(rota)
        if motivo:
            return __("Reencontrar o grupo · {motivo}").format(motivo=motivo[0].lower() + motivo[1:])
        return __("Reencontrar o grupo · só companhia")

    def campus_motivo_grupo(rota=None):
        # Mesmo texto que a agenda usa para o assunto, para mapa e agenda dizerem o mesmo.
        if im_rota(rota) != current_route():
            return ""
        novidade = campus_novidade()
        if not novidade:
            return ""
        return __(AGENDA_GRUPO_ASSUNTOS.get(novidade[0][0], _("Levar um assunto novo para a turma")))

    def campus_falta_grupo(rota=None):
        """Semana (atual ou anterior) em que a terça ficou reservada para o grupo e
        passou sem presença, ainda não comentada. 0 quando não há."""
        if "agenda_estado" not in globals():
            return 0
        vistos = store.campus_assuntos_conversados.get(im_rota(rota), set())
        for semana in (store.im_semana_atual, store.im_semana_atual - 1):
            estado = agenda_estado(semana, rota, criar=False) if semana > 0 else None
            if (estado and estado["reservas"].get("terca") == "grupo" and "terca" in estado.get("fechadas", [])
                    and "terca" not in estado.get("realizadas", {}) and ("falta", semana) not in vistos):
                return semana
        return 0

    def campus_pode_convidar(rota=None):
        # Só propõe outra data quando a próxima semana tem tempo livre.
        semana = store.im_semana_atual
        return semana < 8 and bool(im_dados(semana + 1, rota)) and not campus_convite_pendente()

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

    def mundo_preco(op):
        # Preço de agora: ação, trajeto a partir de onde a pessoa está e energia.
        if op["min_desloc"]:
            texto = __("{a} min + {d} de trajeto").format(a=op["min_acao"], d=op["min_desloc"])
        else:
            texto = __("{n} min").format(n=op["min_acao"])
        if op["energia"] < 0:
            return texto + " · " + __("−{n} energia").format(n=-op["energia"])
        if op["energia"] > 0:
            return texto + " · " + __("+{n} energia").format(n=op["energia"])
        return texto + " · " + __("sem gastar energia")

    def _mundo_folha_destaque(novas):
        bancada = store.laboratorio_defeito_visto or store.laboratorio_observado
        if bancada and "criterio" in novas:
            return "criterio"
        return next((t for t in UNIVERSIDADE_NOVIDADES if t in novas), novas[0])

    def _mundo_novidade(op, rota):
        """(prioridade, texto) do que esta opção traz de novo, ou None."""
        acao = op["acao"]
        if acao == "aula":
            novas = universidade_folhas_novas(rota)
            if not novas:
                return None
            tema = _mundo_folha_destaque(novas)
            texto = __("Curso aberto · folha nova: “{titulo}”").format(titulo=__(UNIVERSIDADE_TEMAS[tema]["titulo"]))
            if tema == "criterio" and (store.laboratorio_defeito_visto or store.laboratorio_observado):
                texto += " " + _("Você começa pela versão corrigida do lembrete que sumiu na bancada.")
            if len(novas) > 1:
                texto += " " + (__("E mais 1 folha nova no catálogo.") if len(novas) == 2
                                else __("E mais {n} folhas novas no catálogo.").format(n=len(novas) - 1))
            return 2, texto
        if acao == "grupo":
            nome = im_nome(campus_colega(rota))
            if not campus_ultima_visita("grupo", rota):
                return 1, __("Grupo de estudos · primeiro encontro com {nome}").format(nome=nome)
            motivo = campus_motivo_grupo(rota)
            if motivo:
                return 1, __("Grupo de estudos com {nome} · {motivo}").format(nome=nome, motivo=motivo)
            return 4, __("Grupo de estudos com {nome} · só companhia, sem assunto novo").format(nome=nome)
        if acao == "biblioteca_companhia":
            return 1, __("Biblioteca · a leitura combinada com {nome}").format(nome=im_nome(campus_colega(rota)))
        if acao == "laboratorio_rever" and not (store.laboratorio_defeito_visto or store.laboratorio_observado):
            return 3, _("Laboratório didático · a bancada do lembrete está aberta para visita")
        if acao == "convivencia" and "convivencia_tem_novidade" in globals() and convivencia_tem_novidade(op["alvo"]):
            p = im_poi(op["poi"], rota) or {}
            # Só a presença e o lugar: o assunto fica para a conversa.
            return 1, __("{nome} está em {lugar} e quer te contar uma coisa").format(
                nome=convivencia_nome(op["alvo"]), lugar=__(p.get("nome", "")))
        return None

    def mundo_novidades(semana, rota=None, limite=4):
        """O que tem de novo neste bloco: só o que cabe agora, com o preço atual.
        Cada item: id (ação), texto, custo e gratis. Nada aqui gasta tempo ou energia."""
        rota = im_rota(rota)
        todas = im_opcoes(semana, todas=True, rota=rota)
        itens, pessoas = [], set()
        for op in todas:
            if not op["ok"]:
                continue
            novidade = _mundo_novidade(op, rota)
            if not novidade:
                continue
            if op["acao"] == "convivencia":
                cid = CONVIVENCIA_ENCONTROS[op["alvo"]]["cid"] if "CONVIVENCIA_ENCONTROS" in globals() else op["alvo"]
                if cid in pessoas:
                    continue
                pessoas.add(cid)
            itens.append((novidade[0], len(itens), {"id": op["acao"], "texto": novidade[1],
                                                     "custo": mundo_preco(op), "gratis": False}))
        itens = [i[2] for i in sorted(itens)][:limite]
        # Sem folha nova, a releitura no caderno vale mais que a ida: é de graça.
        if any(o["acao"] == "aula" for o in todas) and not universidade_folhas_novas(rota):
            itens.append({"id": "aula", "texto": _("Curso aberto · as folhas já estão no seu caderno"),
                          "custo": _("Reler pelo caderno, na Mochila, não gasta tempo nem energia"), "gratis": True})
        return itens

    def mundo_progresso():
        feitos, total = registros_contagem()
        return feitos, total
