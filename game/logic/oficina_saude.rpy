# Estado local do ensaio: defaults participam de save/load e rollback.
default sa_cadastro_aberta = False
default sa_cadastro_ordem = ["gravar", "validar", "duplicidade"]
default sa_cadastro_selecionado = None
default sa_cadastro_revisao = 0
default sa_cadastro_resultados = {}
default sa_cadastro_caso = ""
# Casos que valiam até a última troca de ordem. O último da lista é o que estava na tela.
default sa_cadastro_perdidos = []

init python:
    SA_CADASTRO_PASSOS = {
        "validar": _("Conferir obrigatórios"),
        "duplicidade": _("Conferir documento duplicado"),
        "gravar": _("Gravar ficha"),
    }
    SA_CADASTRO_CASOS = {
        "nome_ausente": _("Nome em branco"),
        "duplicata": _("Documento já cadastrado"),
        "valido": _("Cadastro completo novo"),
        "sem_documento": _("CPF pendente · dados completos"),
        "provisorio_incompleto": _("CPF pendente · falta nome da mãe"),
    }
    SA_CADASTRO_SITUACOES = {
        "aceito": _("Ficha aceita"),
        "nome_ausente": _("Recusado: falta nome"),
        "duplicata": _("Recusado: documento já cadastrado"),
        "dados_provisorios_ausentes": _("Recusado: faltam dados do provisório"),
        "requisito_pendente": _("Pendente: confirmar alternativa sem CPF"),
    }

    def sa_cadastro_provisorio_confirmado():
        return "saude_p_cpf" in store.pistas_usadas

    def sa_cadastro_amostra(caso_id):
        """Identificadores DEMO não representam CPFs nem dados clínicos."""
        if caso_id not in SA_CADASTRO_CASOS:
            raise ValueError("Caso de cadastro desconhecido")
        antes = [
            {"id": "F-DEMO-01", "nome": "Pessoa Alfa (fictícia)", "documento": "DEMO-001", "nascimento": "01/01/1980", "mae": "Pessoa Matriz A (fictícia)"},
            {"id": "F-DEMO-02", "nome": "Pessoa Beta (fictícia)", "documento": "", "nascimento": "02/02/1982", "mae": "Pessoa Matriz B (fictícia)"},
        ]
        candidato = {"id": "F-DEMO-03", "nome": "Pessoa Gama (fictícia)", "documento": "DEMO-003", "nascimento": "03/03/1984", "mae": "Pessoa Matriz C (fictícia)"}
        if caso_id == "nome_ausente":
            candidato["nome"] = "   "
        elif caso_id == "duplicata":
            candidato["documento"] = "DEMO-001"
        elif caso_id in ("sem_documento", "provisorio_incompleto"):
            candidato["documento"] = ""
            if caso_id == "provisorio_incompleto":
                candidato["mae"] = ""
        return antes, candidato

    def sa_cadastro_executar(ordem, caso_id, provisorio=False):
        """Executa os três passos numa cópia e conserva a gravação prematura."""
        if len(ordem) != 3 or set(ordem) != set(SA_CADASTRO_PASSOS):
            raise ValueError("Use os três passos uma vez cada")
        antes, candidato = sa_cadastro_amostra(caso_id)
        depois = [dict(ficha) for ficha in antes]
        validacao = "aceito"
        if not candidato["nome"].strip():
            validacao = "nome_ausente"
        elif not candidato["documento"].strip():
            if not provisorio:
                validacao = "requisito_pendente"
            elif not candidato["nascimento"].strip() or not candidato["mae"].strip():
                validacao = "dados_provisorios_ausentes"
        # Ausência de documento não é um identificador compartilhado.
        duplicado = bool(candidato["documento"].strip()) and any(
            ficha["documento"] == candidato["documento"] for ficha in antes)
        esperado = validacao if validacao != "aceito" else ("duplicata" if duplicado else "aceito")
        resultado, rastro = "aceito", []
        for passo in ordem:
            if resultado != "aceito":
                rastro.append(SA_CADASTRO_PASSOS[passo] + _(" — não executado após a interrupção."))
            elif passo == "validar":
                resultado = validacao
                rastro.append(SA_CADASTRO_PASSOS[passo] + " — " + (_("campos conferidos.") if resultado == "aceito" else SA_CADASTRO_SITUACOES[resultado]))
            elif passo == "duplicidade":
                resultado = "duplicata" if duplicado else "aceito"
                rastro.append(SA_CADASTRO_PASSOS[passo] + " — " + (_("nenhum documento igual encontrado.") if resultado == "aceito" else _("duplicata recusada.")))
            else:
                depois.append(dict(candidato))
                rastro.append(_("Gravar ficha — F-DEMO-03 entrou na cópia."))
        return {"antes": antes, "depois": depois, "candidato": candidato,
                "resultado": resultado, "esperado": esperado,
                "indevida": esperado != "aceito" and len(depois) > len(antes),
                "rastro": rastro, "ordem": list(ordem), "provisorio": bool(provisorio)}

    def sa_cadastro_selecionar(passo):
        if passo not in SA_CADASTRO_PASSOS:
            return False
        store.sa_cadastro_selecionado = passo
        return True

    def sa_cadastro_posicionar(posicao):
        if type(posicao) is not int or posicao not in range(3) or store.sa_cadastro_selecionado not in SA_CADASTRO_PASSOS:
            return False
        ordem = list(store.sa_cadastro_ordem)
        origem = ordem.index(store.sa_cadastro_selecionado)
        if origem != posicao:
            valiam = [c for c, r in store.sa_cadastro_resultados.items() if sa_cadastro_evidencia_atual(r)]
            if valiam:
                ultimo = store.sa_cadastro_caso if store.sa_cadastro_caso in valiam else valiam[-1]
                store.sa_cadastro_perdidos = [c for c in valiam if c != ultimo] + [ultimo]
            ordem[origem], ordem[posicao] = ordem[posicao], ordem[origem]
            store.sa_cadastro_ordem = ordem
            store.sa_cadastro_revisao += 1
            store.sa_cadastro_resultados = {}
            store.sa_cadastro_caso = ""
            if "universidade_registrar_operacao" in globals():
                universidade_registrar_operacao("saude", "organizar", {
                    "revisao": store.sa_cadastro_revisao, "ordem": list(ordem),
                    "observacoes": {"foco": __("Ao reorganizar a ficha, deixei as etapas nesta ordem: {ordem}.").format(
                        ordem=" → ".join(__(SA_CADASTRO_PASSOS[p]) for p in ordem))}})
        return True

    def sa_cadastro_aviso():
        """Só fala do que a troca de ordem invalidou; vazio quando não há teste a repetir."""
        perdidos = [c for c in store.sa_cadastro_perdidos if c not in store.sa_cadastro_resultados]
        if not perdidos:
            return ""
        texto = __("Ordem alterada. Teste de novo “{caso}”.").format(caso=__(SA_CADASTRO_CASOS[perdidos[-1]]))
        if len(perdidos) > 1:
            texto += " " + __("{n} testes perderam a validade.").format(n=len(perdidos))
        return texto

    def sa_cadastro_passo():
        """Passo de agora na bancada: ver a ordem atual, trocar, repetir. 3 quer dizer tudo feito."""
        if sa_cadastro_pronto():
            return 3
        if store.sa_cadastro_revisao:
            return 2
        return 1 if store.sa_cadastro_resultados else 0

    def sa_cadastro_evidencia_atual(relatorio):
        return (relatorio["ordem"] == store.sa_cadastro_ordem
                and relatorio["provisorio"] == sa_cadastro_provisorio_confirmado())

    def sa_cadastro_ensaiar(caso_id):
        if caso_id not in SA_CADASTRO_CASOS:
            return False
        resultados = {caso: relatorio for caso, relatorio in store.sa_cadastro_resultados.items()
                      if sa_cadastro_evidencia_atual(relatorio)}
        resultados[caso_id] = sa_cadastro_executar(store.sa_cadastro_ordem, caso_id, sa_cadastro_provisorio_confirmado())
        resultados[caso_id]["revisao"] = store.sa_cadastro_revisao
        store.sa_cadastro_resultados = resultados
        store.sa_cadastro_caso = caso_id
        projeto_registrar_ensaio("saude")
        if "universidade_registrar_operacao" in globals():
            r = resultados[caso_id]
            resposta = __("{caso}. A ficha mostrou “{mensagem}”.").format(
                caso=__(SA_CADASTRO_CASOS[caso_id]), mensagem=__(SA_CADASTRO_SITUACOES[r["resultado"]]))
            contagem = __("Fichas antes: {antes}. Fichas depois: {depois}.").format(antes=len(r["antes"]), depois=len(r["depois"]))
            if r["indevida"]:
                contagem += " " + __("A ficha recusada ficou gravada.")
            universidade_registrar_operacao("saude", "ensaio", {"caso": caso_id, "revisao": store.sa_cadastro_revisao,
                "resultado": r["resultado"], "indevida": r["indevida"], "observacoes": {
                    "feedback": resposta, "antes_depois": __(SA_CADASTRO_CASOS[caso_id]) + ". " + contagem,
                    "resposta_visivel": resposta + " " + contagem}})
        return True

    def sa_cadastro_pronto():
        for caso in SA_CADASTRO_CASOS:
            relatorio = store.sa_cadastro_resultados.get(caso)
            if (not relatorio or not sa_cadastro_evidencia_atual(relatorio)
                    or relatorio["indevida"] or relatorio["resultado"] == "requisito_pendente"
                    or relatorio["resultado"] != relatorio["esperado"]):
                return False
        return True

    def sa_cadastro_resolver():
        # A conversa clínica é feita no roteiro, antes de executar a solução.
        if not sa_cadastro_provisorio_confirmado():
            return False
        if sa_cadastro_pronto():
            return True
        for posicao, passo in enumerate(("validar", "duplicidade", "gravar")):
            sa_cadastro_selecionar(passo)
            sa_cadastro_posicionar(posicao)
        store.sa_cadastro_perdidos = []
        for caso in SA_CADASTRO_CASOS:
            sa_cadastro_ensaiar(caso)
        return sa_cadastro_pronto()

    def sa_cadastro_resumo():
        atuais = [r for r in store.sa_cadastro_resultados.values() if sa_cadastro_evidencia_atual(r)]
        if any(r["indevida"] for r in atuais):
            return _("Gravação indevida no ensaio: uma ficha permaneceu após a recusa. Revise a ordem e repita os casos.")
        if sa_cadastro_pronto():
            return _("Cinco casos conferidos nesta ordem, sem ficha indevida. Evidência de ensaio, sem aprovação de produção.")
        if not sa_cadastro_provisorio_confirmado():
            return _("Pendente: confirmar a alternativa sem CPF com a equipe clínica. Os demais casos podem ser ensaiados.")
        return _("Pendente: executar os cinco casos na sequência atual e conferir as fichas antes e depois.")

    def sa_cadastro_documento():
        """Resumo sem dados de fichas, para correspondência da rota Saúde."""
        atuais = [(caso, r) for caso, r in store.sa_cadastro_resultados.items() if sa_cadastro_evidencia_atual(r)]
        linhas = [__("ByeByeFumo / {instituto} · ensaio de cadastro").format(instituto=__(NOME_INSTITUTO_SAUDE)),
                  __("Revisão ") + str(store.sa_cadastro_revisao),
                  " → ".join(SA_CADASTRO_PASSOS[p] for p in store.sa_cadastro_ordem), sa_cadastro_resumo()]
        for caso, relatorio in atuais:
            linhas.append(SA_CADASTRO_CASOS[caso] + ": " + SA_CADASTRO_SITUACOES[relatorio["resultado"]] +
                          (_("; ficha indevida na cópia") if relatorio["indevida"] else _("; fichas anteriores preservadas")))
        return {"estado": (_("Ensaiado") if sa_cadastro_pronto() else _("Pendente")), "corpo": "\n\n".join(linhas)}
