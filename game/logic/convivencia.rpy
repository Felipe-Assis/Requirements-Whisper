default convivencia_memoria = {}
# {encontro: {assunto, variante, semana}}: o que a despedida já contou.
default convivencia_assuntos = {}
# {encontro: {semana, bloco}}: o último passeio, para não cobrar duas vezes no mesmo bloco.
default convivencia_visitas = {}

init python:
    CONVIVENCIA_POR_TARDE = 2

    def convivencia_pessoas(encontro):
        return (encontro["cid"],) + encontro.get("junto", ())

    def convivencia_conversados(semana, rota=None):
        """Com quem já houve conversa ou opinião nesta tarde. Cada pessoa conta uma vez; o aceno não conta."""
        reg = im_registro_bloco(semana, rota, criar=False) or {}
        pessoas = set(reg.get("trocas", ()))
        for _poi, acao, alvo in reg.get("acoes", ()):
            if acao == "convivencia" and alvo in CONVIVENCIA_ENCONTROS:
                pessoas.update(convivencia_pessoas(CONVIVENCIA_ENCONTROS[alvo]))
        return pessoas

    def convivencia_cabe(cids, semana=None, rota=None):
        """Quem já conversou hoje não ocupa outra vaga."""
        conversados = convivencia_conversados(store.im_semana_atual if semana is None else semana, rota)
        return conversados.issuperset(cids) or len(conversados.union(cids)) <= CONVIVENCIA_POR_TARDE

    def convivencia_limite(encontro_id, semana, rota=None):
        """Por que este encontro não cabe mais na tarde, ou None."""
        if convivencia_cabe(convivencia_pessoas(CONVIVENCIA_ENCONTROS[encontro_id]), semana, rota):
            return None
        if len(convivencia_conversados(semana, rota)) >= CONVIVENCIA_POR_TARDE:
            return __("Você já parou para conversar com duas pessoas hoje")
        return __("Hoje só dá para conversar com mais uma pessoa")

    def convivencia_trocar(*cids):
        """Anota a conversa na hora: quem pede uma opinião e depois acena também conversou."""
        for encontro in convivencia_agenda().values():
            if encontro["cid"] in cids:
                cids += encontro.get("junto", ())
        reg = im_registro_bloco(store.im_semana_atual)
        reg["trocas"] = sorted(set(reg.get("trocas", ())).union(cids))

    def convivencia_primeira_semana(cid, favor_id):
        if cid == "co_supervisora":
            # A entrevista da segunda semana termina com a apresentação e o registro.
            return 2 if "co_reg_elicitacao" in getattr(store, "registros", set()) else None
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

    def convivencia_ocupados(semana, reservas_favores=None):
        ocupados = set(favor_convivencia_ocupados(semana) if reservas_favores is None else reservas_favores)
        if current_route() == "corporativo":
            for pessoas in (im_dados(semana) or {}).get("agenda", {}).values():
                ocupados.update(pessoas)
        if "route_data" in globals() and "npc_retorno_disponivel" in globals():
            retornos = route_data().get("retornos_pessoas", {}).get(semana, {})
            ocupados.update(cid for pessoas in retornos.values() for cid in pessoas
                            if npc_retorno_disponivel(cid, semana))
        mentoria = mentoria_disponivel(semana) if "mentoria_disponivel" in globals() else None
        if mentoria:
            ocupados.update(CONVIVENCIA_MENTORIAS.get(current_route(), {}).get(mentoria[0], ()))
        return ocupados

    def convivencia_reabre(encontro_id):
        """Visita feita sem fato a lembrar não gasta a lembrança que nasce depois.
        Só volta com fato novo, ainda não contado e em outro momento que a visita anterior."""
        memoria = getattr(store, "convivencia_memoria", {})
        encontro = CONVIVENCIA_ENCONTROS.get(encontro_id, {})
        if encontro.get("quando") and not encontro.get("gente"):
            # Encontro com assunto próprio: volta noutra semana, enquanto houver assunto. Os de
            # data/gente_cidade.rpy contam uma história e acontecem uma vez.
            return memoria.get(encontro_id, 9) < getattr(store, "im_semana_atual", 0)
        if (encontro_id not in memoria or encontro_id in getattr(store, "convivencia_assuntos", {})
                or convivencia_lembranca(encontro_id) is None):
            return False
        semana, bloco = getattr(store, "im_semana_atual", 0), getattr(store, "im_bloco_atual", "principal")
        visita = getattr(store, "convivencia_visitas", {}).get(encontro_id)
        if visita is None:
            # Save anterior ao registro de bloco: só uma semana posterior é certamente outro momento.
            return memoria[encontro_id] < semana
        return (visita["semana"], visita["bloco"]) != (semana, bloco)

    def convivencia_encerrado(encontro_id):
        return encontro_id in getattr(store, "convivencia_memoria", {}) and not convivencia_reabre(encontro_id)

    def convivencia_local_aberto(poi, semana):
        dados = im_poi(poi)
        return bool(dados) and dados.get("abre", 1) <= semana and poi not in (im_dados(semana) or {}).get("fechados", {})

    def convivencia_agenda():
        semana = getattr(store, "im_semana_atual", 0)
        if not 1 <= semana <= 8 or getattr(store, "im_bloco_atual", "principal") not in FAVORES_BLOCOS:
            return {}
        memoria = getattr(store, "convivencia_memoria", {})
        ocupados = convivencia_ocupados(semana)
        agenda = {}
        presentes = set(ocupados)
        agora = {"semana": semana, "bloco": store.im_bloco_atual}
        visitas = getattr(store, "convivencia_visitas", {})
        # A conversa termina; o passeio não desaparece. A pessoa permanece
        # no mesmo endereço neste bloco e não se teletransporta para outro.
        for eid, feita_na_semana in memoria.items():
            if (feita_na_semana == semana or visitas.get(eid) == agora) and eid in CONVIVENCIA_ENCONTROS:
                encontro = CONVIVENCIA_ENCONTROS[eid]
                if encontro["cid"] not in presentes:
                    agenda[eid] = encontro
                    presentes.update((encontro["cid"],) + encontro.get("junto", ()))
        # Quem tem assunto ("quando": nome da função que diz se há) vem antes do passeio da mesma pessoa.
        for eid, encontro in sorted(CONVIVENCIA_ENCONTROS.items(), key=lambda par: "quando" not in par[1]):
            cid = encontro["cid"]
            if "quando" in encontro and not globals()[encontro["quando"]]():
                continue
            if encontro.get("rota") and encontro["rota"] != current_route():
                continue
            if (eid in memoria and not convivencia_reabre(eid)) or cid in presentes:
                continue
            primeira = convivencia_primeira_semana(cid, encontro["favor"])
            if primeira is None:
                continue
            inicio = max(encontro["semana_min"], primeira + 1)
            # Os encontros de data/gente_cidade.rpy dependem da semana certa: conhecer alguém tarde não os adia.
            fim = encontro["semana_max"] if encontro.get("gente") else min(8, max(encontro["semana_max"], inicio))
            if not inicio <= semana <= fim or not convivencia_local_aberto(encontro["poi"], semana):
                continue
            etapa = encontro["etapa"]
            if etapa and etapa not in favor_estado(encontro["favor"])["etapas"]:
                continue
            if encontro.get("gente") and not gente_encontro_pode(encontro, presentes):
                continue
            agenda[eid] = encontro
            presentes.update((cid,) + encontro.get("junto", ()))
        # Assunto que nasceu depois do último encontro: a pessoa volta ao lugar dele para uma conversa curta.
        for eid in sorted((e for e in memoria if e in CONVIVENCIA_ENCONTROS), key=memoria.get, reverse=True):
            encontro = CONVIVENCIA_ENCONTROS[eid]
            pessoas = (encontro["cid"],) + encontro.get("junto", ())
            if (encontro.get("rota") in ("", None, current_route()) and not presentes.intersection(pessoas)
                    and convivencia_local_aberto(encontro["poi"], semana) and any(gente_assunto_pendente(c) for c in pessoas)):
                agenda[eid] = dict(encontro, retomada=True, atividade=_("De volta ao mesmo lugar"))
                presentes.update(pessoas)
        # A mesma agenda alimenta os retratos, as ações e as retomadas.
        # A luz que vale é a da chegada, mesmo ao sair antes do anoitecer.
        for eid in CONVIVENCIA_DIURNA.intersection(agenda):
            viagem = im_trajeto(store.im_local, agenda[eid]["poi"])["minutos"]
            if time_period((_im_minutos_do_dia() + viagem) // 60) == "noite":
                del agenda[eid]
        return agenda

    def celina_no_foyer():
        """O fundo e o painel do cineclube usam a mesma resposta."""
        semana = store.im_semana_atual
        if any(e["cid"] == "favor_celina" and e["poi"] != "favor_cine_foyer" for e in convivencia_agenda().values()):
            return False
        return favor_locais(semana).get("favor_celina", "favor_cine_foyer") == "favor_cine_foyer"

    def convivencia_elegiveis(lugar_id):
        return [dict(e) for eid, e in convivencia_agenda().items()
                if e["poi"] == lugar_id and (e.get("retomada") or not convivencia_encerrado(eid))]

    def convivencia_registrar(encontro_id):
        if convivencia_encerrado(encontro_id) or encontro_id not in convivencia_agenda():
            return False
        memoria = dict(getattr(store, "convivencia_memoria", {}))
        memoria[encontro_id] = store.im_semana_atual
        store.convivencia_memoria = memoria
        convivencia_anotar_visita(encontro_id)
        return True

    def convivencia_anotar_visita(encontro_id):
        store.convivencia_visitas = dict(getattr(store, "convivencia_visitas", {}),
            **{encontro_id: {"semana": store.im_semana_atual, "bloco": store.im_bloco_atual}})

    def convivencia_nome(encontro_id):
        return im_nome(CONVIVENCIA_ENCONTROS[encontro_id]["cid"])

    def convivencia_mostrar(cid, encontro_id=None):
        # O passeio usa o segundo figurino já produzido, sem mudar a regra da
        # roupa usada no encontro reservado do favor. O lugar de cada um vem de
        # G2_PASSEIOS (data/planos_g2.rpy); sem encontro, fica no centro.
        favor_cena_limpar()
        lugar = g2_passeio_lugar(encontro_id)
        banco = G2_PASSEIOS_BANCO.get(encontro_id)
        if banco and " " not in banco:
            g2_bento_pose(banco, lugar, quem=cid)
        elif banco:
            config.show(banco, at_list=[lugar])
        elif cid.startswith("copa_"):
            poses = {"copa_tomas": "b_banco", "copa_danilo": "b_escuta", "copa_renato": "b_conversa"}
            config.show(cid + " " + poses[cid], at_list=[lugar])
        elif encontro_id in ("nina_cine", "nina_titulo"):
            config.show("favor_nina cinema_neutral", at_list=[lugar])
        elif cid == "favor_nina":
            gente_nina("neutral", lugar)
        elif cid in ("favor_nair", "favor_lia", "favor_guto", "favor_ademar", "favor_dora", "favor_iara"):
            config.show(cid + " alternativo_neutral", at_list=[lugar])
        elif cid == "npc_roommate":
            config.show("npc_roommate retorno", at_list=[lugar])
        elif cid == "co_supervisora":
            config.show("co_supervisora retorno", tag="favor_pessoa", at_list=[lugar])
        elif cid.startswith(("saude_npc_", "st_npc_")):
            config.show(npc_sprite(cid, "neutral"), at_list=[lugar])
        elif cid == "favor_celina":
            if encontro_id:
                # celina_imagem já traz o zoom do cineclube; aqui o tamanho é o do lugar.
                config.show("celina", what=rosto_vivo("images/favores/personagens/celina_sessao_acolher.png", "celina", "favor_celina"), at_list=[lugar])
            else:
                celina_mostrar("sessao", "acolher")
        else:
            # Na orla António almoça sentado, no banco dele, que já tem lugar. No resto da cidade fica em pé.
            em_pe = cid == "favor_malu" and encontro_id not in (None, "antonio_orla")
            sentado = cid == "favor_malu" and not em_pe
            favor_historia_pessoa(cid[len("favor_"):], "neutral" if em_pe else "retorno_neutral")
            if encontro_id and not sentado:
                g2_poe("favor_pessoa", [lugar], do_zero=True)
        g2_passeio_camera(encontro_id)

    # ---------------- lembranças do que a pessoa viveu num favor ----------------
    # Resolvedores só leem o registro do favor e a posse. Devolvem uma variante
    # fechada de CONVIVENCIA_LEMBRANCAS, ou None quando o fato não está no save.

    def _cv_sergio():
        escolhas = favor_estado("catalogo")
        if "retorno" not in escolhas["etapas"] or not escolhas["escolhas"].get("atualizado_por_sergio"):
            return None
        return escolhas["escolhas"].get("formato")

    def _cv_nair():
        favor = favor_estado("feira")
        if "retorno" not in favor["etapas"]:
            return None
        item = getattr(store, "favores_itens", {}).get("feira_luminaria", {}).get("estado")
        devolvida = favor["escolhas"].get("luminaria_devolvida")
        if devolvida is True and item == "devolvido":
            return "devolvida"
        if devolvida is False and item == "emprestado":
            return "pendente"
        return None

    def _cv_danilo():
        favor = favor_estado("copa_aterro")
        site = favor["escolhas"].get("site")
        if "retorno" not in favor["etapas"] or not isinstance(site, dict) or site.get("publica", 0) < 2:
            return None
        return site.get("politica")

    def _cv_escolha(favor_id, etapa, chave, exigidas=(), ausentes=()):
        """Escolha de um favor, só se a etapa foi vivida e a prova que a sustenta está no registro.
        Devolve o valor cru; convivencia_lembranca o confere contra as variantes fechadas."""
        favor = favor_estado(favor_id)
        if etapa not in favor["etapas"] or any(a in favor["etapas"] for a in ausentes):
            return None
        escolhas = favor["escolhas"]
        if any(escolhas.get(prova) is not True for prova in exigidas):
            return None
        valor = escolhas.get(chave)
        return valor if isinstance(valor, str) else None

    def _cv_celina():
        formato = _cv_escolha("cineclube", "evento", "formato")
        # O trecho separado só conta se a autorização foi confirmada na sessão.
        if formato == "comentada" and favor_estado("cineclube")["escolhas"].get("trecho_autorizado") is not True:
            return None
        return formato

    CONVIVENCIA_RESOLVEDORES = {
        "sergio_feira": _cv_sergio, "nair_galeria": _cv_nair, "danilo_cafe": _cv_danilo,
        # Nina já conta no ateliê, em "continuidade", como foi observada.
        "nina_cafe": lambda: _cv_escolha("concurso_joice", "preparar", "observacao", ("observacao_entregue",), ("continuidade",)),
        "nina_cine": lambda: _cv_escolha("concurso_joice", "preparar", "observacao", ("observacao_entregue",), ("continuidade",)),
        # Só quem ajudou a fechar a refeição é lembrado dela; quem faltou fica na conversa de sempre.
        "guto_praca": lambda: _cv_escolha("jantar", "preparar", "cardapio", ("tarefa_encerrada",)),
        "guto_cine": lambda: _cv_escolha("jantar", "preparar", "cardapio", ("tarefa_encerrada",)),
        "lia_praca": lambda: _cv_escolha("jantar", "preparar", "tarefa", ("tarefa_encerrada",)),
        "celina_praca": _cv_celina,
        "nara_aterro": lambda: _cv_escolha("portfolio", "preparar", "abertura", ("aprovado",)),
        "antonio_orla": lambda: _cv_escolha("academia", "preparar", "formato", ("fluxo_conferido",)),
        "antonio_cafe": lambda: _cv_escolha("academia", "continuidade", "visita"),
        "bento_aterro": lambda: _cv_escolha("animais", "continuidade", "passeio"),
    }

    def convivencia_lembranca(encontro_id):
        regra = CONVIVENCIA_LEMBRANCAS.get(encontro_id)
        if regra is None or encontro_id not in CONVIVENCIA_ENCONTROS:
            return None
        variante = CONVIVENCIA_RESOLVEDORES[encontro_id]()
        if variante not in regra["variantes"]:
            return None
        # Outro encontro da mesma pessoa já contou este assunto: aqui vale a conversa de sempre.
        if convivencia_assunto_visto(CONVIVENCIA_ENCONTROS[encontro_id]["cid"], regra["assunto"], exceto=encontro_id):
            return None
        return variante

    def convivencia_assunto_visto(cid, assunto, exceto=None):
        return any(r.get("assunto") == assunto and CONVIVENCIA_ENCONTROS.get(eid, {}).get("cid") == cid
                   for eid, r in getattr(store, "convivencia_assuntos", {}).items() if eid != exceto)

    def convivencia_tem_novidade(encontro_id):
        # O mapa só precisa saber se há algo novo, nunca o que é.
        return (encontro_id not in getattr(store, "convivencia_assuntos", {})
                and convivencia_lembranca(encontro_id) is not None)

    def convivencia_assunto_registrar(encontro_id):
        """Chamada pela despedida, antes de registrar o encontro. Grava uma vez só."""
        if encontro_id in getattr(store, "convivencia_assuntos", {}) or encontro_id not in convivencia_agenda():
            return None
        variante = convivencia_lembranca(encontro_id)
        if variante is None:
            return None
        assuntos = dict(getattr(store, "convivencia_assuntos", {}))
        assuntos[encontro_id] = {"assunto": CONVIVENCIA_LEMBRANCAS[encontro_id]["assunto"],
                                 "variante": variante, "semana": store.im_semana_atual}
        store.convivencia_assuntos = assuntos
        return variante
