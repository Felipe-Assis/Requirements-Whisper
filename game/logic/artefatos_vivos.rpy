# Projeções de leitura: abrir o instrumento não inicia nem ensaia a bancada.
init python:
    from copy import deepcopy

    def artefato_vivo(rota=None):
        rota = rota or current_route()
        if rota != current_route():
            return None
        if rota == "startup":
            plano = store.planejamentos.get("st_plano")
            if not plano:
                return None
            selecionados = plano.get("selecionados", [])
            estado = store.st_oficina_gastos
            testes = estado.get("testes", {})
            atuais = (testes.get("revisao") == estado.get("revisao")
                and testes.get("patch") == estado.get("patch")
                and testes.get("amostra") == estado.get("linhas"))
            return {"rota": rota, "ocupadas": len(selecionados), "capacidade": 2,
                "no_ciclo": [__(item) for i, item in enumerate(ST_PLANO_ITENS) if i in selecionados],
                "adiados": [__(item) for i, item in enumerate(ST_PLANO_ITENS) if i not in selecionados],
                "revisao": estado.get("revisao", 0), "tem_app": bool(estado),
                "casos": [(caso, bool(resultado["ok"])) for caso, resultado in testes.get("casos", {}).items()] if atuais else []}
        if rota == "saude":
            if not store.sa_cadastro_aberta:
                return None
            caso = store.sa_cadastro_caso
            ensaio = store.sa_cadastro_resultados.get(caso)
            if not ensaio or not sa_cadastro_evidencia_atual(ensaio):
                ensaio = None
            return {"rota": rota, "revisao": store.sa_cadastro_revisao,
                "ordem": list(store.sa_cadastro_ordem), "provisorio": sa_cadastro_provisorio_confirmado(),
                "caso": caso if ensaio else "", "ensaio": deepcopy(ensaio)}
        if rota == "corporativo" and store.co_farol_iniciado:
            # A amostra é o DEPOIS do último caso, não a base inicial. Só
            # comparar quando o rastro identifica exatamente essa amostra.
            evidencia = next(((caso, rel) for caso, rel in reversed(list(store.co_farol_evidencias.items()))
                if rel.get("revisao") == store.co_farol_revisao
                and rel.get("patch") == store.co_farol_patch
                and rel.get("descricao") == store.co_farol_descricao
                and rel.get("depois") == store.co_farol_amostra), None)
            return {"rota": rota, "revisao": store.co_farol_revisao,
                "patch": store.co_farol_patch, "caso": evidencia[0] if evidencia else "",
                "antes": deepcopy(evidencia[1]["antes"]) if evidencia else {},
                "atual": deepcopy(evidencia[1]["depois"]) if evidencia else {},
                "retorno": deepcopy(store.co_farol_registros) if store.co_farol_reabertura_preparada else {}}
        return None

    def artefatos_vivos_documentos(rota=None):
        dados = artefato_vivo(rota)
        if not dados:
            return []
        titulo = {"startup": _("GranaGo · quadro do ciclo"),
            "saude": _("ByeByeFumo · cadastro antes e depois"),
            "corporativo": _("Compasso · evolução da consulta")}[dados["rota"]]
        return [{"id": dados["rota"] + "_doc_artefato", "titulo": titulo,
            "origem": _("Consulta visual do trabalho na partida"), "estado": _("Estado atual · somente leitura"),
            "corpo": _("Abra o artefato para comparar as escolhas e os efeitos já registrados nesta partida. A consulta acompanha o estado atual da bancada; a cópia incorporada à entrega continua separada no painel da entrega.")}]
