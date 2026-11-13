# Só conversas aceitas entram na memória; recusar não muda vínculo ou custo.
default presenca_elenco_memoria = {}

init python:
    PRESENCA_ELENCO_CONTATOS = {
        "saude": ("developer_coding", "developer_test", "developer_ai", "developer_requirements"),
        "startup": ("st_mobile", "st_techlead", "st_qualidade"),
        "corporativo": ("co_dev", "co_legado", "co_mentora"),
    }

    def presenca_elenco_participou(cid, semana):
        reg = store.im_feitas.get(current_route(), {}).get(semana, {})
        return any(len(a) == 3 and a[1] in ("conversar", "ajudar", "mentoria") and a[2] == cid
                   for a in reg.get("acoes", []))

    def presenca_elenco_elegiveis(semana):
        rota = current_route()
        if (rota == "saude" and semana not in (2, 3)) or (rota != "saude" and semana != 3):
            return []
        return [cid for cid in PRESENCA_ELENCO_CONTATOS.get(rota, ())
                if (cid in store.contacts or getattr(store, "contato_" + cid, False))
                and getattr(store, "disponivel_" + cid, False)]

    def presenca_elenco_escolher(semana):
        """Consulta pura: a mesma partida produz o mesmo convite, sem sortear."""
        rota = current_route()
        memoria = getattr(store, "presenca_elenco_memoria", {}).get(rota, {})
        if semana in memoria:
            return None
        candidatos = presenca_elenco_elegiveis(semana)
        ordem = PRESENCA_ELENCO_CONTATOS.get(rota, ())
        anteriores = [s for s in memoria if s < semana]
        ultimo = memoria[max(anteriores)] if anteriores else None

        def prioridade(cid):
            afinidade = getattr(store, "amizade_" + cid, 0)
            faixa = 2 if afinidade >= 7 else 1 if afinidade >= 3 else 0
            # Recência desempata pertinência antes da afinidade: não monopolizar.
            return (presenca_elenco_participou(cid, semana), cid != ultimo,
                    faixa, -((ordem.index(cid) - semana) % len(ordem)))

        return max(candidatos, key=prioridade) if candidatos else None

    def presenca_elenco_registrar(semana, cid):
        if cid not in presenca_elenco_elegiveis(semana):
            return False
        rota = current_route()
        memoria = dict(getattr(store, "presenca_elenco_memoria", {}))
        semanas = dict(memoria.get(rota, {}))
        if semana in semanas:
            return False
        semanas[semana] = cid
        memoria[rota] = semanas
        store.presenca_elenco_memoria = memoria
        return True
