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
            "laboratorio_anterior": laboratorio, "feedback": (universidade_pergunta_bancada() if laboratorio
                else _("Escolha como quer participar da aula."))}
        return True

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
        a["feedback"] = (_("Faça uma escolha na folha e observe o que muda.") if modo == "experimentar" else
            UNIVERSIDADE_TEMAS[a["tema"]]["debate"])
        if a.get("laboratorio_anterior"):
            a["feedback"] = universidade_pergunta_bancada()
        if modo == "exemplo":
            if a["tema"] == "hierarquia":
                a["ordem"] = ["resposta", "lista", "enfeite"]
                a["guardado"] = True
                a["feedback"] = _("Exemplo: a resposta da ação vem antes do enfeite. Agora compare com a ordem anterior.")
            elif a["tema"] == "criterio":
                a["antes"], a["depois"] = 3, 3
                a["defeito"], a["testado"] = False, True
                a["feedback"] = (_("Na bancada sobraram dois. Na versão corrigida, os três lembretes continuam na lista depois de cancelar.")
                    if a.get("laboratorio_anterior") else _("Exemplo: ao cancelar, os mesmos três lembretes continuam na lista. Essa comparação pode ser repetida."))
            else:
                a["cartoes"] = ["amostra", "rotulos"]
                a["feedback"] = _("Exemplo: 45 + 30 = 75 minutos. O ensaio de feedback ficou de fora e precisa de outra combinação.")
            a["interacoes"] += 1
        return True

    def universidade_experimentar(acao, valor=None):
        a = store.universidade_atividade
        if not a or not a["modo"]:
            return False
        tema = a["tema"]
        if tema == "hierarquia" and acao == "organizar" and valor in a["ordem"]:
            a["ordem"] = [valor] + [i for i in a["ordem"] if i != valor]
            a["feedback"] = (_("A confirmação apareceu primeiro. Ela ajuda a conferir o clique; os dados da lista ainda precisam ser observados.")
                if valor == "resposta" else _("A ordem mudou. Tente encontrar a tarefa e a resposta sem procurar por toda a folha."))
        elif tema == "hierarquia" and acao == "guardar":
            a["guardado"] = True
            a["feedback"] = _("Lembrete guardado · apareceu na lista. A mesma resposta precisa ser perceptível sem depender só da cor.")
        elif tema == "criterio" and acao == "defeito":
            a["defeito"] = not a["defeito"]
            a["antes"], a["depois"], a["testado"] = 3, 3, False
            a["feedback"] = _("Troque a versão da folha e repita o cancelamento. A amostra do projeto não foi tocada.")
        elif tema == "criterio" and acao == "cancelar":
            a["testado"] = True
            a["antes"] = 3
            a["depois"] = 2 if a["defeito"] else 3
            a["feedback"] = (_("A tela disse Cancelado, mas um lembrete sumiu. A mensagem não basta para conferir os dados.")
                if a["defeito"] else _("Cancelado: os mesmos três lembretes continuam. Situação, ação e resultado ficaram verificáveis."))
        elif tema == "criterio" and acao == "criterio" and valor in ("impressao", "observavel"):
            a["feedback"] = (_("'Funcionar bem' ainda depende da impressão de quem lê. Que dado outra pessoa poderia comparar?")
                if valor == "impressao" else _("'Ao cancelar, conservar os mesmos lembretes' permite comparar a lista antes e depois. Experimente as duas versões."))
        elif tema == "capacidade" and acao == "cartao" and valor in [c[0] for c in UNIVERSIDADE_CARTOES]:
            a["cartoes"] = ([c for c in a["cartoes"] if c != valor] if valor in a["cartoes"] else a["cartoes"] + [valor])
            minutos = universidade_minutos_selecionados()
            a["feedback"] = (__ ("{n} de 90 minutos. {consequencia}").format(n=minutos, consequencia=(
                _("Passou do tempo: escolha o que fica de fora ou combine outro prazo.") if minutos > 90 else
                _("Cabe no tempo. O que ficou de fora continua precisando de uma conversa."))))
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
                    and a["modo"] and a["ideia"] and a["interacoes"])

    def universidade_concluir(preparar=False):
        if not universidade_pode_concluir():
            return False
        from copy import deepcopy
        a = store.universidade_atividade
        por_rota = store.universidade_caderno.setdefault(current_route(), {})
        por_rota[a["tema"]] = {"semana": store.im_semana_atual, "modo": a["modo"],
            "ideia": a["ideia"], "experimento": deepcopy(a), "aplicacao": None}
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
                modo=__(dict(UNIVERSIDADE_MODOS)[nota["modo"]]), ideia=__(dict(dado["ideias"])[nota["ideia"]]))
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
                $ renpy.say(uni_mentor, __("Vamos levar “{item}” para a próxima revisão de prioridades. Por enquanto, seguimos com o que coube.").format(item=uni_item))
                $ universidade_registrar_operacao(current_route(), "renegociar", {"plano": pid, "observacoes": {"renegociar": __("Combinei com {nome} retomar “{item}” na próxima revisão.").format(nome=im_nome(AGENDA_MENTORES[current_route()]), item=uni_item)}})
            "Seguir com o plano atual.":
                pass
    return
