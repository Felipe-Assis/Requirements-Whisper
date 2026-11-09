# A conversa guarda somente o recorte mostrado, separado da bancada e entrega.
default joice_previas = {}

init python:
    from copy import deepcopy

    def _joice_previa_valida(previa):
        if not isinstance(previa, dict) or set(previa) != {"versao", "rota", "origem", "revisao", "dados"}:
            return False
        if (previa["versao"] != 1 or previa["rota"] not in ("saude", "startup", "corporativo")
                or previa["origem"] not in ("bancada", "entrega")
                or type(previa["revisao"]) is not int or previa["revisao"] < 0
                or not isinstance(previa["dados"], dict)):
            return False
        dados = previa["dados"]
        if previa["rota"] == "startup":
            return (set(dados) == {"ordem", "linhas"} and isinstance(dados["ordem"], list)
                and all(isinstance(p, str) for p in dados["ordem"])
                and sorted(dados["ordem"]) == ["acoes", "lancamentos", "total"]
                and isinstance(dados["linhas"], list)
                and all(isinstance(l, dict) and set(l) == {"id", "valor"}
                    and l["id"] in ("AL-17", "AL-18", "LI-04", "TR-09")
                    and type(l["valor"]) is int and 0 <= l["valor"] <= 99999999 for l in dados["linhas"])
                and len({l["id"] for l in dados["linhas"]}) == len(dados["linhas"]))
        if previa["rota"] == "saude":
            return (set(dados) == {"ordem", "provisorio", "caso", "campos"}
                and isinstance(dados["ordem"], list)
                and all(isinstance(p, str) for p in dados["ordem"])
                and sorted(dados["ordem"]) == ["duplicidade", "gravar", "validar"]
                and type(dados["provisorio"]) is bool and dados["caso"] in ("", "nome_ausente", "duplicata", "valido", "sem_documento", "provisorio_incompleto")
                and isinstance(dados["campos"], dict)
                and ((dados["caso"] == "" and not dados["campos"])
                    or (dados["caso"] != "" and set(dados["campos"]) == {"nome", "documento", "nascimento", "mae"}
                        and all(type(v) is bool for v in dados["campos"].values()))))
        return (set(dados) == {"chamados"} and isinstance(dados["chamados"], list) and bool(dados["chamados"])
            and all(isinstance(c, dict) and set(c) == {"id", "estado", "tem_solucao", "eventos"}
                and c["id"] in ("48213", "48214", "48215")
                and c["estado"] in ("Em atendimento", "Resolvido", "Reaberto", "Aberto")
                and type(c["tem_solucao"]) is bool and type(c["eventos"]) is int and c["eventos"] >= 0
                for c in dados["chamados"]))

    def joice_previa_disponivel(rota=None):
        rota = rota or current_route()
        if rota != current_route() or rota not in ("saude", "startup", "corporativo"):
            return None
        fonte = projeto_candidato(rota)
        origem = "bancada"
        if fonte is None:
            fonte = projeto_entrega(rota)
            origem = "entrega"
        if fonte is None:
            return None
        config = fonte["configuracao"]
        if rota == "startup":
            dados = {"ordem": list(config["ordem"]), "linhas": [
                {"id": l["id"], "valor": l["valor"]} for l in config["linhas"]]}
        elif rota == "saude":
            resultados = fonte.get("resultados", {})
            escolhido = getattr(store, "sa_cadastro_caso", "") if origem == "bancada" else ""
            candidatos = [escolhido] if escolhido else list(SA_CADASTRO_CASOS)
            caso, campos = "", {}
            for cid in candidatos:
                resultado = resultados.get(cid)
                if (resultado and resultado.get("ordem") == config["ordem"]
                        and resultado.get("provisorio") == config["provisorio"]
                        and isinstance(resultado.get("candidato"), dict)
                        and all(isinstance(resultado["candidato"].get(c), str)
                                for c in ("nome", "documento", "nascimento", "mae"))):
                    caso = cid
                    campos = {campo: bool(resultado["candidato"].get(campo, "").strip())
                              for campo in ("nome", "documento", "nascimento", "mae")}
                    break
            dados = {"ordem": list(config["ordem"]), "provisorio": bool(config["provisorio"]), "caso": caso, "campos": campos}
        else:
            # Conteúdo livre, nomes e notas internas nunca entram na conversa.
            dados = {"chamados": [{"id": cid, "estado": registro["estado_publico"],
                "tem_solucao": bool(registro.get("solucao", "").strip()),
                "eventos": len(registro.get("historico", []))}
                for cid, registro in sorted(fonte.get("retorno", {}).items())]}
        previa = {"versao": 1, "rota": rota, "origem": origem, "revisao": fonte["revisao"], "dados": dados}
        return deepcopy(previa) if _joice_previa_valida(previa) else None

    def joice_previa_comentario(previa):
        if not _joice_previa_valida(previa):
            return _("Ainda não há uma prévia para comentar.")
        dados = previa["dados"]
        if previa["rota"] == "startup":
            if not dados["linhas"]:
                return _("A lista aparece vazia. Como você explicaria esse estado para quem abriu a tela agora?")
            if dados["ordem"][0] == "total":
                return _("Encontro o total primeiro. Onde vejo o que entrou nessa conta? Eu compararia esses dois caminhos antes de escolher o destaque.")
            if dados["ordem"][0] == "lancamentos":
                return _("Vejo os lançamentos antes do total. Se eu quisesse saber quanto ainda posso gastar, onde procuraria? É uma pergunta sobre a leitura, não sobre a conta estar certa.")
            return _("Vejo as ações antes dos dados. Como confiro se é o lançamento que eu queria alterar? Eu procuraria essa referência antes de tocar num botão.")
        if previa["rota"] == "saude":
            if not dados["campos"]:
                return _("Consigo acompanhar a sequência que você mostrou. Para comentar a ficha e seus avisos, precisaria ver um caso que você já registrou. Eu não executei nenhum aqui.")
            if not dados["campos"]["nome"]:
                return _("O campo de nome aparece sem preenchimento. A orientação ajuda a perceber onde voltar? Quem usa a ficha é que pode contar se isso fica claro no atendimento.")
            if not dados["campos"]["documento"]:
                return _("O documento aparece em branco. Onde encontro a orientação para continuar ou entender a pendência? Eu não consigo confirmar essa regra clínica.")
            return _("A ficha reúne os campos preenchidos. Eu procuraria onde conferir a resposta depois de enviar. A aparência não me diz se os dados foram guardados corretamente.")
        if any(c["estado"] == "Resolvido" and not c["tem_solucao"] for c in dados["chamados"]):
            return _("Aqui diz Resolvido, mas não vejo uma explicação. Como a pessoa entende o que foi feito? Estou comentando o que aparece, sem testar o chamado.")
        if any(c["tem_solucao"] for c in dados["chamados"]):
            return _("Encontro o estado e a indicação de uma descrição. O texto faz sentido para quem pediu ajuda? Neste recorte ele está omitido, então eu não consigo dizer.")
        return _("A consulta mostra o estado, mas ainda não traz uma solução. Onde a pessoa procura a próxima orientação? Eu perguntaria isso a quem acompanha o chamado.")

    def _joice_previa_pode_mostrar(previa, semana=None):
        semana = getattr(store, "im_semana_atual", 0) if semana is None else semana
        return (getattr(store, "joice_conhecida", False) and _joice_previa_valida(previa)
                and previa["rota"] == current_route() and type(semana) is int and 1 <= semana <= 8)

    def joice_previa_confirmar(previa, semana=None):
        if not _joice_previa_pode_mostrar(previa, semana):
            return False
        semana = store.im_semana_atual if semana is None else semana
        memoria = {"semana": semana, "rota": previa["rota"], "origem": previa["origem"],
            "revisao": previa["revisao"], "recorte": deepcopy(previa), "comentario": joice_previa_comentario(previa)}
        anteriores = getattr(store, "joice_previas", {})
        if anteriores.get(previa["rota"], {}).get(semana) != memoria:
            novas = deepcopy(anteriores)
            novas.setdefault(previa["rota"], {})[semana] = memoria
            store.joice_previas = novas
        return True

    def joice_previa_memoria(rota=None, semana=None):
        semanas = getattr(store, "joice_previas", {}).get(rota or current_route(), {})
        if not semanas:
            return None
        return deepcopy(semanas.get(max(semanas) if semana is None else semana))

    def joice_previa_documentos(rota=None):
        rota = rota or current_route()
        documentos = []
        for semana, memoria in sorted(getattr(store, "joice_previas", {}).get(rota, {}).items()):
            origem = _("Bancada atual no momento da conversa") if memoria["origem"] == "bancada" else _("Cópia demonstrada")
            corpo = _("{origem} · revisão {revisao}\n\n{comentario}\n\nA conversa não executou testes nem alterou a bancada ou a entrega.").format(
                origem=origem, revisao=memoria["revisao"], comentario=memoria["comentario"])
            documentos.append({"id": "joice_previa_%s_%s" % (rota, semana),
                "titulo": _("Conversa sobre a interface · semana {n}").format(n=semana),
                "origem": NOME_JOICE, "estado": _("Prévia compartilhada"), "corpo": corpo})
        return documentos
