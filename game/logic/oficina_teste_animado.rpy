# Teste animado (C07): palpite, alguém mostra, a pessoa faz, a equipe decide. Tela em scripts/mechanics/teste_animado.rpy.
#
#   call teste_animado("st_excluir") from _st16_teste_animado
#   st_escolher_candidata(_return)
#
# _return é o código da decisão, ou None quando o caso só mostra. Na segunda chamada do mesmo caso a tela abre
# direto na prática. O palpite não vale nota: fica em ta_palpites[caso], com -1 para quem preferiu só ver.
#
# Um caso novo entra em TESTES_ANIMADOS, no arquivo da rota (init 1 python):
#   rota, titulo, lugar; sala: ids de quem está em cena; app: "gastos", "ficha" ou "chamado"
#   lados: ((código, nome), (código, nome)); o segundo é o que a pessoa testa primeiro
#   palpite: (id de quem pergunta, pergunta, [respostas]). Sem ele, começa mostrando
#   quadros: cada um com "t" (rótulo) e, se houver: "dedo" (alvo do toque), "a" e "b" (o que muda em cada lado),
#            "ea" e "eb" (resultado: (True, False ou None, texto)), "fala" (id, texto), "so_b" (dedo só no segundo lado)
#   conferir: [(código, texto)] da prática; vazio tira a prática
#   decisao: (pergunta, [(código, resposta, (id, comentário))]). Código None pede para testar de novo
default ta_estado = {}
default ta_palpites = {}
default ta_conferidos = {}
default ta_vistos = []
default persistent.ta_velocidade = 1.0

init -1 python:
    TESTES_ANIMADOS = {}
    TA_VELOCIDADES = ((1.9, _("Devagar")), (1.0, _("Normal")), (0.55, _("Rápido")))
    TA_CAMPOS = ((_("Nome"), "Pessoa Gama"), (_("Nascimento"), "03/03/1984"), (_("Cigarros por dia"), "20"),
        (_("Anos fumando"), "15"), (_("Tentativas de parar"), "2"))
    TA_MODELO_VPN = _("VPN configurada; confira a conexão na subestação.")

