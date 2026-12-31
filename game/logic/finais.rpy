# finais.rpy
# -------------------------------
# RANKING E FINAIS: leitura do que a partida guardou
# -------------------------------
# Nada aqui concede ponto durante o jogo: as contas só leem o estado e podem ser refeitas
# em qualquer save, inclusive os de antes deste arquivo. O namoro não entra no ranking.
# Tabelas e textos: data/finais.rpy. Limiares e simulação: docs/guia/ranking-e-finais.md.

# Finais e faixas já vistos neste aparelho: {"carreira": [ids], "vida": [ids],
# "rotas": {id: rota em que o final apareceu}, "faixas": {rota: letra},
# "melhores": {rota: {"letra", "total", "pontos": {parte: inteiro}}},
# "concluidas": {rota: [ilustrações do curta que a última conclusão mostrou]}}.
# "faixas" é o que o álbum e o portal mostram; "concluidas" libera a Bia e os filmes (finais_concluidas).
default persistent.rw_finais = None

init python:
    # Saídas a lugares da cidade e encontros; estudo, mentoria e trabalho não entram.
    FINAIS_CONQUISTAS_FORA = ("namoro_joice_conq", "ponto_joice_conq")
    FINAIS_ACOES_PASSEIO = ("visita_publica", "oficina", "convivencia", "praia_curta", "praia_descanso", "grupo")

    def finais_txt(texto, **valores):
        """Texto traduzido, com os nomes do elenco e os valores no lugar."""
        t = renpy.substitute(__(texto))
        return t.format(**valores) if valores else t

    def finais_lista(nomes):
        nomes = list(nomes)
        if len(nomes) < 2:
            return "".join(nomes)
        return __("{varios} e {ultimo}").format(varios=", ".join(nomes[:-1]), ultimo=nomes[-1])

    # ---------------- leitura da partida ----------------

    FINAIS_PREFIXOS = {"saude": ("saude", "sa_"), "startup": ("st_",), "corporativo": ("co_",)}

    def finais_decisoes(rota):
        """(ids sem apoio, ids com revisão) da rota, na ordem em que foram respondidos."""
        feitas = [(d, v) for d, v in store.aprendizagem.items() if d.startswith(FINAIS_PREFIXOS[rota])]
        return [d for d, v in feitas if v], [d for d, v in feitas if not v]

    def finais_favores():
        """Concluídos, sem o encontro com Joice (o namoro não vale pontos) e sem os que são só lembrança."""
        return [f for f in FAVORES if f != "convite_joice" and f not in FAVORES_SO_LEMBRANCA and favor_estado(f)["concluido"]]

    def finais_passeios(rota):
        """Encontros e lugares diferentes. Voltar ao mesmo lugar não soma de novo.
        A gente da cidade e a cozinha de Rafa ficam fora: são conversas, sem ponto."""
        lugares = set()
        for reg in store.im_feitas.get(rota, {}).values():
            for poi, acao, alvo in reg.get("acoes", []):
                if acao == "convivencia" and (alvo in GENTE_ENCONTROS or alvo == "rafa_cozinha"):
                    continue
                if acao in FINAIS_ACOES_PASSEIO:
                    # Ficar e descansar na areia são a mesma praia.
                    lugares.add(("praia", poi) if acao.startswith("praia_") else (acao, alvo))
        return len(lugares) + len(store.joice_encontros) + len(getattr(store, "encontros_semana7", {}))

    def finais_extras(rota):
        """Conquistas de cenas e jogos, mais meio ponto por registro extra. As do namoro ficam fora."""
        ids = [a["id"] for a in conquistas_extra_obtidas(rota) if a["id"] not in FINAIS_CONQUISTAS_FORA]
        return len(ids) + 0.5 * extras_contagem(rota)[0]

    # ---------------- pontos ----------------

    def finais_pontos_decisoes(rota, sozinho, revistas):
        """Valem as melhores respostas, até o número de decisões nomeadas da rota: responder mais nunca tira ponto."""
        meta = len([d for d in FINAIS_DECISOES if d.startswith(FINAIS_PREFIXOS[rota])])
        sozinho = min(sozinho, meta)
        return 25.0 * (sozinho + 0.7 * min(revistas, meta - sozinho)) / meta

    def finais_pontos(rota=None):
        """{parte: pontos} com frações; a soma vai de 0 a 100."""
        rota = rota or current_route()
        sem, com = finais_decisoes(rota)
        descobertos, total_reg = registros_contagem(rota)
        confirmadas, pendentes = resumo_escritas()
        plano = [p for p in store.planejamentos.values() if p.get("total")]
        cobertura = max([p["cobertura"] / float(p["total"]) for p in plano] or [0])
        escrita = 2.5 if confirmadas else 1.0 if pendentes else 0
        favores = len(finais_favores())
        return {
            "entrega": float(FINAIS_ENTREGA_PONTOS[projeto_avaliar(rota)["status"]]),
            "decisoes": finais_pontos_decisoes(rota, len(sem), len(com)),
            "notebook": 10.0 * descobertos / total_reg if total_reg else 0.0,
            "escrita": escrita + 2.5 * min(1.0, cobertura),
            "amizades": 15.0 * min(1.0, projeto_relacoes(rota)["pontos"] / FINAIS_AMIZADE_META[rota]),
            "vida": float(min(10, 2 * favores + finais_passeios(rota))),
            "extras": float(min(5, finais_extras(rota))),
        }

    def finais_faixa(total, status):
        """Letra do ranking. Falha crítica para em B; S+ pede entrega consistente."""
        for letra, minimo, _cor, _frase in FINAIS_FAIXAS:
            if total < minimo:
                continue
            if letra == "S+" and status != "consistente":
                continue
            if status == "revisao" and letra in ("S+", "S", "A"):
                continue
            return letra
        return FINAIS_LETRAS[-1]

    def finais_ranking(rota=None):
        rota = rota or current_route()
        pontos = finais_pontos(rota)
        # O total que decide a faixa é o mesmo número inteiro que a tela mostra.
        total = int(round(sum(pontos.values()) + 1e-6))
        status = projeto_avaliar(rota)["status"]
        letra = finais_faixa(total, status)
        dados = next(f for f in FINAIS_FAIXAS if f[0] == letra)
        i = FINAIS_LETRAS.index(letra)
        return {"letra": letra, "total": total, "pontos": pontos, "status": status, "cor": dados[2],
                "frase": dados[3], "proxima": FINAIS_FAIXAS[i - 1][:2] if i else None,
                "limitada": status == "revisao" and total >= 70}

    # ---------------- finais ----------------

    def finais_carreira(rota=None):
        r = finais_ranking(rota)
        alta = r["letra"] in ("S+", "S", "A")
        if r["status"] == "consistente":
            return "convite" if alta else "mentoria" if r["letra"] == "D" else "renovado"
        if r["status"] == "pendente":
            return "renovado" if alta or r["letra"] == "B" else "mentoria"
        return "mentoria" if alta or r["letra"] == "B" else "correcao"

    def finais_turma(rota=None):
        rota = rota or current_route()
        return (projeto_relacoes(rota)["pontos"] >= 0.75 * FINAIS_AMIZADE_META[rota]
                and len(finais_favores()) >= 2)

    def finais_vida(rota=None):
        estado = getattr(store, "namoro_estado", None)
        if estado == "namoro":
            return "joice_namoro"
        # A resposta dada no encontro vale mais do que a contagem de amizades.
        if estado in ("amizade", "calma"):
            return "joice_amizade"
        if finais_turma(rota):
            return "turma"
        if store.joice_conhecida and get_friendship_point("joice") >= 2 and len(store.joice_encontros) >= 3:
            return "joice_amizade"
        return "trabalho"

    # ---------------- o que o texto cita ----------------

    def finais_proximos(limite=3):
        """Quem ficou perto de fato: conhecidos com amizade a partir de 3, os mais próximos antes."""
        ids = [c for c in route_contacts_order() if getattr(store, "contato_" + c, False) or c in store.contacts]
        ids = [c for c in dict.fromkeys(ids) if get_friendship_point(c) >= 3]
        return sorted(ids, key=lambda c: -get_friendship_point(c))[:limite]

    def finais_decisao_nome(did):
        return finais_txt(FINAIS_DECISOES.get(did, _("uma das conversas com a equipe")))

    def finais_falha(rota=None):
        """Uma falha que aconteceu e como ela foi tratada; None quando não houve nenhuma."""
        rota = rota or current_route()
        av = projeto_avaliar(rota)
        if av["status"] == "revisao":
            caso = next(c["titulo"] for c in av["casos"].values() if c["critica"])
            return finais_txt(_("No último ensaio, uma falha crítica apareceu em “{caso}”. Ela ficou registrada, sem disfarce, e abre o plano de correção."), caso=__(caso))
        if av["status"] == "pendente":
            return finais_txt(_("Um caso chegou à entrega sem comprovação: {caso}. A equipe anotou a pendência em vez de escondê-la."), caso=__(av["pendencias"][0]))
        if av["status"] == "consistente" and projeto_aprendizagem(rota)["primeiro_status"] in ("pendente", "revisao"):
            return finais_txt(_("O primeiro ensaio não passou. Você mudou a cópia, rodou os casos de novo e só entregou depois de ver todos aprovados."))
        _sem, com = finais_decisoes(rota)
        if com:
            return finais_txt(_("Nem tudo saiu na primeira resposta: {decisao} pediu uma segunda olhada, e você refez o raciocínio com a equipe."), decisao=finais_decisao_nome(com[-1]))
        if av["status"] == "nao_avaliado":
            return finais_txt(_("A bancada ficou sem demonstração. É a primeira coisa da lista para uma próxima vez."))
        return None

    def finais_citacoes(rota=None):
        """Frases do que esta partida guardou, na ordem em que aparecem no desfecho."""
        rota = rota or current_route()
        frases = []
        sem, com = finais_decisoes(rota)
        if sem:
            frases.append(finais_txt(_("Você decidiu de primeira, sem apoio, {n} de {t} vezes. Uma delas foi {decisao}."),
                n=len(sem), t=len(sem) + len(com), decisao=finais_decisao_nome(sem[-1]))
                if len(sem) > 1 else finais_txt(_("Você decidiu de primeira, sem apoio, {decisao}."), decisao=finais_decisao_nome(sem[0])))
        perto = [finais_txt(AMIGOS_DATA[c]["name"]) for c in finais_proximos()]
        if perto:
            frases.append(finais_txt(_("Quem mais ficou por perto: {nomes}."), nomes=finais_lista(perto)))
        favores = [__(FAVORES[f]["titulo"]) for f in finais_favores()]
        if favores:
            frases.append(finais_txt(_("Fora do estágio, você foi até o fim em {nomes}."),
                nomes=finais_lista("“%s”" % f for f in favores[-2:])))
        falha = finais_falha(rota)
        if falha:
            frases.append(falha)
        return frases

    def finais_passos(rota=None):
        """{parte: um passo concreto}, só do que ainda dá para somar."""
        rota = rota or current_route()
        _sem, com = finais_decisoes(rota)
        av = projeto_avaliar(rota)
        textos = {}
        if av["status"] == "nao_avaliado":
            textos["entrega"] = finais_txt(_("Abra a bancada nas semanas 6 e 7, rode todos os casos e publique a revisão antes da entrega."))
        elif av["pendencias"]:
            textos["entrega"] = finais_txt(_("Volte à bancada, corrija e rode de novo este caso antes de entregar: {caso}."), caso=__(av["pendencias"][0]))
        if com:
            textos["decisoes"] = finais_txt(_("Antes de responder, consulte o notebook e as pistas da semana. Na próxima, comece por {decisao}."), decisao=finais_decisao_nome(com[0]))
        else:
            textos["decisoes"] = finais_txt(_("Participe das conversas da equipe até o fim: cada decisão respondida conta."))
        faltam = [rec for rec, ok in registros_rota(rota) if not ok]
        if faltam:
            textos["notebook"] = finais_txt(_("Complete o notebook. Falta, por exemplo, o registro “{titulo}”."), titulo=__(faltam[0]["title"]))
        confirmadas, _pend = resumo_escritas()
        textos["escrita"] = (finais_txt(_("Confirme o exercício de escrita depois de conferir os quatro pontos da revisão.")) if not confirmadas
            else finais_txt(_("No planejamento, escolha primeiro os itens sem os quais a entrega não funciona.")))
        distante = min(route_team(rota), key=get_friendship_point)
        textos["amizades"] = finais_txt(_("Passe mais tempo com {nome}: uma conversa no intervalo ou uma resposta no celular já aproxima."), nome=finais_txt(AMIGOS_DATA[distante]["name"]))
        textos["vida"] = finais_txt(_("Aceite um favor e vá até o fim, ou passeie por um lugar novo no tempo livre. Favor concluído vale 2 pontos; passeio, 1."))
        textos["extras"] = finais_txt(_("Diga sim aos convites que aparecem no meio das cenas. Alguns escondem um jogo curto."))
        falta = finais_falta(rota)
        return {p: t for p, t in textos.items() if falta[p] >= 0.5}

    def finais_falta(rota):
        pontos = finais_pontos(rota)
        return {p: maximo - pontos[p] for p, maximo, _n in FINAIS_PARTES}

    def finais_sugestoes(rota=None):
        """Três passos concretos, do que mais pesa para o que menos pesa."""
        rota = rota or current_route()
        textos, falta = finais_passos(rota), finais_falta(rota)
        ordem = sorted(textos, key=lambda p: -falta[p])
        saida = [textos[p] for p in ordem[:3]]
        reserva = [
            finais_txt(_("Responda a outra vaga do portal: a equipe, o projeto e os problemas mudam.")),
            finais_txt(_("Procure no álbum um final que você ainda não viu.")),
            finais_txt(_("Aceite um favor diferente dos que você já fez.")),
        ]
        return (saida + reserva)[:3]

    # ---------------- os momentos de cada área ----------------

    def finais_momentos(parte, rota=None):
        """O que esta partida guardou sobre uma área da nota. Lista vazia quando não guardou nada."""
        return globals()["_finais_momentos_" + parte](rota or current_route())

    def _finais_momentos_entrega(rota):
        av = projeto_avaliar(rota)
        if av["status"] == "nao_avaliado":
            return []
        frases = []
        primeiro = projeto_aprendizagem(rota)["primeiro_status"]
        if av["status"] == "consistente" and primeiro in ("pendente", "revisao"):
            frases.append(finais_falha(rota))
        certos = [__(c["titulo"]) for c in av["casos"].values() if c["resultado"] == "aprovado"]
        if certos:
            frases.append(finais_txt(_("Passou no último ensaio: {casos}."), casos=finais_lista("“%s”" % c for c in certos)))
        for c in av["casos"].values():
            if c["resultado"] != "aprovado":
                texto = _("“{caso}” falhou, e a falha é crítica.") if c["critica"] else {
                    "falhou": _("“{caso}” falhou no último ensaio."),
                    "pendente": _("“{caso}” ficou à espera de um acordo com a equipe."),
                    "desatualizado": _("“{caso}” foi testado antes da última mudança, e não depois dela."),
                    "nao_observado": _("“{caso}” chegou à entrega sem teste."),
                }[c["resultado"]]
                frases.append(finais_txt(texto, caso=__(c["titulo"])))
        return frases

    def _finais_momentos_decisoes(rota):
        frases = []
        # O jogo guarda se foi de primeira ou com ajuda, não qual resposta.
        for did, sozinho in store.aprendizagem.items():
            if did.startswith(FINAIS_PREFIXOS[rota]):
                nome = finais_decisao_nome(did)
                texto = _("{decisao}: de primeira.") if sozinho else _("{decisao}: com ajuda.")
                frases.append(finais_txt(texto, decisao=nome[:1].upper() + nome[1:]))
        return frases

    def _finais_momentos_notebook(rota):
        feitos = [__(rec["title"]) for rec, ok in registros_rota(rota) if ok]
        if not feitos:
            return []
        return [finais_txt(_("Você guardou {n} de {t} registros."), n=len(feitos), t=len(route_records(rota)))] + ["“%s”" % t for t in feitos]

    def _finais_momentos_escrita(rota):
        confirmadas, pendentes = resumo_escritas()
        frases = []
        if confirmadas:
            frases.append(finais_txt(_("Você escreveu e conferiu o texto com os quatro pontos da revisão.")))
        elif pendentes:
            frases.append(finais_txt(_("Você escreveu o texto, e a conferência ficou em aberto.")))
        for plano in store.planejamentos.values():
            if plano.get("total"):
                frases.append(finais_txt(_("No planejamento, entraram {n} dos {t} itens de que a entrega dependia."),
                    n=plano["cobertura"], t=plano["total"]))
        return frases

    def _finais_momentos_amizades(rota):
        equipe = sorted(route_team(rota), key=lambda c: -get_friendship_point(c))
        pontos = [get_friendship_point(c) for c in equipe]
        if not pontos[0]:
            return []
        nomes = lambda valor: [finais_txt(AMIGOS_DATA[c]["name"]) for c, p in zip(equipe, pontos) if p == valor]
        perto, longe = nomes(pontos[0]), nomes(pontos[-1])
        if pontos[0] == pontos[-1]:
            return [finais_txt(_("A equipe inteira ficou à mesma distância: {nomes}."), nomes=finais_lista(perto))]
        frases = [finais_txt(_("Quem ficou mais perto: {nomes}."), nomes=finais_lista(perto))]
        if len(longe) <= 3:
            frases.append(finais_txt(_("Quem ficou mais distante: {nomes}."), nomes=finais_lista(longe)))
        return frases

    FINAIS_SEMANA7 = {
        "saude": _("Semana 7: você viu [NOME_JOICE] testar a receita de [NOME_SAUDE_NPC_RECEPCAO]."),
        "startup": _("Semana 7: você ajudou [NOME_ST_CEO] a escrever o texto da loja."),
        "corporativo": _("Semana 7: você ajudou [NOME_CO_DEV] com a agenda do salão da madrinha dele."),
    }

    def _finais_momentos_vida(rota):
        frases = []
        for f in finais_favores():
            semanas = [s for s in favor_estado(f)["semanas"].values() if s]
            texto = _("Semana {s}: você foi até o fim em “{nome}”.") if semanas else _("Você foi até o fim em “{nome}”.")
            frases.append(finais_txt(texto, s=max(semanas or [0]), nome=__(FAVORES[f]["titulo"])))
        vistos = set()
        for semana, reg in sorted(store.im_feitas.get(rota, {}).items()):
            for poi, acao, alvo in reg.get("acoes", []):
                lugar = ("praia", poi) if acao.startswith("praia_") else (acao, alvo)
                if acao in FINAIS_ACOES_PASSEIO and lugar not in vistos and im_poi(poi, rota):
                    vistos.add(lugar)
                    frases.append(finais_txt(_("Semana {s}: {passeio} ({lugar})."), s=semana,
                        passeio=im_rotulo(acao, alvo, poi, rota), lugar=__(im_poi(poi, rota)["nome"])))
        semanas = sorted(store.joice_encontros)
        if semanas:
            frases.append(finais_txt(_("Encontro com [NOME_JOICE] na semana {semanas}.") if len(semanas) == 1
                else _("Encontros com [NOME_JOICE] nas semanas {semanas}."), semanas=finais_lista(str(s) for s in semanas)))
        # O encontro opcional da semana 7 vale um ponto em finais_passeios.
        frases += [finais_txt(FINAIS_SEMANA7[r]) for r in getattr(store, "encontros_semana7", {}) if r in FINAIS_SEMANA7]
        return frases

    def _finais_momentos_extras(rota):
        nomes = [__(a["title"]) for a in conquistas_extra_obtidas(rota) if a["id"] not in FINAIS_CONQUISTAS_FORA]
        nomes += [__(e["title"]) for e, ok in extras_rota(rota) if ok]
        return ["“%s”" % finais_txt(n) for n in nomes]

    # ---------------- retrospectiva ----------------

    def finais_foto_dados(cid):
        """(semana, legenda, prioridade) de uma ilustração vista; None se ela não entra."""
        if jc_foto_de(cid):
            return (8, epi_legenda(cid), 0)
        if cid in FINAIS_FOTOS:
            semana, legenda, prioridade = FINAIS_FOTOS[cid]
            return (semana, finais_txt(legenda), prioridade)
        # Dos dois quadros do beijo, o álbum guarda o de olhos abertos.
        if cid.startswith("beijo_") and not cid.endswith("_abertos"):
            return None
        do_namoro = {"encontro_sim": _("O começo do namoro"), "beijo_": _("O ônibus que a gente deixou passar")}
        do_namoro = next((legenda for inicio, legenda in do_namoro.items() if cid.startswith(inicio)), None)
        encontro = next((e for e in getattr(store, "encontros_feitos", []) if encontro_cg(ENCONTRO_PROGRAMAS[e["programa"]]["cg"], e.get("look")) == cid
                         or (do_namoro and e["fim"] == "namoro")), None)
        if encontro:
            legenda = do_namoro or ENCONTRO_PROGRAMAS[encontro["programa"]]["titulo"]
            return (encontro["semana"], finais_txt(legenda), 0)
        fid = FINAIS_FOTOS_FAVOR.get(cid)
        if fid is None and cid.startswith("favor_"):
            fid = cid[len("favor_"):].replace("_noite", "")
        if fid == "jardim_joice":
            semanas, titulo = favor_estado("foto_joice")["semanas"], _("O gato do jardim")
        elif fid in FAVORES:
            semanas, titulo = favor_estado(fid)["semanas"], FAVORES[fid]["titulo"]
        else:
            return None
        semanas = [s for s in semanas.values() if s]
        return (max(semanas) if semanas else 7, __(titulo), 1)

    def finais_fotos(rota=None, limite=6):
        """Momentos ilustrados desta partida, em ordem de semana: primeiro um de cada semana."""
        rota = rota or current_route()
        candidatas = [c for c in dict.fromkeys(getattr(store, "cg_vistas", None) or ()) if c in CGS and cg_disponivel(c)]
        foto = jc_foto_id(rota, jc_feitos["foto"]) if jc_feitos.get("foto") is not None and jc_foto and jc_foto["rota"] == rota else None
        if foto:
            candidatas.append(foto)
        dados = [(c,) + finais_foto_dados(c) for c in candidatas if finais_foto_dados(c)]
        dados.sort(key=lambda d: (d[3], d[1]))
        escolhidas, semanas, titulos = [], set(), set()
        for repetir in (False, True):
            for d in dados:
                if len(escolhidas) >= limite or d in escolhidas or d[2] in titulos or (d[1] in semanas and not repetir):
                    continue
                escolhidas.append(d)
                semanas.add(d[1])
                titulos.add(d[2])
        escolhidas.sort(key=lambda d: d[1])
        return [{"cid": c, "semana": s, "legenda": l} for c, s, l, _p in escolhidas] or [
            {"cid": "quarto", "semana": 1, "legenda": __(EPI_LEGENDAS["quarto"])}]

    def finais_pessoas(rota=None, limite=6):
        """Retratos da retrospectiva. Joice entra sempre que você a conheceu."""
        rota = rota or current_route()
        ids = [c for c in chat_contatos_ordem() if c in AMIGOS_DATA and getattr(store, "contato_" + c, False)]
        ids.sort(key=lambda c: -get_friendship_point(c))
        ids = ids[:limite]
        if store.joice_conhecida:
            ids = ["joice"] + [c for c in ids if c != "joice"][:limite - 1]
        return ids

    # ---------------- álbum ----------------

    def finais_album():
        dado = persistent.rw_finais
        if not hasattr(dado, "get"):
            dado = {}
        return {"carreira": [i for i in dado.get("carreira", ()) if i in FINAIS_CARREIRA],
                "vida": [i for i in dado.get("vida", ()) if i in FINAIS_VIDA],
                "rotas": {i: r for i, r in (dado.get("rotas") or {}).items() if r in ROUTES},
                "faixas": {r: l for r, l in (dado.get("faixas") or {}).items() if r in ROUTES and l in FINAIS_LETRAS}}

    def finais_concluidas():
        """{rota: as ilustrações do curta que a última conclusão mostrou}. Fica à parte do álbum: zerar
        isto fecha o caso da Bia e os filmes de outras partidas, e não apaga final, letra nem melhor partida."""
        dado = persistent.rw_finais
        dado = dado.get("concluidas") if hasattr(dado, "get") else None
        return {r: [c for c in CURTA_FILME[r] if c in (cenas or ())]
                for r, cenas in (dado.items() if hasattr(dado, "items") else ()) if r in ROUTES}

    def finais_pontos_inteiros(r):
        return {p: int(round(v)) for p, v in r["pontos"].items()}

    def finais_melhores():
        """{rota: a melhor partida guardada}. Uma entrada incompleta conta como ausente."""
        dado = persistent.rw_finais
        dado = dado.get("melhores") if hasattr(dado, "get") else None
        partes = {p for p, _m, _n in FINAIS_PARTES}
        return {r: m for r, m in (dado.items() if hasattr(dado, "items") else ())
                if r in ROUTES and hasattr(m, "get") and m.get("letra") in FINAIS_LETRAS
                and isinstance(m.get("total"), int) and set(m.get("pontos") or ()) == partes}

    def finais_antes():
        """A melhor partida desta rota antes desta, ou None."""
        return getattr(store, "finais_marca", None) and store.finais_marca.antes or None

    def finais_registrar(chave, fid=None):
        """Guarda no álbum o que acabou de aparecer: um final ("carreira" ou "vida") ou a melhor letra da rota ("faixas")."""
        rota = current_route()
        album = finais_album()
        melhores, concluidas = finais_melhores(), finais_concluidas()
        if chave == "faixas":
            concluidas[rota] = curta_cenas()
            r = finais_ranking(rota)
            fid = r["letra"]
            anterior = melhores.get(rota)
            if store.finais_marca.antes is None:
                store.finais_marca.antes = dict(anterior or {})
            if anterior is None or (-FINAIS_LETRAS.index(fid), r["total"]) > (-FINAIS_LETRAS.index(anterior["letra"]), anterior["total"]):
                melhores[rota] = {"letra": fid, "total": r["total"], "pontos": finais_pontos_inteiros(r)}
            antiga = album["faixas"].get(rota)
            if antiga is None or FINAIS_LETRAS.index(fid) < FINAIS_LETRAS.index(antiga):
                album["faixas"][rota] = fid
        else:
            if fid not in album[chave]:
                album[chave].append(fid)
            album["rotas"].setdefault(fid, rota)
        persistent.rw_finais = dict(album, melhores=melhores, concluidas=concluidas)
        renpy.save_persistent()

    def finais_album_total():
        album = finais_album()
        return len(album["carreira"]) + len(album["vida"]), len(FINAIS_CARREIRA) + len(FINAIS_VIDA)
