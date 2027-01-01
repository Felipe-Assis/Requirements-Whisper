# namoro.rpy
# -------------------------------
# UM CONVITE: quando abre, o que o histórico muda e o que fica depois
# -------------------------------
# O convite abre com 10 de afinidade com Joice, em qualquer semana, e é sempre opcional.
# O encontro acontece no fim de semana, entre o tempo livre e a semana seguinte: não disputa
# minutos com a agenda nem põe ninguém em dois lugares. O clima é 60 do histórico e 40 do dia.
# O namoro não muda pontos do ranking nem o projeto.
default namoro_estado = None  # None, "calma" (cabe mais um encontro), "amizade" ou "namoro"
default namoro_semana = None
default namoro_joice_conq = False
# O ônibus que vocês deixaram passar: vale com beijo ou de mãos dadas.
default ponto_joice_conq = False
default namoro_reacoes_vistas = []
# {"programa", "hora", "objeto", "semana"} do convite aceito; None sem encontro marcado.
default encontro_marcado = None
# Encontros vividos: {"programa", "hora", "objeto", "semana", "clima", "historico", "dia", "fim", "look", "lembrancas"}.
default encontros_feitos = []
default encontro_reparadas = []
default encontro_dia = 0
default encontro_fato = ""
# Pontos de afinidade já dados por algo vivido com Joice. Cada chave vale uma vez.
default joice_pontos_dados = []

