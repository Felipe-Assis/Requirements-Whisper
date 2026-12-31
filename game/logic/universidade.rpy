# A aula usa a hora já cobrada pela intermissão. Só suas folhas são simuladas.
default universidade_caderno = {}
default universidade_atividade = {}
default universidade_apoios = {}

init python:
    def universidade_iniciar(tema):
        if tema not in UNIVERSIDADE_TEMAS or universidade_estado_tema(tema) != "nova":
            return False
        laboratorio = tema == "criterio" and (getattr(store, "laboratorio_defeito_visto", False)
                                              or getattr(store, "laboratorio_observado", False))
        store.universidade_atividade = {"rota": current_route(), "tema": tema, "modo": "", "ideia": "",
            "ordem": ["enfeite", "lista", "resposta"], "pendente": False, "antes": 3, "depois": 3,
            "defeito": False, "testado": False, "guardado": False, "cartoes": [], "interacoes": 0,
            "hipotese": "", "juntar": False, "rodadas": {}, "abertos": [], "uso": "",
            "primeira_acao": "", "observacao": "",
            "laboratorio_anterior": laboratorio, "feedback": (universidade_pergunta_bancada() if laboratorio
                else _("Escolha como quer participar da aula."))}
        return True

    def universidade_rotulo_estado(estado):
        return {"nova": _("Folha nova"), "guardada": _("No caderno · rever"),
                "preparada": _("Preparada para o estágio · rever"),
                "aplicada": _("Aplicada no estágio · rever")}[estado]

    def universidade_rotulo_modo(tema, modo):
        return UNIVERSIDADE_TEMAS[tema].get("modos", {}).get(modo) or dict(UNIVERSIDADE_MODOS)[modo]

    def universidade_folhas_novas(rota=None):
        return [t for t in UNIVERSIDADE_TEMAS if universidade_estado_tema(t, rota) == "nova"]

    def universidade_todas_guardadas(rota=None):
        return not universidade_folhas_novas(rota)

    def universidade_convite(rota=None):
        # Fala de boas-vindas: a folha que abre primeiro e, se houver, uma das folhas novas do catálogo.
        novas = universidade_folhas_novas(rota)
        if not novas:
            return ""
        if len(novas) == 1:
            return __("Só falta uma folha. Quer {a}?").format(a=__(UNIVERSIDADE_TEMAS[novas[0]]["convite"]))
        outra = next((t for t in UNIVERSIDADE_NOVIDADES if t in novas[1:]), novas[1])
        return __("Hoje a mesa é sua. Quer {a} ou {b}?").format(
            a=__(UNIVERSIDADE_TEMAS[novas[0]]["convite"]), b=__(UNIVERSIDADE_TEMAS[outra]["convite"]))

    # Primeira ação com resultado e a observação que ela produziu. Nada sobrescreve
    # o primeiro registro; atividades de saves antigos ganham as chaves aqui.
    def universidade_marcar(a, acao, observacao):
        if not a.get("primeira_acao"):
            a["primeira_acao"] = acao
        if not a.get("observacao"):
            a["observacao"] = observacao

    def universidade_hora(minutos):
        return "%d:%02d" % (18 + minutos // 60, minutos % 60)

    def universidade_fila_rodar(regra, juntar=False):
        repetido = UNIVERSIDADE_FILA_REPETIDO[1]
        pedidos = [p for p in UNIVERSIDADE_FILA if not (juntar and p["id"] == repetido)]
        # sorted é estável: sem desempate declarado, vale a ordem da pilha.
        if regra == "chegada":
            ordem = sorted(pedidos, key=lambda p: (p["prioridade"], p["chegada"]))
        else:
            ordem = sorted(pedidos, key=lambda p: p["prioridade"])
        inicio, espera = {}, {}
        for i, p in enumerate(ordem):
            inicio[p["id"]] = UNIVERSIDADE_FILA_INICIO + i * UNIVERSIDADE_FILA_ATENDIMENTO
            espera[p["id"]] = inicio[p["id"]] - p["chegada"]
        return {"regra": regra, "juntar": bool(juntar), "ordem": [p["id"] for p in ordem],
                "inicio": inicio, "espera": espera, "fora": [repetido] if juntar else []}

    def universidade_fila_pedido(pid):
        return next(p for p in UNIVERSIDADE_FILA if p["id"] == pid)

    def universidade_fila_resultado(a, regra):
        r = universidade_fila_rodar(regra, a.get("juntar"))
        a.setdefault("rodadas", {})[regra] = r
        p9, p12 = UNIVERSIDADE_FILA_EMPATE
        e9, e12 = r["espera"][p9], r["espera"][p12]
        hip = a.get("hipotese")
        if not hip:
            texto = __("Exemplo: com desempate por chegada, o {a} ({ha}) passa na frente do {b} ({hb}). Troque a regra e compare quem espera.").format(
                a=p9, b=p12, ha=universidade_hora(universidade_fila_pedido(p9)["chegada"]), hb=universidade_hora(universidade_fila_pedido(p12)["chegada"]))
        elif regra == "pilha" and hip == p9:
            texto = __("A fila chamou o {b} primeiro. O {a} chegou antes e esperou {ea} min. O {b} esperou {eb}. Sem uma regra de desempate, valeu a ordem da pilha.").format(a=p9, b=p12, ea=e9, eb=e12)
        elif regra == "pilha":
            texto = __("Deu {b}, como você previu, mas foi sorte. Quem desempatou foi a ordem da pilha. O {a} chegou antes e esperou {ea} min.").format(a=p9, b=p12, ea=e9)
        elif hip == p9:
            texto = __("Deu {a}, como você previu. Chegou às {ha}, antes do {b}. Esperou {ea} min e o {b} esperou {eb}.").format(
                a=p9, b=p12, ea=e9, eb=e12, ha=universidade_hora(universidade_fila_pedido(p9)["chegada"]))
        else:
            texto = __("O {a} passou na frente porque chegou às {ha} e o {b}, às {hb}. O horário de chegada desempatou.").format(
                a=p9, b=p12, ha=universidade_hora(universidade_fila_pedido(p9)["chegada"]), hb=universidade_hora(universidade_fila_pedido(p12)["chegada"]))
        mais = max(r["ordem"], key=lambda pid: r["espera"][pid])
        texto += " " + __("Quem mais esperou: {id}, {n} min.").format(id=mais, n=r["espera"][mais])
        if r["fora"]:
            sumido = universidade_fila_pedido(r["fora"][0])
            texto += " " + __("O {id} sumiu da fila. A {quem} ia sair sem cartaz só porque o pedido tinha a mesma descrição do {outro}.").format(
                id=sumido["id"], quem=__(sumido["quem"]).lower(), outro=UNIVERSIDADE_FILA_REPETIDO[0])
        if len(a["rodadas"]) > 1:
            texto += " " + _("Compare as duas colunas. Veja quem ficou na frente no empate e se algum pedido ficou de fora.")
        a["feedback"] = texto
        if hip:
            universidade_marcar(a, __("Montei minha fila: apostei no {hip} e rodei {regra}.").format(
                hip=hip, regra=__(dict(UNIVERSIDADE_FILA_REGRAS)[regra])), texto)
        else:
            universidade_marcar(a, _("Vi um exemplo pronto da fila."), texto)
        return True

    def universidade_ia_placar(sugestao):
        perdidos = [c["id"] for c in UNIVERSIDADE_CHAMADOS if c["urgente"] and not c[sugestao]]
        alarmes = [c["id"] for c in UNIVERSIDADE_CHAMADOS if c[sugestao] and not c["urgente"]]
        total = len(UNIVERSIDADE_CHAMADOS)
        return {"acertos": total - len(perdidos) - len(alarmes), "total": total, "perdidos": perdidos, "alarmes": alarmes}

    def universidade_ia_conferencia(sugestao):
        # A sugestão só põe os alertas na frente; todos os chamados continuam abertos.
        ordem = ([c for c in UNIVERSIDADE_CHAMADOS if c[sugestao]]
                 + [c for c in UNIVERSIDADE_CHAMADOS if not c[sugestao]])
        posicoes = [i + 1 for i, c in enumerate(ordem) if c["urgente"]]
        return {"ordem": [c["id"] for c in ordem], "posicoes_urgentes": posicoes,
                "minutos_ultimo_urgente": (posicoes[-1] - 1) * UNIVERSIDADE_IA_CONFERENCIA,
                "minutos_alarmes": len(universidade_ia_placar(sugestao)["alarmes"]) * UNIVERSIDADE_IA_CONFERENCIA}

    def universidade_ia_texto_erros(sugestao):
        if sugestao == "a":
            return _("A sugestão A não deu nenhum alarme falso, mas deixou passar dois urgentes: o vazamento perto do quadro de luz e o cheiro de queimado na copa.")
        return _("A sugestão B marcou os três urgentes, mas errou dois chamados comuns: o projetor da sala 12 e a senha do wi-fi viraram alarme falso.")

    def universidade_ia_abrir(a, sugestao):
        abertos = a.setdefault("abertos", [])
        if sugestao not in abertos:
            abertos.append(sugestao)
        texto = universidade_ia_texto_erros(sugestao)
        if len(abertos) > 1:
            texto += " " + _("As duas acertaram seis de oito, mas erraram em coisas bem diferentes.") + " " + {
                "igual": _("Você achou que tanto fazia. A taxa de acerto é igual, mas deixar passar uma urgência custa mais."),
                "a": _("Você apostou na A: ela não incomoda ninguém à toa, mas duas urgências ficam sem alerta."),
                "b": _("Você apostou na B: ela faz alguém conferir dois chamados à toa, mas nenhuma urgência fica sem alerta."),
                }.get(a.get("hipotese"), "")
        a["feedback"] = texto
        apostas = {"a": _("na sugestão A"), "b": _("na sugestão B"), "igual": _("que tanto fazia")}
        universidade_marcar(a, __("Abri os erros: apostei {aposta} e comecei pela {sugestao}.").format(
            aposta=__(apostas[a["hipotese"]]), sugestao=__(dict(UNIVERSIDADE_IA_SUGESTOES)[sugestao])), texto)

    def universidade_ia_usar(a, sugestao):
        a["uso"] = sugestao
        c = universidade_ia_conferencia(sugestao)
        ultimo = c["posicoes_urgentes"][-1]
        if c["minutos_alarmes"]:
            texto = __("Com a {s}, você confere o último chamado urgente em {p}º lugar, depois de uns {m} minutos. Só os alarmes falsos tomaram {f} minutos. Nenhum chamado foi fechado.").format(
                s=sugestao.upper(), p=ultimo, m=c["minutos_ultimo_urgente"], f=c["minutos_alarmes"])
        else:
            texto = __("Com a {s}, você só confere o último chamado urgente em {p}º lugar, depois de uns {m} minutos. Nenhum chamado foi fechado. Só mudou a ordem da fila.").format(
                s=sugestao.upper(), p=ultimo, m=c["minutos_ultimo_urgente"])
        a["feedback"] = texto
        universidade_marcar(a, __("Ordenei a conferência pela {sugestao}.").format(
            sugestao=__(dict(UNIVERSIDADE_IA_SUGESTOES)[sugestao])), texto)

    def universidade_tem_resultado(a):
        if a["tema"] == "fila":
            return bool(a.get("rodadas"))
        if a["tema"] == "ia":
            return bool(a.get("abertos") or a.get("uso"))
        return bool(a["interacoes"])

    def universidade_observacao(tema, rota=None):
        # Para retomadas: {} quando a nota não existe ou veio de um save sem histórico.
        nota = store.universidade_caderno.get(rota or current_route(), {}).get(tema)
        if not nota or not (nota.get("primeira_acao") or nota.get("observacao")):
            return {}
        return {"primeira_acao": nota.get("primeira_acao", ""), "observacao": nota.get("observacao", "")}

    def universidade_ementa(rota=None):
        # Só leitura: mesma forma de universidade_documentos, para o caderno anexar.
        rota = rota or current_route()
        dados = getattr(store, "IM_ACOES", {}).get("aula", {})
        texto = _("Curso de extensão aberto a quem cursa a faculdade, nas quintas reservadas na agenda. Aqui dá para montar uma fila de pedidos, comparar as sugestões de uma IA ou experimentar outra versão de uma tela. Você escolhe uma folha por vez.")
        texto += "\n\n" + __("Cada encontro usa {n} min e {e} de energia, cobrados uma vez na noite. Ler esta ementa não gasta tempo nem energia.").format(
            n=dados.get("min", 60), e=abs(dados.get("energia", -1)))
        texto += "\n\n" + _("Folhas")
        for tema, dado in UNIVERSIDADE_TEMAS.items():
            texto += "\n• " + __(dado["titulo"]) + " · " + __(universidade_rotulo_estado(universidade_estado_tema(tema, rota)))
            texto += "\n  " + __(dado["resumo"])
        texto += "\n\n" + _("Os exemplos são fictícios. Guardar a folha não aprova nada no estágio. A ideia só conta como aplicada quando você usa no projeto.")
        return {"id": "universidade_ementa_" + rota, "titulo": _("Curso aberto de Computação Aplicada"),
                "origem": _("Aula aberta da faculdade"), "estado": _("Ementa"), "corpo": texto}

    def universidade_pergunta_bancada():
        return _("Na bancada, Cancelar deixou só dois dos três lembretes. Aqui a versão foi corrigida. Cancele e confira quantos ficam.")

    def universidade_estado_tema(tema, rota=None):
        rota = rota or current_route()
        nota = store.universidade_caderno.get(rota, {}).get(tema)
        if nota is None:
            return "nova"
        if nota.get("aplicacao"):
            return "aplicada"
        return "preparada" if tema in store.universidade_apoios.get(rota, set()) else "guardada"

    def universidade_tema_sugerido():
        conhecidos = store.universidade_caderno.get(current_route(), {})
        return next((t for t in UNIVERSIDADE_TEMAS if t not in conhecidos), None)

    def universidade_modo(modo):
        a = store.universidade_atividade
        if not a or modo not in dict(UNIVERSIDADE_MODOS):
            return False
        a["modo"] = modo
        a["feedback"] = ((UNIVERSIDADE_TEMAS[a["tema"]].get("inicio") or _("Faça uma escolha na folha e observe o que muda."))
            if modo == "experimentar" else UNIVERSIDADE_TEMAS[a["tema"]]["debate"])
        if a.get("laboratorio_anterior"):
            a["feedback"] = universidade_pergunta_bancada()
        if modo == "exemplo":
            if a["tema"] == "fila":
                universidade_fila_resultado(a, "chegada")
            elif a["tema"] == "ia":
                for sugestao, _rotulo in UNIVERSIDADE_IA_SUGESTOES:
                    if sugestao not in a.setdefault("abertos", []):
                        a["abertos"].append(sugestao)
                a["feedback"] = _("As duas acertaram seis de oito. A deixou passar dois urgentes e B deu dois alarmes falsos. Deixar uma urgência passar custa mais. Compare a ordem da fila nas duas sugestões.")
            elif a["tema"] == "hierarquia":
                a["ordem"] = ["resposta", "lista", "enfeite"]
                a["guardado"] = True
                a["feedback"] = _("Aqui você vê primeiro o resultado da ação e depois o enfeite. Compare com a ordem anterior.")
            elif a["tema"] == "criterio":
                a["antes"], a["depois"] = 3, 3
                a["defeito"], a["testado"] = False, True
                a["feedback"] = (_("Na bancada sobraram dois. Na versão corrigida, os três lembretes continuam na lista depois de cancelar.")
                    if a.get("laboratorio_anterior") else _("Ao cancelar, os mesmos três lembretes continuam na lista. Você pode repetir o teste pra conferir."))
            else:
                a["cartoes"] = ["amostra", "rotulos"]
                a["feedback"] = _("Exemplo: 45 + 30 = 75 minutos. O ensaio de feedback ficou de fora e precisa de outra combinação.")
            universidade_marcar(a, _("Vi um exemplo pronto."), a["feedback"])
            a["interacoes"] += 1
        return True

    def universidade_experimentar(acao, valor=None):
        a = store.universidade_atividade
        if not a or not a["modo"]:
            return False
        tema = a["tema"]
        if tema == "fila" and acao == "hipotese" and valor in UNIVERSIDADE_FILA_EMPATE:
            a["hipotese"] = valor
            a["feedback"] = __("Você chamaria o {id}. Agora escolha uma regra e rode a fila.").format(id=valor)
        elif tema == "fila" and acao == "juntar":
            a["juntar"] = not a.get("juntar")
            a["feedback"] = (__("Os dois cartazes viraram um pedido só. Rode a fila e veja o que acontece com a {quem}.").format(
                quem=__(universidade_fila_pedido(UNIVERSIDADE_FILA_REPETIDO[1])["quem"]).lower()) if a["juntar"]
                else __("Os cartazes voltaram a ser dois pedidos: {a} e {b}.").format(a=UNIVERSIDADE_FILA_REPETIDO[0], b=UNIVERSIDADE_FILA_REPETIDO[1]))
        elif tema == "fila" and acao == "rodar" and valor in dict(UNIVERSIDADE_FILA_REGRAS):
            if not a.get("hipotese"):
                a["feedback"] = UNIVERSIDADE_TEMAS["fila"]["inicio"]
                return False
            universidade_fila_resultado(a, valor)
        elif tema == "ia" and acao == "hipotese" and valor in ("a", "b", "igual"):
            a["hipotese"] = valor
            a["feedback"] = (_("Você acha que tanto faz. Abra os erros de cada uma e confira.") if valor == "igual"
                else __("Você apostou na sugestão {s}. Abra os erros de cada uma antes de decidir.").format(s=valor.upper()))
        elif tema == "ia" and acao in ("abrir", "usar") and valor in dict(UNIVERSIDADE_IA_SUGESTOES):
            if not a.get("hipotese"):
                a["feedback"] = UNIVERSIDADE_TEMAS["ia"]["inicio"]
                return False
            if acao == "abrir":
                universidade_ia_abrir(a, valor)
            else:
                universidade_ia_usar(a, valor)
        elif tema == "hierarquia" and acao == "organizar" and valor in a["ordem"]:
            a["ordem"] = [valor] + [i for i in a["ordem"] if i != valor]
            a["feedback"] = (_("A área de resposta ficou no topo. Depois de clicar em Guardar, confira também se o lembrete entrou na lista.")
                if valor == "resposta" else _("A ordem mudou. Dá pra achar de cara a tarefa e a resposta?"))
            nomes = {"resposta": _("a resposta da ação"), "lista": _("a lista"), "enfeite": _("o enfeite")}
            universidade_marcar(a, __("Tentativa própria: pus {item} no topo da folha.").format(item=__(nomes[valor])), a["feedback"])
        elif tema == "hierarquia" and acao == "guardar":
            a["guardado"] = True
            a["feedback"] = _("O lembrete apareceu na lista. Dá pra perceber que ele foi guardado sem depender só da cor?")
            universidade_marcar(a, _("Tentativa própria: guardei um lembrete e procurei a resposta."), a["feedback"])
        elif tema == "criterio" and acao == "defeito":
            a["defeito"] = not a["defeito"]
            a["antes"], a["depois"], a["testado"] = 3, 3, False
            a["feedback"] = _("Você trocou a versão da folha. Cancele de novo e confira a lista. A amostra do projeto continua igual.")
        elif tema == "criterio" and acao == "cancelar":
            a["testado"] = True
            a["antes"] = 3
            a["depois"] = 2 if a["defeito"] else 3
            a["feedback"] = (_("A tela disse Cancelado, mas um lembrete sumiu. A mensagem não basta para conferir os dados.")
                if a["defeito"] else _("Você cancelou e os mesmos três lembretes continuam na lista. Dá pra conferir o que havia antes, o que você fez e o que ficou depois."))
            universidade_marcar(a, (_("Tentativa própria: cancelei na versão que perde um item.") if a["defeito"]
                else _("Tentativa própria: cancelei na versão que preserva a lista.")), a["feedback"])
        elif tema == "criterio" and acao == "criterio" and valor in ("impressao", "observavel"):
            a["feedback"] = (_("'Funcionar bem' ainda depende da impressão de quem lê. Que dado outra pessoa poderia comparar?")
                if valor == "impressao" else _("'Ao cancelar, conservar os mesmos lembretes' permite comparar a lista antes e depois. Experimente as duas versões."))
        elif tema == "capacidade" and acao == "cartao" and valor in [c[0] for c in UNIVERSIDADE_CARTOES]:
            a["cartoes"] = ([c for c in a["cartoes"] if c != valor] if valor in a["cartoes"] else a["cartoes"] + [valor])
            minutos = universidade_minutos_selecionados()
            a["feedback"] = (__ ("{n} de 90 minutos. {consequencia}").format(n=minutos, consequencia=(
                _("Passou do tempo: escolha o que fica de fora ou combine outro prazo.") if minutos > 90 else
                _("Cabe no tempo. Agora falta combinar o que fazer com o que ficou de fora."))))
            universidade_marcar(a, _("Tentativa própria: montei a tarde com os cartões."), a["feedback"])
        else:
            return False
        a["interacoes"] += 1
        return True

    def universidade_minutos_selecionados():
        cartoes = store.universidade_atividade.get("cartoes", [])
        return sum(c[2] for c in UNIVERSIDADE_CARTOES if c[0] in cartoes)

    def universidade_ideia(ideia):
        a = store.universidade_atividade
        if not a or ideia not in dict(UNIVERSIDADE_TEMAS[a["tema"]]["ideias"]):
            return False
        a["ideia"] = ideia
        return True

    def universidade_pode_concluir():
        a = store.universidade_atividade
        return bool(a and a["rota"] == current_route() and universidade_estado_tema(a["tema"]) == "nova"
                    and a["modo"] and a["ideia"] and a["interacoes"] and universidade_tem_resultado(a))

    def universidade_concluir(preparar=False):
        if not universidade_pode_concluir():
            return False
        from copy import deepcopy
        a = store.universidade_atividade
        por_rota = store.universidade_caderno.setdefault(current_route(), {})
        por_rota[a["tema"]] = {"semana": store.im_semana_atual, "modo": a["modo"],
            "ideia": a["ideia"], "experimento": deepcopy(a), "aplicacao": None,
            "primeira_acao": a.get("primeira_acao", ""), "observacao": a.get("observacao", "")}
        im_registrar_extra("universidade_%s_%s" % (current_route(), a["tema"]))
        if preparar:
            universidade_apoiar(a["tema"])
        return True

    def universidade_apoiar(tema, rota=None):
        rota = rota or current_route()
        if rota != current_route() or tema not in store.universidade_caderno.get(rota, {}):
            return False
        store.universidade_apoios.setdefault(rota, set()).add(tema)
        return True

    def universidade_registrar_operacao(rota, operacao, detalhe):
        if rota != current_route() or not isinstance(detalhe, dict):
            return False
        from copy import deepcopy
        mudou = False
        observacoes = detalhe.get("observacoes", {})
        for tema in store.universidade_apoios.get(rota, set()):
            nota = store.universidade_caderno.get(rota, {}).get(tema)
            if not nota or nota.get("aplicacao"):
                continue
            observacao = observacoes.get(nota["ideia"])
            planejamento = (operacao == "planejamento" and nota["ideia"] == "cortar_escopo"
                            and detalhe.get("plano") and "selecionados" in detalhe)
            startup = rota == "startup" and ((tema == "hierarquia" and operacao == "organizar" and detalhe.get("ordem"))
                                            or (tema == "criterio" and operacao == "ensaio" and detalhe.get("casos")))
            if observacao or planejamento or startup:
                copia = deepcopy({k: v for k, v in detalhe.items() if k != "observacoes"})
                if observacao:
                    copia["observacao"] = observacao
                semana = store.im_semana_atual
                # Entre blocos, só uma agenda já iniciada comprova a semana do estágio.
                if not semana and rota in store.im_noites_inicio:
                    semana = store.agenda_semana_atual
                nota["aplicacao"] = {"operacao": operacao, "semana": semana, "detalhe": copia}
                mudou = True
        return mudou

    def universidade_itens_a_combinar(pid, itens):
        nota = store.universidade_caderno.get(current_route(), {}).get("capacidade", {})
        if nota.get("ideia") != "renegociar" or universidade_estado_tema("capacidade") != "preparada":
            return []
        plano = store.planejamentos.get(pid)
        if not plano:
            return []
        return [item for i, item in enumerate(itens) if i not in plano["selecionados"]]

    def universidade_documentos(rota=None):
        rota = rota or current_route()
        documentos = []
        for tema, nota in store.universidade_caderno.get(rota, {}).items():
            dado = UNIVERSIDADE_TEMAS[tema]
            texto = __(dado["nota"]) + __ ("\n\nComo participei: {modo}\nIdeia que escolhi: {ideia}").format(
                modo=__(universidade_rotulo_modo(tema, nota["modo"])), ideia=__(dict(dado["ideias"])[nota["ideia"]]))
            if nota.get("primeira_acao"):
                texto += "\n" + __("Primeira ação: {acao}").format(acao=nota["primeira_acao"])
            if nota.get("observacao"):
                texto += "\n" + __("O que observei: {obs}").format(obs=nota["observacao"])
            aplicacao = nota["aplicacao"]
            if aplicacao:
                operacoes = {"organizar": _("Reorganização"), "ensaio": _("Ensaio"), "operacao": _("Operação no chamado"),
                             "consulta_publica": _("Consulta pública"), "planejamento": _("Planejamento"), "renegociar": _("Conversa sobre o plano")}
                texto += __("\n\nPrimeira aplicação · {op}").format(op=__(operacoes.get(aplicacao["operacao"], aplicacao["operacao"])))
                detalhe = aplicacao["detalhe"]
                if detalhe.get("observacao"):
                    texto += "\n" + __(detalhe["observacao"])
                if "chamado" in detalhe:
                    texto += "\n" + universidade_descrever_chamado(detalhe)
                if "revisao" in detalhe:
                    texto += __ ("\nRevisão observada: {n}.").format(n=detalhe["revisao"])
                if "ordem" in detalhe and rota == "startup":
                    nomes = {"total": _("Total do mês"), "lancamentos": _("Lançamentos"), "acoes": _("Ações e recuperação")}
                    texto += __("\nComposição observada: ") + " → ".join(__(nomes.get(m, m)) for m in detalhe["ordem"])
                if "caso" in detalhe and not detalhe.get("observacao"):
                    texto += __ ("\nCaso executado: {caso}. Resultado observado: {resultado}.").format(
                        caso=detalhe["caso"], resultado=detalhe.get("resultado", _("consulte o rastro da bancada")))
                if "casos" in detalhe:
                    for caso, passou in detalhe["casos"].items():
                        texto += "\n" + __(caso.capitalize()) + ": " + (_("passou na amostra") if passou else _("falhou na amostra"))
                if "selecionados" in detalhe:
                    texto += __ ("\nItens escolhidos: {n}. Cobertura conferida: {cobertura} de {total} itens necessários.").format(
                        n=len(detalhe["selecionados"]), cobertura=detalhe.get("cobertura", 0), total=detalhe.get("total", 0))
            else:
                texto += _("\n\nIdeia disponível para levar ao projeto. Abrir a nota não aplica a ideia, não corrige o produto e não aprova teste.")
            documentos.append({"id": "universidade_" + rota + "_" + tema, "titulo": dado["titulo"],
                "origem": _("Aula aberta da faculdade"), "estado": (_("Aplicação acompanhada") if aplicacao else _("Ideia da aula")), "corpo": texto})
        return documentos

    def universidade_descrever_chamado(detalhe):
        acoes = {"reabrir": _("Reabertura"), "consultar": _("Consulta"), "trilha": _("Acesso à trilha"),
                 "resolver": _("Resolução"), "rotina72": _("Resolução após 72 h")}
        resultados = {"recusado": _("recusada"), "negado": _("acesso negado"), "reaberto": _("chamado reaberto"),
            "consultado": _("consulta autorizada"), "trilha": _("trilha autorizada"), "publicado": _("publicada"),
            "divergente": _("estados divergentes"), "passou": _("passou no ensaio"), "falhou": _("falhou no ensaio")}
        acao = acoes.get(detalhe.get("operacao"), _("Ensaio"))
        resultado = detalhe.get("resposta", detalhe.get("resultado", ""))
        return __("{acao} · chamado {id} · {resultado}.").format(
            acao=__(acao), id=detalhe["chamado"], resultado=__(resultados.get(resultado, resultado)))

label universidade_conversar_plano(pid, itens):
    $ renpy.dynamic("uni_pendentes", "uni_item", "uni_mentor")
    $ uni_pendentes = universidade_itens_a_combinar(pid, itens)
    if uni_pendentes:
        $ uni_item = uni_pendentes[0]
        $ uni_mentor = getattr(store, AGENDA_MENTORES[current_route()])
        menu:
            "Combinar com a equipe quando retomar “[uni_item]”.":
                $ renpy.say(uni_mentor, __("Na próxima revisão de prioridades a gente volta a falar de “{item}”. Por enquanto, vamos seguir com o que coube no plano.").format(item=uni_item))
                $ universidade_registrar_operacao(current_route(), "renegociar", {"plano": pid, "observacoes": {"renegociar": __("Combinei com {nome} retomar “{item}” na próxima revisão.").format(nome=im_nome(AGENDA_MENTORES[current_route()]), item=uni_item)}})
            "Seguir com o plano atual.":
                pass
    return
