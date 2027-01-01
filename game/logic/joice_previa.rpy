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
                return _("A lista tá vazia. O que você diria pra quem acabou de abrir essa tela?")
            if dados["ordem"][0] == "total":
                return _("Meu olho vai direto pro total. E se eu quiser ver o que entrou na conta? Eu compararia os dois jeitos antes de decidir o que destacar.")
            if dados["ordem"][0] == "lancamentos":
                return _("Vi os lançamentos primeiro. Se eu quiser saber quanto ainda posso gastar, onde eu olho? Tô falando de achar o total. Não conferi a conta.")
            return _("Vi os botões antes de ver os dados. Antes de tocar, como eu sei se é esse mesmo o lançamento que eu quero mudar?")
        if previa["rota"] == "saude":
            if not dados["campos"]:
                return _("Deu pra seguir os passos. Pra eu comentar a ficha e os avisos, me mostra um caso que você já registrou? Eu não rodei nenhum aqui.")
            if not dados["campos"]["nome"]:
                return _("O nome ficou em branco. Pelo aviso, dá pra saber onde voltar? Eu perguntaria pra quem usa a ficha no atendimento.")
            if not dados["campos"]["documento"]:
                return _("O documento tá em branco. Onde eu vejo se dá pra continuar e o que fica pendente? Essa regra só o pessoal da clínica pode confirmar.")
            return _("Os campos estão preenchidos. Depois de enviar, onde eu vejo a resposta? Só de olhar a ficha não dá pra saber se salvou tudo direitinho.")
        if any(c["estado"] == "Resolvido" and not c["tem_solucao"] for c in dados["chamados"]):
            return _("Aqui diz “Resolvido”. Cadê a explicação? Como a pessoa vai saber o que fizeram? Eu só olhei a tela, não testei o chamado.")
        if any(c["tem_solucao"] for c in dados["chamados"]):
            return _("Vi o estado e vi que tem uma descrição. Será que quem pediu ajuda entende o texto? Aqui ele não aparece, então não sei dizer.")
        return _("Dá pra ver o estado, mas a solução ainda não apareceu. E agora, a pessoa olha onde? Eu perguntaria pra quem acompanha o chamado.")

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
            corpo = __("{origem} · revisão {revisao}\n\n{comentario}\n\nA conversa não executou testes nem alterou a bancada ou a entrega.").format(
                origem=__(origem), revisao=memoria["revisao"], comentario=__(memoria["comentario"]))
            documentos.append({"id": "joice_previa_%s_%s" % (rota, semana),
                "titulo": __("Conversa sobre a interface · semana {n}").format(n=semana),
                "origem": NOME_JOICE, "estado": __("Prévia compartilhada"), "corpo": corpo})
        return documentos
