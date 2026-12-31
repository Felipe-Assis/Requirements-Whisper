# A chave da conversa é o contato ou o grupo. O ID da entrega é local à conversa.
default rw_conversas = {}
default rw_conversas_lidas = set()
# Na virada da semana o relógio ainda marca a cena anterior: a mensagem fica sem hora no Papo.
default papo_sem_hora = False

init python:
    def conversa_mensagens(cid):
        """Consulta sem marcar leitura, inclusive na previsão de telas."""
        return store.rw_conversas.get(cid, [])

    def conversa_nao_lidas(cid):
        return sum(1 for m in conversa_mensagens(cid)
                   if m["autor"] != "user" and (cid, m["id"]) not in store.rw_conversas_lidas)

    def conversa_ler(cid):
        """Ação de abertura no celular ou no notebook."""
        mensagens = conversa_mensagens(cid)
        if conversa_nao_lidas(cid):
            store.rw_conversas_lidas.update((cid, m["id"]) for m in mensagens if m["autor"] != "user")
            renpy.retain_after_load()
        return mensagens

    def _conversa_importar_pares(cid):
        # O histórico anterior ao Papo só continha falas já vistas, sem horário.
        if cid in store.rw_conversas or not store.chat_historicos.get(cid):
            return
        mensagens = []
        for i, (autor, texto) in enumerate(store.chat_historicos[cid]):
            entrega = "legado:%d" % i
            mensagens.append({"id": entrega, "autor": cid if autor == "assistant" else autor,
                              "texto": texto, "citacao": None, "foto": None, "audio": None,
                              "semana": None, "hora": None})
            store.rw_conversas_lidas.add((cid, entrega))
        store.rw_conversas[cid] = mensagens

    def conversa_entregar(cid, entrega, autor, texto, citacao=None, foto=None, audio=None, lida=False):
        """Texto também serve de legenda ou transcrição. Citação referencia outra entrega."""
        _conversa_importar_pares(cid)
        mensagens = conversa_mensagens(cid)
        if not entrega or any(m["id"] == entrega for m in mensagens):
            return False
        if citacao is not None and not any(m["id"] == citacao for m in mensagens):
            return False
        mensagem = {"id": entrega, "autor": autor, "texto": texto, "citacao": citacao,
                    "foto": foto, "audio": audio, "semana": chat_semana_contexto(),
                    "hora": None if store.papo_sem_hora else "%02d:%02d" % (store.game_hour, store.game_minute)}
        store.rw_conversas[cid] = mensagens + [mensagem]
        if lida:
            store.rw_conversas_lidas.add((cid, entrega))

        # A tela antiga desempacota pares e a grade consulta o histórico por contato.
        if cid in AMIGOS_DATA:
            pares = [("user" if m["autor"] == "user" else "assistant", m["texto"])
                     for m in store.rw_conversas[cid]]
            store.chat_historicos[cid] = pares
            if store.chat_contato_ativo == cid:
                store.chat_history = pares
        jogo = getattr(store, "RECADOS_JOGOS", {}).get(entrega)
        if jogo:
            store.jogos_tem.add(jogo)
            if rw_app_apresentar("primeiro_jogo", current_route(), chat_semana_contexto()):
                store.jogos_de = cid
        renpy.retain_after_load()
        return True
