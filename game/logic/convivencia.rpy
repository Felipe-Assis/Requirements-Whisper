default convivencia_memoria = {}

init python:
    def convivencia_primeira_semana(cid, favor_id):
        semana = getattr(store, "chat_conhecidos_semana", {}).get(cid)
        # Uma etapa vivida comprova apresentação em saves anteriores ao celular
        # ampliado. Consultar essa prova não adiciona telefone nem altera o favor.
        favores = [favor_id] if favor_id else []
        if cid == "npc_roommate":
            favores.append("jantar")
        if cid == "favor_helena":
            favores.append("prova")
        etapas_presenciais = globals().get("FAVORES_PESSOAS", {}).get(cid, {}).get("etapas")
        semanas = [s for fid in favores for etapa, s in favor_estado(fid).get("semanas", {}).items()
                   if isinstance(s, int) and s > 0 and (etapas_presenciais is None or etapa in etapas_presenciais)]
        if isinstance(semana, int):
            semanas.append(max(1, semana))
        if cid == "npc_roommate" and CONVIVENCIA_RAFA_REGISTROS.get(current_route()) in getattr(store, "registros", set()):
            semanas.append(1)
        npc = getattr(store, "npc_encontros", {}).get(cid, {})
        if isinstance(npc.get("primeira_semana"), int):
            semanas.append(npc["primeira_semana"])
        elif isinstance(npc.get("retorno_a_partir"), int):
            semanas.append(npc["retorno_a_partir"] - 1)
        return min(semanas) if semanas else None

    def convivencia_compromissos_no_local(poi, semana):
        presentes = set(npc_retornos_no_local(poi, semana)) if "npc_retornos_no_local" in globals() else set()
        mentoria = mentoria_disponivel(semana) if "mentoria_disponivel" in globals() else None
        if mentoria:
            dados = route_data()
            mentor = dados.get("mentoria", {}).get("mentor")
            agenda = dados.get("intermissoes", {}).get(semana, {}).get("agenda", {})
            if mentor in agenda.get(poi, ()):
                presentes.update(CONVIVENCIA_MENTORIAS.get(current_route(), {}).get(mentoria[0], ()))
        return presentes

    def convivencia_ocupados(semana):
        ocupados = set(favor_convivencia_ocupados(semana))
        if "route_data" in globals() and "npc_retorno_disponivel" in globals():
            retornos = route_data().get("retornos_pessoas", {}).get(semana, {})
            ocupados.update(cid for pessoas in retornos.values() for cid in pessoas
                            if npc_retorno_disponivel(cid, semana))
        mentoria = mentoria_disponivel(semana) if "mentoria_disponivel" in globals() else None
        if mentoria:
            ocupados.update(CONVIVENCIA_MENTORIAS.get(current_route(), {}).get(mentoria[0], ()))
        return ocupados

    def convivencia_agenda():
        semana = getattr(store, "im_semana_atual", 0)
        if not 1 <= semana <= 8 or getattr(store, "im_bloco_atual", "principal") not in FAVORES_BLOCOS:
            return {}
        memoria = getattr(store, "convivencia_memoria", {})
        ocupados = convivencia_ocupados(semana)
        agenda = {}
        presentes = set(ocupados)
        # A conversa termina; o passeio não desaparece. A pessoa permanece
        # no mesmo endereço neste bloco e não se teletransporta para outro.
        for eid, feita_na_semana in memoria.items():
            if feita_na_semana == semana and eid in CONVIVENCIA_ENCONTROS:
                encontro = CONVIVENCIA_ENCONTROS[eid]
                if encontro["cid"] not in presentes:
                    agenda[eid] = encontro
                    presentes.add(encontro["cid"])
        for eid, encontro in CONVIVENCIA_ENCONTROS.items():
            cid = encontro["cid"]
            if encontro.get("rota") and encontro["rota"] != current_route():
                continue
            if eid in memoria or cid in presentes:
                continue
            primeira = convivencia_primeira_semana(cid, encontro["favor"])
            if primeira is None:
                continue
            inicio = max(encontro["semana_min"], primeira + 1)
            fim = min(8, max(encontro["semana_max"], inicio))
            if not inicio <= semana <= fim:
                continue
            etapa = encontro["etapa"]
            if etapa and etapa not in favor_estado(encontro["favor"])["etapas"]:
                continue
            agenda[eid] = encontro
            presentes.add(cid)
        return agenda

    def convivencia_elegiveis(lugar_id):
        memoria = getattr(store, "convivencia_memoria", {})
        return [dict(e) for eid, e in convivencia_agenda().items()
                if e["poi"] == lugar_id and eid not in memoria]

    def convivencia_registrar(encontro_id):
        if encontro_id in getattr(store, "convivencia_memoria", {}) or encontro_id not in convivencia_agenda():
            return False
        memoria = dict(getattr(store, "convivencia_memoria", {}))
        memoria[encontro_id] = store.im_semana_atual
        store.convivencia_memoria = memoria
        return True

    def convivencia_nome(encontro_id):
        return im_nome(CONVIVENCIA_ENCONTROS[encontro_id]["cid"])

    def convivencia_mostrar(cid):
        # O passeio usa o segundo figurino já produzido, sem mudar a regra da
        # roupa usada no encontro reservado do favor.
        favor_cena_limpar()
        if cid.startswith("copa_"):
            poses = {"copa_tomas": "b_banco", "copa_danilo": "b_escuta", "copa_renato": "b_conversa"}
            renpy.show(cid + " " + poses[cid], at_list=[center_zoom])
        elif cid in ("favor_nina", "favor_nair", "favor_lia", "favor_guto", "favor_ademar", "favor_dora", "favor_iara"):
            renpy.show(cid + " alternativo_neutral", at_list=[center_zoom])
        elif cid == "npc_roommate":
            renpy.show("npc_roommate retorno", at_list=[center_zoom])
        elif cid.startswith(("saude_npc_", "st_npc_")):
            renpy.show(npc_sprite(cid, "neutral"), at_list=[center_zoom])
        elif cid == "favor_celina":
            celina_mostrar("sessao", "acolher")
        else:
            favor_historia_pessoa(cid[len("favor_"):], "retorno_neutral")
