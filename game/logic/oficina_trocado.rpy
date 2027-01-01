# A bancada usa amostras locais; não altera decisões nem entregas de produção.
default st_oficina_gastos = {}
default st_interface_ordem = ["total", "lancamentos", "acoes"]
# O que a última ação da pessoa fez na lista. Os testes em cópias não mexem aqui.
default st_gastos_mudanca = {}

init python:
    from copy import deepcopy

    ST_INTERFACE_MODULOS = {"total": _("Total do mês"), "lancamentos": _("Lançamentos"), "acoes": _("Ações e recuperação")}

    ST_GASTOS_CASOS = (("cancelar", _("Abrir e cancelar")), ("confirmar", _("Confirmar")), ("desfazer", _("Desfazer")))

    def st_gastos_icone(linha_id):
        return {"AL": "talher", "LI": "livro", "TR": "onibus"}.get(linha_id[:2], "nota")

    def st_gastos_fixture():
        return [
            {"id": "AL-17", "nome": _("Almoço · recibo C-071"), "valor": 2000},
            {"id": "AL-18", "nome": _("Almoço · mesmo recibo C-071"), "valor": 2000},
            {"id": "LI-04", "nome": _("Livros"), "valor": 4000},
            {"id": "TR-09", "nome": _("Transporte · outra compra"), "valor": 2000},
        ]

    def st_gastos_iniciar():
        if not store.st_oficina_gastos:
            store.st_oficina_gastos = {"revisao": 0, "patch": "abrir", "linhas": st_gastos_fixture(),
                "pendente": None, "desfazer": None, "antes": {}, "testes": {}, "concluido": False,
                "feedback": _("Amostra fictícia. Rode os casos da versão anterior; depois experimente abrir e cancelar AL-18.")}
        return store.st_oficina_gastos

    def st_gastos_dinheiro(centavos):
        return "R$ %d,%02d" % (centavos // 100, centavos % 100)

    def st_gastos_total():
        return sum(linha["valor"] for linha in store.st_oficina_gastos.get("linhas", []))

    def _st_gastos_invalidar(estado):
        estado["revisao"] += 1
        estado["testes"] = {}
        estado["concluido"] = False

    def _st_gastos_operar(estado, acao, linha_id=None, valor_centavos=None):
        """Operações do app, compartilhadas pela tela e pelos testes em cópia."""
        linhas = estado["linhas"]
        linha = next((l for l in linhas if l["id"] == linha_id), None)
        if acao == "abrir":
            if estado["pendente"] or linha is None:
                return False
            estado["pendente"] = linha_id
            if estado["patch"] == "abrir":
                estado["desfazer"] = deepcopy(linhas)
                estado["linhas"] = [dict(l) for l in linhas if l["id"] != linha_id]
                estado["feedback"] = _("Defeito: abrir a pergunta já removeu o lançamento. Cancele e confira o total.")
            else:
                estado["feedback"] = _("Pergunta aberta. Lista e total preservados até a confirmação.")
        elif acao in ("cancelar", "confirmar"):
            if not estado["pendente"]:
                return False
            alvo = estado["pendente"]
            if acao == "confirmar" and estado["patch"] == "confirmar":
                if not any(l["id"] == alvo for l in linhas):
                    return False
                estado["desfazer"] = deepcopy(linhas)
                estado["linhas"] = [dict(l) for l in linhas if l["id"] != alvo]
            estado["pendente"] = None
            estado["feedback"] = (_("Cancelado. Confira se a lista e o total continuam iguais.") if acao == "cancelar"
                else _("Confirmação encerrada. Apenas o ID escolhido pode sair da lista."))
        elif acao == "desfazer":
            if estado["pendente"] or estado["desfazer"] is None:
                return False
            estado["linhas"] = deepcopy(estado["desfazer"])
            estado["desfazer"] = None
            estado["feedback"] = _("Última alteração desfeita. Valores e ordem restaurados; repita os testes.")
        elif acao == "editar":
            if (estado["pendente"] or linha is None or type(valor_centavos) is not int
                    or not 0 < valor_centavos <= 99999999):
                return False
            estado["desfazer"] = deepcopy(linhas)
            estado["linhas"] = [dict(l, valor=valor_centavos) if l["id"] == linha_id else dict(l) for l in linhas]
            estado["feedback"] = _("Valor alterado na amostra. A evidência anterior perdeu validade.")
        elif acao == "repor":
            if estado["pendente"]:
                return False
            estado["linhas"] = st_gastos_fixture()
            estado["desfazer"] = None
            estado["feedback"] = _("Amostra reposta: quatro linhas, R$ 100,00. O patch foi mantido; repita os testes.")
        else:
            return False
        return True

    def st_gastos_acao(acao, linha_id=None, valor_centavos=None):
        if not store.st_oficina_gastos:
            return False
        estado = deepcopy(store.st_oficina_gastos)
        if not _st_gastos_operar(estado, acao, linha_id, valor_centavos):
            return False
        # Cancelar se compara com a lista de antes da pergunta: na versão anterior a perda vem na abertura.
        antes = store.st_oficina_gastos["linhas"]
        if acao == "cancelar" and store.st_gastos_mudanca.get("acao") == "abrir":
            antes = store.st_gastos_mudanca["linhas"]
        ids = [l["id"] for l in antes]
        store.st_gastos_mudanca = {"acao": acao, "linhas": deepcopy(antes),
            "antes": sum(l["valor"] for l in antes), "depois": sum(l["valor"] for l in estado["linhas"]),
            "voltou": [l["id"] for l in estado["linhas"] if l["id"] not in ids],
            "igual": antes == estado["linhas"]}
        if estado["linhas"] != store.st_oficina_gastos["linhas"] or acao == "repor":
            _st_gastos_invalidar(estado)
        store.st_oficina_gastos = estado
        return True

    def st_gastos_patch(patch):
        if patch not in ("abrir", "confirmar") or not store.st_oficina_gastos or store.st_oficina_gastos["pendente"]:
            return False
        if patch == store.st_oficina_gastos["patch"]:
            return True
        estado = deepcopy(store.st_oficina_gastos)
        estado["patch"] = patch
        store.st_gastos_mudanca = {}
        _st_gastos_invalidar(estado)
        estado["feedback"] = _("Patch alterado. Os testes precisam ser executados nesta revisão.")
        store.st_oficina_gastos = estado
        return True

    def st_gastos_ensaiar(apoio=False):
        if not store.st_oficina_gastos or store.st_oficina_gastos["pendente"]:
            return False
        estado = deepcopy(store.st_oficina_gastos)
        casos = {}
        alvo = "AL-18"
        for caso, operacoes in (("cancelar", ("abrir", "cancelar")),
                ("confirmar", ("abrir", "confirmar")), ("desfazer", ("abrir", "confirmar", "desfazer"))):
            copia = deepcopy(estado)
            copia["desfazer"] = None
            rastro = []
            executado = True
            for acao in operacoes:
                executado = _st_gastos_operar(copia, acao, alvo) and executado
                rastro.append(__(acao) + ": " + ", ".join(l["id"] for l in copia["linhas"])
                    + " · " + st_gastos_dinheiro(sum(l["valor"] for l in copia["linhas"])))
            total = sum(l["valor"] for l in copia["linhas"])
            esperado = [l for l in st_gastos_fixture() if caso != "confirmar" or l["id"] != alvo]
            casos[caso] = {"ok": executado and copia["linhas"] == esperado,
                "total": total, "rastro": rastro, "antes": deepcopy(estado["linhas"]), "depois": deepcopy(copia["linhas"])}
        relatorio = {"revisao": estado["revisao"], "patch": estado["patch"], "amostra": deepcopy(estado["linhas"]), "casos": casos}
        if estado["patch"] == "abrir":
            estado["antes"] = deepcopy(relatorio)
        estado["testes"] = relatorio
        estado["concluido"] = False
        estado["feedback"] = (_("Casos executados em cópias desta amostra. Leia o rastro antes de concluir.")
            if estado["linhas"] == st_gastos_fixture() else
            _("A amostra mudou. Os casos ainda esperam R$ 100,00; desfaça ou reponha antes de comparar."))
        store.st_oficina_gastos = estado
        projeto_registrar_ensaio("startup")
        cancelar = casos["cancelar"]
        if "universidade_registrar_operacao" in globals() and any(l["id"] == alvo for l in cancelar["antes"]):
            detalhe = {"revisao": estado["revisao"], "patch": estado["patch"],
                "casos": {c: r["ok"] for c, r in casos.items()}, "cancelamento": {
                    "alvo": alvo, "presente": any(l["id"] == alvo for l in cancelar["depois"]),
                    "total_antes": sum(l["valor"] for l in cancelar["antes"]), "total_depois": cancelar["total"]}}
            if not apoio and _st_gastos_identidade_ok(estado, casos["confirmar"]):
                detalhe["observacoes"] = {"identidade": __("Conferi pelo ID, não pela descrição: ao confirmar, saiu só o AL-18, o segundo lançamento do recibo C-071. O AL-17 e o transporte TR-09, que custa o mesmo {valor}, continuaram na lista.").format(
                    valor=st_gastos_dinheiro(2000))}
            universidade_registrar_operacao("startup", "ensaio", detalhe)
        return True

    def _st_gastos_identidade_ok(estado, confirmar):
        # Só vale a amostra original (AL-17 e TR-09 com o mesmo preço), a versão candidata
        # e um exemplo que a própria pessoa rodou; mostrar a solução não entra aqui.
        amostra = st_gastos_fixture()
        return bool(estado["patch"] == "confirmar" and estado["linhas"] == amostra and confirmar["ok"]
            and confirmar["antes"] == amostra
            and confirmar["depois"] == [l for l in amostra if l["id"] != "AL-18"])

    def st_gastos_primeira_comparacao():
        nota = store.universidade_caderno.get("startup", {}).get("criterio", {})
        aplicacao = nota.get("aplicacao") or {}
        if aplicacao.get("operacao") == "ensaio":
            return aplicacao["detalhe"].get("cancelamento")

    def st_gastos_antes_valido(relatorio):
        amostra = st_gastos_fixture()
        cancelamento = relatorio.get("casos", {}).get("cancelar", {})
        return bool(relatorio.get("patch") == "abrir" and relatorio.get("amostra") == amostra
            and cancelamento.get("antes") == amostra
            and cancelamento.get("depois") == [linha for linha in amostra if linha["id"] != "AL-18"]
            and cancelamento.get("ok") is False)

    def st_gastos_pronto():
        estado = store.st_oficina_gastos
        testes = estado.get("testes", {})
        antes = estado.get("antes", {})
        return bool(estado and not estado["pendente"] and estado["patch"] == "confirmar"
            and st_gastos_antes_valido(antes)
            and testes.get("revisao") == estado["revisao"] and testes.get("patch") == estado["patch"]
            and set(testes.get("casos", {})) == {"cancelar", "confirmar", "desfazer"}
            and all(c["ok"] for c in testes["casos"].values()))

    def st_gastos_passo():
        """Passo de agora na bancada: versão anterior, troca, repetição. 3 quer dizer tudo feito."""
        estado = store.st_oficina_gastos
        if st_gastos_pronto():
            return 3
        if not st_gastos_antes_valido(estado.get("antes", {})):
            return 0
        return 1 if estado["patch"] == "abrir" else 2

    def st_gastos_falta():
        """Por que o ensaio ainda fica pendente. Texto vazio quando está pronto."""
        estado = store.st_oficina_gastos
        if st_gastos_pronto():
            return ""
        if estado["linhas"] != st_gastos_fixture():
            return _("Falta repor a amostra de R$ 100,00.")
        passo = st_gastos_passo()
        if passo == 0:
            return _("Falta executar os três casos na versão anterior.")
        if passo == 1:
            return _("Falta trocar a versão e repetir os três casos.")
        return _("Falta executar os três casos nesta versão.")

    def st_gastos_guardar():
        if not store.st_oficina_gastos:
            return "pendente"
        estado = deepcopy(store.st_oficina_gastos)
        estado["concluido"] = st_gastos_pronto()
        store.st_oficina_gastos = estado
        return "concluido" if estado["concluido"] else "pendente"

    def st_gastos_resolver():
        st_gastos_iniciar()
        if st_gastos_pronto():
            st_gastos_guardar()
            return True
        # Uma pergunta aberta impede trocar o patch ou repor a amostra.
        if store.st_oficina_gastos["pendente"]:
            st_gastos_acao("cancelar")
        if store.st_oficina_gastos["linhas"] != st_gastos_fixture():
            st_gastos_acao("repor")
        antes = store.st_oficina_gastos.get("antes", {})
        # Falhar por ausência de AL-18 não demonstra a remoção prematura.
        if not st_gastos_antes_valido(antes):
            st_gastos_patch("abrir")
            st_gastos_ensaiar(apoio=True)
        st_gastos_patch("confirmar")
        st_gastos_ensaiar(apoio=True)
        st_gastos_guardar()
        store.st_oficina_gastos["feedback"] = _("Antes, cancelar perdia o gasto. Agora só a confirmação remove AL-18; cancelar e desfazer preservam a lista e o total. Veja os rastros e incorpore esta revisão em Revisar entrega.")
        return st_gastos_pronto()

    def st_gastos_relatorio():
        return deepcopy(store.st_oficina_gastos)

    def st_interface_colocar(modulo, posicao):
        ordem = list(store.st_interface_ordem)
        if modulo not in ordem or type(posicao) is not int or posicao not in range(3):
            return False
        anterior = ordem.index(modulo)
        ordem[anterior], ordem[posicao] = ordem[posicao], ordem[anterior]
        if ordem != store.st_interface_ordem and store.st_oficina_gastos:
            estado = deepcopy(store.st_oficina_gastos)
            _st_gastos_invalidar(estado)
            store.st_oficina_gastos = estado
        mudou = ordem != store.st_interface_ordem
        store.st_interface_ordem = ordem
        if mudou and "universidade_registrar_operacao" in globals():
            universidade_registrar_operacao("startup", "organizar", {"ordem": list(ordem),
                "revisao": store.st_oficina_gastos.get("revisao", 0)})
        return True

    def st_interface_adotar_sugestao():
        for posicao, modulo in enumerate(("lancamentos", "total", "acoes")):
            st_interface_colocar(modulo, posicao)

    # Cada cena da rota que deixa um papel no caderno acrescenta aqui a função dela.
    ST_DOCUMENTOS = []

    def st_gastos_documentos():
        """Os documentos da Startup que nascem do jogo: o caso da Bia (J06) e a bancada."""
        documentos = [d for papeis in ST_DOCUMENTOS for d in papeis()]
        estado = st_gastos_relatorio()
        if not estado:
            return documentos
        corpo = __("Amostra fictícia / recibo C-071\n\nBia pagou um almoço. AL-17 e AL-18 se referem ao mesmo recibo. TR-09 custa os mesmos R$ 20,00, mas é outra compra. Igualdade de valor não prova duplicidade.\n\nEnsaio local, separado da versão das lojas.\n")
        corpo += __("\nRevisão {rev} · {patch}\n").format(rev=estado["revisao"], patch=estado["patch"])
        for titulo, rel in ((_("Antes"), estado["antes"]), (_("Revisão atual"), estado["testes"])):
            corpo += "\n" + __(titulo) + "\n"
            if not rel:
                corpo += __("Ainda sem evidência nesta revisão.\n")
            for caso, resultado in rel.get("casos", {}).items():
                corpo += caso + (__(" · passou\n") if resultado["ok"] else __(" · falhou\n"))
                corpo += "\n".join(resultado["rastro"]) + "\n"
        comparacao = st_gastos_primeira_comparacao()
        if comparacao:
            corpo += __("\nPrimeira comparação com a folha da aula · Cancelar\n{alvo} {efeito}. Total antes: {antes}. Total depois: {depois}.\n").format(
                alvo=comparacao["alvo"], efeito=(__("continuou na lista") if comparacao["presente"] else __("sumiu da lista")),
                antes=st_gastos_dinheiro(comparacao["total_antes"]), depois=st_gastos_dinheiro(comparacao["total_depois"]))
        return documentos + [{"id": "st_doc_oficina_gastos", "titulo": _("GranaGo · ensaio de exclusão"),
            "origem": _("Bancada com Davi e Lorena"),
            "estado": (_("Ensaio concluído") if estado["concluido"] and st_gastos_pronto() else _("Ensaio pendente")), "corpo": corpo}]

    def st_gastos_mensagens():
        estado = store.st_oficina_gastos
        if not estado or not (estado["antes"] or estado["testes"]):
            return []
        return [{"id": "st_msg_oficina_gastos_r%d" % estado["revisao"],
            "remetente": AMIGOS_DATA["st_qualidade"]["name"], "assunto": _("Rastro do ensaio da GranaGo"),
            "corpo": (_("Cancelar, confirmar e desfazer passaram na amostra desta revisão. O rastro está no anexo; isso não substitui os testes de sincronização e segurança.")
                if st_gastos_pronto() else _("O ensaio ainda tem pendências. Confira a revisão e os casos no anexo antes de apresentar uma conclusão.")),
            "anexo_id": "st_doc_oficina_gastos"}]


# Caso da reserva: desistir de uma troca de horário. Amostra fictícia; só este dicionário
# muda, nunca a agenda real, o caderno da aula nem a entrega.
default st_reserva = {}

init python:
    ST_RESERVA_CASOS = {
        "com": {"reserva": "18h30", "troca": "19h"},
        "sem": {"reserva": None, "troca": "19h"},
    }
    # (código, texto) de cada previsão possível. "erro" nunca é resultado do app.
    ST_RESERVA_OPCOES = {
        "com": [("manter", _("Continua confirmada às 18h30")), ("perder", _("Fica sem nenhuma reserva")),
            ("trocar", _("Passa para as 19h"))],
        "sem": [("nada", _("Continua sem reserva")), ("criar", _("Fica reservada às 19h")),
            ("erro", _("Dá erro: não havia o que desistir"))],
    }
    ST_RESERVA_CODIGOS = {
        "com": {"18h30": "manter", None: "perder", "19h": "trocar"},
        "sem": {None: "nada", "19h": "criar"},
    }
    ST_RESERVA_VERSOES = ("equipe", "corrigida")

    def st_reserva_situacao(caso):
        return dict(ST_RESERVA_CASOS[caso])

    def st_reserva_iniciar():
        if not store.st_reserva:
            store.st_reserva = {"previsoes": {}, "versao": "equipe", "tentativas": [], "dica": False,
                "tempo": False, "concluido": False, "relacao": None,
                "feedback": _("Amostra fictícia. Preveja o que sobra depois de Desistir da troca, nas duas situações, e rode a versão da equipe.")}
        return store.st_reserva

    def st_reserva_prever(caso, codigo):
        if not store.st_reserva or caso not in ST_RESERVA_OPCOES or codigo not in dict(ST_RESERVA_OPCOES[caso]):
            return False
        estado = deepcopy(store.st_reserva)
        estado["previsoes"][caso] = codigo
        store.st_reserva = estado
        return True

    def st_reserva_versao(versao):
        if not store.st_reserva or versao not in ST_RESERVA_VERSOES:
            return False
        if versao != store.st_reserva["versao"]:
            estado = deepcopy(store.st_reserva)
            estado["versao"] = versao
            estado["concluido"] = False
            estado["feedback"] = (_("Versão corrigida: Desistir da troca devolve a reserva que existia antes. Rode de novo as duas situações.")
                if versao == "corrigida" else _("Versão da equipe selecionada. Rode as duas situações para ver o que ela faz."))
            store.st_reserva = estado
        return True

    def _st_reserva_desistir(situacao, versao):
        # Na versão da equipe, desistir limpa a reserva, exista ou não uma original.
        return situacao["reserva"] if versao == "corrigida" else None

    def st_reserva_texto(reserva):
        return __("reserva às {hora}").format(hora=reserva) if reserva else __("sem reserva")

    def st_reserva_rodar():
        if not store.st_reserva or set(store.st_reserva["previsoes"]) != set(ST_RESERVA_CASOS):
            return False
        estado = deepcopy(store.st_reserva)
        tentativa = {"versao": estado["versao"], "previsao": dict(estado["previsoes"]),
            "resultado": {}, "previsao_ok": {}, "app_ok": {}}
        for caso, situacao in ST_RESERVA_CASOS.items():
            reserva = _st_reserva_desistir(situacao, estado["versao"])
            tentativa["resultado"][caso] = reserva
            tentativa["app_ok"][caso] = reserva == situacao["reserva"]
            tentativa["previsao_ok"][caso] = estado["previsoes"][caso] == ST_RESERVA_CODIGOS[caso][situacao["reserva"]]
        estado["tentativas"].append(tentativa)
        estado["concluido"] = False
        if tentativa["app_ok"]["com"] and tentativa["app_ok"]["sem"]:
            estado["feedback"] = _("Nas duas situações, Desistir da troca deixou tudo como estava: com reserva, as 18h30 continuam; sem reserva, continua sem reserva.")
        elif tentativa["app_ok"]["sem"]:
            estado["feedback"] = _("Defeito: com a reserva das 18h30, a tela disse Cancelado, mas a reserva sumiu. Sem reserva o resultado saiu certo e esconde o problema.")
        else:
            estado["feedback"] = _("O resultado não bate com o que existia antes do pedido de troca. Confira o rastro das duas situações.")
        if not all(tentativa["previsao_ok"].values()):
            estado["feedback"] += " " + _("Sua previsão era outra em pelo menos uma situação: compare com o rastro.")
        store.st_reserva = estado
        # Só a primeira tentativa entra no registro de aprendizagem; a dica o torna "com apoio".
        decisao("st_d16_reserva", all(tentativa["previsao_ok"].values()))
        return True

    def st_reserva_pronto():
        estado = store.st_reserva
        if not estado or not estado["tentativas"]:
            return False
        ultima = estado["tentativas"][-1]
        return bool(ultima["versao"] == estado["versao"] == "corrigida" and all(ultima["app_ok"].values()))

    def st_reserva_defeito_visto():
        return bool(store.st_reserva) and any(not t["app_ok"]["com"] for t in store.st_reserva["tentativas"])

    def st_reserva_guardar():
        if not store.st_reserva:
            return "pendente"
        estado = deepcopy(store.st_reserva)
        estado["concluido"] = st_reserva_pronto()
        store.st_reserva = estado
        return "concluido" if estado["concluido"] else "pendente"

    def st_reserva_acesso():
        return "sem_aula" if universidade_estado_tema("criterio", "startup") == "nova" else "aula"

    def st_reserva_dica_texto():
        if st_reserva_acesso() == "aula":
            return _("Volte à folha da aula, \"Como outra pessoa confere isso?\": o que a lista mostrava antes e depois de cancelar? Aqui é igual. Compare o que havia antes do pedido de troca com o que sobrou depois de desistir.")
        return _("Pense no que havia antes de alguém pedir a troca. Desistir deveria devolver exatamente isso: as 18h30, se a reserva existia, ou nada, se não existia. Confira a lista, não só o aviso.")

    def st_reserva_dica():
        st_reserva_iniciar()
        estado = deepcopy(store.st_reserva)
        estado["dica"] = True
        store.st_reserva = estado
        aprendizagem_orientar("st_d16_reserva")
        return st_reserva_dica_texto()

    def st_reserva_cobrar_tempo(minutos=20):
        st_reserva_iniciar()
        if store.st_reserva["tempo"]:
            return False
        estado = deepcopy(store.st_reserva)
        estado["tempo"] = True
        store.st_reserva = estado
        advance_minutes(minutos)
        return True

    def st_reserva_registrar_relacao(adequada):
        st_reserva_iniciar()
        if store.st_reserva["relacao"] is not None:
            return False
        estado = deepcopy(store.st_reserva)
        estado["relacao"] = bool(adequada)
        store.st_reserva = estado
        return True

    def st_reserva_resumo():
        estado = store.st_reserva
        if not estado or not estado["tentativas"]:
            return {"estado": "nao_feito", "previu_certo": None, "dica": False, "defeito_visto": False, "relacao": None}
        return {"estado": "concluido" if estado["concluido"] and st_reserva_pronto() else "pendente",
            "previu_certo": all(estado["tentativas"][0]["previsao_ok"].values()), "dica": estado["dica"],
            "defeito_visto": st_reserva_defeito_visto(), "relacao": estado["relacao"]}