init python:
    def _ta_sem(alvo):
        return [l for l in st_gastos_fixture() if l["id"] != alvo]

    def ta_gasto(alvo):
        return next(l for l in st_gastos_fixture() if l["id"] == alvo)

    def ta_app_inicial(app, lado):
        if app == "gastos":
            return {"lado": lado, "patch": lado, "linhas": st_gastos_fixture(), "pendente": None, "desfazer": None}
        if app == "ficha":
            return {"lado": lado, "campos": 0, "guardados": 0, "rede": True, "rascunho": False}
        return {"lado": lado, "texto": "", "resolvido": False, "recusado": False}

    def ta_caso():
        return TESTES_ANIMADOS[store.ta_estado["caso"]]

    def ta_movimento():
        """A escolha feita no botão vale até este teste fechar. Sem ela, valem as Preferências."""
        escolha = store.ta_estado.get("movimento")
        return im_animacoes_ligadas() if escolha is None else escolha

    def ta_abrir(caso):
        dados = TESTES_ANIMADOS[caso]
        store.ta_estado = {"caso": caso, "modo": "palpite", "quadro": 0, "maximo": 0, "fase": "fez",
            "toca": False, "lado": 1, "app": None, "retorno": "", "decisao": None, "movimento": None}
        if caso in store.ta_vistos and dados.get("conferir"):
            ta_praticar()
        elif not dados.get("palpite"):
            ta_repetir()

    def _ta_mudar(**valores):
        store.ta_estado = dict(store.ta_estado, **valores)

    def ta_ultimo():
        return len(ta_caso()["quadros"]) - 1

    def ta_terminou():
        e = store.ta_estado
        return e["modo"] == "ver" and e["quadro"] >= ta_ultimo() and e["fase"] == "fez"

    def ta_palpitar(resposta):
        store.ta_palpites = dict(store.ta_palpites, **{store.ta_estado["caso"]: resposta})
        ta_repetir()

    def ta_repetir():
        _ta_mudar(modo="ver", quadro=0, maximo=0, fase="fez", toca=ta_movimento())

    def _ta_marcar_visto():
        if ta_terminou():
            _ta_mudar(toca=False)
            if store.ta_estado["caso"] not in store.ta_vistos:
                store.ta_vistos = store.ta_vistos + [store.ta_estado["caso"]]

    def ta_tique():
        """Um passo do relógio: o dedo chega e, depois, o app responde."""
        e = store.ta_estado
        if e["fase"] == "vai":
            _ta_mudar(fase="fez")
        elif e["quadro"] < ta_ultimo():
            k = e["quadro"] + 1
            _ta_mudar(quadro=k, maximo=max(k, e["maximo"]),
                fase="vai" if ta_movimento() and ta_caso()["quadros"][k].get("dedo") is not None else "fez")
        _ta_marcar_visto()

    def ta_espera():
        """Segundos até o próximo passo, já com a velocidade."""
        e = store.ta_estado
        base = 1.15 if e["fase"] == "vai" else 0.9 if e["quadro"] == 0 else 2.8
        return base * persistent.ta_velocidade

    def ta_proximo():
        """Um toque inteiro, com o relógio parado."""
        _ta_mudar(toca=False)
        ta_tique()
        if store.ta_estado["fase"] == "vai":
            ta_tique()

    def ta_tocar(liga):
        # Parar no meio do toque mostra o resultado dele, para não deixar a tela entre dois estados.
        _ta_mudar(toca=liga, fase="fez" if not liga else store.ta_estado["fase"])
        _ta_marcar_visto()

    def ta_quadro(k):
        if 0 <= k <= ta_ultimo():
            _ta_mudar(modo="ver", toca=False, fase="fez", quadro=k, maximo=max(k, store.ta_estado["maximo"]))
            _ta_marcar_visto()

    def ta_pular():
        ta_quadro(ta_ultimo())

    def ta_trocar_movimento():
        _ta_mudar(movimento=not ta_movimento())
        if not ta_movimento() and store.ta_estado["modo"] == "ver":
            ta_tocar(False)

    def ta_estado_app(lado):
        """O app de um lado no quadro de agora. Enquanto o dedo chega, ainda é o quadro anterior."""
        caso, e = ta_caso(), store.ta_estado
        app = ta_app_inicial(caso["app"], caso["lados"][lado][0])
        ate = 0 if e["modo"] == "palpite" else e["quadro"] - (1 if e["fase"] == "vai" else 0)
        for quadro in caso["quadros"][:ate + 1]:
            app.update(quadro.get("ab"[lado], {}))
        return app

    def ta_dedo(lado):
        e = store.ta_estado
        if e["modo"] != "ver" or e["fase"] != "vai":
            return None
        quadro = ta_caso()["quadros"][e["quadro"]]
        return None if lado == 0 and quadro.get("so_b") else quadro["dedo"]

    def ta_etiqueta(lado, k=None):
        e = store.ta_estado
        if e["modo"] != "ver" or k is None and e["fase"] == "vai":
            return None
        return ta_caso()["quadros"][e["quadro"] if k is None else k].get(("ea", "eb")[lado])

    def ta_fala():
        """A última coisa que alguém disse até o quadro de agora."""
        e = store.ta_estado
        ate = e["quadro"] - (1 if e["fase"] == "vai" else 0)
        for quadro in reversed(ta_caso()["quadros"][:ate + 1]):
            if quadro.get("fala"):
                return quadro["fala"]
        return None

    def ta_praticar(lado=1):
        _ta_mudar(modo="fazer", toca=False, fase="fez", lado=lado, decisao=None, retorno="",
            app=ta_app_inicial(ta_caso()["app"], ta_caso()["lados"][lado][0]))
        if store.ta_estado["caso"] not in store.ta_vistos:
            store.ta_vistos = store.ta_vistos + [store.ta_estado["caso"]]

    def ta_mexer(acao, alvo=None):
        """Toque da pessoa no app da prática."""
        tipo, caso = ta_caso()["app"], store.ta_estado["caso"]
        app = deepcopy(store.ta_estado["app"])
        visto, retorno = {"gastos": _ta_gastos, "ficha": _ta_ficha, "chamado": _ta_chamado}[tipo](app, acao, alvo)
        if retorno is None:
            return False
        if visto and visto not in store.ta_conferidos.get(caso, []):
            store.ta_conferidos = dict(store.ta_conferidos, **{caso: store.ta_conferidos.get(caso, []) + [visto]})
        _ta_mudar(app=app, retorno=retorno)
        return True

    def _ta_gastos(app, acao, alvo):
        # A mesma regra da bancada de exclusão, numa cópia.
        app["feedback"] = ""
        if not _st_gastos_operar(app, acao, alvo):
            return None, None
        n, total = len(app["linhas"]), st_gastos_dinheiro(sum(l["valor"] for l in app["linhas"]))
        textos = {"abrir": __("A pergunta abriu. Total: {total}."),
            "cancelar": __("Você cancelou e o total ficou em {total}. O gasto já tinha saído.") if app["patch"] == "abrir" else __("Você cancelou. {n} linhas, {total}."),
            "confirmar": __("Você confirmou. Agora são {n} linhas, {total}."), "desfazer": __("O gasto voltou. {n} linhas, {total}.")}
        return (acao if acao != "abrir" else None), textos[acao].format(n=n, total=total)

    def _ta_ficha(app, acao, alvo):
        antiga = app["lado"] == "antigo"
        if acao == "preencher" and app["campos"] < len(TA_CAMPOS):
            app["campos"] += 1
            app["rascunho"] = False
            campo = __(TA_CAMPOS[app["campos"] - 1][0])
            if antiga:
                return acao, __("{campo}: digitado. Aqui só grava no botão Salvar.").format(campo=campo)
            if app["rede"]:
                app["guardados"] = app["campos"]
                return acao, __("{campo}: guardado no rascunho.").format(campo=campo)
            return acao, __("{campo}: digitado sem rede. Ainda não foi guardado.").format(campo=campo)
        if acao == "rede" and app["rede"]:
            app["rede"] = False
            return acao, __("A rede caiu.")
        if acao == "abrir":
            perdidos = app["campos"] - app["guardados"]
            app["campos"], app["rede"], app["rascunho"] = app["guardados"], True, app["guardados"] > 0
            if not app["campos"]:
                return acao, __("Não havia rascunho para voltar.")
            retorno = __("A ficha voltou com {n} de 5 campos.").format(n=app["campos"])
            if perdidos == 1:
                retorno += " " + __("O campo digitado sem rede não voltou.")
            elif perdidos:
                retorno += " " + __("{n} campos digitados sem rede não voltaram.").format(n=perdidos)
            return acao, retorno
        return None, None

    def _ta_chamado(app, acao, alvo):
        if app["resolvido"]:
            return None, None
        if acao == "escrever":
            app["texto"], app["recusado"] = alvo, False
            return None, __("Texto pronto. Falta tocar em Resolver.")
        vazio = not app["texto"].strip()
        visto = "vazio" if vazio else "curto" if app["texto"] == "ok" else "modelo"
        if vazio and app["lado"] != "sgc":
            app["recusado"] = True
            return visto, __("Recusado. O chamado continua Em atendimento.")
        app["resolvido"] = True
        return visto, {"vazio": __("Resolvido sem explicação. O SGC aceitou."),
            "curto": __("Passou. A regra confere se há texto, não se ele ajuda o [NOME_CO_SOLICITANTE]."),
            "modelo": __("Resolvido. O [NOME_CO_SOLICITANTE] lê a solução na consulta.")}[visto]

    def ta_decidir(codigo):
        opcoes = [o[0] for o in ta_caso()["decisao"][1]]
        if codigo not in opcoes:
            return False
        if codigo is None:
            ta_praticar(store.ta_estado["lado"])
        _ta_mudar(decisao=opcoes.index(codigo))
        return True

    def ta_resposta():
        """Código da decisão tomada; None enquanto não há uma."""
        if store.ta_estado["decisao"] is None:
            return None
        return ta_caso()["decisao"][1][store.ta_estado["decisao"]][0]

