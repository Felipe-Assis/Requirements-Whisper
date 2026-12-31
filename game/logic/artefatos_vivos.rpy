# Projeções de leitura: abrir o instrumento não inicia nem ensaia a bancada.
default st_metricas_apresentadas = False

init python:
    from copy import deepcopy

    def av_primeira_analise(did):
        if did not in store.aprendizagem:
            return _("Não registrada neste save; não inferir erro ou acerto")
        return _("Adequada sem apoio") if store.aprendizagem[did] else _("Revisada com apoio")

    def av_ficha_fagerstrom():
        return {"id": "sa_doc_fagerstrom", "rota": "saude",
            "titulo": _("ByeByeFumo · ficha de revisão do requisito"),
            "origem": _("Inspeção · Fagerström"),
            "estado": _("Revisado · casos não executados"),
            "corpo": _("Fronteiras para conferir na etapa de testes."),
            "linhas": [(_("Anterior"), _("Classificar a pontuação, sem explicitar a recusa de valores fora da faixa.")),
                (_("Critério revisado"), _("Aceitar somente valores de 0 a 10; recusar 11.")),
                (_("Casos de fronteira propostos"), _("2 / 3 · 4 / 5 · 5 / 6 · 7 / 8")),
                (_("Primeira análise"), av_primeira_analise("saude_d12_fagerstrom"))],
            "limite": _("Exemplo de especificação do roteiro. A revisão não comprova execução dos casos nem constitui orientação clínica.")}

    def av_trilha_documento(qid):
        quadro = store.rast_quadros.get(qid, {})
        dados = rast_dados(qid)
        linhas = []
        for criterio in dados["criterios"]:
            par = quadro.get("ligacoes", {}).get(criterio["id"], ["", ""])
            teste = (_("nenhum teste") if par[1] is None else (par[1] or _("não selecionado")))
            linhas.append((criterio["id"], (par[0] or _("não selecionado")) + " → " + teste + "\n" + __(criterio["texto"])))
        linhas.append((_("Lacuna na atividade"), _("Identificada pelo jogador") if rast_lacuna_achada(qid) else _("Não identificada pelo jogador; não há crédito retroativo")))
        return linhas

    def av_documentos_didaticos(rota=None):
        rota = rota or current_route()
        if rota != current_route():
            return []
        docs = []
        if rota == "saude":
            if "saude_reg_inspecao" in store.registros:
                docs.append(av_ficha_fagerstrom())
            qid = "saude_rast_acesso"
            if store.rast_quadros.get(qid, {}).get("concluido"):
                docs.append({"id": "sa_doc_trilha", "rota": rota,
                    "titulo": _("ByeByeFumo · requisito, critério e teste"),
                    "origem": _("Quadro de rastreabilidade da partida"), "estado": _("Ligações registradas · consulta"),
                    "corpo": _("R3 / SEG01: o acesso da recepção ao histórico clínico exige um teste específico."),
                    "linhas": av_trilha_documento(qid),
                    "limite": _("Selecionar um teste não comprova sua execução. O quadro conserva a resposta; não preenche a lacuna ao ser consultado.")})
        elif rota == "startup" and "st_reg_metricas" in store.registros:
            linhas = [(_("Panorama inicial · 30 dias"), _("22% de retenção. Período distinto da medida semanal.")),
                (_("Pergunta acordada"), _("Os estudantes voltam a lançar e confiam no total?")),
                (_("Experimento · coorte beta"), _("Acompanhar retorno semanal; no fim do mês perguntar se o total bate com o gasto.")),
                (_("Primeira análise"), av_primeira_analise("st_d15_metrica"))]
            if store.st_metricas_apresentadas:
                linhas.append((_("Relato da equipe no lançamento"), _("Retenção semanal: 41% → 57%. Total conferido: 312 estudantes no último mês. Não é uma série de 22% a 57%.")))
            docs.append({"id": "st_doc_coorte", "rota": rota, "titulo": _("GranaGo · ficha de experimento"),
                "origem": _("Acordo de métricas"), "estado": _("Revisado · relato separado"),
                "corpo": _("A mesma pergunta, com período e população explícitos."), "linhas": linhas,
                "limite": _("Os números apresentados são relatos da equipe, não resultados calculados pela bancada do jogador.")})
        elif rota == "corporativo" and "co_reg_transicao" in store.registros:
            linhas = [(_("Cliente"), _("Solicita a consulta ou a ação; esconder botão não autoriza nem impede uma URL.")),
                (_("Servidor · autorização"), _("Confere perfil e escopo antes de aceitar a operação.")),
                (_("SGC e API"), _("O legado continua dono do chamado. O Compasso consulta pela integração, sem escrever por fora.")),
                (_("Histórico"), _("Cada mudança acrescenta autor, perfil, horário, ação, valor anterior e novo; não apaga a mudança anterior."))]
            if store.rast_quadros.get("co_rast_farol", {}).get("concluido"):
                linhas.extend(av_trilha_documento("co_rast_farol"))
            docs.append({"id": "co_doc_arquitetura_visual", "rota": rota,
                "titulo": _("Compasso · caminho da requisição"), "origem": _("Arquitetura e rastreabilidade"),
                "estado": _("Referência · execução separada"),
                "corpo": _("Cliente → autorização no servidor → SGC / API → histórico"), "linhas": linhas,
                "limite": _("O diagrama não comprova autorização em execução. Casos e evidências permanecem na bancada; a entrega conserva sua própria cópia.")})
        return docs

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