init 7 python:
    ENCONTRO_LIMITE = 2

    def joice_favores():
        """Os favores vividos com Joice. Na conta da sopa, só se ela esteve em alguma visita."""
        return FAVORES_COM_JOICE + (("conta_sopa",) if sopa_com_joice() else ())

    # ---------------- afinidade ----------------

    def joice_pontos_vividos():
        """{chave: pontos} do que já aconteceu. Só conta etapa jogada: não há como repetir."""
        pontos = {}
        for fid in joice_favores():
            registro = _favor_ref(fid)
            for etapa in registro["etapas"]:
                if fid != "conta_sopa" or sopa_com_joice(etapa):
                    pontos["%s:%s" % (fid, etapa)] = 0.5
            if registro["concluido"]:
                pontos[fid] = 0.5
        for rota, ids in store.joice_fatos.items():
            for fato in ids:
                pontos["fato:%s:%s" % (rota, fato)] = 0.5
        if store.caneta_emprestada_para == "joice" or "joice" in store.caneta_gestos:
            pontos["caneta"] = 0.5
        return pontos

    def joice_pontos_acertar():
        """Soma o que foi vivido e ainda não contou, inclusive em saves anteriores a esta regra."""
        if not store.joice_conhecida:
            return 0
        dados = list(getattr(store, "joice_pontos_dados", None) or [])
        novos = {c: v for c, v in joice_pontos_vividos().items() if c not in dados}
        if novos:
            store.joice_pontos_dados = dados + sorted(novos)
            add_friendship_point("joice", sum(novos.values()))
        return sum(novos.values())

    def _joice_pontos_ouvinte(evento, favor_id, item_id):
        if evento in ("atualizado", "concluido") and favor_id in joice_favores():
            joice_pontos_acertar()

    FAVORES_EVENTOS.append(_joice_pontos_ouvinte)

    # ---------------- quando abre ----------------

    def namorando():
        return getattr(store, "namoro_estado", None) == "namoro"

    def namoro_comecou_no_domingo():
        """Se foi no encontro de domingo desta semana. Vocês só chegaram em casa às dez."""
        ultimo = store.encontros_feitos[-1] if store.encontros_feitos else None
        return bool(ultimo and ultimo["fim"] == "namoro" and ultimo["semana"] == chat_semana_contexto()
                    and ultimo["hora"].startswith("domingo"))

    def domingo_a_noite(hora, minuto):
        """(hora, minuto) de uma cena de domingo à noite, que nunca vem antes da volta do encontro."""
        return divmod(hora * 60 + minuto + (130 if namoro_comecou_no_domingo() else 0), 60)

    def encontro_falta():
        return max(0, ENCONTRO_AFINIDADE - get_friendship_point("joice"))

    def encontro_situacao():
        """"fechado" (falta afinidade), "pode", "marcado", "namoro", "amizade" ou "fim" (os dois encontros já foram)."""
        if not store.joice_conhecida:
            return None
        estado = getattr(store, "namoro_estado", None)
        if estado in ("namoro", "amizade"):
            return estado
        if getattr(store, "encontro_marcado", None):
            return "marcado"
        if len(getattr(store, "encontros_feitos", [])) >= ENCONTRO_LIMITE:
            return "fim"
        return "fechado" if encontro_falta() else "pode"

    def _encontro_feito(fid):
        return _favor_ref(fid)["concluido"]

    def encontro_programas():
        """[(id, por que está aqui)]: dois sempre existem; os outros vêm do que vocês viveram."""
        saida = [("praca", ""), ("orla", "")]
        if store.jc_feitos.get("lanterna"):
            saida.append(("orla_noite", __("por causa da noite sem luz")))
        if _encontro_feito("cineclube") or _encontro_feito("foto_joice"):
            saida.append(("cinema", __("por causa da sessão do cineclube") if _encontro_feito("cineclube") else __("porque o retrato deu vontade de ver outros")))
        if store.joice_convite_casa and (_encontro_feito("versoes_joice") or 5 in store.joice_encontros or 6 in store.joice_encontros):
            saida.append(("casa", __("porque a casa dela já conhece você")))
        for fid, porque in (("pagina_joice", __("por causa da página dos desenhos")), ("concurso_joice", __("por causa da apresentação da peça")),
                            ("campus_avesso", __("por causa das fotos do campus"))):
            if _encontro_feito(fid):
                saida.append(("mostra", porque))
                break
        feitos = [e["programa"] for e in store.encontros_feitos]
        return [p for p in saida if p[0] not in feitos]

    # ---------------- a cor e o look ----------------

    def joice_cor():
        """A cor que você disse a Joice, no ateliê dela ou na tarde das tintas; None se ainda não disse. A tarde das
        tintas vale mais: nela dá para trocar a do ateliê, que por sua vez não pergunta de novo."""
        cor = getattr(store, "tintas_cor", None) or _favor_ref("pagina_joice")["escolhas"].get("cor_sua")
        return cor if cor in ENCONTRO_CORES else None

    def encontro_look():
        return joice_cor() or "preto"

    def encontro_cg(base, look=None):
        """Id da ilustração na roupa do encontro ("encontro_orla" + "azul"); None se essa arte não existe."""
        look = look or encontro_look()
        cid = ENCONTRO_LOOKS[look]["cgs"].get(base, "%s_%s" % (base, look))
        return cid if cid in CGS and cg_disponivel(cid) else None

    def encontro_objetos():
        registro = _favor_ref("campus_avesso")
        tem = {
            "nada": True,
            "caneta": "joice" in store.caneta_gestos and store.item_caneta,
            "lapis": joice_cor() is not None,
            "fotos": registro["concluido"] and registro["escolhas"].get("destino") != "descartado",
            "bilhete": store.favores_itens.get("foto_joice_bilhete", {}).get("estado") == "posse",
            "sopa": _encontro_feito("conta_sopa"),
            "vela": bool(store.jc_feitos.get("lanterna")),
        }
        return [o for o in ENCONTRO_OBJETOS if tem[o]]

    def encontro_hora_motivo(hora, semana=None):
        """None se o horário cabe; senão, por que não cabe."""
        semana = semana or chat_semana_contexto()
        if hora == "sabado_tarde" and semana == 6 and favor_aceito("copa_aterro"):
            return __("A copa do Aterro é neste sábado à tarde.")
        # Na tarde desse domingo o Danilo conta o sábado no abrigo da chuva (st_sabado_domingo).
        if hora == "domingo_manha" and semana == 4 and current_route() == "startup":
            return __("O domingo tem previsão de chuva.")
        # O convite pode abrir só no fim do próprio sábado.
        if hora == "sabado_tarde" and cel_dia_atual() == "sabado" and (store.game_hour, store.game_minute) > ENCONTRO_HORAS[hora][1:3]:
            return __("O sábado já começou.")
        # Com a ligação da manhã já atendida, uma segunda à noite cairia no mesmo dia.
        if hora.startswith("sabado") and not ligacao_dia_livre(semana, "sabado"):
            return __("O sábado já começou.")
        if hora.startswith("domingo") and not ligacao_dia_livre(semana, "domingo"):
            return __("O domingo já começou.")
        return None

    def encontro_dia_reservado():
        """(semana, dia) do encontro marcado ou do que virou namoro: nesse, Joice ainda fala com você ao telefone."""
        ultimo = store.encontros_feitos[-1] if store.encontros_feitos else None
        encontro = store.encontro_marcado or (ultimo if ultimo and ultimo["fim"] == "namoro" else None)
        return (encontro["semana"], encontro["hora"].split("_")[0]) if encontro else None

    def encontro_horas(programa, semana=None):
        """[(id, motivo ou None)] dos horários do programa."""
        return [(h, encontro_hora_motivo(h, semana)) for h in ENCONTRO_PROGRAMAS[programa]["horas"]]

    def encontro_marcar(programa, hora, objeto="nada"):
        """O jogador convida pelo celular; Joice responde na mesma conversa."""
        if (encontro_situacao() != "pode" or programa not in [p for p, _m in encontro_programas()]
                or hora not in [h for h, m in encontro_horas(programa) if m is None] or objeto not in encontro_objetos()):
            return False
        store.encontro_marcado = {"programa": programa, "hora": hora, "objeto": objeto, "semana": chat_semana_contexto()}
        titulo, quando = __(ENCONTRO_PROGRAMAS[programa]["titulo"]), __(ENCONTRO_HORAS[hora][0]).lower()
        vez = "convite_joice:%d:" % (len(store.encontros_feitos) + 1)
        chat_guardar("joice", "user", __("oi! Topa sair cmg? Pensei em {p}, {h}. Um encontro msm, se vc quiser 🙂").format(p=titulo.lower(), h=quando), vez + "eu")
        if store.encontros_feitos:
            chat_guardar("joice", "assistant", __("topo! Tava torcendo pra vc chamar de novo 💛"), vez + "joice")
            chat_guardar("joice", "assistant", __("dessa vez eu não vou trocar de roupa quatro vezes. Três, no máximo"), vez + "joice2")
        else:
            chat_guardar("joice", "assistant", __("pera, um encontro ENCONTRO? 😅 Topo!"), vez + "joice")
            chat_guardar("joice", "assistant", __("já tô escolhendo a roupa, me ignora. Até lá 💛"), vez + "joice2")
        favor_aceitar("convite_joice")
        return True

    # ---------------- histórico ----------------

    def encontro_favores_parados():
        """Favores com ela que você aceitou e estão parados há duas semanas ou mais."""
        semana = chat_semana_contexto()
        parados = []
        for fid in joice_favores():
            registro = _favor_ref(fid)
            if not favor_aceito(fid) or registro["concluido"]:
                continue
            ultima = max([q["semana"] for q in registro["etapas"].values()] + [store.favores_aceitos[fid]["semana"]])
            # A peça tem uma semana de intervalo prevista entre a prova e a revisão.
            if semana - ultima >= (3 if fid == "concurso_joice" else 2):
                parados.append(fid)
        return parados

    def encontro_pendencias():
        """Ids das pendências reais, na ordem de ENCONTRO_PENDENCIAS, sem as já reparadas."""
        parados = encontro_favores_parados()
        valem = {
            "recusou": any(_favor_ref(f)["escolhas"].get("convite") == "recusado" for f in FAVORES_COM_JOICE),
            "sumiu": len(store.joice_encontros) < 2 and chat_semana_contexto() >= 4,
        }
        return [pid for pid, _fala in ENCONTRO_PENDENCIAS
                if (valem.get(pid) or pid in parados) and pid not in store.encontro_reparadas]

    def encontro_lembrancas_possiveis():
        """O que ela pode lembrar: só o que esta partida viveu e não foi citado no encontro anterior."""
        escolhas = {s: e["escolha"] for s, e in store.joice_encontros.items()}
        concurso = _favor_ref("concurso_joice")["escolhas"]
        fatos = joice_fatos_compartilhados()
        store.encontro_fato = __(fatos[-1]["titulo"]) if fatos else ""
        valem = {
            "abraco": "abraco" in escolhas.values(),
            "concurso_foi": bool(concurso.get("presenca_evento")),
            "concurso_relato": bool(concurso.get("relato_recebido")) and not concurso.get("presenca_evento"),
            "versoes": _encontro_feito("versoes_joice"),
            "pagina": _encontro_feito("pagina_joice"),
            "sopa": _encontro_feito("conta_sopa") and sopa_com_joice(),
            "camisas": _encontro_feito("camisas"),
            "plaquinha": _encontro_feito("plaquinha"),
            "pilha": "joice_pilha" in store.jogos_conversas,
            "campus": _encontro_feito("campus_avesso"),
            "foto": bool(_favor_ref("foto_joice")["escolhas"].get("versao") in ("riso", "tranquila")),
            "gato": "jardim_conhecer" in _favor_ref("foto_joice")["etapas"],
            "lanterna": bool(store.jc_feitos.get("lanterna")),
            "bagunca": escolhas.get(1) == "ouvir",
            "mensagem_prazo": escolhas.get(2) == "ouvir",
            "silencio": bool(set(escolhas.values()) & {"pausa", "companhia"}),
            "estagio": bool(fatos),
            "mensagens": True,
        }
        citadas = {l for e in store.encontros_feitos for l in e["lembrancas"]}
        return [l for l, _f, _r in ENCONTRO_LEMBRANCAS if valem[l] and l not in citadas]

    def encontro_lembrancas():
        """As duas que entram na conversa: a mais marcante e outra de outro momento."""
        return encontro_lembrancas_possiveis()[:2]

    def encontro_historico():
        """0 a 60: o que vocês viveram antes. O segundo encontro já conta o primeiro."""
        pontos = 0.0
        for fid in joice_favores():
            registro = _favor_ref(fid)
            pontos += 2 if registro["concluido"] else 1 if registro["etapas"] and favor_aceito(fid) else 0
        pontos += min(5, len(store.joice_encontros))
        pontos += min(3, len(joice_fatos_compartilhados()))
        pontos += 1 if "joice" in store.caneta_gestos else 0
        pontos += 1 if store.jc_feitos.get("lanterna") else 0
        pontos += 1 if sum(e["escolha"] in ("ouvir", "abraco", "companhia", "pausa") for e in store.joice_encontros.values()) >= 2 else 0
        pontos += 4 * len(store.encontros_feitos)
        pontos -= 2 * min(2, len(encontro_pendencias()))
        return int(max(0, min(60, pontos * 5)))

    def encontro_somar(pontos):
        store.encontro_dia = min(40, store.encontro_dia + pontos * 5)

    def encontro_clima():
        """"perto", "leve" ou "calma"."""
        total = encontro_historico() + store.encontro_dia
        return "perto" if total >= 60 else "leve" if total >= 35 else "calma"

    def encontro_joice_aceita():
        """Ela só pede calma quando ainda não conhece você o bastante; no segundo encontro, a dúvida é menor."""
        return encontro_historico() + store.encontro_dia >= (40 if store.encontros_feitos else 60)

    # ---------------- fim do encontro ----------------

    def encontro_encerrar(fim, lembrancas):
        """Guarda o encontro e o que vocês decidiram: "namoro", "calma" ou "amizade"."""
        marcado = store.encontro_marcado
        if not marcado or fim not in ("namoro", "calma", "amizade"):
            return False
        feito = dict(marcado, clima=encontro_clima(), historico=encontro_historico(), dia=store.encontro_dia, fim=fim, look=encontro_look(),
                     lembrancas=list(lembrancas))
        store.encontros_feitos = list(store.encontros_feitos) + [feito]
        store.encontro_marcado = None
        store.namoro_estado = fim
        favor_retornar("convite_joice", "encontro_%d" % len(store.encontros_feitos))
        if fim == "namoro":
            store.namoro_semana = marcado["semana"]
            store.namoro_joice_conq = True
        if fim != "calma" or len(store.encontros_feitos) >= ENCONTRO_LIMITE:
            favor_concluir("convite_joice", fim)
        return True

    # ---------------- o ponto de ônibus ----------------

    def encontro_ponto_lembranca():
        """A lembrança da espera; None se os encontros já usaram todas."""
        possiveis = encontro_lembrancas_possiveis()
        return next((ENCONTRO_PONTO_LEMBRANCAS[l] for l in ENCONTRO_PONTO_LEMBRANCAS if l in possiveis), None)

    def beijo_cg(roupa, abertos=False):
        """Único lugar que escolhe a ilustração do beijo: pela roupa e pelos olhos dela."""
        return BEIJO_CGS.get(roupa, "beijo_passeio") + ("_abertos" if abertos else "")

    def beijo_pausa(segundos):
        """Pausa que o clique e o pulo não encurtam. Desliga o pulo aqui porque um save feito no meio volta com ele ligado."""
        renpy.stop_skipping()
        store._skipping = False
        renpy.pause(segundos, hard=True)

    def namoro_mensagem(entrega, resposta=None):
        """Leva para a conversa do celular a mensagem que Joice acabou de mandar na cena e a resposta do jogador."""
        papo_guardar("joice", entrega)
        if resposta:
            papo_responder("joice", entrega.replace("chega:", "") + ":eu", resposta)

    def namoro_desde_texto():
        return __("juntos desde a semana {n}").format(n=store.namoro_semana)

    def encontro_etapas_texto():
        """Linhas do cartão no notebook."""
        saida = []
        for i, e in enumerate(store.encontros_feitos, 1):
            saida.append((__(ENCONTRO_PROGRAMAS[e["programa"]]["titulo"]), __("na semana {n}").format(n=e["semana"])))
        if store.encontro_marcado:
            m = store.encontro_marcado
            saida.append((__(ENCONTRO_PROGRAMAS[m["programa"]]["titulo"]), __("marcado: {h}").format(h=__(ENCONTRO_HORAS[m["hora"]][0]).lower())))
        final = {"namoro": __("Vocês estão namorando"), "amizade": __("A amizade ficou do tamanho certo"), "calma": __("Com calma, sem pular página")}.get(store.namoro_estado)
        if final:
            saida.append((final, namoro_desde_texto() if namorando() else __("combinado entre vocês")))
        return saida

    # ---------------- acertos em outros sistemas ----------------

    for _rota in ROUTES:
        ROUTES[_rota].setdefault("conquistas_extra", []).append({"id": "namoro_joice_conq", "var": "namoro_joice_conq",
            "title": _("Sem pular página"), "desc": _("Você e Joice começaram a namorar."), "cena": True})
        ROUTES[_rota]["conquistas_extra"].append({"id": "ponto_joice_conq", "var": "ponto_joice_conq",
            "title": _("Deixa esse passar"), "desc": _("Você e Joice perderam o ônibus de propósito."), "cena": True,
            "icone": "images/mapa/icones/onibus_ponto.png"})

    def _namoro_apos_carregar():
        if store.joice_conhecida:
            joice_pontos_acertar()

    config.after_load_callbacks.append(_namoro_apos_carregar)
