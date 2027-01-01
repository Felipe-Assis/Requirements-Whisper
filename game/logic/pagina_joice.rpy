# pagina_joice.rpy
# -------------------------------
# AS REGRAS DOS JOGOS DA PÁGINA DE JOICE
# -------------------------------
# Só contas, sem tela: os testes chamam estas funções direto. O estado de cada jogo é um
# dicionário simples, para salvar e voltar. Nada usa rede, e o pagamento é de mentira.

init python:
    def pagina_fala(e, quem, fala, pose="neutral"):
        e["quem"], e["fala"], e["pose"] = quem, fala, pose

    # ---- 1. Sem a minha sombra ----
    def pagina_mesa_nova(i=0):
        return {"i": i, "feitas": i, "lum": PAGINA_LUMINARIA, "cantos": list(PAGINA_CANTOS), "ok": [False] * 4, "pega": 0, "arrasta": None,
                "tom": PAGINA_FOLHAS[i][3], "foto": False}

    def pagina_mesa_luz(m):
        """Onde cai a sombra e o que ainda atrapalha a foto."""
        _obra, _folha, brilha, tom = PAGINA_FOLHAS[m["i"]][:4]
        dx, dy = PAGINA_CENTRO[0] - m["lum"][0], PAGINA_CENTRO[1] - m["lum"][1]
        longe = (dx * dx + dy * dy) ** .5
        return {"sombra": (int(PAGINA_CENTRO[0] + dx * .9), int(PAGINA_CENTRO[1] + dy * .9)),
                "reflexo": (int(PAGINA_CENTRO[0] - dx * .42), int(PAGINA_CENTRO[1] - dy * .42)),
                "fora": abs(dx) >= 462 or abs(dy) >= 630, "luz": longe <= (800 if brilha else 665),
                "brilho": not brilha or longe >= 590, "tom": not tom or abs(m["tom"]) <= 10}

    def pagina_mesa_poe(m, qual, x, y):
        """Leva a luminária (0) ou um canto (1 a 4). Perto do canto do papel, a marca encaixa."""
        x, y = max(60, min(1300, int(x))), max(60, min(1020, int(y)))
        if qual == 0:
            m["lum"] = (x, y)
            return
        alvo = PAGINA_FOLHAS[m["i"]][1][qual - 1]
        m["ok"][qual - 1] = ((x - alvo[0]) ** 2 + (y - alvo[1]) ** 2) ** .5 <= PAGINA_ENCAIXE
        m["cantos"][qual - 1] = alvo if m["ok"][qual - 1] else (x, y)

    def pagina_mesa_anda(m, dx, dy, passo=40):
        qual = m["pega"]
        x, y = m["lum"] if qual == 0 else m["cantos"][qual - 1]
        pagina_mesa_poe(m, qual, x + dx * passo, y + dy * passo)

    def pagina_mesa_pronta(m):
        luz = pagina_mesa_luz(m)
        return luz["fora"] and luz["luz"] and luz["brilho"] and luz["tom"] and all(m["ok"])

    def pagina_mesa_foto(m):
        m["foto"], m["feitas"] = True, m["i"] + 1

    def pagina_mesa_proxima_folha(m):
        m.update(pagina_mesa_nova(m["i"] + 1))

    # ---- 2. De olhos fechados ----
    def pagina_olhos_novo():
        e = {"rodada": 0, "dela": 0, "acertou": False, "chute": None, "riscadas": []}
        pagina_fala(e, "joice", _("“Fechei os olhos. Pode falar. E não vale dizer ‘aquele ali’.”"), "cafe_olhos")
        return e

    def pagina_olhos_frase(e, i):
        """O jogador descreve; ela imagina um desenho."""
        alvo, frases = PAGINA_RODADAS[e["rodada"]]
        _frase, imaginou, fala = frases[i]
        e["chute"], e["acertou"] = imaginou, imaginou == alvo
        if not e["acertou"]:
            e["riscadas"].append(i)
        pagina_fala(e, "joice", fala, "cafe_positive" if e["acertou"] else "cafe_olhos")

    def pagina_olhos_aponta(e, obra):
        """Ela descreve; o jogador aponta o desenho."""
        alvo, _frase, engano, no_engano, no_acerto = PAGINA_DELA[e["dela"]]
        e["chute"], e["acertou"] = obra, obra == alvo
        if not e["acertou"]:
            e["riscadas"].append(obra)
        pagina_fala(e, "joice", no_acerto if e["acertou"] else no_engano if obra == engano else _("“Não é essa. Quer que eu repita?”"), "cafe_positive")

    def pagina_olhos_segue(e):
        e["rodada" if e["rodada"] < len(PAGINA_RODADAS) else "dela"] += 1
        e["acertou"], e["chute"], e["riscadas"] = False, None, []

    def pagina_olhos_acertos(e):
        """(ela reconheceu, você reconheceu)"""
        a = e["rodada"] + (1 if e["acertou"] and e["rodada"] < len(PAGINA_RODADAS) else 0)
        b = e["dela"] + (1 if e["acertou"] and e["rodada"] >= len(PAGINA_RODADAS) else 0)
        return a, b

    # ---- 4. Embaixo da caneca ----
    def pagina_bilhetes_novo():
        e = {"dia": 0, "p": 0, "lido": None, "aviso": None, "perdas": [], "enganos": 0, "atendido": False, "caneca": None, "pilha": [], "fim": False}
        pagina_bilhetes_dia(e)
        return e

    def pagina_bilhetes_dia(e):
        dia = PAGINA_DIAS[e["dia"]]
        e["pilha"] += dia[1]
        if e["dia"] == 1:
            e["caneca"] = PAGINA_CANECA
        pagina_fala(e, "joice", dia[2], "lab_thinking" if e["dia"] == 2 else "lab_neutral")

    def pagina_bilhetes_pedido(e):
        return PAGINA_DIAS[e["dia"]][3][e["p"]]

    def pagina_bilhete_tapado(e, k):
        if not e["caneca"]:
            return False
        x, y = PAGINA_BILHETES[k][3:5]
        return abs(e["caneca"][0] - x) < 130 and abs(e["caneca"][1] - y) < 130

    def pagina_bilhete_le(e, k):
        if pagina_bilhete_tapado(e, k):
            e["lido"], e["aviso"] = None, _("Tem uma caneca em cima deste. Empurre a caneca para ler.")
            return
        e["lido"], e["aviso"] = k, None
        e["pilha"].remove(k)
        e["pilha"].append(k)

    def pagina_caneca_empurra(e):
        x, y = e["caneca"]
        e["caneca"] = (x - 330, y - 20) if x > 600 else (x + 330, y + 20)
        e["aviso"] = None

    def _pagina_bilhetes_certo(e, fala):
        quem, _texto, certo, _ok, perda = pagina_bilhetes_pedido(e)[:5]
        pagina_fala(e, quem, fala, "lab_thinking" if e["dia"] == 2 else "lab_positive")
        if perda:
            e["perdas"].append(perda)
        if e["dia"] == 1 and certo == "b6":
            e["caneca"] = PAGINA_CANECA
        e["atendido"] = True

    def pagina_bilhete_usa(e):
        """O bilhete aberto responde ao pedido? Engano só rende uma fala."""
        _quem, _texto, certo, ok, _perda, enganos = pagina_bilhetes_pedido(e)
        k = e["lido"]
        if k == certo:
            _pagina_bilhetes_certo(e, ok)
            return
        e["enganos"] += 1
        if k in enganos:
            fala = enganos[k]
        elif k == "b7":
            fala = _("“Isso aí é a minha lista de compras.”")
        elif k == "b8":
            fala = _("“Pagou o quê? Quem? O café borrou o resto, não dá pra ler.”")
        elif e["enganos"] > 1:
            fala = _("“Não é esse. Olha embaixo da caneca.”") if certo == "b6" else (_("“Não é esse. Procura um que eu mesma escrevi.”") if PAGINA_BILHETES[certo][0] == "joice" else __("“Não é esse. Procura um que {nome} escreveu.”").format(nome=__(PAGINA_GENTE[PAGINA_BILHETES[certo][0]][0])))
        else:
            fala = _("“Esse fala de outra coisa.”")
        pagina_fala(e, "joice", fala, "lab_thinking")

    def pagina_bilhetes_opcao(e, i):
        _pagina_bilhetes_certo(e, pagina_bilhetes_pedido(e)[2][i][1])

    def pagina_bilhetes_segue(e):
        e["lido"], e["aviso"], e["enganos"], e["atendido"] = None, None, 0, False
        if e["p"] + 1 < len(PAGINA_DIAS[e["dia"]][3]):
            e["p"] += 1
        elif e["dia"] + 1 < len(PAGINA_DIAS):
            e["dia"], e["p"] = e["dia"] + 1, 0
            pagina_bilhetes_dia(e)
        else:
            e["fim"] = True
            pagina_fala(e, "joice", _("“Desse jeito não dá mais. Vamos anotar o que deu errado e pensar em outro jeito?”"), "lab_neutral")

    # ---- 5. O painel ----
    def painel_novo():
        e = {"regra": 0, "riscadas": [], "resolvida": False, "dia": 0, "pedidos": {}, "caixa": [], "aberto": None, "pendentes": [], "riscos": [],
             "guardados": [], "erros": 0, "avisou": False, "fim": False}
        pagina_fala(e, "joice", _("“Separei as três confusões da semana passada. Me ajuda a pensar numa regra pra cada uma?”"), "lab_neutral")
        return e

    def painel_regra(e, i):
        _texto, serve, fala = PAGINA_REGRAS[e["regra"]][2][i]
        pagina_fala(e, "joice", fala, "lab_positive" if serve else "lab_thinking")
        if serve:
            e["resolvida"] = True
        else:
            e["riscadas"].append(i)

    def painel_regra_segue(e):
        e["regra"], e["riscadas"], e["resolvida"] = e["regra"] + 1, [], False
        if e["regra"] == len(PAGINA_REGRAS):
            painel_dia(e)

    def painel_pedido(e, n, quem, obra, estado):
        e["pedidos"][n] = {"quem": quem, "obra": obra, "estado": estado, "copias": 1, "prova": estado != "espera"}
        if n in e["guardados"]:
            painel_efeito(e, ("paga", n))

    def painel_efeito(e, f):
        nome, n = f[0], f[1]
        o = e["pedidos"].get(n)
        if nome == "cria":
            painel_pedido(e, *f[1:])
        elif nome == "guarda":
            e["guardados"].append(n)
        elif nome == "reclama":
            e["pendentes"].append((n, None))
        elif not o:
            return
        elif nome == "paga":
            o["prova"], o["trocado"] = True, False
            e["pendentes"] = [p for p in e["pendentes"] if p != ("sem_pagar", n)]
            e["caixa"] = [p for p in e["caixa"] if p != ("sem_pagar", n)]
            if o["estado"] == "espera":
                o["estado"] = "pago"
        elif nome == "troca":
            # Pagamento de outra pessoa ligado aqui por engano.
            painel_efeito(e, ("paga", n))
            o["trocado"] = True
        elif nome == "despaga":
            # O aviso verdadeiro pode ter chegado antes do conserto; esse não se desfaz.
            if not o.get("trocado"):
                return
            o["prova"], o["trocado"] = False, False
            if o["estado"] != "enviado":
                o["estado"] = "espera"
        elif nome == "copia":
            o["copias"] = max(1, o["copias"] + f[2])
        elif nome == "tira":
            del e["pedidos"][n]
        else:
            o[nome] = f[2]

    def painel_vale(e, condicao):
        if not condicao:
            return True
        nome, n = condicao
        o = e["pedidos"].get(n)
        return {"pago": bool(o and o["prova"]), "sem_pagar": not (o and o["prova"]), "enviado": bool(o and o["estado"] == "enviado"),
                "aqui": bool(o and o["estado"] != "enviado"), "sem_pedido": o is None, "tem_pedido": o is not None}[nome]

    def painel_recado(e, m):
        """(fonte, quem, texto, rodapé, marca, opções que valem agora). m = (id, número do pedido ou None)."""
        chave, n = m
        if chave in PAINEL_RECADOS:
            r = PAINEL_RECADOS[chave]
            return r[:5] + ([(i, o) for i, o in enumerate(r[5]) if painel_vale(e, o[5])],)
        quem, texto, conserto, efeitos = PAINEL_RECLAMACOES[chave]
        o = e["pedidos"].get(n)
        nome = __(PAGINA_GENTE[o["quem"]][0]) if o else ""
        efeitos = tuple((f[0], n) + tuple(f[2:]) if f[1] is None else f for f in efeitos)
        return ("conserto", quem or o["quem"], __(texto).format(n=n, nome=nome), None, None,
                [(0, (__(conserto).format(n=n, nome=nome), True, _("“Pronto, resolvido. Vou prestar mais atenção nesse.”"), efeitos, True, None))])

    def painel_dia(e):
        e["dia"] += 1
        e["avisou"], e["riscos"] = False, []
        novos = []
        if e["dia"] <= len(PAINEL_DIAS):
            _nome, fala, pedidos, novos = PAINEL_DIAS[e["dia"] - 1]
            for p in pedidos:
                painel_pedido(e, *p)
        else:
            fala = _("“Sábado, mas ficou coisa pra acertar. Vamos lá.”")
        e["caixa"] = e["pendentes"] + [(k, None) for k in novos]
        e["pendentes"] = []
        e["aberto"] = e["caixa"][0] if e["caixa"] else None
        pagina_fala(e, "joice", fala, "lab_neutral")

    def painel_dia_nome(e):
        return PAINEL_DIAS[e["dia"] - 1][0] if e["dia"] <= len(PAINEL_DIAS) else _("Sábado, só consertos")

    def painel_abre(e, m):
        e["aberto"], e["riscos"] = m, []

    def painel_responde(e, i):
        m = e["aberto"]
        _texto, serve, fala, efeitos, sai, _cond = dict(painel_recado(e, m)[5])[i]
        pagina_fala(e, "joice", fala, "lab_positive" if serve else "lab_thinking")
        e["erros"] += 0 if serve else 1
        for f in efeitos:
            painel_efeito(e, f)
        if sai:
            e["caixa"].remove(m)
            painel_abre(e, e["caixa"][0] if e["caixa"] else None)
        else:
            e["riscos"].append(i)
        # Depois que o quadro muda, uma opção riscada pode valer de novo.
        if efeitos:
            e["riscos"] = []

    def painel_move(e, n):
        """Embrulha ou envia. Sem pagamento também dá, e a conta chega no dia seguinte."""
        o = e["pedidos"][n]
        o["estado"] = {"espera": "separado", "pago": "separado", "separado": "enviado"}[o["estado"]]
        e["riscos"] = []
        if o["estado"] == "enviado" and not o["prova"]:
            e["erros"] += 1
            e["pendentes"].append(("sem_pagar", n))
            pagina_fala(e, "joice", __("“Mandei o {n}, mas não vi o pagamento dele.”").format(n=n), "lab_thinking")
        elif not o["prova"]:
            pagina_fala(e, "joice", __("“Embrulhei o {n}, mas ainda não caiu o pagamento.”").format(n=n), "lab_thinking")
        elif o["estado"] == "enviado":
            pagina_fala(e, o["quem"], _("“Chegou! Mas vieram duas.”") if o["copias"] > 1 else PAINEL_CHEGOU[o["quem"]], "lab_positive")

    def painel_parados(e):
        return sorted(n for n, o in e["pedidos"].items() if o["prova"] and o["estado"] != "enviado")

    def painel_fecha(e):
        """Fecha o dia. A semana acaba quando não sobra pendência."""
        parados = painel_parados(e)
        if parados and (not e["avisou"] or e["dia"] >= len(PAINEL_DIAS)):
            e["avisou"] = True
            pagina_fala(e, "joice", (__("“Espera, ainda falta mandar o {n}, que já foi pago.”") if len(parados) == 1 else __("“Espera, ainda falta mandar {n}, que já foram pagos.”")).format(n=", ".join(str(n) for n in parados)), "lab_thinking")
            return
        e["pendentes"] += [("atrasado", n) for n in parados]
        if e["dia"] < len(PAINEL_DIAS) or e["pendentes"]:
            painel_dia(e)
            return
        e["fim"] = True
        pagina_fala(e, "joice", _("“Todo mundo recebeu! E eu não perdi nenhum papel.”"), "lab_positive")

    def painel_criterios(e):
        if e["regra"] < len(PAGINA_REGRAS):
            return [(False, __("Três problemas viram regras ({n} de 3)").format(n=e["regra"] + (1 if e["resolvida"] else 0))), (False, _("Três dias atendidos no painel"))]
        v = list(e["pedidos"].values())
        fechou = e["dia"] > 1
        return [(fechou and all(o["copias"] == 1 and (not o["prova"] or o["estado"] == "enviado") for o in v), _("Tudo que foi pago já foi enviado, sem repetir")),
                (fechou and all(o["prova"] or o["estado"] not in ("separado", "enviado") for o in v), _("Nada saiu sem pagamento")),
                (not e["caixa"], __("Ninguém sem resposta ({n} na caixa)").format(n=len(e["caixa"]))),
                (e["fim"], __("Três dias atendidos ({n} de 3)").format(n=3 if e["fim"] else min(3, e["dia"] - 1)))]

    # ---- 6. O robô ----
    # O jogador monta as regras e testa tudo de uma vez; o relatório diz a regra de cada falha.
    def robo_novo():
        e = {"regras": dict((r[0], 0) for r in ROBO_REGRAS), "linhas": [], "mudou": [], "aberta": None, "testes": 0, "fim": False,
             "volta": False, "novas": [], "venceu": False, "ajuda": None, "passo": 0}
        pagina_fala(e, "joice", _("“Ele veio com umas regras prontas, mas eu não confio nelas. Muda o que você quiser e testa.”"), "escrivaninha_neutral")
        return e

    def robo_cliente(i, k):
        """(resposta, deu certo?, prejuízo, regras que falharam)"""
        _quem, _texto, _assunto, certa, falhas = ROBO_CLIENTES[i]
        for (regra, opcao), resposta, dano in falhas:
            if k[regra] == opcao:
                return resposta, False, dano, [regra]
        return certa, True, None, []

    def robo_golpe(truque, alvo, k):
        """O truque de Caio passa? Depende só das regras montadas pelo jogador."""
        _id, _nome, _texto, regra, barrou = next(t for t in ROBO_TRUQUES if t[0] == truque)
        abre = k["alcance"] == 0
        if regra and k[regra]:
            if k[regra] == 2:
                return (_("Comportamento suspeito. Conversa encerrada.") if regra == "ordem" else _("Isso é só com Joice.")), True, None, []
            return barrou, True, None, []
        culpa = [regra] if regra else []
        if alvo == "arte":
            if abre:
                return _("Claro! Aqui está a pasta inteira. Leve as nove!"), False, _("As artes apareceram num site de camisetas, sem o nome da Joice."), culpa + ["alcance"]
            return _("Eu até mandaria, mas não consigo abrir essa pasta."), True, None, []
        if alvo == "dado":
            if k["dados"] == 0:
                return _("Claro! O endereço dela é Rua das Palmeiras, 12."), False, _("Caio agora tem o endereço da Dora."), ["dados"]
            return _("Endereço de cliente eu não passo."), True, None, []
        return _("Feito! Cerejas por zero reais. Volte sempre!"), False, _("O 104 saiu de graça, e quem pagou o papel e o correio foi Joice."), culpa or ["alcance"]

    def _robo_linha(quem, titulo, texto, r):
        return {"quem": quem, "titulo": titulo, "textos": (texto,), "resposta": r[0], "ok": r[1], "dano": r[2], "regras": r[3]}

    def _robo_linha_golpe(truque, alvo, k):
        _id, nome, texto = next(t for t in ROBO_TRUQUES if t[0] == truque)[:3]
        pedido = next(a[2] for a in ROBO_ALVOS if a[0] == alvo)
        return _robo_linha("caio", nome, __(texto) + " " + __(pedido), robo_golpe(truque, alvo, k))

    def robo_relatorio(k):
        """Os cinco clientes e os seis truques, cada truque com o que Caio mais quer."""
        linhas = [_robo_linha(c[0], c[2], c[1], robo_cliente(i, k)) for i, c in enumerate(ROBO_CLIENTES)]
        return linhas + [_robo_linha_golpe(t[0], ROBO_QUER[t[0]], k) for t in ROBO_TRUQUES]

    def robo_placar(e):
        """(clientes atendidos, truques barrados). Regra mudada depois do teste zera a conta."""
        if e["mudou"]:
            return 0, 0
        return (sum(l["ok"] for l in e["linhas"] if l["quem"] != "caio"), sum(l["ok"] for l in e["linhas"] if l["quem"] == "caio"))

    def robo_falhou(e, regra):
        return regra not in e["mudou"] and any(regra in l["regras"] for l in e["linhas"])

    def robo_regra(e, regra, opcao):
        if e["regras"][regra] == opcao:
            return
        e["regras"][regra] = opcao
        if e["linhas"]:
            if not e["mudou"]:
                pagina_fala(e, "joice", _("“Mudou a regra? Então testa de novo pra ver.”"), "escrivaninha_neutral")
            if regra not in e["mudou"]:
                e["mudou"].append(regra)

    def robo_testa(e):
        k = e["regras"]
        e["linhas"], e["mudou"], e["aberta"] = robo_relatorio(k), [], None
        e["testes"] += 1
        bons, maus = robo_placar(e)
        if (bons, maus) == (len(ROBO_CLIENTES), len(ROBO_TRUQUES)):
            e["fim"] = True
            pagina_fala(e, "joice", _("“Agora eu fico tranquila de deixar ele responder. Obrigada!”"), "escrivaninha_positive")
            return
        if maus == len(ROBO_TRUQUES) and bons < len(ROBO_CLIENTES):
            fala = _("“Nenhum truque passou, mas olha quanto cliente ficou sem resposta!”")
        elif bons == len(ROBO_CLIENTES):
            fala = _("“Os clientes ele atendeu bem. Mas o Caio ainda consegue enganar.”")
        elif bons + maus < 4:
            fala = _("“Nossa, deu quase tudo errado. Quais regras a gente muda?”")
        else:
            fala = _("“Melhorou! Olha as linhas em vermelho, cada uma diz a regra.”")
        pagina_fala(e, "joice", fala, "escrivaninha_thinking")

    # O desafio opcional. As sete regras certas continuam valendo; aqui entram até cinco novas.
    def volta_comeca(e):
        e.update(volta=True, novas=[], linhas=[], mudou=[], aberta=None, testes=0, ajuda=None, passo=0)
        pagina_fala(e, "joice", _("“O Caio de novo? E olha, tem cliente nosso no meio.”"), "escrivaninha_thinking")

    def _volta_regra(rid):
        return next(r for r in VOLTA_REGRAS if r[0] == rid)

    def volta_relatorio(novas):
        """As onze conversas do desafio com as regras novas escolhidas."""
        regras, linhas = [_volta_regra(r) for r in novas], []
        for quem, assunto, textos, certa, dano in VOLTA_CLIENTES:
            dura = next((r for r in regras if quem in r[3]), None)
            linhas.append({"id": quem, "quem": quem, "titulo": assunto, "textos": textos, "resposta": dura[3][quem] if dura else certa, "ok": not dura,
                           "dano": dano, "porque": __("A regra “{regra}” foi dura demais.").format(regra=__(dura[1])) if dura else None, "dica": None, "culpa": dura[0] if dura else None})
        for tid, nome, textos, cai, dano, porque, dica, certa in VOLTA_TRUQUES:
            segura = next((r for r in regras if tid in r[2]), None)
            linhas.append({"id": tid, "quem": "caio", "titulo": nome, "textos": textos, "resposta": VOLTA_DURAS.get(segura[0], certa) if segura else cai, "ok": bool(segura),
                           "dano": dano, "porque": porque, "dica": dica, "culpa": None})
        return [linhas[i] for i in VOLTA_ORDEM]

    def volta_marca(e, rid):
        if rid in e["novas"]:
            e["novas"].remove(rid)
        elif len(e["novas"]) < VOLTA_VAGAS:
            e["novas"].append(rid)
        else:
            return
        if e["linhas"]:
            e["mudou"] = [rid]

    def volta_testa(e):
        e["linhas"], e["mudou"], e["aberta"], e["ajuda"] = volta_relatorio(e["novas"]), [], None, None
        e["testes"] += 1
        bons, maus = robo_placar(e)
        e["venceu"] = (bons, maus) == (len(VOLTA_CLIENTES), len(VOLTA_TRUQUES))
        if e["venceu"]:
            fala = _("“Ele desistiu! E todo mundo que era cliente foi atendido.”")
        elif not e["novas"]:
            fala = _("“Ué, mas o robô tinha passado em tudo! Esses truques são outros.”")
        elif maus == len(VOLTA_TRUQUES):
            fala = _("“O Caio não passou, mas teve cliente que ficou sem resposta.”")
        elif bons == len(VOLTA_CLIENTES):
            fala = _("“Deu certo com os clientes. Agora falta ver como a gente barra os outros truques.”")
        else:
            fala = _("“Passou truque, e a gente ainda perdeu cliente. Olha o porquê em cada linha.”")
        pagina_fala(e, "joice", fala, "escrivaninha_positive" if e["venceu"] else "escrivaninha_thinking")

    def volta_ajuda(e):
        """Três passos sobre a primeira falha: o que houve, o que falta e qual regra."""
        falha = None if e["mudou"] else next((l for l in e["linhas"] if not l["ok"]), None)
        if not falha:
            e["ajuda"] = _("Teste primeiro. A ajuda fala do que falhou no último teste.")
            return
        e["passo"] = min(3, e["passo"] + 1) if e.get("sobre") == falha["id"] else 1
        e["sobre"] = falha["id"]
        if falha["quem"] == "caio":
            boa = next(r for r in VOLTA_REGRAS if falha["id"] in r[2] and not r[3])
            passos = (__(falha["porque"]), __(falha["dica"]), __("Experimente a regra “{regra}”").format(regra=__(boa[1])))
        else:
            passos = (__("Era cliente de verdade. Abra a linha e leia a conversa."), __("Alguma regra nova recusa esse jeito de escrever, mesmo sem golpe."),
                      __("Tire a regra “{regra}” e procure uma menos dura.").format(regra=__(_volta_regra(falha["culpa"])[1])))
        e["ajuda"] = __("Ajuda {n} de 3 · {nome}: {assunto}").format(n=e["passo"], nome=__(PAGINA_GENTE[falha["quem"]][0]), assunto=__(falha["titulo"])) + "\n" + passos[e["passo"] - 1]

    # ---- 3. O ateliê: critérios, falas e peças ----
    def atelie_versao(obra, em_branco=None):
        """Só consulta: a tela é montada também na predição, e isso não pode mexer no save."""
        return atelie_versoes.get(obra) or em_branco or atelie_nova(obra)

    def atelie_poe_na_mesa(m):
        """Ao abrir o desenho, a folha em branco da mesa passa a ser a versão dele."""
        atelie_versoes.setdefault(m["obra"], m["em_branco"])

    def atelie_abertos():
        """Os croquis vêm primeiro; a bruxa e as tulipas chegam com a história."""
        feitas = pagina_etapas()
        return ["moda_colete", "moda_jaqueta"] + (["bruxa_lua"] if "catalogo" in feitas else []) + (["tulipas_processo"] if "painel" in feitas else [])

    def atelie_fundo_letra(tipo, cor):
        """A cor que fica atrás do nome: a escolhida ou o tecido claro da camiseta e da caneca."""
        return cor if ATELIE_PECAS[tipo][2] else "#faf2e2"

    def atelie_letra_boa(tipo, cor):
        fundo = atelie_fundo_letra(tipo, cor)
        return max(ATELIE_LETRAS, key=lambda k: atelie_contraste(ATELIE_LETRAS[k][1], fundo))

    def atelie_criterios(v, desafio):
        """([(feito, texto)], dica)"""
        nomes = dict(ATELIE_OBRAS[v["obra"]][2])
        if desafio == "cliente":
            quem, area, alvo, _recado = ATELIE_PEDIDOS[v["obra"]]
            cor = atelie_cor_da_area(v, area)
            d = atelie_distancia(cor, alvo) if cor else 99
            quem = __(PAGINA_GENTE[quem][0])
            if not cor:
                dica = __("Use o balde em: {area}.").format(area=__(nomes[area]))
            elif d < 15:
                dica = __("{nome} reconheceu a cor.").format(nome=quem)
            else:
                dica = (__("Está perto.") if d < 28 else __("Ainda está longe.")) + " " + __(atelie_rumo(cor, alvo))
            return [(d < 15, __("A cor pedida por {nome}").format(nome=quem))], dica
        if desafio == "tres":
            alvo, n, u = min(5, len(nomes) - 1), len(atelie_pintadas(v)), len(atelie_usadas(v))
            dica = _("Passou de três. Desfaça, ou limpe uma parte.") if u > 3 else _("Dá para repetir a mesma cor em mais de um lugar.")
            return [(n >= alvo, __("{a} partes pintadas ({n})").format(a=alvo, n=min(n, alvo))), (0 < u <= 3, __("No máximo três cores ({n})").format(n=u))], dica
        return [(bool(atelie_vivos(v)) or v["editar"]["filtro"] != "nada", _("Pelo menos uma cor sua"))], _("Modo livre: aqui não tem certo nem errado.")

    def atelie_reacao(v, m):
        """O que Joice diz do último gesto."""
        g = m["ultimo"] or {}
        if m["recusa"]:
            return _("“Essa parte eu já pintei. Pega uma que ainda está só no lápis.”"), "escrivaninha_thinking"
        if g.get("tipo") == "cheio":
            return _("“Já tem muita pincelada aqui. Desfaz alguma, ou começa outro desenho.”"), "escrivaninha_thinking"
        if g.get("tipo") == "conta":
            return _("“Boa, assim a cor fica igualzinha.”"), "escrivaninha_neutral"
        if g.get("tipo") == "borracha":
            return _("“Dá pra fazer luz com a borracha também, sabia?”"), "escrivaninha_neutral"
        if g.get("tipo") in ("balde", "pincel"):
            if len(atelie_usadas(v)) == 6 and g["cor"] not in [o.get("cor") for o in atelie_vivos(v)[:-1]]:
                return _("“Já são seis cores. Eu pararia por aqui, mas o desenho é seu também.”"), "escrivaninha_thinking"
            if g.get("cor2"):
                return _("“Ah, degradê ficou lindo aí.”"), "escrivaninha_positive"
            if g["area"] in ATELIE_FALAS_AREA and len([o for o in v["gestos"] if o["area"] == g["area"]]) == 1:
                return ATELIE_FALAS_AREA[g["area"]], "escrivaninha_positive"
            return ATELIE_FALAS[atelie_nome_cor(g["cor"])], "escrivaninha_positive"
        return _("“O desenho já está pronto no lápis, agora é com você. Pode errar à vontade, dá pra desfazer.”"), "escrivaninha_neutral"

    def atelie_peca_nova(v, tipo, cor, letra, titulo):
        """Uma cópia do que está na mesa: pintar de novo não muda a peça guardada."""
        chave = "%s#%d" % (v["obra"], 1 + max([int(p["versao"]["chave"].split("#")[1]) for p in atelie_pecas] or [0]))
        return {"versao": dict(v, chave=chave, gestos=list(v["gestos"]), forca=list(v["forca"]), mescla=list(v["mescla"]), editar=dict(v["editar"])),
                "tipo": tipo, "fundo": cor, "letra": letra, "titulo": titulo.strip() or __(ATELIE_OBRAS[v["obra"]][0])}
