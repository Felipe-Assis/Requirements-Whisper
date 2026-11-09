# A demonstração é uma cópia deliberada da bancada, independente do candidato.
default projeto_entregas = {}
default projeto_historico = {}
default projeto_primeiros_ensaios = {}
default projeto_resultados_historicos = {}

init python:
    from copy import deepcopy

    def projeto_candidato(rota=None):
        rota = rota or current_route()
        if rota == "saude":
            if not store.sa_cadastro_aberta:
                return None
            config = {"ordem": list(store.sa_cadastro_ordem), "provisorio": sa_cadastro_provisorio_confirmado()}
            return {"revisao": store.sa_cadastro_revisao, "configuracao": config,
                    "resultados": deepcopy(store.sa_cadastro_resultados)}
        if rota == "startup":
            estado = store.st_oficina_gastos
            if not estado or estado.get("pendente"):
                return None
            return {"revisao": estado["revisao"],
                    "configuracao": {"patch": estado["patch"], "linhas": deepcopy(estado["linhas"]), "ordem": list(store.st_interface_ordem)},
                    "resultados": deepcopy(estado.get("testes", {}))}
        if rota == "corporativo":
            if not store.co_farol_iniciado:
                return None
            return {"revisao": store.co_farol_revisao,
                    "configuracao": {"patch": store.co_farol_patch, "descricao": store.co_farol_descricao},
                    "resultados": deepcopy(store.co_farol_evidencias),
                    "retorno": deepcopy(store.co_farol_registros), "auditoria": deepcopy(store.co_farol_auditoria)}
        return None

    def projeto_registrar_ensaio(rota):
        if rota not in store.projeto_primeiros_ensaios:
            candidato = projeto_candidato(rota)
            if candidato:
                store.projeto_primeiros_ensaios = dict(store.projeto_primeiros_ensaios, **{rota: deepcopy(candidato)})

    def projeto_entrega(rota=None):
        """Leitura isolada: nem abrir o documento nem alterá-lo muda o save."""
        return deepcopy(store.projeto_entregas.get(rota or current_route()))

    def projeto_publicar(rota=None):
        rota = rota or current_route()
        candidato = projeto_candidato(rota)
        if candidato is None or candidato == projeto_entrega(rota):
            return False
        store.projeto_entregas = dict(store.projeto_entregas, **{rota: deepcopy(candidato)})
        historico = deepcopy(store.projeto_historico)
        historico[rota] = historico.get(rota, []) + [deepcopy(candidato)]
        store.projeto_historico = historico
        return True

    def projeto_entrega_diferente(rota=None):
        return projeto_candidato(rota) != projeto_entrega(rota)

    def projeto_documentos(rota=None):
        rota = rota or current_route()
        avaliacao = projeto_avaliar(rota)
        linhas = [projeto_status_texto(avaliacao["status"]), projeto_escopo(rota)]
        entrega = projeto_entrega(rota)
        if entrega:
            linhas.append(_("Revisão demonstrada: ") + str(entrega["revisao"]))
            config = entrega["configuracao"]
            if rota == "saude":
                linhas.append(" → ".join(SA_CADASTRO_PASSOS[p] for p in config["ordem"]))
                linhas.append(_("Alternativa sem CPF confirmada") if config["provisorio"] else _("Alternativa sem CPF ainda sem acordo"))
            elif rota == "startup":
                linhas.append(_("Exclusão aplicada ao ") + (__("confirmar") if config["patch"] == "confirmar" else __("abrir a pergunta")))
                linhas += [l["id"] + " · " + st_gastos_dinheiro(l["valor"]) for l in config["linhas"]]
            else:
                linhas.append(dict(CO_FAROL_PATCHES)[config["patch"]])
                for registro in entrega.get("retorno", {}).values():
                    linhas.append(registro["titulo"] + " · " + registro["estado_publico"])
                    linhas += [evento["evento"] for evento in registro["historico"]]
            for caso in avaliacao["casos"].values():
                linhas.append(caso["titulo"] + " · " + projeto_caso_texto(caso["resultado"]))
            if projeto_entrega_diferente(rota):
                linhas.append(_("A bancada atual difere desta cópia. A entrega anterior foi preservada."))
        else:
            linhas.append(_("Não registrado nesta versão. Abra a oficina e escolha incorporar a revisão à demonstração."))
        linhas += avaliacao["pendencias"]
        return [{"id": rota + "_doc_entrega", "titulo": _("Demonstração da entrega"),
                 "origem": route_data(rota)["produto"], "estado": projeto_status_texto(avaliacao["status"]),
                 "corpo": "\n\n".join(linhas)}]
