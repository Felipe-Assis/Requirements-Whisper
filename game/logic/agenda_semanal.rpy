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

    # Trabalho já anunciado pela campanha; nada aqui antecipa resultado.
    AGENDA_SEMANA_TRABALHO = {
        "saude": {2: _("entrevista com as médicas"), 3: _("casos de uso e especificação"),
                  4: _("arquitetura do sistema"), 5: _("gestão do trabalho"), 6: _("implementação"),
                  7: _("testes e segurança"), 8: _("implantação e apresentação")},
        "startup": {2: _("entrevistas sobre o app"), 3: _("histórias e critérios"), 4: _("arquitetura do app"),
                    5: _("plano e prioridades"), 6: _("codificação"), 7: _("testes e segurança"),
                    8: _("lançamento e demo day")},
        "corporativo": {2: _("entrevistas sobre os chamados"), 3: _("histórias e critérios"),
                        4: _("arquitetura do SGC e do Compasso"), 5: _("planejamento e mudanças"),
                        6: _("correção do legado"), 7: _("testes e segurança"), 8: _("implantação do Compasso")},
    }
    AGENDA_FALAS_SEMANA = {
        "saude": {
            2: _("Essa semana a gente ouve as médicas. Pensa em perguntas sobre o dia a dia delas, não em telas prontas."),
            3: _("Agora o cadastro de paciente vira caso de uso. As exceções também entram, tá?"),
            4: _("Essa semana a gente senta com a equipe de arquitetura. Traz suas anotações da especificação."),
            5: _("Essa semana a gente vai montar o plano. Antes de prometer um prazo, vamos ver o que cabe, o que pode atrasar e o que dá pra deixar pra depois."),
            6: _("A gente começa a programar essa semana. Vamos pensar um pouco em como fazer, pra não ter que refazer tudo depois?"),
            7: _("Semana de testes e segurança. A gente tenta quebrar o sistema antes que alguém de fora tente."),
            8: _("Já é a última semana! A gente vai implantar o sistema e fazer a apresentação. Respira um pouquinho. Você aprendeu mais do que acha nessas semanas.")},
        "startup": {
            2: _("Essa semana a gente entrevista quem usa o app. Bora chegar com pergunta aberta, nada de vender ideia pronta."),
            3: _("Essa semana, aquele gasto repetido vai parar no quadro. Vamos escrever o que o app tem que fazer."),
            4: _("Bora ver o que acontece quando o app sincroniza? Quero descobrir por que aquele gasto aparece duas vezes."),
            5: _("Vamos olhar o quadro? Do jeito que tá, não tem gente pra fazer tudo isso. O que vocês acham que dá pra pegar primeiro?"),
            6: _("Essa semana a gente vai programar! Mandem o teste junto com o PR e tentem deixar o PR pequeno, que aí fica bem mais fácil de revisar."),
            7: _("Vamos testar o app como se o semestre já tivesse começado. Carga, token, tudo."),
            8: _("Semana de lançamento, com demo day no fim. Eu tô animada. E você?")},
        "corporativo": {
            2: _("Nesta semana vamos ouvir o atendimento e quem abre os chamados. Anote o que fazem, não só o que pedem."),
            3: _("Vamos transformar o que ouvimos em histórias e critérios. Reabertura de chamado vai render conversa."),
            4: _("Nesta semana vamos abrir o desenho do sistema antigo com a equipe. Tem muita coisa ligada a ele."),
            5: _("Semana de planejamento. Toda mudança passa pelo comitê, então dependência e risco precisam estar no papel."),
            6: _("Nesta semana vamos mexer na camada entre o Compasso e o SGC. Devagar e sem perder histórico."),
            7: _("Nesta semana vamos testar os perfis e as permissões e fazer os testes de regressão. Vamos com calma, que é fácil deixar passar alguma coisa no sistema antigo."),
            8: _("Chegou a janela de implantação. Plano de volta pronto, e o resto a gente faz com calma.")},
    }
    # Com a semana andando, quem orienta só dá as boas-vindas: a fala da agenda convida a começar o que já pode estar feito.
    AGENDA_FALAS_VOLTA = {
        "saude": _("Que bom te ver de novo! Se precisar lembrar de alguma coisa, suas anotações estão no notebook."),
        "startup": _("Oi! Que bom que você voltou. Se esqueceu de algum detalhe, dá uma olhada no seu notebook."),
        "corporativo": _("Que bom ver você de novo. Antes de continuar, dê uma olhada nas suas anotações."),
    }
    # (semana de abertura, decisão, fala se acertou sozinha, fala após revisão guiada)
    AGENDA_FALAS_FATO = {
        "startup": (3, "st_d05_ambiguidade",
                    _("Era um almoço só, lembra? Essa semana a gente escreve como apagar o repetido sem mexer no outro."),
                    _("Vamos levar o caso do almoço pro quadro nessa semana.")),
        "saude": (4, "saude_d12_had",
                  _("Fiquei pensando na sua pergunta. Se alguém deixar uma resposta em branco, o que a gente faz com o formulário?"),
                  None),
        "corporativo": (4, "co_ok_caso_limite",
                        _("Você deixou uma boa pergunta pra central. Sem ninguém escrever a solução, dá pra dizer que o chamado foi resolvido?"),
                        None),
    }
    AGENDA_FALAS_MENTORA = {
        "saude": {
            "pedido": _("Você pediu para estudar em grupo. Quer deixar o grupo como opção na quinta?"),
            "aceito": _("Pode escolher o grupo na agenda. Se a aula estiver marcada, é só liberar a noite antes."),
            "retirado": _("Tudo bem, fica como estava."),
            "grupo_quinta": _("Então a quinta fica com o grupo. Aproveita a turma!"),
            "aula": _("Aula na quinta, então. Depois me conta como foi?"),
            "liberou": _("Tudo bem, vou liberar essa noite na agenda. Aproveita pra descansar."),
            "mantida": _("Combinado. Deixei anotado aqui."),
            "depois": _("Sem pressa. Até a gente conversar, vale o que já estava combinado."),
            "falta": _("Vi que você não foi naquela noite que a gente tinha reservado. Tudo bem. Se quiser tentar de novo, ainda tem horário nesta semana.")},
        "startup": {
            "pedido": _("Vi que você quer estudar com a turma. Quer deixar o grupo como opção na quinta?"),
            "aceito": _("Pode escolher o grupo na agenda. Se tiver aula marcada, libera a noite primeiro."),
            "retirado": _("De boa, segue o que estava."),
            "grupo_quinta": _("Fechado, quinta é da turma."),
            "aula": _("Aula na quinta? Boa! Depois me mostra o que rolou."),
            "liberou": _("Beleza, noite livre. Descansa um pouco, tá?"),
            "mantida": _("Fechou, tá no calendário."),
            "depois": _("Tranquilo. Enquanto isso, vale o combinado de antes."),
            "falta": _("A noite que você marcou passou batido, né? Relaxa. Dá pra marcar de novo nesta semana.")},
        "corporativo": {
            "pedido": _("Recebi seu pedido. Quer que eu inclua o grupo de estudos nas opções de quinta?"),
            "aceito": _("Pode escolher o grupo na agenda. Se a aula estiver reservada, libere a noite antes."),
            "retirado": _("Certo. Mantenho o que estava registrado."),
            "grupo_quinta": _("Certo. A quinta fica para o grupo de estudos."),
            "aula": _("Aula na quinta. Registrei aqui."),
            "liberou": _("Certo. Vou deixar essa noite livre aqui também."),
            "mantida": _("Registrado. Se mudar, me avise antes."),
            "depois": _("Combinado. Até lá, vale o acordo anterior."),
            "falta": _("Vi que você não foi na semana passada. Isso não afeta o estágio. Se quiser, ainda há horário nesta semana.")},
    }
    # Motivo concreto para voltar ao grupo, pela chave de campus_novidade.
    AGENDA_GRUPO_ASSUNTOS = {"bancada": _("Levar a anotação do lembrete que sumiu"),
                             "folha": _("Mostrar no caderno o que você levou ao estágio"),
                             "leitura": _("Voltar à mesa de leitura com o colega"),
                             "convite": _("Conferir a leitura combinada na biblioteca"),
                             "convite_passado": _("Retomar a leitura que ficou combinada")}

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
        if current_route() not in store.im_noites_inicio and max(conhecidas, default=0) > 1 and not store.im_semana_atual:
            # Entre cenas de um save antigo, a última intermissão concluída
            # não prova em que dia da semana seguinte a partida parou.
            # Na semana 1 o registro das noites ainda não existe em nenhuma partida.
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

    def _agenda_proposta(estado):
        proposta = dict(estado["reservas"])
        acordo = estado["acordo"]
        if acordo is not None:
            # Confirmar outra noite não muda o compromisso de uma noite já jogada.
            for noite in AGENDA_NOITES:
                if noite in estado["fechadas"] or noite in estado["realizadas"]:
                    if noite in acordo:
                        proposta[noite] = acordo[noite]
                    else:
                        proposta.pop(noite, None)
        return proposta

    def agenda_pendente(semana, rota=None):
        estado = agenda_estado(semana, rota, criar=False)
        return bool(estado and (estado["pedido_quinta"] or _agenda_proposta(estado) != (estado["acordo"] or {})))

    def agenda_confirmar(semana, rota=None):
        estado = agenda_estado(semana, rota)
        estado["acordo"] = _agenda_proposta(estado)
        return True

    def agenda_compromisso(semana, noite, rota=None):
        if not agenda_noite_disponivel(semana, noite, rota):
            return None
        estado = agenda_estado(semana, rota, criar=False)
        if estado:
            plano = estado["reservas"] if estado["acordo"] is None else estado["acordo"]
            return plano.get(noite)

    def agenda_falta_noite(semana, noite, rota=None):
        estado = agenda_estado(semana, rota, criar=False)
        if estado and noite in estado["fechadas"] and noite not in estado["realizadas"]:
            return agenda_compromisso(semana, noite, rota)

    def agenda_realizar(semana, noite, atividade, rota=None):
        if atividade not in AGENDA_ATIVIDADES or agenda_compromisso(semana, noite, rota) != atividade:
            return False
        estado = agenda_estado(semana, rota)
        if noite in estado["realizadas"] or noite in estado["fechadas"]:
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
        proposta = _agenda_proposta(estado)
        linhas = [__("Semana {n} · Estava combinado → Você propõe").format(n=semana)]
        for noite in AGENDA_NOITES:
            anterior = estado["acordo"]
            de = agenda_resumo_escolha(anterior.get(noite)) if anterior is not None else __("Ainda não combinado")
            para = agenda_resumo_escolha(proposta.get(noite))
            linhas.append(__("{dia}: {anterior} → {atual}.").format(dia=agenda_noite_nome(noite), anterior=de, atual=para))
        return "\n".join(linhas)

    def agenda_mentora_nome(rota=None):
        return im_nome(AGENDA_MENTORES[rota or current_route()])

    def agenda_tem_decisao(semana, rota=None):
        return (any(agenda_editavel(semana, noite, rota) for noite in AGENDA_NOITES)
                or agenda_pendente(semana, rota))

    def agenda_resumo_noites(semana, rota=None):
        rota = rota or current_route()
        if rota == "saude" and semana == 2:
            return __("Sem noite no campus: entrevista, café e volta para casa acontecem no mesmo dia.")
        if semana not in AGENDA_SEMANAS_NOITES:
            return __("Sem noite no campus nesta semana. Você segue direto para o próximo compromisso.")
        if not agenda_noite_disponivel(semana, "terca", rota):
            return __("As noites desta semana não entram numa partida que já estava em andamento.")
        return __("Terça {terca} · Quinta {quinta} · 90 min por noite no campus").format(
            terca=agenda_janela(semana, "terca", rota), quinta=agenda_janela(semana, "quinta", rota))

    def agenda_fala_abertura(semana, rota=None):
        rota = rota or current_route()
        fato = AGENDA_FALAS_FATO.get(rota)
        aprendizagem = getattr(store, "aprendizagem", {})
        if fato and fato[0] == semana and fato[1] in aprendizagem:
            # Só a primeira tentativa registrada; save sem o registro fica na fala da semana.
            fala = fato[2] if aprendizagem[fato[1]] else fato[3]
            if fala:
                return __(fala)
        return __(AGENDA_FALAS_SEMANA[rota].get(semana, ""))

    def agenda_aviso_falta(semana, rota=None):
        # Só lembra a falta da semana anterior e só quando há janela para remarcar.
        rota = rota or current_route()
        if not any(agenda_editavel(semana, noite, rota) for noite in AGENDA_NOITES):
            return ""
        faltou = any(agenda_falta_noite(semana - 1, noite, rota) for noite in AGENDA_NOITES)
        return __(AGENDA_FALAS_MENTORA[rota]["falta"]) if faltou else ""

    def agenda_abertura(semana, rota=None):
        rota = rota or current_route()
        decisao = agenda_tem_decisao(semana, rota)
        disponivel = any(agenda_noite_disponivel(semana, n, rota) for n in AGENDA_NOITES)
        return {"titulo": __("Semana {n} · {trabalho}").format(n=semana, trabalho=__(AGENDA_SEMANA_TRABALHO[rota][semana])),
                "mentora": AGENDA_MENTORES[rota], "fala": agenda_fala_abertura(semana, rota),
                "noites": agenda_resumo_noites(semana, rota), "aviso": agenda_aviso_falta(semana, rota),
                "proxima": "" if disponivel else agenda_proxima_oportunidade(semana, rota),
                "decisao": decisao, "pendente": agenda_pendente(semana, rota)}

    def agenda_fala_confirmacao(semana, rota=None):
        rota = rota or current_route()
        estado = agenda_estado(semana, rota)
        antes, agora = estado["acordo"] or {}, _agenda_proposta(estado)
        if agora.get("quinta") == "grupo" and antes.get("quinta") != "grupo":
            caso = "grupo_quinta"
        elif any(antes.get(n) and not agora.get(n) for n in AGENDA_NOITES):
            caso = "liberou"
        elif agora.get("quinta") == "aula" and antes.get("quinta") != "aula":
            caso = "aula"
        else:
            caso = "mantida"
        return __(AGENDA_FALAS_MENTORA[rota][caso])

    def agenda_dica_quinta(semana, estado, rota=None):
        nome = agenda_mentora_nome(rota)
        if estado.get("quinta_autorizada"):
            return __("{nome} liberou o grupo na quinta. Se a aula estiver reservada, libere a noite antes de trocar.").format(nome=nome)
        if estado.get("pedido_quinta"):
            return __("Pedido enviado. {nome} responde quando você fechar a agenda; a reserva atual continua valendo.").format(nome=nome)
        return __("Para estudar em grupo na quinta, combine com {nome}.").format(nome=nome)

    def agenda_todas_folhas_guardadas(rota=None):
        # O curso publica o helper; até lá, compara com a lista real de temas.
        publicado = globals().get("universidade_todas_guardadas")
        if publicado:
            return bool(publicado(rota))
        temas = globals().get("UNIVERSIDADE_TEMAS", {})
        caderno = getattr(store, "universidade_caderno", {}).get(rota or current_route(), {})
        return bool(temas) and all(t in caderno for t in temas)

    def agenda_tema_sugerido():
        inicial = globals().get("universidade_tema_inicial")
        tema = inicial() if inicial else None
        return tema if tema in globals().get("UNIVERSIDADE_TEMAS", {}) else None

    def agenda_fechar_noite(semana, noite, rota=None):
        estado = agenda_estado(semana, rota)
        if noite not in estado["fechadas"]:
            estado["fechadas"].append(noite)

    # A noite no campus começa depois que escurece (minutos do dia).
    AGENDA_INICIO = 19 * 60 + 10

    # Cenas que terminam tão tarde que o trajeto passa dessa hora.
    AGENDA_CHEGADA_TARDE = {("startup", 2, "quinta"): 19 * 60 + 45, ("corporativo", 2, "quinta"): 19 * 60 + 40, ("corporativo", 3, "quinta"): 19 * 60 + 55}

    def agenda_saida(rota=None):
        """Trajeto do trabalho até o campus, saindo a tempo do começo quando dá. None no mesmo prédio."""
        de = im_lugar_do_poi(im_mapa_dados(rota).get("inicio"), rota)
        if not de or de == "predio_projeto":
            return None
        minutos = im_deslocamento_livre(de, "predio_projeto")
        minutos = minutos["hora_fim"] - minutos["hora_ini"]
        time_at_least(*_im_hm(AGENDA_INICIO - minutos))
        desl = im_deslocamento_livre(de, "predio_projeto")
        desl["marcador"] = False
        return desl

    def agenda_janela(semana, noite, rota=None):
        rota = rota or current_route()
        bloco = getattr(store, "im_blocos", {}).get(rota, {}).get(semana, {}).get(noite, {})
        inicio = bloco.get("inicio_hora")
        if inicio is None:
            inicio = AGENDA_CHEGADA_TARDE.get((rota, semana, noite), AGENDA_INICIO)
        return "%02d:%02d–%02d:%02d" % (inicio // 60, inicio % 60, (inicio + 90) // 60, (inicio + 90) % 60)

    def agenda_primeiras_noites(rota=None):
        """Semana em que as noites começam, enquanto a primeira virada de semana não chega. Depois, None."""
        rota = rota or current_route()
        if rota in store.im_noites_inicio:
            return None
        return next((n for n in AGENDA_SEMANAS_NOITES if n > agenda_semana_visivel() and not (rota == "saude" and n == 2)), None)

    def agenda_motivo_semana(semana, rota=None):
        rota = rota or current_route()
        if rota == "saude" and semana == 2:
            return __("A entrevista e o café são no mesmo dia. Nesta semana, não há noite no campus.")
        if semana in AGENDA_SEMANAS_NOITES:
            if agenda_noite_disponivel(semana, "terca", rota) or semana >= (agenda_primeiras_noites(rota) or 9):
                return __("Duas noites no campus · 90 min por noite · chegada depois do expediente")
            return __("A semana já começou nesta partida. Se houver outra noite, ela aparece na próxima virada.")
        return __("Sem noite no campus nesta semana.")

    def agenda_proxima_oportunidade(semana, rota=None):
        for proxima in range(max(semana + 1, agenda_semana_visivel()), 9):
            if any(agenda_editavel(proxima, noite, rota) for noite in AGENDA_NOITES):
                return __("Próxima oportunidade: semana {n}, terça e quinta no campus.").format(n=proxima)
        primeira = agenda_primeiras_noites(rota)
        if primeira:
            return __("As noites de estudo no campus começam na semana {n}, na terça e na quinta.").format(n=primeira)
        return __("As noites de estudo desta partida já ficaram para trás.")

    def agenda_efeito(atividade):
        # Usa o mesmo custo da execução; reservar não o cobra.
        dados = getattr(store, "IM_ACOES", {}).get(atividade, {})
        minutos = dados.get("min", 60 if atividade == "aula" else 45)
        energia = abs(dados.get("energia", -1))
        if atividade == "aula":
            tema = agenda_tema_sugerido()
            if agenda_todas_folhas_guardadas():
                efeito = __("Todas as folhas já estão no seu caderno. Abrir o caderno não gasta tempo nem energia")
            elif tema:
                efeito = __("Sugestão de hoje: “{titulo}”").format(titulo=__(UNIVERSIDADE_TEMAS[tema]["titulo"]))
            else:
                efeito = __("Uma folha nova à sua escolha")
        elif campus_ultima_visita("grupo"):
            novidade = campus_novidade()
            efeito = (__(AGENDA_GRUPO_ASSUNTOS.get(novidade[0][0], _("Levar um assunto novo para a turma")))
                      if novidade else __("Sentar com a turma de novo"))
        else:
            efeito = __("Conversa com a turma, dentro do limite semanal de amizade")
        return __("Ao participar: {min} min e {energia} de energia · {efeito}").format(min=minutos, energia=energia, efeito=efeito)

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
                    linhas.append(__("Sem noite no campus. As reservas antigas ficam guardadas."))
                linhas.append(__("Reserva: {atividade}").format(atividade=agenda_resumo_escolha(estado["reservas"].get(noite))))
                acordo = estado["acordo"]
                linhas.append(__("Acordo: {atividade}").format(atividade=(agenda_resumo_escolha(acordo.get(noite)) if acordo is not None else __("Ainda não confirmado"))))
                if agenda_falta_noite(semana, noite, rota):
                    linhas.append(__("Ausência · compromisso reservado não realizado"))
                else:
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
