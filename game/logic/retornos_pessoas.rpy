# Pessoas sem contato próprio: memória de encontro e retorno opcional.
default npc_encontros = {}

init python:
    NPC_ENCONTROS = {
        "saude_npc_recepcao": {"rota": "saude", "mentoria": 3, "espera": 1},
        "saude_npc_ivo": {"rota": "saude", "mentoria": 2, "espera": 2},
        "saude_npc_celia": {"rota": "saude", "mentoria": 5, "espera": 1},
        "st_npc_joana": {"rota": "startup", "mentoria": 1, "espera": 1},
        "st_npc_rayane": {"rota": "startup", "mentoria": 1, "espera": 1},
        "st_npc_italo": {"rota": "startup", "mentoria": 4, "espera": 1},
    }

    def npc_encontro_registrar(cid, semana=None):
        """Registra presença, nunca uma menção em documento ou conversa."""
        semana = store.im_semana_atual if semana is None else semana
        if cid not in NPC_ENCONTROS or semana < 1:
            return False
        if cid in store.npc_encontros:
            return False
        store.npc_encontros[cid] = {
            "primeira_semana": semana,
            "retorno_a_partir": semana + NPC_ENCONTROS[cid]["espera"],
            "origem": "cena",
        }
        return True

    def npc_encontros_migrar(semana):
        """Mentoria comprova presença antiga, mas não a data do encontro."""
        if semana < 1:
            return
        rota = current_route()
        feitos = store.mentoria_passos.get(rota, 0)
        for cid, dados in NPC_ENCONTROS.items():
            if dados["rota"] == rota and feitos >= dados["mentoria"] and cid not in store.npc_encontros:
                # Sem semana comprovada: só a próxima semana pode receber
                # a nova ocasião. Reabrir o save não empurra esse limite.
                store.npc_encontros[cid] = {
                    "primeira_semana": None,
                    "retorno_a_partir": semana + 1,
                    "origem": "mentoria_legada",
                }

    def npc_roupa_retorno(cid, semana=None):
        semana = store.im_semana_atual if semana is None else semana
        encontro = store.npc_encontros.get(cid)
        return bool(encontro and semana >= encontro["retorno_a_partir"])

    def npc_sprite(cid, estado="neutral", semana=None):
        atributo = ("retorno_" if npc_roupa_retorno(cid, semana) else "") + estado
        return cid + " " + atributo

    def npc_retorno_disponivel(cid, semana=None):
        semana = store.im_semana_atual if semana is None else semana
        dados = NPC_ENCONTROS.get(cid)
        encontro = store.npc_encontros.get(cid)
        return bool(dados and dados["rota"] == current_route() and encontro
                    and "retorno_semana" not in encontro
                    and semana >= encontro["retorno_a_partir"])

    def npc_retorno_concluir(cid, semana=None):
        semana = store.im_semana_atual if semana is None else semana
        if not npc_retorno_disponivel(cid, semana):
            return False
        store.npc_encontros[cid]["retorno_semana"] = semana
        return True

    def npc_retornos_no_local(poi, semana=None):
        semana = store.im_semana_atual if semana is None else semana
        agenda = route_data().get("retornos_pessoas", {}).get(semana, {})
        return [cid for cid in agenda.get(poi, []) if npc_retorno_disponivel(cid, semana)]


# Complemento da observação escolhida, sem custo/recompensa adicionais.
# Recusar não marca retorno e não altera a mentoria nem a rota principal.
label npc_retornos_oferecer(op):
    $ npc_encontros_migrar(im_semana_atual)
    if op["acao"] != "observar":
        return
    $ renpy.dynamic("npc_retornos_pendentes", "npc_retorno_cid")
    $ npc_retornos_pendentes = npc_retornos_no_local(op["poi"])
    while npc_retornos_pendentes:
        $ npc_retorno_cid = npc_retornos_pendentes.pop(0)
        if npc_retorno_cid == "saude_npc_ivo":
            menu:
                "Conversar com [NOME_SAUDE_NPC_IVO] antes de sair":
                    call im_saude_retorno_ivo from _npc_retorno_ivo
                "Seguir com a observação que você já anotou":
                    pass
        elif npc_retorno_cid == "saude_npc_celia":
            menu:
                "Ouvir como [NOME_SAUDE_NPC_CELIA] reencontra os controles":
                    call im_saude_retorno_celia from _npc_retorno_celia
                "Deixar a conversa para outra ocasião":
                    pass
        elif npc_retorno_cid == "st_npc_italo":
            menu:
                "Rever as tarefas com [NOME_ST_NPC_ITALO]":
                    call im_startup_retorno_italo from _npc_retorno_italo
                "Seguir com a observação que você já anotou":
                    pass
    return
