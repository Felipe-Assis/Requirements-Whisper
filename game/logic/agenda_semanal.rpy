# Reservar não cobra tempo nem comprova presença. Só a execução registra isso.
default agenda_semanas = {}
default agenda_semana_atual = 1
default im_noites_inicio = {}

init python:
    AGENDA_NOITES = ("terca", "quinta")
    AGENDA_MENTORES = {"saude": "developer_requirements", "startup": "st_mentora", "corporativo": "co_mentora"}
    AGENDA_ATIVIDADES = {"grupo": _("Estudo em grupo"), "aula": _("Curso aberto")}
    # As outras semanas já contêm passagens de vários dias dentro da cena.
    AGENDA_SEMANAS_NOITES = (2, 3, 4)

    def agenda_estado(semana, rota=None, criar=True):
        rota = rota or current_route()
        estados = store.agenda_semanas.get(rota, {})
        if semana not in estados:
            if not criar:
                return None
            estados = store.agenda_semanas.setdefault(rota, {})
            estados[semana] = {"reservas": {}, "acordo": None, "realizadas": {},
                               "quinta_autorizada": False, "pedido_quinta": False, "fechadas": []}
        return estados[semana]

    def agenda_semana_visivel():
        conhecidas = list(store.im_feitas.get(current_route(), {}))
        semana = max([store.agenda_semana_atual, store.im_semana_atual] + conhecidas)
        if current_route() not in store.im_noites_inicio and conhecidas and not store.im_semana_atual:
            # Entre cenas de um save antigo, a última intermissão concluída
            # não prova em que dia da semana seguinte a partida parou.
            semana = max(semana, max(conhecidas) + 1)
        return max(1, min(8, semana))

    def agenda_editavel(semana, noite, rota=None):
        rota = rota or current_route()
        estado = agenda_estado(semana, rota, criar=False) or {}
        legada_em_curso = (rota not in store.im_noites_inicio and
            bool(store.im_feitas.get(rota) or store.im_semana_atual))
        return (agenda_noite_disponivel(semana, noite, rota)
                and noite not in estado.get("realizadas", {})
                and noite not in estado.get("fechadas", [])
                and semana >= agenda_semana_visivel()
                and not (legada_em_curso and semana == agenda_semana_visivel()))

    def agenda_reservar(semana, noite, atividade, rota=None):
        if not agenda_editavel(semana, noite, rota) or atividade not in AGENDA_ATIVIDADES:
            return False
        estado = agenda_estado(semana, rota)
        if noite in estado["reservas"]:
            return estado["reservas"][noite] == atividade
        if atividade == "aula" and noite != "quinta":
            return False
        if atividade == "grupo" and noite == "quinta" and not estado["quinta_autorizada"]:
            return False
        estado["reservas"][noite] = atividade
        return True

    def agenda_liberar(semana, noite, rota=None):
        if not agenda_editavel(semana, noite, rota):
            return False
        estado = agenda_estado(semana, rota)
        return estado["reservas"].pop(noite, None) is not None

    def agenda_solicitar_quinta(semana, rota=None):
        if not agenda_editavel(semana, "quinta", rota):
            return False
        agenda_estado(semana, rota)["pedido_quinta"] = True
        return True

    def agenda_renegociar_quinta(semana, aceita, rota=None):
        estado = agenda_estado(semana, rota)
        if not estado["pedido_quinta"]:
            return False
        estado["pedido_quinta"] = False
        if aceita and agenda_editavel(semana, "quinta", rota):
            estado["quinta_autorizada"] = True
        return bool(aceita)

    def agenda_pendente(semana, rota=None):
        estado = agenda_estado(semana, rota, criar=False)
        return bool(estado and (estado["pedido_quinta"] or
            (estado["acordo"] is None and estado["reservas"]) or
            (estado["acordo"] is not None and estado["acordo"] != estado["reservas"])))

    def agenda_confirmar(semana, rota=None):
        estado = agenda_estado(semana, rota)
        estado["acordo"] = dict(estado["reservas"])
        return True

    def agenda_realizar(semana, noite, atividade, rota=None):
        if not agenda_noite_disponivel(semana, noite, rota) or atividade not in AGENDA_ATIVIDADES:
            return False
        estado = agenda_estado(semana, rota)
        if noite in estado["realizadas"]:
            return False
        estado["realizadas"][noite] = atividade
        return True

    def agenda_preparar_semana(semana, rota=None):
        rota = rota or current_route()
        # Executado na passagem de semana: carregar um save no meio dela
        # nunca decide a migração nem insere uma noite anterior ao save.
        store.im_noites_inicio.setdefault(rota, semana)
        store.agenda_semana_atual = min(8, semana)
        agenda_estado(min(8, semana), rota)

    def agenda_entrar_semana(semana, rota=None):
        # Também alcançável ao voltar de um save antigo já aberto na tela
        # de fim de semana, que passou pelo preparo antes da atualização.
        agenda_preparar_semana(semana, rota)

    def agenda_noite_disponivel(semana, noite, rota=None):
        rota = rota or current_route()
        inicio = store.im_noites_inicio.get(rota)
        return bool(inicio is not None and semana >= inicio and not (rota == "saude" and semana == 2)
                    and semana in AGENDA_SEMANAS_NOITES and noite in AGENDA_NOITES)

    def agenda_noite_nome(noite):
        return __("Terça-feira") if noite == "terca" else __("Quinta-feira")

    def agenda_resumo_escolha(atividade):
        return __(AGENDA_ATIVIDADES[atividade]) if atividade in AGENDA_ATIVIDADES else __("Livre")

    def agenda_descrever_mudanca(semana, rota=None):
        estado = agenda_estado(semana, rota)
        linhas = [__("Vamos combinar sua semana {n}:").format(n=semana)]
        for noite in AGENDA_NOITES:
            anterior = estado["acordo"]
            de = agenda_resumo_escolha(anterior.get(noite)) if anterior is not None else __("Ainda não combinado")
            para = agenda_resumo_escolha(estado["reservas"].get(noite))
            linhas.append(__("{dia}: {anterior} → {atual}.").format(dia=agenda_noite_nome(noite), anterior=de, atual=para))
        return "\n".join(linhas)

    def agenda_fechar_noite(semana, noite, rota=None):
        estado = agenda_estado(semana, rota)
        if noite not in estado["fechadas"]:
            estado["fechadas"].append(noite)

    def agenda_janela(semana, noite, rota=None):
        rota = rota or current_route()
        bloco = getattr(store, "im_blocos", {}).get(rota, {}).get(semana, {}).get(noite, {})
        inicio = bloco.get("inicio_hora")
        if inicio is None:
            inicio = 19 * 60 if rota == "startup" and semana == 2 and noite == "quinta" else 18 * 60 + 30
        return "%02d:%02d–%02d:%02d" % (inicio // 60, inicio % 60, (inicio + 90) // 60, (inicio + 90) % 60)

    def agenda_motivo_semana(semana, rota=None):
        rota = rota or current_route()
        if rota == "saude" and semana == 2:
            return __("Planejamento: entrevista, café e volta para casa acontecem no mesmo dia. Esta semana mantém os encontros do roteiro.")
        if semana in AGENDA_SEMANAS_NOITES:
            if agenda_noite_disponivel(semana, "terca", rota):
                return __("Duas noites no campus · 90 min por noite · chegada depois do expediente")
            return __("Planejamento: as noites desta semana não são inseridas em uma partida já iniciada.")
        return __("Planejamento: esta semana mantém os encontros do roteiro. A agenda não cria novas noites.")

    def agenda_proxima_oportunidade(semana, rota=None):
        for proxima in range(max(semana + 1, agenda_semana_visivel()), 9):
            if any(agenda_editavel(proxima, noite, rota) for noite in AGENDA_NOITES):
                return __("Próxima oportunidade: semana {n}, terça e quinta no campus.").format(n=proxima)
        return __("Não há outra noite de campus disponível nesta partida. Os encontros do roteiro continuam.")

    def agenda_efeito(atividade):
        # Usa o mesmo custo da execução; reservar não o cobra.
        dados = getattr(store, "IM_ACOES", {}).get(atividade, {})
        minutos = dados.get("min", 60 if atividade == "aula" else 45)
        energia = abs(dados.get("energia", -1))
        efeito = __("Vivência universitária") if atividade == "aula" else __("Conversa e amizade, dentro do limite semanal")
        if atividade == "grupo" and campus_ultima_visita("grupo"):
            efeito = __("Reencontro de acompanhamento com o colega")
        elif atividade == "aula" and len(getattr(store, "universidade_caderno", {}).get(current_route(), {})) == 3:
            efeito = __("Você já guardou as três folhas. Pode consultá-las e preparar uma ideia antes de entrar na aula")
        return __("Ao participar: {min} min · {energia} de energia · {efeito}. Não aprova exercícios técnicos.").format(min=minutos, energia=energia, efeito=efeito)

    def agenda_rotulo_atividade(opcao):
        sufixo = " · " + __("{n} min").format(n=opcao["min_acao"])
        return opcao["rotulo"].removesuffix(sufixo)

    def agenda_documentos(rota=None):
        rota = rota or current_route()
        documentos = []
        for semana, estado in sorted(store.agenda_semanas.get(rota, {}).items()):
            linhas = [__("Semana {n}").format(n=semana), agenda_motivo_semana(semana, rota)]
            for noite in AGENDA_NOITES:
                linhas.append("\n" + agenda_noite_nome(noite))
                if not agenda_noite_disponivel(semana, noite, rota):
                    linhas.append(__("Consulta histórica · sem encontro executável correspondente. Reservas e acordos antigos foram preservados."))
                linhas.append(__("Reserva: {atividade}").format(atividade=agenda_resumo_escolha(estado["reservas"].get(noite))))
                acordo = estado["acordo"]
                linhas.append(__("Acordo: {atividade}").format(atividade=(agenda_resumo_escolha(acordo.get(noite)) if acordo is not None else __("Ainda não confirmado"))))
                linhas.append(__("Realizado: {atividade}").format(atividade=(agenda_resumo_escolha(estado["realizadas"][noite]) if noite in estado["realizadas"] else __("Sem presença registrada"))))
            documentos.append({"id": "agenda_%s_%s" % (rota, semana), "titulo": __("Agenda · semana {n}").format(n=semana),
                "origem": im_nome(AGENDA_MENTORES[rota]), "estado": (_("Mudança a combinar") if agenda_pendente(semana, rota) else _("Planejamento registrado")),
                "corpo": "\n".join(linhas)})
        return documentos

    def agenda_mensagens(rota=None):
        rota = rota or current_route()
        mensagens = []
        for doc in agenda_documentos(rota):
            semana = int(doc["id"].rsplit("_", 1)[1])
            estado = agenda_estado(semana, rota, criar=False)
            if not (estado["acordo"] is not None or agenda_pendente(semana, rota) or estado["fechadas"]):
                continue
            assinatura = []
            for campo in ("reservas", "acordo", "realizadas"):
                valores = estado[campo] or {}
                assinatura.extend(valores.get(noite, "livre") for noite in AGENDA_NOITES)
            mensagens.append({"id": doc["id"] + "_" + "_".join(assinatura),
                "remetente": doc["origem"], "assunto": doc["titulo"] + " · " + __(doc["estado"]),
                "corpo": agenda_descrever_mudanca(semana, rota) + "\n\n" + doc["corpo"],
                "anexo_id": doc["id"]})
        return mensagens