# As amostras vêm das bancadas, que o motor lê depois deste arquivo.
init 1 python:
    TESTES_ANIMADOS["st_excluir"] = {
        "rota": "startup", "titulo": _("Excluir e cancelar"), "lugar": _("Bancada do [NOME_ST_MOBILE]"),
        "sala": ("st_mobile", "st_techlead"), "app": "gastos",
        "lados": (("abrir", _("Versão antiga")), ("confirmar", _("Candidata"))),
        "palpite": ("st_mobile", _("Vou tocar em Excluir num almoço e depois em Cancelar. Quanto vai dar o total?"),
            [_("R$ 100 nas duas"), _("R$ 80 nas duas"), _("R$ 80 na antiga e R$ 100 na candidata")]),
        "quadros": [
            {"t": _("Abrir a amostra"), "fala": ("st_mobile", _("Dois almoços do mesmo recibo, livros e a passagem. Dá cem."))},
            {"t": _("Excluir AL-18"), "dedo": "AL-18", "a": {"linhas": _ta_sem("AL-18"), "pendente": "AL-18"}, "b": {"pendente": "AL-18"},
                "ea": (False, _("Já saiu, sem resposta")), "eb": (True, _("Espera a resposta")),
                "fala": ("st_techlead", _("Olha o total da esquerda. Ninguém respondeu nada ainda."))},
            {"t": _("Cancelar"), "dedo": "cancelar", "a": {"pendente": None}, "b": {"pendente": None},
                "ea": (False, _("Três linhas, R$ 80")), "eb": (True, _("Quatro linhas, R$ 100")),
                "fala": ("st_mobile", _("Cancelei nas duas. Na antiga o almoço foi embora do mesmo jeito."))}],
        "conferir": [("cancelar", _("Cancelar e conferir o total")), ("confirmar", _("Confirmar e ver quem sai")), ("desfazer", _("Desfazer"))],
        "dica": _("Toque na lixeira de um gasto."),
        "decisao": (_("Qual versão vai para a revisão?"), [
            ("B", _("A candidata"), ("st_techlead", _("Então põe no PR os casos que você rodou."))),
            ("A", _("A antiga, e a confirmação fica para depois"), ("st_mobile", _("Dá para mandar. Só que a [NOME_ST_ESTUDANTE] cancela e perde o almoço do mesmo jeito."))),
            (None, _("Ainda não sei, quero rodar de novo"), ("st_mobile", _("Roda aí. A amostra volta para cem.")))]),
    }

    TESTES_ANIMADOS["sa_ficha"] = {
        "rota": "saude", "titulo": _("A ficha que volta"), "lugar": _("Mesa da equipe"),
        "sala": ("developer_test", "developer_quality", "developer_security"), "app": "ficha",
        "lados": (("antigo", _("Sistema antigo")), ("novo", "ByeByeFumo")),
        "palpite": ("developer_test", _("Vou preencher três campos, derrubar a rede e abrir a página de novo. O que volta?"),
            [_("Nada, nos dois"), _("Os três campos, só no novo"), _("Os três campos, nos dois")]),
        "quadros": [
            {"t": _("Abrir a ficha"), "fala": ("developer_test", _("Pessoa Gama, ficha inventada. Vou digitar igual nos dois lados."))},
            {"t": _("Digitar nome e nascimento"), "dedo": 0, "a": {"campos": 2}, "b": {"campos": 2, "guardados": 2}},
            {"t": _("Digitar 20 cigarros por dia"), "dedo": 2, "a": {"campos": 3}, "b": {"campos": 3, "guardados": 3},
                "fala": ("developer_test", _("Vinte por dia. Agora eu puxo a rede."))},
            {"t": _("A rede cai"), "a": {"rede": False}, "b": {"rede": False},
                "fala": ("developer_quality", _("A [NOME_DOUTORA_2] contou na entrevista: “Perdi tudo”. Foi nessa hora."))},
            {"t": _("Abrir a página de novo"), "a": {"rede": True, "campos": 0}, "b": {"rede": True, "rascunho": True},
                "ea": (False, _("Em branco")), "eb": (True, _("Voltaram três")),
                "fala": ("developer_test", _("Voltou no novo. No antigo a médica pergunta tudo outra vez."))}],
        "conferir": [("preencher", _("Preencher um campo")), ("rede", _("Derrubar a rede")), ("abrir", _("Abrir a página de novo"))],
        "dica": _("Preencha alguns campos e derrube a rede quando quiser."),
        "decisao": (_("Como a ficha volta para a médica?"), [
            ("rascunho", _("Como rascunho, com o que falta marcado"), ("developer_quality", _("Boa. E rascunho não entra na lista de pacientes. Anota isso no checklist."))),
            ("salva", _("Como ficha salva"), ("developer_quality", _("Aí ela fecha a consulta sem ver que faltaram duas respostas."))),
            ("perguntar", _("Perguntar para a [NOME_DOUTORA_2]"), ("developer_test", _("Pergunta sim. Eu deixo o caso pendente até ela responder.")))]),
    }

    TESTES_ANIMADOS["co_espacos"] = {
        "rota": "corporativo", "titulo": _("Três espaços no 48213"), "lugar": _("Mesa do [NOME_CO_DEV]"),
        "sala": ("co_dev", "co_legado"), "app": "chamado",
        "lados": (("sgc", "SGC"), ("compasso", "Compasso")),
        "palpite": ("co_dev", _("Vou resolver o 48213 com três espaços no lugar da descrição. Quem aceita?"), [_("Os dois"), _("Só o SGC"), _("Nenhum")]),
        "quadros": [
            {"t": _("Abrir o 48213"), "fala": ("co_dev", _("Peguei o 48213 numa cópia. SGC de um lado, a nossa camada do outro."))},
            {"t": _("Digitar três espaços"), "dedo": "texto", "a": {"texto": "   "}, "b": {"texto": "   "},
                "fala": ("co_legado", _("O truque de 2011. Ainda funciona."))},
            {"t": _("Resolver"), "dedo": "resolver", "a": {"resolvido": True}, "b": {"recusado": True},
                "ea": (False, _("Fechou sem explicação")), "eb": (True, _("Recusou")), "fala": ("co_dev", _("Passou no SGC. No nosso, parou."))},
            {"t": _("Usar o modelo de VPN"), "dedo": "texto", "so_b": True, "b": {"texto": TA_MODELO_VPN, "recusado": False},
                "ea": (None, _("Já está fechado")), "fala": ("co_dev", _("Agora com o modelo."))},
            {"t": _("Resolver de novo"), "dedo": "resolver", "so_b": True, "b": {"resolvido": True},
                "ea": (False, _("Solução em branco")), "eb": (True, _("Dá para ler o que foi feito")), "fala": ("co_legado", _("Essa o [NOME_CO_SOLICITANTE] consegue ler."))}],
        "conferir": [("vazio", _("Resolver sem escrever nada")), ("curto", _("Resolver com “ok”")), ("modelo", _("Resolver com o modelo"))],
        "dica": _("Escolha um texto e toque em Resolver."),
        # Os códigos são os da bancada: co_farol_escolher_patch(_return) já abre com a escolha marcada.
        "decisao": (_("Onde a regra deve ficar?"), [
            ("tela", _("Só na tela"), ("co_dev", _("O botão travou. Agora olha o que chegou pela integração."))),
            ("atomico", _("No servidor, só para este chamado"), ("co_dev", _("Fechou. E olha o 48214 ali, continua do jeito que estava."))),
            ("todos", _("Em todos os chamados de uma vez"), ("co_dev", _("Pô, aí eu resolvo a VPN e fecho a impressora do Financeiro junto.")))]),
    }
