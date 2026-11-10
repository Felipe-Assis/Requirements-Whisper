init python:
    def projeto_status_texto(status):
        return {"consistente": _("Entrega consistente"), "pendente": _("Entrega com pendências"),
                "revisao": _("Requer revisão"), "nao_avaliado": _("Ainda sem avaliação")}[status]

    def projeto_caso_texto(resultado):
        return {"aprovado": _("Aprovado no ensaio"), "falhou": _("Falha observada"),
                "desatualizado": _("Evidência desatualizada"), "pendente": _("Acordo ainda pendente"), "nao_observado": _("Não observado")}[resultado]

    def projeto_escopo(rota):
        return {"saude": _("Escopo: cinco casos de cadastro fictício e acordo provisório. Não avalia toda a segurança clínica."),
                "startup": _("Escopo: cancelar, confirmar e desfazer na amostra de lançamentos. Não avalia sincronização nem lojas."),
                "corporativo": _("Escopo: resolução, RN-07 e três recusas de perfil na amostra do Compasso. Não avalia toda a produção.")}[rota]

    def projeto_avaliar(rota=None, candidato=False):
        rota = rota or current_route()
        entrega = projeto_candidato(rota) if candidato else projeto_entrega(rota)
        return projeto_avaliar_copia(rota, entrega)

    def projeto_avaliar_copia(rota, entrega):
        titulos = (SA_CADASTRO_CASOS if rota == "saude" else
                   {"cancelar": _("Cancelar exclusão"), "confirmar": _("Confirmar exclusão"), "desfazer": _("Desfazer exclusão")} if rota == "startup" else
                   dict(CO_FAROL_CASOS + CO_FAROL_PERFIS))
        avaliacao = {"status": "nao_avaliado", "casos": {}, "pendencias": [],
                     "revisao": entrega["revisao"] if entrega else None}
        if not entrega:
            return avaliacao
        config, resultados, revisao = entrega["configuracao"], entrega["resultados"], entrega["revisao"]
        for caso, titulo in titulos.items():
            rel = resultados.get("casos", {}).get(caso) if rota == "startup" else resultados.get(caso)
            atual, ok, critica = False, False, False
            if rel:
                if rota == "saude":
                    atual = (rel.get("revisao") == revisao and rel.get("ordem") == config["ordem"] and rel.get("provisorio") == config["provisorio"])
                    ok = (not rel.get("indevida") and rel.get("resultado") == rel.get("esperado")
                          and rel.get("resultado") != "requisito_pendente"
                          and rel.get("depois") == (rel.get("antes", []) + [rel.get("candidato")] if rel.get("esperado") == "aceito" else rel.get("antes"))
                          and (caso not in ("sem_documento", "provisorio_incompleto") or config["provisorio"]))
                    critica = bool(rel.get("indevida") or (caso == "duplicata" and rel.get("resultado") == "aceito")
                                   or (caso == "provisorio_incompleto" and rel.get("resultado") == "aceito"))
                elif rota == "startup":
                    atual = (resultados.get("revisao") == revisao and resultados.get("patch") == config["patch"]
                             and resultados.get("amostra") == config["linhas"])
                    esperado = [l for l in st_gastos_fixture() if caso != "confirmar" or l["id"] != "AL-18"]
                    ok = (rel.get("ok") is True and rel.get("depois") == esperado
                          and rel.get("total") == sum(l["valor"] for l in esperado))
                    antes, depois = rel.get("antes", []), rel.get("depois", [])
                    critica = bool((caso == "cancelar" and antes != depois)
                                   or any(l not in depois for l in antes if l["id"] != "AL-18"))
                else:
                    atual = (rel.get("revisao") == revisao and rel.get("patch") == config["patch"]
                             and rel.get("descricao") == config["descricao"])
                    antes, depois = rel.get("antes", {}), rel.get("depois", {})
                    esperado = "publicado" if caso == "normal" else "passou"
                    ok = rel.get("resultado") == esperado
                    chamado = "48215" if caso == "rotina72" else "48213"
                    critica = bool((caso in dict(CO_FAROL_PERFIS) and rel.get("resposta") != "negado")
                                   or (caso not in dict(CO_FAROL_PERFIS) and any(depois.get(k) != v for k, v in antes.items() if k != chamado))
                                   or any(depois.get(k, {}).get("historico", [])[:len(v["historico"])] != v["historico"] for k, v in antes.items()))
                    if caso == "normal":
                        registro = depois.get(chamado, {})
                        ok = ok and registro.get("estado_publico") == "Resolvido" and registro.get("solucao") == config["descricao"] and bool(config["descricao"].strip())
            resultado = "nao_observado" if not rel else "desatualizado" if not atual else "aprovado" if ok else "falhou"
            if atual and rota == "saude" and not critica and rel.get("resultado") == "requisito_pendente":
                resultado = "pendente"
            avaliacao["casos"][caso] = {"titulo": titulo, "resultado": resultado, "critica": critica and atual,
                "origem": "oficina_" + rota, "observado": deepcopy(rel)}
            if resultado != "aprovado":
                avaliacao["pendencias"].append(titulo + ": " + projeto_caso_texto(resultado))
        if any(c["critica"] for c in avaliacao["casos"].values()):
            avaliacao["status"] = "revisao"
        elif avaliacao["pendencias"]:
            avaliacao["status"] = "pendente"
        else:
            avaliacao["status"] = "consistente"
        return avaliacao

    def projeto_aprendizagem(rota=None):
        rota = rota or current_route()
        prefixo = {"saude": "saude", "startup": "st_", "corporativo": "co_"}[rota]
        tentativas = {k: v for k, v in store.aprendizagem.items() if k.startswith(prefixo)}
        # A primeira escolha é só leitura; uma correção não reescreve seu acerto.
        entrega = projeto_entrega(rota)
        casos = projeto_avaliar(rota)["casos"]
        return {"sem_apoio": sum(v is True for v in tentativas.values()),
                "com_apoio": sum(v is False for v in tentativas.values()),
                "demonstrada": bool(entrega and any(c["resultado"] == "aprovado" for c in casos.values())),
                "demonstradas": [c["titulo"] for c in casos.values() if c["resultado"] == "aprovado"],
                "observados": sum(r["id"] in store.registros for r in route_records(rota)),
                "primeiro_ensaio": deepcopy(store.projeto_primeiros_ensaios.get(rota)),
                "primeiro_status": projeto_avaliar_copia(rota, store.projeto_primeiros_ensaios.get(rota))["status"],
                "tentativas": deepcopy(tentativas)}

    def projeto_relacoes(rota=None):
        rota = rota or current_route()
        pontos = sum(get_friendship_point(cid) for cid in route_team(rota))
        return {"pontos": pontos, "proxima": pontos >= (30 if rota == "saude" else 15)}

    def projeto_nota_compat(rota):
        status = projeto_avaliar(rota)["status"]
        return {"consistente": "excelente", "pendente": "bom", "revisao": "ok", "nao_avaliado": None}[status]

    def projeto_registrar_resultado_historico(rota):
        nome = {"saude": "final_grade", "startup": "st_final_resultado", "corporativo": "co_final_resultado"}[rota]
        antigo = getattr(store, nome, None)
        if antigo and not store.projeto_historico.get(rota) and rota not in store.projeto_resultados_historicos:
            store.projeto_resultados_historicos = dict(store.projeto_resultados_historicos, **{rota: antigo})

    def projeto_epilogo_texto(rota=None):
        rota = rota or current_route()
        status = projeto_avaliar(rota)["status"]
        proxima = projeto_relacoes(rota)["proxima"]
        if status == "consistente":
            return (_("A equipe confere os casos aprovados com você e combina a próxima revisão. O vínculo continua depois da entrega.") if proxima else
                    _("Os casos demonstrados passaram. A despedida é breve; você leva um resultado documentado e a vontade de conversar mais na próxima equipe."))
        if status == "nao_avaliado":
            return _("A história da equipe chegou ao fim, mas esta partida não registrou uma demonstração da oficina. O projeto permanece sem avaliação desses casos.")
        if proxima:
            return _("A equipe fica ao seu lado para ordenar as pendências. O acolhimento ajuda a continuar; os casos ainda precisam ser corrigidos e demonstrados de novo.")
        if status == "revisao":
            return _("A falha crítica fica registrada para revisão. A despedida é reservada, e o próximo passo é corrigir a operação e procurar a equipe para conferir o resultado.")
        return _("A entrega conserva casos sem comprovação. Você leva as pendências anotadas e uma conversa de revisão para marcar com a equipe.")
