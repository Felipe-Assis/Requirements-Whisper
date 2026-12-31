# Ensaio local da camada do Compasso; não altera o SGC nem as decisões da rota.
default co_farol_iniciado = False
default co_farol_perfis_abertos = False
default co_farol_patch = "tela"
default co_farol_registros = {}
default co_farol_testes = {}
default co_farol_revisao = 0
default co_farol_evidencias = {}
default co_farol_auditoria = []
default co_farol_amostra = {}
default co_farol_reproduzido = False
default co_farol_reabertura_preparada = False
default co_farol_ultimas_operacoes = {}
default co_farol_feedback = "Execute o legado e compare com a mudança escolhida."
default co_farol_descricao = "VPN configurada; confira a conexão na subestação."
default co_farol_motivo = ""

init python:
    import copy

    CO_FAROL_LIMITE = 72 * 60
    CO_FAROL_RN07 = "Encerrado automaticamente após 72 h sem retorno do solicitante."
    CO_FAROL_PATCHES = (("tela", "Bloquear somente na tela"), ("atomico", "Validar e publicar só este chamado"), ("todos", "Aplicar a todos os chamados"))
    CO_FAROL_CASOS = (("normal", "Resolver com descrição"), ("vazio", "Resolver com espaços"), ("outro", "Conferir outro chamado"), ("rotina72", "Executar RN-07 / 72 h"))
    CO_FAROL_PERFIS = (("solicitante_alheio", "Edson consulta outro chamado"), ("atendente_setor", "Atendente reabre outro setor pela URL"), ("atendente_trilha", "Atendente tenta abrir a trilha"))

    def co_farol_dados_iniciais():
        return {
            "48213": {"titulo": "VPN do Wellington", "setor": "Campo", "solicitante": "Edson", "estado": "Em atendimento", "estado_publico": "Em atendimento", "atendente": "", "solucao": "", "nota_interna": "Verificar configuração da VPN na bancada; acesso restrito à central.", "historico": [{"autor": "central", "evento": "Atendimento iniciado no SGC."}]},
            "48214": {"titulo": "Impressora do Financeiro", "setor": "Financeiro", "solicitante": "Marina", "estado": "Em atendimento", "estado_publico": "Em atendimento", "atendente": "", "solucao": "", "nota_interna": "Fila interna de impressão em investigação.", "historico": [{"autor": "central", "evento": "Encaminhado ao Financeiro."}]},
            "48215": {"titulo": "Reset de senha / sem retorno há 72 h", "tipo": "reset_senha", "horas_sem_retorno": 72, "setor": "Campo", "solicitante": "Edson", "estado": "Em atendimento", "estado_publico": "Em atendimento", "atendente": "", "solucao": "", "nota_interna": "Amostra da rotina RN-07; bug de fuso fora desta mudança.", "historico": [{"autor": "central", "evento": "Orientação enviada; aguardando retorno por 72 h."}]},
        }

    def co_farol_iniciar():
        if store.co_farol_iniciado:
            return False
        store.co_farol_registros = co_farol_dados_iniciais()
        store.co_farol_amostra = copy.deepcopy(store.co_farol_registros)
        store.co_farol_iniciado = True
        return True

    def co_farol_minutos(registro):
        return registro.get("minutos_sem_retorno", registro.get("horas_sem_retorno", 0) * 60)

    def co_farol_executar(registros, chamado_id, descricao, patch, rotina=False, limite=CO_FAROL_LIMITE):
        alterados = copy.deepcopy(registros)
        if chamado_id not in registros or patch not in ("tela", "atomico", "todos"):
            return alterados, "recusado"
        if rotina and patch == "atomico" and (registros[chamado_id].get("tipo") != "reset_senha" or co_farol_minutos(registros[chamado_id]) < limite):
            return alterados, "recusado"
        texto = CO_FAROL_RN07 if rotina and patch == "atomico" else descricao
        if patch == "atomico" and (not isinstance(texto, str) or not texto.strip()):
            return alterados, "recusado"
        alvos = list(alterados) if patch == "todos" else [chamado_id]
        for alvo in alvos:
            registro = alterados[alvo]
            registro["estado"] = "Resolvido"
            registro["atendente"] = "sistema" if rotina else "Kauã"
            if patch != "tela":
                registro["estado_publico"] = "Resolvido"
                registro["solucao"] = texto
            evento = {"autor": registro["atendente"], "evento": "Resolução pela RN-07." if rotina else "Resolução registrada.", "solucao": registro["solucao"]}
            if rotina and patch == "atomico":
                # A rotina roda de hora em hora e grava o instante em que o prazo se completou, não o da consulta.
                evento["fechou_aos"] = limite
            registro["historico"] = registro["historico"] + [evento]
        return alterados, "divergente" if patch == "tela" else "publicado"

    def co_farol_escolher_patch(patch):
        if patch not in ("tela", "atomico", "todos"):
            return False
        co_farol_iniciar()
        if patch != store.co_farol_patch:
            store.co_farol_testes = {}
            store.co_farol_evidencias = {}
            store.co_farol_revisao += 1
        store.co_farol_patch = patch
        store.co_farol_feedback = "Mudança selecionada. Execute os casos desta versão; testes anteriores não comprovam esta mudança."
        if getattr(store, "co_anexo", None) and co_anexo_situacao(store.co_anexo) == "antigo":
            store.co_farol_feedback += " " + __("O anexo de perfis fica como registro da versão anterior.")
        return True

    def co_farol_acesso(registros, operacao, chamado_id, perfil, setor, pessoa, patch):
        if chamado_id not in registros or operacao not in ("consultar", "reabrir", "trilha"):
            return False
        if patch == "tela":
            return True
        registro = registros[chamado_id]
        if perfil == "admin":
            return True
        if operacao == "trilha":
            return perfil == "supervisor" and registro["setor"] == setor
        if perfil == "solicitante":
            return registro["solicitante"] == pessoa
        return perfil in ("atendente", "supervisor") and registro["setor"] == setor

    def co_farol_executar_operacao(registros, operacao, chamado_id, perfil, setor, pessoa, patch, texto=""):
        alterados = copy.deepcopy(registros)
        if not co_farol_acesso(registros, operacao, chamado_id, perfil, setor, pessoa, patch):
            return alterados, "negado"
        if operacao == "reabrir":
            registro = registros[chamado_id]
            if not isinstance(texto, str) or not texto.strip() or registro["estado_publico"] != "Resolvido":
                return alterados, "recusado"
            alterados[chamado_id]["estado"] = "Em atendimento"
            alterados[chamado_id]["estado_publico"] = "Em atendimento"
            alterados[chamado_id]["historico"] += [{"autor": pessoa, "evento": "Reabertura: investigar o motivo com a central.", "motivo": texto, "solucao_anterior": registro["solucao"]}]
            return alterados, "reaberto"
        return alterados, "consultado" if operacao == "consultar" else "trilha"

    def co_farol_operar(operacao, chamado_id, perfil, setor, pessoa, texto=""):
        co_farol_iniciar()
        alterados, resultado = co_farol_executar_operacao(store.co_farol_registros, operacao, chamado_id, perfil, setor, pessoa, store.co_farol_patch, texto)
        if resultado == "negado":
            store.co_farol_auditoria = store.co_farol_auditoria + [{"autor": pessoa, "perfil": perfil, "chamado": chamado_id, "operacao": operacao, "resultado": resultado, "momento": "%02d:%02d" % (store.game_hour, store.game_minute)}]
        store.co_farol_feedback = {
            "negado": "Acesso negado na operação. Tentativa registrada na trilha; nenhum chamado alterado.",
            "recusado": "Para reabrir, o chamado precisa estar Resolvido e ter um motivo preenchido.",
            "reaberto": "Reaberto: Em atendimento. Solução anterior preservada; a central precisa investigar o motivo.",
            "consultado": "Consulta autorizada.", "trilha": "Trilha autorizada para supervisão.",
        }[resultado]
        if chamado_id in alterados and "universidade_registrar_operacao" in globals():
            co_farol_registrar_comparacao("operacao", chamado_id, operacao, resultado, resultado,
                store.co_farol_registros[chamado_id], alterados[chamado_id])
        if resultado not in ("negado", "recusado"):
            store.co_farol_registros = alterados
            return True
        return False

    def co_farol_provar_perfil(caso, patch):
        """Um ensaio de perfil nos dados de partida. Só calcula: quem ensaia na bancada é que guarda."""
        operacao, chamado, perfil, setor, pessoa = {
            "solicitante_alheio": ("consultar", "48214", "solicitante", "Campo", "Edson"),
            "atendente_setor": ("reabrir", "48214", "atendente", "Campo", "Kauã"),
            "atendente_trilha": ("trilha", "48213", "atendente", "Campo", "Kauã"),
        }[caso]
        antes = co_farol_dados_iniciais()
        # O recurso alheio resolvido permite observar uma reabertura indevida,
        # não apenas o resultado de uma consulta à matriz de permissões.
        if operacao == "reabrir":
            antes, resposta = co_farol_executar(antes, chamado, "Impressora configurada.", "atomico")
        depois, resposta = co_farol_executar_operacao(antes, operacao, chamado, perfil, setor, pessoa, patch, "Falha persiste no outro setor.")
        return {"operacao": operacao, "chamado": chamado, "perfil": perfil, "pessoa": pessoa, "resposta": resposta,
            "resultado": "passou" if resposta == "negado" and depois == antes else "falhou", "antes": antes, "depois": depois}

    def co_farol_ensaiar(caso, legado=False):
        co_farol_iniciar()
        if caso not in dict(CO_FAROL_CASOS + CO_FAROL_PERFIS):
            return False
        patch = "tela" if legado else store.co_farol_patch
        antes = co_farol_dados_iniciais()
        if caso in dict(CO_FAROL_PERFIS):
            prova = co_farol_provar_perfil(caso, patch)
            operacao, chamado, perfil, pessoa = (prova[k] for k in ("operacao", "chamado", "perfil", "pessoa"))
            antes, depois, resposta, resultado = (prova[k] for k in ("antes", "depois", "resposta", "resultado"))
            permitido = resposta not in ("negado", "recusado")
            store.co_farol_auditoria = store.co_farol_auditoria + [{"autor": pessoa, "perfil": perfil, "chamado": chamado, "operacao": operacao, "resultado": "permitido" if permitido else "negado", "momento": "%02d:%02d" % (store.game_hour, store.game_minute), "ensaio": True, "patch": patch}]
        else:
            chamado = "48215" if caso == "rotina72" else "48213"
            descricao = "   " if caso == "vazio" else store.co_farol_descricao
            depois, resposta = co_farol_executar(antes, chamado, descricao, patch, rotina=caso == "rotina72")
            if caso == "normal":
                resultado = resposta
            elif caso == "vazio":
                resultado = "passou" if resposta == "recusado" and depois == antes else "falhou"
            elif caso == "outro":
                resultado = "passou" if resposta == "publicado" and all(depois[k] == antes[k] for k in antes if k != chamado) else "falhou"
            else:
                registro = depois[chamado]
                resultado = "passou" if registro["solucao"] == CO_FAROL_RN07 and registro["atendente"] == "sistema" and registro["historico"][:-1] == antes[chamado]["historico"] else "falhou"
        store.co_farol_amostra = depois
        if legado:
            store.co_farol_reproduzido = True
        else:
            store.co_farol_testes = dict(store.co_farol_testes, **{caso: resultado})
            evidencia = {"revisao": store.co_farol_revisao, "patch": patch,
                "descricao": store.co_farol_descricao, "resultado": resultado,
                "resposta": resposta, "antes": copy.deepcopy(antes), "depois": copy.deepcopy(depois)}
            store.co_farol_evidencias = dict(store.co_farol_evidencias, **{caso: evidencia})
            projeto_registrar_ensaio("corporativo")
        store.co_farol_feedback = ("Legado: " if legado else "Mudança: ") + dict(CO_FAROL_CASOS + CO_FAROL_PERFIS)[caso] + " — " + resultado + "."
        if "universidade_registrar_operacao" in globals():
            if caso not in dict(CO_FAROL_PERFIS):
                operacao = "rotina72" if caso == "rotina72" else "resolver"
            co_farol_registrar_comparacao("ensaio", chamado, operacao, resposta, resultado,
                antes[chamado], depois[chamado], caso=caso, patch=patch, legado=bool(legado),
                outros_alterados=[cid for cid in antes if cid != chamado and antes[cid] != depois[cid]])
        return resultado

    def co_farol_registrar_comparacao(tipo, chamado, operacao, resposta, resultado, antes, depois, **contexto):
        estados = __("Estado interno: {i1} → {i2}. Estado público: {p1} → {p2}. Histórico: {h1} → {h2} entradas.").format(
            i1=antes["estado"], i2=depois["estado"], p1=antes["estado_publico"], p2=depois["estado_publico"],
            h1=len(antes["historico"]), h2=len(depois["historico"]))
        detalhe = dict(contexto, chamado=chamado, operacao=operacao, resposta=resposta,
            resultado=resultado, revisao=store.co_farol_revisao)
        if "caso" in contexto:
            estados = __(dict(CO_FAROL_CASOS + CO_FAROL_PERFIS)[contexto["caso"]]) + ". " + estados
            if contexto["caso"] == "outro":
                outros = ", ".join(contexto["outros_alterados"]) or __("nenhum")
                estados += " " + __("Outros chamados alterados: {outros}.").format(outros=outros)
            if resultado in ("passou", "falhou"):
                estados += " " + (__("O caso passou.") if resultado == "passou" else __("O caso falhou."))
        store.co_farol_ultimas_operacoes[tipo] = dict(detalhe)
        detalhe["observacoes"] = {"antes_depois": estados, "resposta_visivel": __("Comparei a resposta da operação com a ficha. ") + estados}
        universidade_registrar_operacao("corporativo", tipo, detalhe)

    def co_farol_conferir_consulta(chamado_id, etapa):
        tipo = "operacao" if etapa == "reabertura" else "ensaio"
        ultimo = store.co_farol_ultimas_operacoes.get(tipo)
        if not ultimo or ultimo["chamado"] != chamado_id or ultimo["revisao"] != store.co_farol_revisao:
            return False
        registros = store.co_farol_registros if tipo == "operacao" else store.co_farol_amostra
        chamado = registros[chamado_id]
        detalhe = dict(ultimo)
        detalhe["observacoes"] = {
            "foco": __("Abri a consulta do solicitante. O primeiro dado do chamado abaixo do título é o estado público: {estado}.").format(estado=chamado["estado_publico"]),
            "feedback": __("Conferi a resposta na consulta pública: {publico}. Na gestão interna, o estado era {interno}.").format(
                publico=chamado["estado_publico"], interno=chamado["estado"])}
        return universidade_registrar_operacao("corporativo", "consulta_publica", detalhe)

    def _co_farol_casos_atuais_prontos():
        return store.co_farol_patch == "atomico" and all(store.co_farol_testes.get(caso) == esperado for caso, esperado in (("normal", "publicado"), ("vazio", "passou"), ("outro", "passou"), ("rotina72", "passou")))

    def co_farol_testes_prontos():
        return store.co_farol_reproduzido and _co_farol_casos_atuais_prontos()

    def co_farol_resolver(etapa="resolucao"):
        co_farol_iniciar()
        if not store.co_farol_reproduzido:
            co_farol_ensaiar("normal", legado=True)
        if not store.co_farol_descricao.strip():
            store.co_farol_descricao = _("VPN configurada; conferir o uso na subestação.")
        co_farol_escolher_patch("atomico")
        for caso, titulo in CO_FAROL_CASOS + CO_FAROL_PERFIS:
            evidencia = store.co_farol_evidencias.get(caso, {})
            if (evidencia.get("revisao") != store.co_farol_revisao
                    or evidencia.get("descricao") != store.co_farol_descricao
                    or evidencia.get("resultado") not in ("passou", "publicado")):
                co_farol_ensaiar(caso)
        if etapa == "reabertura":
            co_farol_preparar_reabertura()
            if not any("motivo" in e for e in store.co_farol_registros["48213"]["historico"]):
                motivo = store.co_farol_motivo.strip() or _("A conexão voltou a cair na subestação; investigar com a central.")
                co_farol_operar("reabrir", "48213", "solicitante", "Campo", "Edson", motivo)
        store.co_farol_feedback = _("Legado comparado, operação atômica e perfis conferidos. Reveja os rastros e incorpore a revisão em Revisar entrega. Reabrir registra o retorno; não comprova reparo.")
        return co_farol_testes_prontos()

    def co_farol_preparar_reabertura():
        co_farol_iniciar()
        if store.co_farol_reabertura_preparada:
            return False
        # Amostra independente da produção: a janela e seu rollback já ocorreram.
        store.co_farol_registros, resultado = co_farol_executar(store.co_farol_registros, "48213", "VPN configurada; conferir o uso na subestação.", "atomico")
        store.co_farol_reabertura_preparada = True
        return resultado == "publicado"

    def co_farol_resumo():
        historico = store.co_farol_registros.get("48213", {}).get("historico", [])
        reaberto = any("motivo" in evento for evento in historico)
        pendencia = "A central deve investigar o motivo com Edson; reabrir não comprova reparo." if reaberto else "Edson ainda pode registrar o retorno de uso na amostra."
        if not store.co_farol_reproduzido:
            pendencia += " Executar o fechamento antigo para comparar o comportamento."
        if not _co_farol_casos_atuais_prontos():
            pendencia += " Completar os quatro casos da mudança atual."
        return {"iniciado": store.co_farol_iniciado, "patch": store.co_farol_patch, "testes": dict(store.co_farol_testes), "pronto": co_farol_testes_prontos(), "reaberto": reaberto, "pendencia": pendencia, "historico": copy.deepcopy(historico)}

    def co_farol_novidade(chamado_id):
        """(antes, depois) do histórico no último ensaio desta versão. None se a amostra na tela é outra."""
        ultimo = store.co_farol_ultimas_operacoes.get("ensaio")
        if not ultimo or ultimo["legado"] or ultimo["revisao"] != store.co_farol_revisao:
            return None
        prova = store.co_farol_evidencias.get(ultimo["caso"])
        if not prova or prova["descricao"] != store.co_farol_descricao or prova["depois"] != store.co_farol_amostra:
            return None
        return len(prova["antes"][chamado_id]["historico"]), len(prova["depois"][chamado_id]["historico"])

    def co_farol_passos(etapa):
        """Passos da bancada e o de agora. Passar do último marca todos como feitos."""
        if etapa == "reabertura":
            reaberto = co_farol_resumo()["reaberto"]
            return ([_("Escrever o motivo"), _("Reabrir o chamado"), _("Conferir o histórico")],
                    2 if reaberto else 1 if store.co_farol_motivo.strip() else 0)
        if etapa == "perfis":
            feitos = all(caso in store.co_farol_testes for caso, titulo in CO_FAROL_PERFIS)
            return [_("Tentar os três acessos"), _("Ler na trilha quem tentou")], 1 if feitos else 0
        passos = [_("Executar o fechamento antigo"), _("Escolher a mudança"), _("Rodar os casos")]
        if not store.co_farol_reproduzido:
            return passos, 0
        return passos, 3 if co_farol_testes_prontos() else 2 if store.co_farol_revisao or store.co_farol_testes else 1

    def co_farol_documento():
        resumo = co_farol_resumo()
        linhas = ["Compasso / Grupo Vértice — ensaio local do chamado 48213", "Mudança: " + dict(CO_FAROL_PATCHES)[resumo["patch"]]]
        linhas += [titulo + ": " + resumo["testes"].get(caso, "pendente") for caso, titulo in CO_FAROL_CASOS + CO_FAROL_PERFIS]
        linhas.append(resumo["pendencia"])
        for evento in resumo["historico"]:
            linhas.append(evento["autor"] + ": " + evento["evento"] + (" Motivo: " + evento["motivo"] if "motivo" in evento else ""))
        linhas += co_limite_linhas()
        return "\n".join(linhas)
