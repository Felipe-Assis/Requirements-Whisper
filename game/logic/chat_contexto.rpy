# Histórico de cada contato faz parte do save. A requisição em curso não faz.
default chat_historicos = {}
default chat_contato_ativo = ""
default chat_request_token = ""
default chat_mode_status = ""

init python:
    def chat_texto_literal(mensagem):
        # substitute=False já conserva colchetes. Só as chaves abrem tags.
        return mensagem.replace("{", "{{")

    def chat_registros_contexto():
        return [r for r in route_records() if r["id"] in store.registros]

    def chat_semana_contexto():
        if store.im_semana_atual:
            return store.im_semana_atual
        semanas = {"saude": (1, 2, 2, 3, 3, 4, 7, 8),
                   "startup": (1, 2, 2, 3, 3, 4, 5, 7),
                   "corporativo": (1, 1, 2, 2, 3, 3, 4, 7)}
        marcos = [semanas[current_route()][i] for i, r in enumerate(route_records())
                  if i < 8 and r["id"] in store.registros]
        feitas = list(store.im_feitas.get(current_route(), {}))
        return max(marcos + feitas + [1])

    def chat_contexto_resumo():
        registros = chat_registros_contexto()
        tema = __(registros[-1]["title"]) if registros else _("conhecendo o projeto")
        return __(route_data()["produto"]) + " · " + tema

    def chat_resposta_local(cid, mensagem):
        registros = chat_registros_contexto()
        produto = __(route_data()["produto"])
        texto = mensagem.casefold()
        if any(t in texto for t in ("faculdade", "aula", "cansad", "descans", "tempo livre")):
            if store.energia_semana <= 3:
                return _("A semana pesou. Reserve uma pausa antes de assumir outro compromisso. As aulas e o grupo do campus são opcionais; o mapa mostra o tempo e a energia que cada escolha pede.")
            return _("Vale separar tempo para o estágio, as aulas e o descanso. No campus você pode escolher a aula aberta ou o grupo de estudo; confira os minutos do bloco antes de se comprometer.")
        if not registros:
            return _("Estamos conhecendo {produto}. Antes de propor uma solução, converse com a equipe e peça um exemplo do problema. O que você já conseguiu observar?").format(produto=produto)
        ultimo = registros[-1]
        abertura = _("Sobre {produto}, o caderno já tem ‘{tema}’. ").format(produto=produto, tema=__(ultimo["title"]))
        if any(t in texto for t in ("revis", "requis", "teste", "criter", "critér", "como", "dúvida", "duvida")):
            return abertura + __(ultimo["text"]) + _(" Qual situação do projeto você quer comparar com isso?")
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

    def chat_guardar(cid, autor, mensagem):
        historico = list(store.chat_historicos.get(cid, []))
        historico.append((autor, mensagem))
        store.chat_historicos[cid] = historico
        if store.chat_contato_ativo == cid:
            store.chat_history = historico
        # A conversa pode ser salva sem sair do call screen.
        renpy.retain_after_load()

    def chat_abrir(cid):
        chat_fechar()
        store.chat_contato_ativo = cid
        store.chat_history = store.chat_historicos.setdefault(cid, [])
        info = AMIGOS_DATA.get(cid, {})
        store.current_assistant_id = info.get("assistant_id")
        store.chat_mode_status = (_("Modo local · sem internet") if chat_is_offline(cid) or is_web()
                                  else _("IA online · conversa sobre o projeto"))

    def chat_fechar():
        _chat_cancelar_requisicao()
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
            if not store.chat_mode_status:
                store.chat_mode_status = (_("Modo local · sem internet") if chat_is_offline(cid) or is_web()
                                          else _("IA online · conversa sobre o projeto"))
