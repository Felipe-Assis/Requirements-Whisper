# Só as curtidas de quem joga são escolhas. As do elenco acompanham o histórico.
default papo_curtidas = set()

init 8 python:
    PAPO_REPLICAS = {}
    for _pessoa, _assunto_id, _escolha_id in PAPO_CURTIDAS_ROTEIRO:
        _par = {"assunto": _assunto_id, "escolha": _escolha_id}
        PAPO_REPLICAS[_pessoa, _chat_roteiro_id(_par, "user")] = (
            _chat_roteiro_id(_par, "assistant"), _pessoa, _pessoa)

    # Jorge curte a sugestão de pôr a foto na wiki. A outra opção tem os
    # mesmos IDs, mas quem responde no grupo é o próprio Jorge, não a Ingrid.
    PAPO_REPLICAS["grupo_corporativo", "co_s3_foto:eu"] = ("co_s3_foto:3", "co_qualidade", "co_legado")

    def papo_curtiu(cid, entrega, mensagens):
        replica = PAPO_REPLICAS.get((cid, entrega))
        if replica:
            resposta, autor, quem = replica
            if any(m["id"] == resposta and m["autor"] == autor for m in mensagens):
                return quem
        return None

    def papo_curtir(cid, entrega):
        chave = (cid, entrega)
        if chave in store.papo_curtidas:
            store.papo_curtidas.remove(chave)
        else:
            store.papo_curtidas.add(chave)
            comentario = PAPO_COMENTARIOS_CURTIDA.get(chave)
            if (comentario and chat_roteiro_acessivel(cid) and not chat_roteiro_pendente(cid)
                    and conversa_mensagens(cid)[-1]["id"] == entrega):
                conversa_entregar(cid, entrega + ":curtida", cid, __(comentario), lida=True)
        renpy.retain_after_load()
