# O menu de carregar lê apenas o JSON do slot. A leitura de um save antigo
# sem rw_retomada não deve buscar dados na partida aberta.
init python:
    def retomada_contexto():
        # O menu de salvar pode estar em outro contexto. Os retornos da
        # história continuam na pilha da partida, inclusive no automático.
        retornos = renpy.game.contexts[0].get_return_stack()
        epilogo = any(r in retornos for r in ("_scene_epilogo_conquistas_final",
                      "_epilogo_favores_oferecer", "_epilogo_finais_desfecho", "_epilogo_quarto"))
        semana_agenda = agenda_semana_visivel()
        semana = semana_agenda
        concluida = None
        if epilogo:
            semana = concluida = 8
        elif hasattr(store, "im_parada_novos") and not hasattr(store, "im_proxima_cena"):
            # im_ponto_parada(N) prepara a agenda de N+1 antes de salvar.
            # Ao sair do resumo, o indicador de dia já pertence à nova semana.
            semana = concluida = store.semana

        rota = current_route() if store.chosen_job or concluida or semana > 1 or store.registros else ""
        trabalho = AGENDA_SEMANA_TRABALHO.get(rota, {})
        assunto = __(trabalho[semana]) if semana in trabalho else (
            __("Chegada ao estágio") if rota else __("Escolha da vaga"))
        feito = ""
        pendencia = ""
        proxima = None
        if rota and not epilogo:
            proximo = __("Retomar o trabalho com a equipe.")
            eid = {"saude": "saude_escrita", "startup": ST_ESCRITA_ID, "corporativo": "co_reabrir"}[rota]
            if agenda_pendente(semana_agenda, rota):
                pendencia = __("A mudança na agenda ainda não foi combinada.")
                proximo = __("Conferir a agenda com a mentoria.")
            elif store.escritas.get(eid, {}).get("status") == "pendente":
                pendencia = __("O requisito ficou em rascunho.")
                proximo = __("Rever o requisito e o critério de aceitação.")

        if concluida:
            feito = __("Semana {n} concluída").format(n=semana)
            if semana == 8:
                proximo = __("Ver como terminou o estágio.")
            else:
                proxima = semana + 1
                proximo = __(trabalho[proxima])
        elif rota:
            # Só títulos conhecidos. O texto escrito e as conversas ficam fora do JSON.
            feito = next((__(r["title"]) for r in reversed(route_records(rota))
                          if r["id"] in store.registros), "")
            if store.im_semana_atual:
                proximo = __("Voltar ao tempo livre.")
        else:
            proximo = __("Conferir as vagas de estágio.")
        return {"rota": rota, "semana": semana, "semana_concluida": concluida,
                "proxima_semana": proxima, "assunto": assunto, "feito": feito,
                "pendencia": pendencia, "proximo": proximo}

    def retomada_salvar_json(dados):
        dados["rw_retomada"] = retomada_contexto()

    config.save_json_callbacks.append(retomada_salvar_json)
