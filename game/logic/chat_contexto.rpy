# Histórico de cada contato faz parte do save. A requisição em curso não faz.
default chat_historicos = {}
default chat_contato_ativo = ""
default chat_request_token = ""
default chat_mode_status = ""

init python:
    def chat_texto_literal(mensagem):
        # substitute=False já conserva colchetes. Só as chaves abrem tags.
        return mensagem.replace("{", "{{")

    def chat_contexto_publico(contato):
        rota = current_route()
        contexto = {"versao": 1, "rota": rota, "marco": "sem_fatos_compartilhados",
                    "fatos": [], "compromissos": []}
        if (contato not in route_data()["contacts_order"]
                or not getattr(store, "contato_" + contato, False)):
            return contexto
        for fato in CHAT_FATOS.get(rota, []):
            if fato["id"] in store.registros and contato in fato["contatos"]:
                contexto["fatos"].append({"id": fato["id"], "titulo": __(fato["titulo"]),
                                          "texto": __(fato["texto"])})
                contexto["marco"] = fato["id"]
        # Só o acordo já conversado é conhecido pela mentoria. Reservas
        # novas e presenças do campus não são compartilhadas por inferência.
        if contato == CHAT_MENTORES.get(rota):
            semanas = getattr(store, "agenda_semanas", {}).get(rota, {})
            for semana, estado in sorted(semanas.items()):
                acordo = estado.get("acordo")
                if acordo is not None:
                    noites = {noite: acordo[noite] for noite in ("terca", "quinta")
                              if acordo.get(noite) in ("grupo", "aula")}
                    contexto["compromissos"].append({"semana": semana, "noites": noites})
        return contexto

    def chat_registros_contexto():
        # Compatibilidade para leitores locais; nunca retorna o texto de
        # resolução dos exercícios guardado nos registros do notebook.
        return chat_contexto_publico(store.amigo_selecionado)["fatos"]

    # Semanas das chamadas de registrar(), na ordem de route_records().
    SEMANAS_REGISTROS = {"saude": (1, 2, 2, 3, 3, 4, 7, 8),
                         "startup": (1, 2, 2, 3, 3, 4, 5, 7),
                         "corporativo": (1, 2, 2, 2, 3, 3, 4, 7)}

    def chat_semana_contexto():
        if store.im_semana_atual:
            return store.im_semana_atual
        if current_route() in store.im_noites_inicio:
            return store.agenda_semana_atual
        # Saves anteriores à agenda só têm os marcos e as intermissões.
        marcos = [s for s, r in zip(SEMANAS_REGISTROS[current_route()], route_records())
                  if r["id"] in store.registros]
        feitas = list(store.im_feitas.get(current_route(), {}))
        return max(marcos + feitas + [1])

    def chat_contexto_resumo():
        cid = store.amigo_selecionado
        if cid == "joice":
            return joice_chat_resumo()
        if cid not in route_contacts_order():
            return ""
        fatos = chat_contexto_publico(cid)["fatos"]
        if fatos:
            return __(route_data()["produto"]) + " · " + fatos[-1]["titulo"]
        empresa = _("ISR-UG") if current_route() == "saude" else __(route_data()["empresa"])
        return __("{empresa} · conversa com {nome}").format(empresa=empresa, nome=__(AMIGOS_DATA[cid]["name"]))

    def chat_resposta_local(cid, mensagem):
        if cid == "joice":
            return joice_chat_resposta(mensagem)
        contexto = chat_contexto_publico(cid)
        fatos = contexto["fatos"]
        texto = mensagem.casefold()
        if any(t in texto for t in ("agenda", "acordo", "combinado", "terça", "terca", "quinta")):
            if contexto["compromissos"]:
                nomes = {"terca": _("terça-feira"), "quinta": _("quinta-feira")}
                atividades = {"grupo": _("estudo em grupo"), "aula": _("curso aberto")}
                linhas = []
                for compromisso in contexto["compromissos"]:
                    noites = compromisso["noites"]
                    escolhas = ", ".join(__("{noite}: {atividade}").format(noite=__(nomes[n]), atividade=__(atividades[a]))
                                         for n, a in noites.items()) or _("nenhuma atividade combinada")
                    linhas.append(__("semana {semana}: {escolhas}").format(semana=compromisso["semana"], escolhas=escolhas))
                return __("Aqui está o que ficou confirmado em cada semana: {acordos}. Se quiser mudar alguma coisa, a gente conversa de novo. Isso é só o combinado, não diz se você foi à aula ou ao grupo.").format(acordos="; ".join(linhas))
            return _("Não achei aqui nenhum horário que a gente já tenha confirmado. Dá uma olhada no planejamento do notebook e, se precisar mudar alguma coisa, combina com a mentoria.")
        if any(t in texto for t in ("faculdade", "aula", "cansad", "descans", "tempo livre")):
            return _("Vale separar tempo para o estágio, as aulas e o descanso. No campus você pode escolher a aula aberta ou o grupo de estudo; confira os minutos do bloco antes de se comprometer.")
        if not fatos:
            return _("Ainda não tenho aqui nenhuma anotação do que a gente conversou sobre isso. Me dá um exemplo do que ficou em dúvida? Assim eu não vou partir do princípio de que vocês já terminaram essa etapa.")
        ultimo = fatos[-1]
        abertura = __("Podemos retomar ‘{tema}’. ").format(tema=__(ultimo["titulo"]))
        if any(t in texto for t in ("revis", "requis", "teste", "criter", "critér", "como", "dúvida", "duvida")):
            return abertura + ultimo["texto"] + _(" Qual situação do projeto você quer comparar com isso?")
        enfoques = {
            "st_estudante": _("Me conta o que mudou para quem usa o app, com um exemplo do dia a dia."),
            "st_techlead": _("Vamos seguir o caminho do dado e conferir o que acontece quando alguma etapa falha."),
            "co_legado": _("Compare a anotação com a rotina existente antes de mudar o que já funciona."),
            "co_supervisora": _("Traga um episódio da central: quem precisava de quê e o que aconteceu."),
            "developer_test": _("Escolha uma situação inicial e um resultado que dê para observar."),
            "developer_security": _("Confira também quem pode fazer a ação e como o sistema responde a quem não pode."),
        }
        foco = enfoques.get(cid, _("Escolha um exemplo concreto e me conte o que ainda precisa esclarecer."))
        if any(autor == "assistant" for autor, _texto in store.chat_historicos.get(cid, [])):
            foco += _(" Podemos continuar pela dúvida que ficou na conversa anterior.")
        return abertura + foco

    def chat_guardar(cid, autor, mensagem, entrega=None):
        if entrega is None:
            entrega = "chat:%d" % len(store.chat_historicos.get(cid, []))
        return conversa_entregar(cid, entrega, cid if autor == "assistant" else autor, mensagem, lida=True)

    def chat_abrir(cid):
        chat_fechar()
        _conversa_importar_pares(cid)
        conversa_ler(cid)
        store.chat_contato_ativo = cid
        store.chat_history = store.chat_historicos.setdefault(cid, [])
        store.chat_mode_status = ""

    def chat_fechar():
        store.chat_despediu = False
        store.user_input = ""
        store.is_waiting = False
        store.pending_response = None
        store.chat_request_token = ""

    def chat_restaurar_historico():
        # Migra a conversa que saves antigos guardavam apenas na lista global.
        cid = store.chat_contato_ativo or store.amigo_selecionado
        if cid in AMIGOS_DATA:
            if cid not in store.chat_historicos and store.chat_history:
                store.chat_historicos[cid] = list(store.chat_history)
            store.chat_contato_ativo = cid
            store.chat_history = store.chat_historicos.setdefault(cid, [])
            store.chat_mode_status = ""
        for contato in store.chat_historicos:
            _conversa_importar_pares(contato)
