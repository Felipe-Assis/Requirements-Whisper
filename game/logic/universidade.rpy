# A aula usa a hora já cobrada pela intermissão. Só suas folhas são simuladas.
default universidade_caderno = {}
default universidade_atividade = {}
default universidade_apoios = {}

init python:
    def universidade_iniciar(tema):
        if tema not in UNIVERSIDADE_TEMAS:
            return False
        store.universidade_atividade = {"rota": current_route(), "tema": tema, "modo": "", "ideia": "",
            "ordem": ["enfeite", "lista", "resposta"], "pendente": False, "antes": 3, "depois": 3,
            "defeito": False, "testado": False, "guardado": False, "cartoes": [], "interacoes": 0, "feedback": _("Escolha como quer participar da aula.")}
        return True

    def universidade_tema_sugerido():
        conhecidos = store.universidade_caderno.get(current_route(), {})
        return next((t for t in UNIVERSIDADE_TEMAS if t not in conhecidos), "hierarquia")

    def universidade_modo(modo):
        a = store.universidade_atividade
        if not a or modo not in dict(UNIVERSIDADE_MODOS):
            return False
        a["modo"] = modo
        a["feedback"] = (_("Faça uma escolha na folha e observe o que muda.") if modo == "experimentar" else
            UNIVERSIDADE_TEMAS[a["tema"]]["debate"])
        if modo == "exemplo":
            if a["tema"] == "hierarquia":
                a["ordem"] = ["resposta", "lista", "enfeite"]
                a["guardado"] = True
                a["feedback"] = _("Exemplo: a resposta da ação vem antes do enfeite. Agora compare com a ordem anterior.")
            elif a["tema"] == "criterio":
                a["antes"], a["depois"] = 3, 3
                a["defeito"], a["testado"] = False, True
                a["feedback"] = _("Exemplo: ao cancelar, os mesmos três lembretes continuam na lista. Essa comparação pode ser repetida.")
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
        return bool(a and a["rota"] == current_route() and a["modo"] and a["ideia"] and a["interacoes"])

    def universidade_concluir(preparar=False):
        if not universidade_pode_concluir():
            return False
        from copy import deepcopy
        a = store.universidade_atividade
        por_rota = store.universidade_caderno.setdefault(current_route(), {})
        if a["tema"] in por_rota:
            if preparar:
                universidade_apoiar(a["tema"])
            return False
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
        permitidas = {"hierarquia": {"saude": ("ensaio",), "startup": ("organizar",), "corporativo": ("ensaio", "operacao")},
                      "criterio": {"saude": ("ensaio",), "startup": ("ensaio",), "corporativo": ("ensaio", "operacao")},
                      "capacidade": {"saude": ("planejamento",), "startup": ("planejamento",), "corporativo": ("planejamento",)}}
        for tema in store.universidade_apoios.get(rota, set()):
            nota = store.universidade_caderno.get(rota, {}).get(tema)
            if nota and nota["aplicacao"] is None and operacao in permitidas[tema][rota]:
                nota["aplicacao"] = {"operacao": operacao, "semana": store.im_semana_atual, "detalhe": deepcopy(detalhe)}
                mudou = True
        return mudou

    def universidade_documentos(rota=None):
        rota = rota or current_route()
        documentos = []
        for tema, nota in store.universidade_caderno.get(rota, {}).items():
            dado = UNIVERSIDADE_TEMAS[tema]
            texto = __(dado["nota"]) + __ ("\n\nComo participei: {modo}\nIdeia que escolhi: {ideia}").format(
                modo=__(dict(UNIVERSIDADE_MODOS)[nota["modo"]]), ideia=__(dict(dado["ideias"])[nota["ideia"]]))
            aplicacao = nota["aplicacao"]
            if aplicacao:
                texto += __ ("\n\nAplicação acompanhada\nOperação realizada: {op}. Esta é a primeira aplicação registrada, em uma revisão do ensaio; não certifica o produto atual.").format(op=aplicacao["operacao"])
                detalhe = aplicacao["detalhe"]
                if "revisao" in detalhe:
                    texto += __ ("\nRevisão observada: {n}.").format(n=detalhe["revisao"])
                if "ordem" in detalhe:
                    nomes = {"total": _("Total do mês"), "lancamentos": _("Lançamentos"), "acoes": _("Ações e recuperação")}
                    texto += __("\nComposição observada: ") + " → ".join(__(nomes.get(m, m)) for m in detalhe["ordem"])
                if "caso" in detalhe:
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
